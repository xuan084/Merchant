"""Fair baseline for a run: what the town would have earned if EVERY store had held, under the same conditions.

A run whose environment model sets its own macro or district shocks cannot be compared with the scripted
baselines (`--role-policy hold` under `rule_env` sees no shocks). This tool replays the recorded months with all
stores holding while keeping the recorded adjudication (shocks, awards made by the engine), so the difference
between the actual total profit and the all-hold total is the value of the stores' own actions under the same
economy. The replay is verified first (the current engine must reproduce the recorded months exactly).

Usage: python hold_replay.py <run_dir> [<run_dir> ...] [--md out.md] [--csv out.csv]
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import decision_value as dv

COLUMNS = ["run", "months", "actual_profit", "all_hold_profit", "value_of_actions", "value_share", "final_index",
           "all_hold_monthly"]


def compute(run_dir: Path, verify: bool = True) -> dict:
    d = Path(run_dir)
    initial = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
    events = dv.read_jsonl(d / "events.jsonl")
    scenario = initial["scenario"]
    if verify:
        dv.verify(initial, dv.read_jsonl(d / "snapshots.jsonl"), events, scenario)
    ids = {s["id"] for s in initial["stores"]}
    world, monthly = initial, []
    for ev in events:
        world, cf_ev = dv.replay_month(world, ev, ids, scenario)
        monthly.append(round(sum(r["net_profit"] for r in cf_ev["ledger"]), 2))
    actual = round(sum(r["net_profit"] for ev in events for r in ev["ledger"]), 2)
    all_hold = round(sum(monthly), 2)
    return {"run": d.name, "months": len(events), "actual_profit": actual, "all_hold_profit": all_hold,
            "value_of_actions": round(actual - all_hold, 2),
            "value_share": round((actual - all_hold) / all_hold, 4) if all_hold else None,
            "final_index": world.get("economic_index"), "all_hold_monthly": monthly}


def markdown(rows: list[dict]) -> str:
    L = ["# All-hold replay (fair baseline)", "",
         "Each run replayed with every store holding under its own recorded shocks. `value of actions` = actual - "
         "all-hold; a negative value means the stores' actions earned less than doing nothing would have.", "",
         "| run | months | actual profit | all-hold profit | value of actions | share | final index |",
         "|---|---|---|---|---|---|---|"]
    for r in rows:
        share = f"{r['value_share'] * 100:+.1f}%" if r["value_share"] is not None else "-"
        L.append(f"| {r['run']} | {r['months']} | {r['actual_profit']:,.0f} | {r['all_hold_profit']:,.0f} | "
                 f"{r['value_of_actions']:+,.0f} | {share} | {r['final_index']} |")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dirs", nargs="+")
    ap.add_argument("--md", default=None)
    ap.add_argument("--csv", default=None)
    ap.add_argument("--no-verify", action="store_true", help="skip the replay fidelity check")
    a = ap.parse_args()
    rows = []
    for run in a.run_dirs:
        try:
            rows.append(compute(Path(run), verify=not a.no_verify))
        except dv.ReplayError as e:
            print(f"{run}: cannot replay: {e}", file=sys.stderr)
            continue
        r = rows[-1]
        print(f"{r['run']:28s} actual {r['actual_profit']:>11,.0f}  all-hold {r['all_hold_profit']:>11,.0f}  "
              f"actions {r['value_of_actions']:>+11,.0f} ({r['value_share'] * 100:+.1f}%)  index {r['final_index']}")
    if a.csv:
        with open(a.csv, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            w.writeheader()
            for r in rows:
                w.writerow({**r, "all_hold_monthly": json.dumps(r["all_hold_monthly"])})
    if a.md:
        Path(a.md).write_text(markdown(rows), encoding="utf-8")
    return 0 if rows else 1


if __name__ == "__main__":
    sys.exit(main())
