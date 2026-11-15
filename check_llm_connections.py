"""Connection check for the two v0.7 model endpoints (restaurants local, environment remote).

Verifies, without starting a run, that
  1. the restaurant endpoint answers and serves the restaurant model (default Qwen/Qwen3-8B at ROLE_BASE_URL),
  2. the environment endpoint answers with the environment model (default gpt-6.1-sol at ENV_BASE_URL via the
     Responses API) using ENV_API_KEY, and reports the tokens, latency and estimated cost of that one tiny call,
  3. the two connections are really separate: a local restaurant model is never pointed at a remote host.
Keys are read from the environment only and never printed or written; the report names the VARIABLE each key came
from. Exit code 0 = every requested check passed, 2 = a check failed, 1 = configuration error.

Usage:
  python check_llm_connections.py [--role-model Qwen/Qwen3-8B] [--env-model gpt-6.1-sol] [--skip-role] [--skip-env]
                                  [--out outputs/v07_smoke/connection_check.json]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

import town

HERE = Path(__file__).resolve().parent


def _get(url: str, key: str, timeout: float) -> dict:
    req = Request(url, headers={"Authorization": "Bearer " + key}, method="GET")
    with urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def check_role(ep: dict, timeout: float) -> dict:
    out = {"side": "restaurants", "model": ep["model"], "base_url": ep["base_url"], "host": urlparse(ep["base_url"]).hostname,
           "local": ep["local"], "key_source": ep["key_source"], "api": "chat", "ok": False}
    try:
        t0 = time.perf_counter()
        models = _get(ep["base_url"].rstrip("/") + "/models", ep["api_key"], timeout)
        ids = [m.get("id") for m in models.get("data", [])]
        out["served_models"] = ids
        out["model_listed"] = ep["model"] in ids
        client = town.OpenAICompatible(ep["model"], ep["base_url"], ep["api_key"], timeout, 0, temperature=0.0, max_tokens=40)
        parsed, rec = client.json("Reply with JSON only.", {"instruction": "reply with the JSON object {\"ok\": true}"},
                                  context={"role": "connection_check"})
        out["answer"] = parsed
        out["usage"] = rec["attempts"][-1].get("usage")
        out["latency_s"] = round(time.perf_counter() - t0, 2)
        out["ok"] = bool(out["model_listed"]) and isinstance(parsed, dict)
        if not out["model_listed"]:
            out["error"] = f"model {ep['model']!r} is not served at this endpoint (served: {ids})"
    except (HTTPError, URLError, OSError, town.LLMCallError, ValueError, KeyError) as e:
        out["error"] = f"{type(e).__name__}: {str(e)[:300]}"
    return out


def check_env(ep: dict, timeout: float, effort: str) -> dict:
    out = {"side": "environment", "model": ep["model"], "base_url": ep["base_url"], "host": urlparse(ep["base_url"]).hostname,
           "local": ep["local"], "key_source": ep["key_source"], "api": ep["api"], "ok": False}
    try:
        t0 = time.perf_counter()
        if ep["api"] == "responses":
            client = town.OpenAIResponses(ep["model"], ep["base_url"], ep["api_key"], timeout, 0, reasoning_effort=effort,
                                          max_output_tokens=200, schema={"type": "object", "properties": {"ok": {"type": "boolean"},
                                                                                                           "model_family": {"type": "string"}},
                                                                         "required": ["ok", "model_family"], "additionalProperties": False},
                                          schema_name="connection_check")
            payload = client.payload("Answer the user's request. Reply with JSON only.",
                                     {"instruction": "set ok to true and model_family to the name of the model you are"})
            req = Request(client.base_url + "/responses", data=json.dumps(payload).encode("utf-8"),
                          headers={"Content-Type": "application/json", "Authorization": "Bearer " + client.api_key}, method="POST")
            with urlopen(req, timeout=timeout) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            text, usage, problem = client.extract(body)
            out["responded_model"] = body.get("model")
            out["response_status"] = body.get("status")
            out["usage"] = usage
            out["cost_usd_estimate"] = town.estimate_cost_usd(ep["model"], usage)
            out["answer"] = town.find_json(text)
            out["problem"] = problem
            out["model_matches"] = str(body.get("model", "")).startswith(ep["model"])
        else:
            client = town.OpenAICompatible(ep["model"], ep["base_url"], ep["api_key"], timeout, 0, temperature=0.0, max_tokens=40)
            parsed, rec = client.json("Reply with JSON only.", {"instruction": "reply with the JSON object {\"ok\": true}"},
                                      context={"role": "connection_check"})
            out["answer"], out["usage"] = parsed, rec["attempts"][-1].get("usage")
            out["model_matches"] = True
        out["latency_s"] = round(time.perf_counter() - t0, 2)
        out["ok"] = bool(out.get("model_matches")) and isinstance(out.get("answer"), dict) and not out.get("problem")
        if not out.get("model_matches"):
            out["error"] = f"the endpoint answered with model {out.get('responded_model')!r}, not {ep['model']!r}"
    except HTTPError as e:
        body = ""
        try:
            body = e.read().decode("utf-8", "replace")[:300]
        except Exception:  # noqa: BLE001
            pass
        out["error"] = f"HTTP {e.code}: {e.reason} {body}".strip()
    except (URLError, OSError, town.LLMCallError, ValueError, KeyError) as e:
        out["error"] = f"{type(e).__name__}: {str(e)[:300]}"
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--role-model", default="Qwen/Qwen3-8B")
    ap.add_argument("--env-model", default="gpt-6.1-sol")
    ap.add_argument("--role-base-url", default=None)
    ap.add_argument("--env-base-url", default=None)
    ap.add_argument("--env-api", choices=list(town.ENV_APIS), default=None)
    ap.add_argument("--env-reasoning-effort", choices=list(town.REASONING_EFFORTS), default="low")
    ap.add_argument("--timeout", type=float, default=60.0)
    ap.add_argument("--skip-role", action="store_true")
    ap.add_argument("--skip-env", action="store_true")
    ap.add_argument("--out", default=str(HERE / "outputs" / "v07_smoke" / "connection_check.json"))
    a = ap.parse_args()
    report = {"checked_at_utc": datetime.now(timezone.utc).isoformat(), "town_version": town.VERSION, "checks": []}
    try:
        ep = town.resolve_endpoints(a.role_model, a.env_model, None, a.role_base_url, a.env_base_url, a.env_api,
                                    need_role=not a.skip_role, need_env=not a.skip_env)
    except ValueError as e:
        print(f"CONFIGURATION ERROR: {e}")
        report["configuration_error"] = str(e)
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
        return 1
    report["endpoints"] = town.endpoint_metadata(ep)
    sep = {"name": "separate_connections",
           "role_host": urlparse(ep["role"]["base_url"]).hostname, "env_host": urlparse(ep["env"]["base_url"]).hostname,
           "role_local": ep["role"]["local"], "env_local": ep["env"]["local"],
           "role_key_source": ep["role"]["key_source"], "env_key_source": ep["env"]["key_source"]}
    sep["ok"] = (ep["role"]["local"] or a.skip_role) and (ep["env"]["base_url"] != ep["role"]["base_url"] or a.skip_env or a.skip_role)
    sep["note"] = ("restaurants on a local host, environment on a different endpoint" if sep["ok"] else
                   "WARNING: the restaurants are not on a local host or share the environment's endpoint")
    report["checks"].append(sep)
    if not a.skip_role:
        report["checks"].append(check_role(ep["role"], a.timeout))
    if not a.skip_env:
        report["checks"].append(check_env(ep["env"], a.timeout, a.env_reasoning_effort))
    ok = all(c.get("ok") for c in report["checks"])
    report["all_ok"] = ok
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    for c in report["checks"]:
        name = c.get("side") or c.get("name")
        line = f"[{'OK ' if c.get('ok') else 'FAIL'}] {name}: "
        if "model" in c:
            line += f"model {c['model']} at {c['host']} ({'local' if c['local'] else 'remote'}, key from {c['key_source']}, api {c['api']})"
            if c.get("responded_model"):
                line += f"; answered as {c['responded_model']}"
            if c.get("usage"):
                line += f"; tokens {c['usage']}"
            if c.get("cost_usd_estimate") is not None:
                line += f"; est. cost {c['cost_usd_estimate']:.5f} USD"
            if c.get("latency_s") is not None:
                line += f"; {c['latency_s']} s"
        else:
            line += c.get("note", "")
        if c.get("error"):
            line += f"; error: {c['error']}"
        print(line)
    print(f"report: {a.out}")
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
