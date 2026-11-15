"""Minimal OpenAI-compatible chat server for a locally cached Qwen model (free, offline).

Serves POST /v1/chat/completions and GET /v1/models on 127.0.0.1:PORT using transformers.
Only what town.py needs is implemented: messages, temperature, max_tokens, usage accounting.
`response_format` is accepted and ignored (no grammar-constrained decoding).

Usage (from a Python environment that has torch+CUDA, transformers and accelerate):
    python local_qwen_server.py --model Qwen/Qwen2.5-7B-Instruct --port 8008
    python local_qwen_server.py --model Qwen/Qwen3-8B --port 8008          # Qwen3: thinking is off unless --think
    (a request may override it per call with {"chat_template_kwargs": {"enable_thinking": true|false}} and bound
    the reasoning with {"thinking_budget": N}; usage reports completion_tokens_details.reasoning_tokens and the
    reasoning text comes back as message.reasoning_content)
Then:
    set OPENAI_API_KEY=local  (any non-empty string)   set OPENAI_BASE_URL=http://127.0.0.1:8008/v1
    python town.py --mode llm --role-model Qwen/Qwen2.5-7B-Instruct --env-model Qwen/Qwen2.5-7B-Instruct ...
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

# Reduce allocator fragmentation; must be set before torch is imported.
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
from http.server import BaseHTTPRequestHandler, HTTPServer

import torch
from torch.nn.attention import SDPBackend, sdpa_kernel
from transformers import AutoModelForCausalLM, AutoTokenizer

# transformers passes enable_gqa=True to SDPA for Qwen2 (4 KV heads); on Windows there is no flash kernel and
# the memory-efficient kernel does not support GQA, so torch silently falls back to the MATH kernel, which
# materialises a [heads, L, L] fp32 matrix (~16 GiB at 8k tokens). Excluding MATH makes torch use cuDNN
# attention (O(L) memory); if no kernel is available the call fails fast instead of paging VRAM.
# Second finding (2026-11-07): cuDNN attention builds a new execution plan for every new KV length, so the
# first generation at any new prompt length crawls at ~3 tok/s (every environment call hit the 240 s cap
# once and only its retry, with a warm plan cache, was fast). Expanding the K/V heads (repeat_kv) instead of
# enable_gqa lets the memory-efficient kernel run, which needs no per-shape plans; it costs a few hundred MB.
try:
    from transformers.integrations import sdpa_attention as _sdpa_integration
    _sdpa_integration.use_gqa_in_sdpa = lambda attention_mask, key: False   # -> repeat_kv, no enable_gqa
except Exception as _e:  # pragma: no cover - older/newer transformers layout
    print(f"[server] warning: could not disable enable_gqa ({_e}); cuDNN path will be used", file=sys.stderr)
SDPA_BACKENDS = [SDPBackend.EFFICIENT_ATTENTION, SDPBackend.FLASH_ATTENTION, SDPBackend.CUDNN_ATTENTION]


def attention_backends():
    """Prefer the memory-efficient kernel; keep cuDNN only as a fallback (never MATH)."""
    try:
        return sdpa_kernel(SDPA_BACKENDS, set_priority=True)
    except TypeError:          # torch < 2.6 has no set_priority
        return sdpa_kernel(SDPA_BACKENDS)

STATE: dict = {"model": None, "tokenizer": None, "name": "", "calls": 0, "max_time": 240.0, "think": False,
               "think_budget": 0}


def load(model_name: str, local_only: bool, memory_fraction: float):
    t0 = time.perf_counter()
    # Fail fast with a CUDA OOM (-> HTTP 500 -> client retry/fallback) instead of letting the Windows driver
    # page VRAM to system memory, which turns one long-prompt prefill into an hours-long stall.
    torch.cuda.set_per_process_memory_fraction(memory_fraction)
    tok = AutoTokenizer.from_pretrained(model_name, local_files_only=local_only)
    # sdpa: no materialised seq x seq attention matrix during prefill (eager needs ~8 GiB at 6k tokens).
    model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.bfloat16, device_map="cuda",
                                                 local_files_only=local_only, attn_implementation="sdpa")
    model.eval()
    STATE.update(model=model, tokenizer=tok, name=model_name)
    print(f"[server] loaded {model_name} in {time.perf_counter() - t0:.1f}s on {torch.cuda.get_device_name(0)}; "
          f"attention={model.config._attn_implementation}, memory fraction={memory_fraction}, "
          f"allocated {torch.cuda.memory_allocated() / 2**30:.1f} GiB", file=sys.stderr, flush=True)


THINK_CLOSE = "\n\nTime is up; I will answer now.\n</think>\n\n"   # closes an over-long reasoning block


def _generate_ids(model, ids: torch.Tensor, kwargs: dict, max_new: int) -> torch.Tensor:
    with attention_backends():
        out = model.generate(input_ids=ids, attention_mask=torch.ones_like(ids), **kwargs, max_new_tokens=max_new)
    new = out[0][ids.shape[1]:]
    del out
    return new


def _ended(tok, model, ids: torch.Tensor) -> bool:
    eos = model.generation_config.eos_token_id
    eos = set(eos if isinstance(eos, (list, tuple)) else [eos]) | {tok.eos_token_id}
    return int(ids[-1]) in eos


@torch.inference_mode()
def generate(messages: list[dict], temperature: float, max_tokens: int, seed: int | None, think: bool | None = None,
             think_budget: int | None = None):
    """Returns (answer_text, prompt_tokens, generated_tokens, reasoning_tokens). With Qwen3 reasoning on, a
    reasoning block that has not closed within ``think_budget`` generated tokens is closed with THINK_CLOSE and
    the model then answers with the rest of ``max_tokens`` (the answer always keeps at least 64 tokens)."""
    tok, model = STATE["tokenizer"], STATE["model"]
    is_qwen3 = "qwen3" in STATE["name"].lower()
    think_on = bool(STATE["think"] if think is None else think)
    template_kwargs = {"enable_thinking": think_on} if is_qwen3 else {}   # only Qwen3 templates take it
    text = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True, **template_kwargs)
    ids = tok([text], return_tensors="pt")["input_ids"].to(model.device)
    prompt_tokens = int(ids.shape[1])
    if seed is not None:
        torch.manual_seed(seed)
    # max_time bounds a pathological generation (e.g. VRAM paged to system memory) instead of hanging
    # the single-threaded server forever; a truncated completion is returned with finish_reason "length".
    kwargs = {"pad_token_id": tok.eos_token_id, "max_time": STATE["max_time"]}
    if temperature and temperature > 0:
        kwargs.update(do_sample=True, temperature=float(temperature), top_p=0.9)
    else:
        kwargs.update(do_sample=False)
    think_end = tok.convert_tokens_to_ids("</think>") if (is_qwen3 and think_on) else None
    if not (isinstance(think_end, int) and think_end >= 0 and think_end != tok.unk_token_id):
        think_end = None
    budget = int(STATE["think_budget"] if think_budget is None else think_budget) if think_end is not None else 0
    budget = min(budget, max(max_tokens - 64, 1)) if budget > 0 else 0
    new_ids = _generate_ids(model, ids, kwargs, budget or max_tokens)
    if budget and int(new_ids.shape[0]) >= budget and not _ended(tok, model, new_ids):   # stopped at the budget
        if not len((new_ids == think_end).nonzero()):        # reasoning still open: close it, then let the model answer
            forced = tok(THINK_CLOSE, return_tensors="pt", add_special_tokens=False)["input_ids"][0].to(model.device)
            new_ids = torch.cat([new_ids, forced])
        remaining = max_tokens - int(new_ids.shape[0])
        if remaining > 0:
            more = _generate_ids(model, torch.cat([ids, new_ids[None, :]], dim=1), kwargs, remaining)
            new_ids = torch.cat([new_ids, more])
    generated = int(new_ids.shape[0])
    reasoning, reasoning_text = 0, ""
    if think_end is not None:
        pos = (new_ids == think_end).nonzero()
        if len(pos):                                # a reasoning block was generated: return only the answer after it
            reasoning = int(pos[-1]) + 1
            reasoning_text = tok.decode(new_ids[:reasoning], skip_special_tokens=True).strip()
            new_ids = new_ids[reasoning:]
    completion = tok.decode(new_ids, skip_special_tokens=True).strip()
    del ids
    torch.cuda.empty_cache()   # hand reserved blocks back so VRAM does not creep across calls
    return completion, prompt_tokens, generated, reasoning, reasoning_text


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):   # quieter default logging
        pass

    def do_GET(self):
        if self.path.startswith("/v1/models"):
            self._send(200, {"object": "list", "data": [{"id": STATE["name"], "object": "model"}]})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        if not self.path.startswith("/v1/chat/completions"):
            self._send(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            req = json.loads(self.rfile.read(length).decode("utf-8"))
            messages = req["messages"]
            temperature = float(req.get("temperature", 0.2))
            max_tokens = int(req.get("max_tokens", 800))
            seed = req.get("seed")
            think = (req.get("chat_template_kwargs") or {}).get("enable_thinking")   # per-request override
            think = None if think is None else bool(think)
            budget = req.get("thinking_budget")
            budget = None if budget is None else int(budget)
            print(f"[server] call {STATE['calls'] + 1} start: max_tokens {max_tokens}, "
                  f"think {STATE['think'] if think is None else think}, "
                  f"budget {STATE['think_budget'] if budget is None else budget}, "
                  f"allocated {torch.cuda.memory_allocated() / 2**30:.1f} GiB", file=sys.stderr, flush=True)
            t0 = time.perf_counter()
            content, p_tok, c_tok, r_tok, r_text = generate(messages, temperature, max_tokens, seed, think, budget)
            dt = time.perf_counter() - t0
            STATE["calls"] += 1
            print(f"[server] call {STATE['calls']}: prompt {p_tok} tok, completion {c_tok} tok (reasoning {r_tok}), {dt:.1f}s "
                  f"({c_tok / dt if dt else 0:.1f} tok/s), reserved {torch.cuda.memory_reserved() / 2**30:.1f} GiB",
                  file=sys.stderr, flush=True)
            self._send(200, {"id": f"local-{STATE['calls']}", "object": "chat.completion", "created": int(time.time()),
                             "model": STATE["name"],
                             "choices": [{"index": 0, "message": {"role": "assistant", "content": content,
                                                                  **({"reasoning_content": r_text} if r_text else {})},
                                          "finish_reason": "length" if c_tok >= max_tokens else "stop"}],
                             "usage": {"prompt_tokens": p_tok, "completion_tokens": c_tok,
                                       "total_tokens": p_tok + c_tok,
                                       "completion_tokens_details": {"reasoning_tokens": r_tok}}})
        except Exception as e:  # noqa: BLE001 - report every failure to the client
            torch.cuda.empty_cache()
            print(f"[server] error: {type(e).__name__}: {str(e)[:300]}", file=sys.stderr, flush=True)
            self._send(500, {"error": {"message": f"{type(e).__name__}: {e}"}})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="Qwen/Qwen2.5-7B-Instruct")
    ap.add_argument("--port", type=int, default=8008)
    ap.add_argument("--allow-download", action="store_true", help="allow fetching weights (default: local cache only)")
    ap.add_argument("--max-time", type=float, default=240.0, help="seconds budget per generation (default 240)")
    ap.add_argument("--memory-fraction", type=float, default=0.9,
                    help="max share of VRAM this process may allocate; exceeding it raises OOM instead of paging")
    ap.add_argument("--think", action="store_true", help="Qwen3 only: let the model reason before answering (slow)")
    ap.add_argument("--think-budget", type=int, default=0,
                    help="Qwen3: close a reasoning block after this many generated tokens and answer (0 = unbounded); "
                         "a request's thinking_budget overrides it")
    a = ap.parse_args()
    STATE["max_time"], STATE["think"], STATE["think_budget"] = a.max_time, a.think, a.think_budget
    load(a.model, local_only=not a.allow_download, memory_fraction=a.memory_fraction)
    server = HTTPServer(("127.0.0.1", a.port), Handler)
    print(f"[server] listening on http://127.0.0.1:{a.port}/v1", file=sys.stderr, flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
