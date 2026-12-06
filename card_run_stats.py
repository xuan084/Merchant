"""Statistics of a card-mode run (memory_mode 'card', v0.9.1): read rounds per store and stage with the addresses asked
for, ledger verdicts, sections rewritten, the judge's admissibility checks, specificity returns and cost.

    python card_run_stats.py outputs/v09_dc/run4_card_high_6m            # prints a Markdown summary; --json for the data
"""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path


def load(run: Path) -> tuple[list[dict], list[dict], dict]:
    events = [json.loads(l) for l in (run / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    prompts = [json.loads(l) for l in (run / "prompts.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()] \
        if (run / "prompts.jsonl").exists() else []
    meta = json.loads((run / "run_metadata.json").read_text(encoding="utf-8")) if (run / "run_metadata.json").exists() else {}
    return events, prompts, meta


def _flag(command: str, name: str) -> str | None:
    parts = str(command or "").split()
    return parts[parts.index(name) + 1] if name in parts and parts.index(name) + 1 < len(parts) else None


def stats(run: Path) -> dict:
    events, prompts, meta = load(run)
    stores = sorted({r["agent_id"] for e in events for r in e["proposals"]})
    out: dict = {"run": run.as_posix(), "months": len(events), "stores": stores, "per_month": [], "totals": {}}
    reads_plan = collections.Counter()
    reads_review = collections.Counter()
    addresses = collections.Counter()
    verdicts = collections.Counter()
    sections = collections.Counter()
    checks_inadmissible, approved, rejected, returned = 0, 0, 0, 0
    for e in events:
        m: dict = {"month": e["month"], "stores": {}}
        for r in e["proposals"]:
            sid = r["agent_id"]
            d = (e["adjudication"].get("decisions") or {}).get(sid) or {}
            refl = (e.get("reflections") or {}).get(sid) or {}
            plan_reads = [x for x in (r.get("reads") or [])]
            review_reads = [x for x in ((refl.get("review") or {}).get("reads") or [])]
            for x in plan_reads:
                reads_plan[sid] += 1
                for a in x.get("requested", []):
                    addresses[a.split("/")[0]] += 1
            for x in review_reads:
                reads_review[sid] += 1
                for a in x.get("requested", []):
                    addresses[a.split("/")[0]] += 1
            for v in refl.get("ledger_review") or []:
                verdicts[v.get("verdict")] += 1
            for s in (refl.get("sections_written") or {}):
                sections[s] += 1
            check = str(d.get("environment_check") or "")
            if any(w in check.lower() for w in ("inadmissible", "not admissible", "rejected", "outside the", "outside its")):
                checks_inadmissible += 1
            approved += 1 if d.get("approved") else 0
            rejected += 0 if d.get("approved") else 1
            returned += 1 if (r.get("specificity") or {}).get("returned") else 0
            m["stores"][sid] = {"action": str(r.get("action", ""))[:120], "status": next((x["status"] for x in e["executed_actions"] if x["agent_id"] == sid), None),
                                "plan_reads": [x.get("requested") for x in plan_reads], "review_reads": [x.get("requested") for x in review_reads],
                                "verdicts": [(v.get("id"), v.get("verdict")) for v in (refl.get("ledger_review") or [])],
                                "sections_written": sorted(refl.get("sections_written") or {}),
                                "check": check[:200]}
        out["per_month"].append(m)
    read_rounds = sum(1 for p in prompts if p.get("read_round"))
    ls = meta.get("llm_stats") or {}
    out["totals"] = {"plan_reads_by_store": dict(reads_plan), "review_reads_by_store": dict(reads_review),
                     "addresses_by_kind": dict(addresses), "read_rounds_logged": read_rounds,
                     "verdicts": dict(verdicts), "sections_written": dict(sections),
                     "plans_approved": approved, "plans_rejected": rejected, "checks_flagging_inadmissible": checks_inadmissible,
                     "specificity_returns": returned,
                     "role_calls": (ls.get("role_model") or {}).get("calls"), "role_cost_usd": (ls.get("role_model") or {}).get("cost_usd_reported"),
                     "env_calls": (ls.get("environment_model") or {}).get("calls"), "env_cost_usd": (ls.get("environment_model") or {}).get("cost_usd_reported"),
                     "role_reasoning_effort": meta.get("role_reasoning_effort") or _flag(meta.get("command", ""), "--role-reasoning-effort"),
                     "env_reasoning_effort": meta.get("env_reasoning_effort") or _flag(meta.get("command", ""), "--env-reasoning-effort"),
                     "status": meta.get("status"), "duration_s": meta.get("duration_seconds")}
    return out


def markdown(s: dict) -> str:
    t = s["totals"]
    lines = [f"# card-mode run stats: {s['run']}", "",
             f"- months {s['months']}, status {t['status']}, {t['duration_s']} s; role {t['role_calls']} calls {t['role_cost_usd']} USD "
             f"(effort {t['role_reasoning_effort']}); judge {t['env_calls']} calls {t['env_cost_usd']} USD (effort {t['env_reasoning_effort']})",
             f"- read rounds logged: {t['read_rounds_logged']}; plan reads by store {t['plan_reads_by_store']}; review reads by store "
             f"{t['review_reads_by_store']}; addresses by kind {t['addresses_by_kind']}",
             f"- ledger verdicts {t['verdicts']}; sections rewritten {t['sections_written']}",
             f"- plans approved {t['plans_approved']}, rejected {t['plans_rejected']}, checks flagging something inadmissible "
             f"{t['checks_flagging_inadmissible']}, specificity returns {t['specificity_returns']}", "",
             "| month | store | action | status | plan reads | review reads | verdicts | sections |", "|---|---|---|---|---|---|---|---|"]
    for m in s["per_month"]:
        for sid, x in m["stores"].items():
            lines.append(f"| {m['month']} | {sid} | {x['action'][:70]} | {x['status']} | {x['plan_reads'] or ''} | {x['review_reads'] or ''} | "
                         f"{', '.join(f'{i}:{v}' for i, v in x['verdicts']) or ''} | {', '.join(x['sections_written']) or ''} |")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    s = stats(Path(a.run_dir))
    print(json.dumps(s, ensure_ascii=False, indent=1) if a.json else markdown(s))


if __name__ == "__main__":
    main()
