"""Behavioural metrics of finished runs for the business-evolution study (v0.6.1).

For every run directory: which measures each restaurant used in each month (from the executed effects, not the
plan text), when each measure was first used, how varied each restaurant's behaviour was, whether measures that
paid off were repeated more than measures that did not (needs decision_values.csv, computed here if missing),
how long it took other restaurants to adopt a measure after its first use, profits against the market, and the
share of decisions with a positive counterfactual value by month. Runs are grouped by condition (the directory
name without its trailing `_s<seed>`), and group means / standard deviations are reported.

Usage:  python evolution_metrics.py RUN_DIR [RUN_DIR ...] [--md EVOLUTION_METRICS.md] [--json metrics.json]
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import statistics
import sys
from pathlib import Path

import decision_value
import town

MEASURES = ("price_cut", "price_raise", "quality", "hire", "layoff", "hours_up", "hours_down", "promotion", "advertising",
            "solicitation", "contract_bid", "acquisition", "spend_other")
NON_MEASURES = ("hold", "no_effect", "rejected")
SPREAD_MEASURES = ("advertising", "solicitation", "contract_bid", "acquisition", "promotion", "quality", "hire", "hours_up", "price_cut")


def read_jsonl(p: Path):
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def classify(rec: dict, price_before: float) -> list[str]:
    """Measures contained in one executed-action record (empty list = hold)."""
    if rec["status"] in ("rejected_by_environment", "rejected_by_engine"):
        return ["rejected"]
    if rec["status"] == "no_effect":
        return ["no_effect"]
    e = rec["executed_action"]["effects"]
    out = []
    if e.get("price") is not None and abs(float(e["price"]) - price_before) > 0.004:
        out.append("price_cut" if float(e["price"]) < price_before else "price_raise")
    if e.get("quality_delta"):
        out.append("quality")
    if e.get("employees_delta"):
        out.append("hire" if e["employees_delta"] > 0 else "layoff")
    if e.get("hours_delta"):
        out.append("hours_up" if e["hours_delta"] > 0 else "hours_down")
    if e.get("attractiveness_adjustment"):
        out.append("promotion")
    if isinstance(e.get("advertising"), dict):
        out.append("advertising")
    if isinstance(e.get("solicitation"), dict):
        out.append("solicitation")
    if isinstance(e.get("contract_bid"), dict):
        out.append("contract_bid")
    if isinstance(e.get("acquisition"), dict):
        out.append("acquisition")
    if e.get("one_off_spend") and not any(k in out for k in ("quality", "promotion")):
        out.append("spend_other")
    return out or ["hold"]


def run_metrics(run_dir: Path, horizon: int = 3) -> dict:
    d = Path(run_dir)
    events = read_jsonl(d / "events.jsonl")
    initial = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
    meta = json.loads((d / "run_metadata.json").read_text(encoding="utf-8")) if (d / "run_metadata.json").exists() else {}
    final = json.loads((d / "final_world.json").read_text(encoding="utf-8"))
    store_ids = [s["id"] for s in final["stores"]]                 # entrants included
    months = len(events)
    # --- decision values (compute if missing) ---
    dv_path = d / "decision_values.csv"
    dv_rows = None
    if dv_path.exists():
        with dv_path.open(encoding="utf-8", newline="") as f:
            dv_rows = list(csv.DictReader(f))
        for r in dv_rows:
            for k in ("month",):
                r[k] = int(r[k])
            for k in ("value_1m", "value_h"):
                r[k] = float(r[k])
    else:
        try:
            dv_rows = decision_value.compute(d, horizon)
            decision_value.write_rows(dv_rows, dv_path)
        except decision_value.ReplayError as e:
            print(f"[{d.name}] decision values unavailable: {e}", file=sys.stderr)
            dv_rows = None
    dv_index = {(r["month"], r["store_id"]): r for r in (dv_rows or [])}
    # --- measures per store-month ---
    price_before = {s["id"]: float(initial["rules"]["initial_price"]) for s in final["stores"]}
    for st in initial["stores"]:
        price_before[st["id"]] = float(st["price"])
    measures: dict[tuple[int, str], list[str]] = {}
    for ev in events:
        for rec in ev["executed_actions"]:
            sid = rec["agent_id"]
            measures[(ev["month"], sid)] = classify(rec, price_before.get(sid, float(initial["rules"]["initial_price"])))
            row = next(r for r in ev["ledger"] if r["store_id"] == sid)
            price_before[sid] = float(row["price"])
    usage = {m: 0 for m in MEASURES + NON_MEASURES}
    first_use: dict[str, int | None] = {m: None for m in MEASURES}
    first_use_by_store: dict[str, dict[str, int | None]] = {sid: {m: None for m in MEASURES} for sid in store_ids}
    for (mo, sid), ms in sorted(measures.items()):
        for m in ms:
            usage[m] += 1
            if m in MEASURES:
                if first_use[m] is None:
                    first_use[m] = mo
                if first_use_by_store[sid][m] is None:
                    first_use_by_store[sid][m] = mo
    store_months = len(measures)
    diversity = {sid: sum(1 for m in MEASURES if first_use_by_store[sid][m] is not None) for sid in store_ids}
    active_share = 1 - sum(1 for ms in measures.values() if ms == ["hold"]) / store_months
    # --- contagion: months from the first use by anyone to the first use by another store ---
    contagion = {}
    for m in SPREAD_MEASURES:
        firsts = sorted((mo, sid) for sid in store_ids for mo in [first_use_by_store[sid][m]] if mo is not None)
        if not firsts:
            contagion[m] = {"first_month": None, "adopters": 0, "lag_to_second": None}
            continue
        m0, s0 = firsts[0]
        others = [mo for mo, sid in firsts if sid != s0]
        contagion[m] = {"first_month": m0, "first_store": s0, "adopters": len(firsts),
                        "lag_to_second": (others[0] - m0) if others else None}
    # --- repeat conditional on the previous month's value ---
    rep_pos, rep_neg = [], []
    for (mo, sid), ms in measures.items():
        if mo >= months or not any(m in MEASURES for m in ms):
            continue
        dv = dv_index.get((mo, sid))
        if dv is None or dv.get("note"):
            continue
        nxt = measures.get((mo + 1, sid), [])
        repeated = any(m in nxt for m in ms if m in MEASURES)
        (rep_pos if dv["value_1m"] > 0 else rep_neg).append(repeated)
    # --- good-decision share by month ---
    good_by_month = {}
    for mo in range(1, months + 1):
        vals = [dv_index[(mo, sid)]["value_1m"] for sid in store_ids if (mo, sid) in dv_index and not dv_index[(mo, sid)].get("note")]
        good_by_month[mo] = (sum(1 for v in vals if v > 0), len(vals))
    half = months // 2
    first_half = [good_by_month[mo] for mo in range(1, half + 1)]
    second_half = [good_by_month[mo] for mo in range(half + 1, months + 1)]
    share = lambda part: (sum(p for p, n in part) / sum(n for p, n in part)) if sum(n for p, n in part) else None
    # --- money ---
    cum = {s["id"]: s["cumulative_profit"] for s in final["stores"]}
    owners = {}
    for st in final["stores"]:
        owners[st.get("owner", st["id"])] = round(owners.get(st.get("owner", st["id"]), 0.0) + st["cumulative_profit"], 2)
    captured = [ev["total_revenue"] / ev["market_total_budget"] if ev.get("market_total_budget") else None for ev in events]
    return {"run": d.name, "months": months, "stores": len(store_ids), "meta": {k: meta.get(k) for k in
            ("mechanism_disclosure", "reflection_enabled", "role_policy", "role_model", "env_model", "seed", "scenario",
             "environment_announcement_style")},
            "usage": usage, "usage_share": {k: round(v / store_months, 4) for k, v in usage.items()},
            "active_share": round(active_share, 4), "first_use": first_use, "first_use_by_store": first_use_by_store,
            "diversity": diversity, "diversity_mean": round(statistics.mean(diversity.values()), 3),
            "contagion": contagion,
            "repeat_after_gain": round(statistics.mean(rep_pos), 3) if rep_pos else None, "n_repeat_after_gain": len(rep_pos),
            "repeat_after_loss": round(statistics.mean(rep_neg), 3) if rep_neg else None, "n_repeat_after_loss": len(rep_neg),
            "good_share_by_month": good_by_month, "good_share_first_half": share(first_half), "good_share_second_half": share(second_half),
            "decision_values_available": dv_rows is not None,
            "mean_value_1m": round(statistics.mean(r["value_1m"] for r in dv_rows if not r.get("note")), 2)
            if dv_rows and any(not r.get("note") for r in dv_rows) else None,
            "cumulative_profit_total": round(sum(cum.values()), 2), "cumulative_profit_by_store": cum,
            "cumulative_profit_best": round(max(cum.values()), 2), "cumulative_profit_by_owner": owners,
            "stores_final": len(final["stores"]), "owners_final": len(owners),
            "closures": sum(1 for s in final["stores"] if s["status"] == "closed"),
            "acquisitions": sum(len(ev.get("acquisitions", [])) for ev in events),
            "contracts_awarded": sum(len(ev.get("contract_awards", [])) for ev in events),
            "captured_share_first": captured[0], "captured_share_last": captured[-1],
            "counts": json.loads((d / "summary.json").read_text(encoding="utf-8")).get("counts", {})}


def group_label(run_name: str) -> str:
    return re.sub(r"_s\d+$", "", run_name)


def agg(values):
    vals = [v for v in values if isinstance(v, (int, float))]
    if not vals:
        return "-"
    if len(vals) == 1:
        return f"{vals[0]:,.2f}" if isinstance(vals[0], float) and abs(vals[0]) < 100 else f"{vals[0]:,.0f}"
    m, sd = statistics.mean(vals), statistics.stdev(vals)
    return f"{m:,.2f} ± {sd:,.2f}" if abs(m) < 100 else f"{m:,.0f} ± {sd:,.0f}"


def report(all_metrics: list[dict]) -> str:
    groups: dict[str, list[dict]] = {}
    for m in all_metrics:
        groups.setdefault(group_label(m["run"]), []).append(m)
    L = ["# Evolution metrics", "", f"{len(all_metrics)} run(s) in {len(groups)} condition(s). Measures are read from the executed "
         "effects, never from the plan text. 'good decisions' = decisions with a positive 1-month counterfactual value.", ""]
    L.append("| condition | runs | months | active store-months | measures per store | advertising first use | solicitation first use | "
             "advertising use | solicitation use | contract bids | acquisitions | closures | no_effect | rejected | repeat after gain | "
             "repeat after loss | good 1st half | good 2nd half | mean value 1m | total profit | best store profit | captured share end |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for label, ms in groups.items():
        L.append(f"| {label} | {len(ms)} | {agg([m['months'] for m in ms])} | {agg([m['active_share'] for m in ms])} | "
                 f"{agg([m['diversity_mean'] for m in ms])} | {agg([m['first_use']['advertising'] for m in ms])} | "
                 f"{agg([m['first_use']['solicitation'] for m in ms])} | {agg([m['usage_share']['advertising'] for m in ms])} | "
                 f"{agg([m['usage_share']['solicitation'] for m in ms])} | {agg([m['usage']['contract_bid'] for m in ms])} | "
                 f"{agg([m['acquisitions'] for m in ms])} | {agg([m['closures'] for m in ms])} | {agg([m['usage']['no_effect'] for m in ms])} | "
                 f"{agg([m['usage']['rejected'] for m in ms])} | {agg([m['repeat_after_gain'] for m in ms])} | "
                 f"{agg([m['repeat_after_loss'] for m in ms])} | {agg([m['good_share_first_half'] for m in ms])} | "
                 f"{agg([m['good_share_second_half'] for m in ms])} | {agg([m['mean_value_1m'] for m in ms])} | "
                 f"{agg([m['cumulative_profit_total'] for m in ms])} | {agg([m['cumulative_profit_best'] for m in ms])} | "
                 f"{agg([m['captured_share_last'] for m in ms])} |")
    L += ["", "## Measure usage (share of store-months)", ""]
    L.append("| condition | " + " | ".join(MEASURES + NON_MEASURES) + " |")
    L.append("|---|" + "---|" * len(MEASURES + NON_MEASURES))
    for label, ms in groups.items():
        L.append(f"| {label} | " + " | ".join(agg([m["usage_share"][k] for m in ms]) for k in MEASURES + NON_MEASURES) + " |")
    L += ["", "## Spread of measures (first use -> second store)", ""]
    L.append("| condition | " + " | ".join(SPREAD_MEASURES) + " |")
    L.append("|---|" + "---|" * len(SPREAD_MEASURES))
    for label, ms in groups.items():
        cells = []
        for k in SPREAD_MEASURES:
            firsts = [m["contagion"][k]["first_month"] for m in ms]
            lags = [m["contagion"][k]["lag_to_second"] for m in ms]
            adopters = [m["contagion"][k]["adopters"] for m in ms]
            cells.append(f"first {agg(firsts)}; adopters {agg(adopters)}; lag {agg(lags)}")
        L.append(f"| {label} | " + " | ".join(cells) + " |")
    L += ["", "## Runs", ""]
    L.append("| run | disclosure | reflection | policy | months | active | measures/store | ads | solicit | no_effect | good 1st | good 2nd | total profit | stores' cumulative profit |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for m in all_metrics:
        meta = m["meta"]
        prof = ", ".join(f"{k} {v:,.0f}" for k, v in m["cumulative_profit_by_store"].items())
        L.append(f"| {m['run']} | {meta.get('mechanism_disclosure')} | {meta.get('reflection_enabled')} | {meta.get('role_policy') or 'model'} | "
                 f"{m['months']} | {m['active_share']:.2f} | {m['diversity_mean']:.1f} | {m['usage']['advertising']} | {m['usage']['solicitation']} | "
                 f"{m['usage']['no_effect']} | {agg([m['good_share_first_half']])} | {agg([m['good_share_second_half']])} | "
                 f"{m['cumulative_profit_total']:,.0f} | {prof} |")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dirs", nargs="+")
    ap.add_argument("--md", default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--horizon", type=int, default=3)
    a = ap.parse_args()
    metrics = [run_metrics(Path(r), a.horizon) for r in a.run_dirs]
    text = report(metrics)
    if a.md:
        Path(a.md).write_text(text, encoding="utf-8")
    if a.json:
        Path(a.json).write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
