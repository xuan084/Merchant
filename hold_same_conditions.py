"""Same-conditions hold baseline of a finished run: replay the months from the run's initial world with every store
holding, under the conditions the environment model set in that run (macro multiplier, neighbourhood shocks and flows,
cost indices), so the owners' decisions can be compared with doing nothing in the same year.

    python hold_same_conditions.py outputs/v09_dc/run3_card_3m            # writes hold_same_conditions_ledger.csv + .json

The replay is deterministic (the engine, the recorded adjudications, the scenario's exogenous events). It never calls a
model. Each store's total net profit over the replayed months is written next to the run's own totals."""
from __future__ import annotations

import argparse
import copy
import csv
import json
from pathlib import Path

import town


def hold_decisions(adjudication: dict, store_ids: list[str]) -> dict:
    return {sid: town.Decision(sid, True, "hold (same-conditions replay)", town.empty_effects(), "structured_rules",
                               "holds").to_dict() for sid in store_ids}


def replay(run_dir: Path, months: int | None = None) -> tuple[list[dict], dict, dict]:
    world = json.loads((run_dir / "initial_world.json").read_text(encoding="utf-8"))
    events = [json.loads(l) for l in (run_dir / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if months is not None:
        events = events[:months]
    meta = json.loads((run_dir / "run_metadata.json").read_text(encoding="utf-8"))
    ckpt = json.loads((run_dir / "checkpoint.json").read_text(encoding="utf-8"))
    scenario_cfg = ckpt.get("scenario_cfg")
    engine = town.WorldEngine()
    rows, run_totals = [], {}
    for ev in events:
        nxt, snap = engine.begin_month(world, scenario_cfg)
        props = [town._hold_proposal(s["id"], snap["month"]) for s in nxt["stores"]]
        adj = copy.deepcopy(ev["adjudication"])
        adj["decisions"] = hold_decisions(adj, [s["id"] for s in nxt["stores"]])
        adj["month"] = snap["month"]
        world, out = engine.settle(nxt, snap, props, adj)
        rows.extend(out["ledger"])
        for r in ev["ledger"]:
            run_totals[r["store_id"]] = round(run_totals.get(r["store_id"], 0.0) + float(r["net_profit"]), 2)
    hold_totals: dict[str, float] = {}
    for r in rows:
        hold_totals[r["store_id"]] = round(hold_totals.get(r["store_id"], 0.0) + float(r["net_profit"]), 2)
    return rows, hold_totals, run_totals


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--months", type=int, default=None)
    ap.add_argument("--out", default="hold_same_conditions")
    a = ap.parse_args()
    run_dir = Path(a.run_dir)
    rows, hold_totals, run_totals = replay(run_dir, a.months)
    cols = list(rows[0].keys())
    with open(run_dir / f"{a.out}_ledger.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    summary = {"months": len({r["month"] for r in rows}), "hold_net_profit": hold_totals,
               "hold_town": round(sum(hold_totals.values()), 2), "run_net_profit": run_totals,
               "run_town": round(sum(run_totals.values()), 2),
               "difference_run_minus_hold": {k: round(run_totals.get(k, 0.0) - v, 2) for k, v in hold_totals.items()},
               "note": "every store holds for the replayed months under the same monthly conditions the environment set in "
                       "this run (macro and neighbourhood multipliers, migration, cost indices); deterministic, no model calls"}
    (run_dir / f"{a.out}.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    flat = {**hold_totals, "town": summary["hold_town"]}                 # the form v07_full_report.py --hold reads
    (run_dir / f"{a.out}_totals.json").write_text(json.dumps(flat, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
