"""Summarise an llm-mode run directory: per-month actions, interpretations, rejections, validation
issues, fallbacks and LLM cost. Usage: python llm_run_report.py outputs/llm_qwen25_7b_baseline [--md out.md]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def read_jsonl(p: Path):
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def fx(e: dict) -> str:
    parts = []
    if e.get("price") is not None:
        parts.append(f"price->{e['price']}")
    if e.get("one_off_spend"):
        parts.append(f"spend {e['one_off_spend']:.0f}")
    if e.get("employees_delta"):
        parts.append(f"staff {e['employees_delta']:+d}")
    if e.get("quality_delta"):
        parts.append(f"quality +{e['quality_delta']}")
    if e.get("hours_delta"):
        parts.append(f"hours {e['hours_delta']:+d}")
    if e.get("attractiveness_adjustment"):
        parts.append(f"attr {e['attractiveness_adjustment']:+.2f}")
    if isinstance(e.get("advertising"), dict):
        parts.append(f"ads {e['advertising']['district']} {e['advertising']['spend']:.0f}")
    if isinstance(e.get("solicitation"), dict):
        parts.append(f"solicit {e['solicitation']['district']} {e['solicitation']['spend']:.0f}")
    return ", ".join(parts) or "no change"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--md", help="also write a markdown report to this path")
    a = ap.parse_args()
    d = Path(a.run_dir)
    events = read_jsonl(d / "events.jsonl")
    summary = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    meta = json.loads((d / "run_metadata.json").read_text(encoding="utf-8"))
    L: list[str] = []
    L.append(f"# LLM run report: {d.name}")
    L.append("")
    L.append(f"- Command: `{meta['command']}`")
    L.append(f"- Models: role `{meta['role_model']}`, environment `{meta['env_model']}` via `{meta.get('base_url')}`; "
             f"env_kind `{meta['env_kind']}`, scenario `{meta['scenario']}`, seed {meta['seed']}")
    L.append(f"- Wall-clock: {meta['duration_seconds']:.0f} s for {meta['months']} months "
             f"(started {meta['started_at_utc'][:19]} UTC)")
    for k, st in summary["llm_stats"].items():
        if st:
            L.append(f"- {k}: {st['calls']} calls, {st['attempts']} attempts, {st['failures']} failures, "
                     f"{st['prompt_tokens']} prompt + {st['completion_tokens']} completion tokens, "
                     f"{st['latency_seconds']:.0f} s in model")
    c = summary["counts"]
    L.append(f"- Outcomes: {c['executed']} executed, {c.get('no_effect', 0)} approved without effect, "
             f"{c['rejected_by_environment']} rejected by environment, "
             f"{c['rejected_by_engine']} rejected by engine, {c['fallback_holds']} schema fallbacks, "
             f"{c['environment_fallbacks']} environment fallbacks")
    if meta.get("mechanism_disclosure") is not None:
        L.append(f"- Market channels: {'enabled' if meta.get('market_channels_enabled') else 'disabled'}; "
                 f"disclosure to the restaurants: {meta['mechanism_disclosure']}; role policy: {meta.get('role_policy') or 'model'}")
    L.append("")
    L.append("## Month by month")
    L.append("")
    for e in events:
        adj = e["adjudication"]
        m = e["shocks_applied"]["macro"]
        L.append(f"### Month {e['month']}  (index {m['economic_index_before']} -> {m['economic_index_after']}, "
                 f"population {e['population_accounting']['end_of_month_total']}, market {e['total_revenue']:,.0f})")
        L.append("")
        L.append(f"**Environment ({adj['source']}):** {adj['public_explanation']}")
        if e.get("status_report"):
            flag = " *(environment text withheld: it contained advice)*" if e.get("environment_text_filtered") else ""
            L.append("")
            L.append(f"**Public text shown to the restaurants (engine status report):** {e['public_explanation_final']}{flag}")
        shocks = {k: v for k, v in e["shocks_applied"]["districts"].items()
                  if v["population_delta_applied"] or v["demand_multiplier_applied"] != 1.0}
        if shocks:
            L.append("")
            L.append("District shocks applied: " + "; ".join(
                f"{k}: pop {v['population_delta_applied']:+d}, demand x{v['demand_multiplier_applied']}" for k, v in shocks.items()))
        if adj.get("validation", {}).get("issues"):
            L.append("")
            L.append("Validation issues: " + " | ".join(adj["validation"]["issues"]))
        L.append("")
        L.append("| agent | proposed (free text) | hints | environment reason | status | applied effects | revenue | profit | cash |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        ledger = {r["store_id"]: r for r in e["ledger"]}
        props = {p["agent_id"]: p for p in e["proposals"]}
        for r in e["executed_actions"]:
            p = props[r["agent_id"]]
            row = ledger[r["agent_id"]]
            text = str(r["proposed"]["action"]).replace("|", "/")[:110]
            if p.get("fallback_applied"):
                text = f"[fallback: {'; '.join(p['validation']['errors'])[:80]}] " + text
            reason = str(r["environment_reason"]).replace("|", "/")[:90]
            applied = fx(r["executed_action"]["effects"])
            dropped = [n for n in r.get("notes", []) if "dropped" in n]
            if dropped:
                applied += " *(dropped: " + "; ".join(n.split(" dropped")[0] for n in dropped) + ")*"
            L.append(f"| {r['agent_id']} | {text} | {json.dumps(r['proposed']['parameters'])} | {reason} | "
                     f"{r['status'].replace('rejected_by_', 'rej:')} | {applied} | "
                     f"{row['revenue']:,.0f} | {row['net_profit']:,.0f} | {row['ending_cash']:,.0f} |")
        L.append("")
        reasons = [p for p in e["proposals"] if p.get("reasoning")]
        if reasons:
            L.append("Agent reasoning (private):")
            L.append("")
            for p in reasons:
                L.append(f"- {p['agent_id']}: {str(p['reasoning'])[:220]}")
            L.append("")
        st = e.get("settlement")
        if st:
            L.append("Month-end settlement (before -> after; unchanged fields show one value):")
            L.append("")
            L.append("| store | staff | hours/day | price | quality | reputation | cash | service load | ads / solicitation | plan outcome |")
            L.append("|---|---|---|---|---|---|---|---|---|---|")
            for sid, f in st["stores"].items():
                def ar(name, fmt="{}"):
                    x = f[name]
                    return fmt.format(x["before"]) if not x["delta"] else f"{fmt.format(x['before'])} -> {fmt.format(x['after'])}"
                fl = f["flows"]
                chan = []
                if fl.get("advertising_spend"):
                    chan.append(f"ads {fl['advertising_spend']:,.0f}")
                if fl.get("solicitation_spend"):
                    chan.append(f"solicit {fl['solicitation_spend']:,.0f} (+{fl['solicitation_gain']:,.0f})")
                if fl.get("solicitation_loss"):
                    chan.append(f"lost {fl['solicitation_loss']:,.0f}")
                L.append(f"| {sid} | {ar('employees')} | {ar('opening_hours')} | {ar('price')} | {ar('quality', '{:.3f}')} | "
                         f"{ar('reputation', '{:.3f}')} | {f['cash']['before']:,.0f} -> {f['cash']['after']:,.0f} | "
                         f"{fl['service_load']:.2f} | {', '.join(chan) or '-'} | {f['plan_outcome']['status']} |")
            L.append("")
            t = st["town"]
            L.append("| district | population | 0-4 | 5-14 | 15-64 | 65+ | customer-eq | births/deaths | external | environment |")
            L.append("|---|---|---|---|---|---|---|---|---|---|")
            for name, dd in t["districts"].items():
                ba, fl = dd["by_age"], dd["flows"]
                L.append(f"| {name} | {dd['population']['before']} -> {dd['population']['after']} | "
                         + " | ".join(str(ba[b]["after"]) for b in ("age_0_4", "age_5_14", "age_15_64", "age_65_plus"))
                         + f" | {dd['customer_equivalents']['before']:.1f} -> {dd['customer_equivalents']['after']:.1f} | "
                         f"{fl['births'] + fl['births_environment']}/{fl['deaths'] + fl['deaths_environment']} | "
                         f"{sum(fl['migration_exogenous'].values()):+d} | {sum(fl['migration_environment'].values()):+d} |")
            L.append("")
            ok = t["conservation"]["population_ok"] and t["conservation"]["revenue_ok"]
            outside = t.get("spent_elsewhere", {}).get("value")
            market = (f"residents' budget {t['market_budget']['value']:,.0f} (restaurants {t['spent_at_restaurants']['value']:,.0f}, "
                      f"elsewhere {outside:,.0f})" if outside else f"market budget {t['market_budget']['value']:,.0f}")
            L.append(f"Town: customer-equivalents {t['customer_equivalents']['before']:,.1f} -> "
                     f"{t['customer_equivalents']['after']:,.1f}, {market}, "
                     f"index {t['economic_index']['before']} -> {t['economic_index']['after']}, "
                     f"conservation {'ok' if ok else 'VIOLATED'}")
            L.append("")
    # --- feedback -> reaction: what the environment said in month m and what each agent did in month m+1
    L.append("## Feedback -> next-month reaction")
    L.append("")
    for prev, nxt in zip(events, events[1:]):
        L.append(f"### Month {prev['month']} verdicts -> Month {nxt['month']} proposals")
        L.append("")
        L.append("| agent | month %d proposal | environment verdict | month %d proposal | month %d private reasoning |" % (prev["month"], nxt["month"], nxt["month"]))
        L.append("|---|---|---|---|---|")
        nprops = {q["agent_id"]: q for q in nxt["proposals"]}
        nexec = {r["agent_id"]: r for r in nxt["executed_actions"]}
        for r in prev["executed_actions"]:
            aid = r["agent_id"]
            verdict = f"{r['status'].replace('rejected_by_', 'rej:')}: {str(r['environment_reason']).replace('|', '/')[:100]}"
            q = nprops[aid]
            nt = str(nexec[aid]["proposed"]["action"]).replace("|", "/")[:100]
            if q.get("fallback_applied"):
                nt = "[fallback hold] " + nt
            L.append(f"| {aid} | {str(r['proposed']['action']).replace('|', '/')[:80]} | {verdict} | {nt} | "
                     f"{str(q.get('reasoning', '')).replace('|', '/')[:160]} |")
        L.append("")
    # --- environment trajectory
    L.append("## Environment trajectory")
    L.append("")
    L.append("| month | adjudication | econ index | population (N/E/S/W/C) | market revenue | revenue ranking | cash ranking |")
    L.append("|---|---|---|---|---|---|---|")
    for e in events:
        m = e["shocks_applied"]["macro"]
        pops = e["population_accounting"]["by_district"]
        pop_s = "/".join(str(pops[k]) for k in ("North", "East", "South", "West", "Central"))
        rev = sorted(e["ledger"], key=lambda r: -r["revenue"])
        cash = sorted(e["ledger"], key=lambda r: -r["ending_cash"])
        L.append(f"| {e['month']} | {e['adjudication']['source']} | {m['economic_index_before']} -> {m['economic_index_after']} | "
                 f"{pop_s} (total {e['population_accounting']['end_of_month_total']}) | {e['total_revenue']:,.0f} | "
                 f"{' > '.join(r['store_id'] + ' ' + format(r['revenue'], ',.0f') for r in rev)} | "
                 f"{' > '.join(r['store_id'] + ' ' + format(r['ending_cash'], ',.0f') for r in cash)} |")
    L.append("")
    L.append("## Final state")
    L.append("")
    L.append("| store | district | price | employees | quality | reputation | cash | cumulative profit |")
    L.append("|---|---|---|---|---|---|---|---|")
    final = json.loads((d / "final_world.json").read_text(encoding="utf-8"))
    for s in final["stores"]:
        L.append(f"| {s['id']} | {s['district']} | {s['price']:.2f} | {s['employees']} | {s['quality']:.2f} | "
                 f"{s['reputation']:.3f} | {s['cash']:,.0f} | {s['cumulative_profit']:,.0f} |")
    text = "\n".join(L)
    if a.md:
        Path(a.md).write_text(text, encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
