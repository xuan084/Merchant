"""Evaluate the environment model as a plan -> effects mapper against labelled cases (v0.6).

Each labelled plan (eval/mapper_cases.json) is put in front of the environment model exactly as in a run: a
start-of-month snapshot of a fresh town plus five plans (five cases per call, one per restaurant). The model's
decisions go through the same validation as in a run (validate_adjudication), then through the engine's basis
guard (basis_check). Both the raw and the guarded effects are scored against the labels, so the report shows how
often the model invents effects, how often it misses stated ones, and how much the guard repairs.

Usage:
  OPENAI_API_KEY=local OPENAI_BASE_URL=http://127.0.0.1:8008/v1 python eval_mapper.py --model Qwen/Qwen2.5-7B-Instruct
  python eval_mapper.py --mock            # the deterministic keyword mapper (rule_env / mock) instead of a model
Options: --cases eval/mapper_cases.json  --out eval/mapper_eval_<label>.md  --env-style descriptive|free  --repeat N
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

import town

HERE = Path(__file__).resolve().parent
VIRTUAL = {"promo_or_ads": ("attractiveness_adjustment", "advertising"),
           "spend_any": ("one_off_spend", "advertising", "solicitation")}


CURRENT_PRICE = float(town.DEFAULT_RULES["initial_price"])


def present(effects: dict) -> dict:
    """Which effect keys are active, with the value that matters for scoring (sign / district / number). A price
    equal to the current one changes nothing and does not count as an effect."""
    out = {}
    for k in town.EFFECT_KEYS:
        v = effects.get(k)
        if not town.effect_active(k, v):
            continue
        if k == "price" and abs(float(v) - CURRENT_PRICE) < 0.005:
            continue
        if isinstance(v, dict):
            out[k] = v.get("district", v.get("institution", v.get("target")))
        else:
            out[k] = v
    return out


def engine_view(text: str, parameters: dict, raw_effects: dict, rules: dict) -> tuple[dict, list[str], bool]:
    """What the engine would execute: the basis guard, then the bounds / duplicate-spend checks of check_effects."""
    world = town.new_world()
    explicit = town.explicit_channel_effects(text, parameters, rules, world["stores"][0]["district"])
    raw_effects = {**raw_effects, **explicit} if explicit else raw_effects
    guarded, notes, _ = town.basis_check(text, parameters, raw_effects)
    store = world["stores"][0]
    store["cash"] = 100000.0                                  # enough for the labelled acquisition offers
    ok, code, msg, applied, more = town.check_effects(store, guarded, rules, world["stores"])
    if not ok:
        return town.empty_effects(), notes + [f"engine rejected: {code} {msg}"], False
    return applied, notes + more, True


def engine_approval(approved: bool, reason: str, text: str, parameters: dict, rules: dict) -> bool:
    """Approval as the engine sees it: a 'no channel' rejection of an explicit bid/offer is overturned."""
    explicit = town.explicit_channel_effects(text, parameters, rules, town.DISTRICT_NAMES[0])
    return approved or town.no_channel_override(approved, reason, explicit)


def matches(expected, actual) -> bool:
    if expected is True or expected == "optional":
        return True
    if isinstance(expected, str):                       # district name
        return actual == expected
    if isinstance(expected, (int, float)):
        if isinstance(actual, (int, float)):
            if isinstance(expected, int) and expected in (-3, -2, -1, 1, 2, 3, 4, -4):
                return (actual > 0) == (expected > 0)   # sign for staff / hours
            return abs(float(actual) - float(expected)) < 0.051
        return False
    return False


def score(expect: dict, approved: bool, effects: dict) -> dict:
    """Per-key verdicts for one expectation set. Returns {'ok': bool, 'fp': [...], 'fn': [...], 'wrong': [...]}."""
    got = present(effects) if (approved or expect.get("reject") or expect.get("hold")) else {}
    if expect.get("reject"):
        ok = (not approved) or not got
        return {"ok": ok, "fp": sorted(got) if not ok else [], "fn": [], "wrong": [], "explicit": not approved}
    if expect.get("hold"):
        return {"ok": not got, "fp": sorted(got), "fn": [], "wrong": []}
    fp, fn, wrong = [], [], []
    covered = set()
    for vk, keys in VIRTUAL.items():
        if vk in expect:
            covered.update(keys)
            if expect[vk] == "optional":
                continue
            if not any(k in got for k in keys):
                fn.append(vk)
    for k in town.EFFECT_KEYS:
        exp = expect.get(k)
        if exp is None:
            if k in got and k not in covered:
                fp.append(k)
        elif exp == "optional":
            continue
        elif k not in got:
            fn.append(k)
        elif not matches(exp, got[k]):
            wrong.append(f"{k}={got[k]!r} (expected {exp!r})")
    return {"ok": not (fp or fn or wrong), "fp": fp, "fn": fn, "wrong": wrong}


def best_score(case: dict, approved: bool, effects: dict) -> dict:
    options = [case["expect"]] + list(case.get("alt", []))
    results = [score(e, approved, effects) for e in options]
    return next((r for r in results if r["ok"]), results[0])


def batches(cases: list[dict], size: int = 5):
    for i in range(0, len(cases), size):
        yield cases[i:i + size]


def run(cases: list[dict], llm, env_style: str, mock: bool, repeat: int, log: list[dict], env_shocks: str = "model",
        profiles: str | None = None) -> list[dict]:
    rows = []
    world = town.new_world(profiles=profiles, rule_overrides={"env_shocks_source": env_shocks}) if profiles else \
        town.new_world(rule_overrides={"env_shocks_source": env_shocks})
    world["rules"]["environment_announcement_style"] = env_style
    engine = town.WorldEngine()
    nxt, snap = engine.begin_month(world)
    rules = nxt["rules"]
    strict = isinstance(llm, town.OpenAIResponses)          # v0.7: Responses API with the strict adjudication schema
    if strict and llm.schema is None:
        llm.schema = town.adjudication_json_schema(env_shocks == "model")
    prompt = town.env_system_prompt(env_style, shocks=env_shocks == "model", strict=strict,
                                    profile_world=bool(rules.get("store_profiles_enabled")))
    for rep in range(repeat):
        for batch in batches(cases):
            props = []
            for i, case in enumerate(batch):
                aid = town.AGENT_IDS[i]
                prop, errors = town.validate_proposal({"agent_id": aid, "month": 1, "action": case["text"],
                                                       "parameters": case["parameters"], "reasoning": "eval"}, aid, 1)
                assert not errors, (case["id"], errors)
                props.append(prop.to_dict())
            for j in range(len(batch), 5):                      # pad the call with holds
                props.append(town.Proposal(town.AGENT_IDS[j], 1, "hold", {}, "pad", "", "hold").to_dict())
            call = None
            if mock:
                raw, source, latency = town.MockEnvironmentLLM(rules=rules).judge(snap, props), "mock", 0.0
            else:
                t0 = time.perf_counter()
                try:
                    raw, call = llm.json(prompt, {"snapshot": snap, "proposals": props, "env_kind": "hybrid_env"},
                                         context={"role": "environment", "month": 1, "eval_batch": [c["id"] for c in batch]})
                except town.LLMCallError as e:          # v0.7: budget exhausted or endpoint down -> stop, keep what was scored
                    log.append({"repeat": rep, "cases": [c["id"] for c in batch], "error": str(e)[:400], "latency_s": 0.0,
                                "stopped": True})
                    print(f"STOPPED after {len(rows)} judgements: {str(e)[:200]}")
                    return rows
                source, latency = "llm", time.perf_counter() - t0
            adj = town.validate_adjudication(raw, snap, props, "hybrid_env", rules, source).to_dict()
            att = (call or {}).get("attempts", [{}])[-1] if not mock else {}
            log.append({"repeat": rep, "cases": [c["id"] for c in batch], "raw": raw, "issues": adj["validation"]["issues"],
                        "latency_s": round(latency, 2), "usage": att.get("usage"), "cost_usd_estimate": att.get("cost_usd_estimate"),
                        "attempts": len((call or {}).get("attempts", [])) if not mock else 0})
            for i, case in enumerate(batch):
                aid = town.AGENT_IDS[i]
                d = adj["decisions"][aid]
                raw_eff = d["effects"]
                guarded, notes, engine_ok = engine_view(case["text"], case["parameters"], raw_eff, rules)
                approved = engine_approval(d["approved"], d["reason"], case["text"], case["parameters"], rules)
                rows.append({"id": case["id"], "repeat": rep, "text": case["text"], "parameters": case["parameters"],
                             "expect": case["expect"], "approved": d["approved"], "reason": d["reason"],
                             "env_basis": d.get("environment_basis", ""), "raw_effects": raw_eff, "guarded_effects": guarded,
                             "guard_notes": notes, "raw": best_score(case, d["approved"], raw_eff),
                             "guarded": best_score(case, approved and engine_ok, guarded)})
    return rows


def rescore(rows: list[dict], cases: list[dict]) -> list[dict]:
    """Re-score saved judgements (the model's raw effects) with the current guard, checks and labels."""
    by_id = {c["id"]: c for c in cases}
    rules = town.new_world()["rules"]
    out = []
    for r in rows:
        case = by_id[r["id"]]
        guarded, notes, engine_ok = engine_view(case["text"], case["parameters"], r["raw_effects"], rules)
        approved = engine_approval(r["approved"], r.get("reason", ""), case["text"], case["parameters"], rules)
        out.append({**r, "expect": case["expect"], "guarded_effects": guarded, "guard_notes": notes,
                    "raw": best_score(case, r["approved"], r["raw_effects"]),
                    "guarded": best_score(case, approved and engine_ok, guarded)})
    return out


def report(rows: list[dict], label: str, cases: list[dict], log: list[dict]) -> str:
    n = len(rows)
    cost = sum(x.get("cost_usd_estimate") or 0.0 for x in log)
    toks_in = sum(int((x.get("usage") or {}).get("prompt_tokens") or 0) for x in log)
    toks_out = sum(int((x.get("usage") or {}).get("completion_tokens") or 0) for x in log)
    calls = [x for x in log if not x.get("stopped")]
    stopped = [x for x in log if x.get("stopped")]
    L = [f"# Mapper evaluation: {label}", "",
         f"{len(cases)} labelled plans x {max(r['repeat'] for r in rows) + 1} repeat(s) = {n} judgements; "
         f"{len(calls)} environment calls; validation issues in {sum(1 for x in calls if x.get('issues'))} calls"
         + (f"; tokens in/out {toks_in:,}/{toks_out:,}; estimated cost {cost:.4f} USD" if toks_in else "")
         + (f"; mean latency {sum(x['latency_s'] for x in calls) / len(calls):.1f} s" if calls else "")
         + (f"; STOPPED EARLY ({stopped[0]['error'][:120]}), {n} of {len(cases)} plans scored" if stopped else "") + ". "
         "'raw' = the model's effects as validated; 'guarded' = what the engine would execute (basis guard, bounds, "
         "duplicate-spend rule). A price equal to the current price counts as no effect.", ""]
    for stage in ("raw", "guarded"):
        ok = sum(1 for r in rows if r[stage]["ok"])
        fp = sum(len(r[stage]["fp"]) for r in rows)
        fn = sum(len(r[stage]["fn"]) for r in rows)
        wrong = sum(len(r[stage]["wrong"]) for r in rows)
        L.append(f"- **{stage}**: {ok}/{n} plans interpreted exactly as labelled ({100 * ok / n:.0f}%); "
                 f"invented effects {fp}, missed effects {fn}, wrong value/district {wrong}.")
    rej = [r for r in rows if r["expect"].get("reject")]
    if rej:
        explicit = sum(1 for r in rej if not r["approved"])
        silent = sum(1 for r in rej if r["approved"] and r["guarded"]["ok"])
        translated = sum(1 for r in rej if not r["guarded"]["ok"])
        L.append(f"- No-channel plans ({len(rej)}): explicitly rejected {explicit}, approved with zero effect {silent}, "
                 f"translated into something else after the guard {translated} (before the guard: "
                 f"{sum(1 for r in rej if not r['raw']['ok'])}).")
    hold = [r for r in rows if r["expect"].get("hold")]
    if hold:
        L.append(f"- Hold-like plans ({len(hold)}): zero effects after the guard in {sum(1 for r in hold if r['guarded']['ok'])}, "
                 f"before the guard in {sum(1 for r in hold if r['raw']['ok'])}.")
    # per effect key
    L += ["", "| effect | expected | found (raw) | invented (raw) | invented (guarded) | missed (guarded) |", "|---|---|---|---|---|---|"]
    for k in list(town.EFFECT_KEYS) + list(VIRTUAL):
        expected = sum(1 for r in rows if r["expect"].get(k) not in (None, "optional") and not r["expect"].get("reject") and not r["expect"].get("hold"))
        found = sum(1 for r in rows if r["expect"].get(k) not in (None, "optional") and k not in r["raw"]["fn"] and not r["expect"].get("reject") and not r["expect"].get("hold"))
        inv_raw = sum(1 for r in rows if k in r["raw"]["fp"])
        inv_g = sum(1 for r in rows if k in r["guarded"]["fp"])
        miss_g = sum(1 for r in rows if k in r["guarded"]["fn"])
        L.append(f"| {k} | {expected} | {found} | {inv_raw} | {inv_g} | {miss_g} |")
    L += ["", "## Per plan", "", "| id | plan | parameters | approved | raw effects | guarded effects | raw | guarded | model's basis |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        def verdict(sc):
            if sc["ok"]:
                return "ok"
            return "; ".join(filter(None, ["invented " + ",".join(sc["fp"]) if sc["fp"] else "",
                                           "missed " + ",".join(sc["fn"]) if sc["fn"] else "",
                                           "wrong " + ",".join(sc["wrong"]) if sc["wrong"] else ""]))
        L.append(f"| {r['id']}{'' if r['repeat'] == 0 else '/' + str(r['repeat'])} | {r['text'][:80].replace('|', '/')} | "
                 f"{json.dumps(r['parameters'])} | {r['approved']} | {town.describe_effects(r['raw_effects'])} | "
                 f"{town.describe_effects(r['guarded_effects'])} | {verdict(r['raw'])} | {verdict(r['guarded'])} | "
                 f"{str(r['env_basis'])[:80].replace('|', '/')} |")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", default=str(HERE / "eval" / "mapper_cases.json"))
    ap.add_argument("--model", default=os.environ.get("ENV_MODEL", ""))
    ap.add_argument("--base-url", default=None)
    ap.add_argument("--timeout", type=float, default=300.0)
    ap.add_argument("--env-style", choices=list(town.ENV_STYLES), default="descriptive")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--mock", action="store_true", help="score the deterministic keyword mapper instead of a model")
    ap.add_argument("--rescore", default=None, help="re-score a saved mapper_eval_*.jsonl instead of calling a model")
    ap.add_argument("--out", default=None)
    # v0.7: the environment model's own endpoint (ENV_BASE_URL / ENV_API_KEY), Responses API, scripted shocks, budget
    ap.add_argument("--env-api", choices=list(town.ENV_APIS), default=None,
                    help="responses (default for api.openai.com): Responses API with the strict schema; chat: chat completions")
    ap.add_argument("--reasoning-effort", choices=list(town.REASONING_EFFORTS), default="low")
    ap.add_argument("--max-output-tokens", type=int, default=4000)
    ap.add_argument("--env-shocks", choices=list(town.SHOCK_SOURCES), default="model",
                    help="scripted: the prompt and schema carry no shocks (the v0.7 formal setting)")
    ap.add_argument("--profiles", default=None, help="judge the plans in a v0.7 profile world instead of the default one")
    ap.add_argument("--budget-usd", type=float, default=None, help="stop once the estimated spend reaches this amount")
    a = ap.parse_args()
    cases = json.loads(Path(a.cases).read_text(encoding="utf-8"))["cases"]
    log: list[dict] = []
    if a.rescore:
        src = Path(a.rescore)
        rows = rescore([json.loads(l) for l in src.read_text(encoding="utf-8").splitlines() if l.strip()], cases)
        label = src.stem.replace("mapper_eval_", "", 1) + "_rescored"
        calls = src.with_name(src.stem + "_calls.jsonl")
        if calls.exists():
            log = [json.loads(l) for l in calls.read_text(encoding="utf-8").splitlines() if l.strip()]
    else:
        label = "mock_keyword_mapper" if a.mock else re.sub(r"[^A-Za-z0-9._-]+", "_", a.model)
        llm = None
        if not a.mock:
            ep = town.resolve_endpoints(env_model=a.model, env_base_url=a.base_url, env_api=a.env_api, need_role=False, need_env=True)["env"]
            label += f"_{ep['api']}" + ("_scripted" if a.env_shocks == "scripted" else "")
            print(f"environment model {ep['model']} at {ep['base_url']} ({ep['api']}, key from {ep['key_source']})")
            if ep["api"] == "responses":
                llm = town.OpenAIResponses(ep["model"], ep["base_url"], ep["api_key"], a.timeout, 2, reasoning_effort=a.reasoning_effort,
                                           max_output_tokens=a.max_output_tokens, budget_usd=a.budget_usd)
            else:
                llm = town.OpenAICompatible(ep["model"], ep["base_url"], ep["api_key"], a.timeout, 2, max_tokens=2000)
            llm.prompt_log = HERE / "eval" / f"mapper_eval_{label}_prompts.jsonl"
            llm.prompt_log.unlink(missing_ok=True)
        rows = run(cases, llm, a.env_style, a.mock, a.repeat, log, a.env_shocks, a.profiles)
        if llm is not None and getattr(llm, "stats", None):
            print("environment client stats:", json.dumps(llm.stats))
        if not rows:
            print("no judgements scored; no report written")
            return
    out = Path(a.out) if a.out else HERE / "eval" / f"mapper_eval_{label}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = report(rows, label, cases, log)
    out.write_text(text, encoding="utf-8")
    out.with_suffix(".jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    out.with_name(out.stem + "_calls.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in log) + "\n", encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(text.splitlines()[:12]))
    print(f"\n... written to {out}")


if __name__ == "__main__":
    main()
