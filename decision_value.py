"""Counterfactual value of every store-month decision in a finished run (v0.6).

The world is deterministic given the state, the applied effects and the environment's shocks, so each decision
can be valued by replaying the month with that one store holding instead (everything else, including the other
stores' executed effects and the environment's shocks, is replayed as recorded):

  value_1m = actual net profit this month - net profit if the store had held
  value_3m = the same over this month and the next two, the store holding throughout the replay while the other
             stores repeat their recorded effects (an approximation: in the real run their later decisions
             reacted to the actual history)

Usage:  python decision_value.py RUN_DIR [--horizon 3] [--csv RUN_DIR/decision_values.csv]
Writes decision_values.csv (one row per store-month) and prints a summary. Replays are verified against the
recorded snapshot hashes and ledgers first; a run the current engine cannot reproduce is refused.
"""
from __future__ import annotations

import argparse
import copy
import csv
import json
import sys
from pathlib import Path

import town

HOLD = {"action_type": "hold", "action": "hold", "parameters": {}, "reasoning": "counterfactual", "expected_effect": ""}
COLUMNS = ["month", "store_id", "status", "action", "effects", "actual_profit", "counterfactual_profit_1m", "value_1m",
           "value_h", "horizon_months", "note"]


class ReplayError(RuntimeError):
    pass


def read_jsonl(p: Path):
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def hold_decision(aid: str) -> dict:
    return town.Decision(aid, True, "counterfactual hold", town.empty_effects(), "structured_rules", "hold").to_dict()


def replay_month(world: dict, event: dict, hold_ids: set[str], scenario: dict) -> tuple[dict, dict]:
    """Replay one recorded month from ``world`` with the stores in ``hold_ids`` holding."""
    engine = town.WorldEngine()
    nxt, snap = engine.begin_month(world, scenario)
    props, adj = [], copy.deepcopy(event["adjudication"])
    for p in event["proposals"]:
        aid = p["agent_id"]
        base = {k: p.get(k) for k in ("agent_id", "month", "action", "parameters", "reasoning", "expected_effect", "action_type")}
        rec = next(r for r in event["executed_actions"] if r["agent_id"] == aid)
        if aid in hold_ids or rec["status"] != "executed":
            props.append({**base, **HOLD, "agent_id": aid, "month": snap["month"]})
            adj["decisions"][aid] = hold_decision(aid)
        else:
            # replay exactly what was executed: the recorded applied effects become the decision (the environment's
            # interpretation and the basis guard are already in the record; the engine's own checks still run)
            eff = rec["executed_action"]["effects"]
            adj["decisions"][aid] = town.Decision(aid, True, "replay", {**town.empty_effects(), **eff},
                                                   "structured_rules", rec["executed_action"]["description"]).to_dict()
            props.append({**base, "action_type": "replay" if p["action_type"] == "open" else p["action_type"]})
    return engine.settle(nxt, snap, props, adj)


def verify(initial: dict, worlds: list[dict], events: list[dict], scenario: dict) -> None:
    world = initial
    for m, ev in enumerate(events, start=1):
        _, replayed = replay_month(world, ev, set(), scenario)
        if replayed["snapshot_hash"] != ev["snapshot_hash"]:
            raise ReplayError(f"month {m}: snapshot hash differs; this run cannot be replayed by the current engine")
        for r_rec, r_new in zip(ev["ledger"], replayed["ledger"]):
            if abs(r_rec["net_profit"] - r_new["net_profit"]) > 0.02:
                raise ReplayError(f"month {m} {r_rec['store_id']}: replayed profit {r_new['net_profit']} != recorded {r_rec['net_profit']}")
        world = worlds[m - 1]


def compute(run_dir: Path, horizon: int = 3) -> list[dict]:
    d = Path(run_dir)
    initial = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
    worlds = read_jsonl(d / "snapshots.jsonl")
    events = read_jsonl(d / "events.jsonl")
    scenario = initial["scenario"]
    verify(initial, worlds, events, scenario)
    rows = []
    for m, ev in enumerate(events, start=1):
        start = initial if m == 1 else worlds[m - 2]
        for rec in ev["executed_actions"]:
            sid = rec["agent_id"]
            actual = {k: next(r["net_profit"] for r in events[k - 1]["ledger"] if r["store_id"] == sid)
                      for k in range(m, min(m + horizon, len(events)) + 1)
                      if any(r["store_id"] == sid for r in events[k - 1]["ledger"])}
            base = {"month": m, "store_id": sid, "status": rec["status"], "action": rec["proposed"]["action"][:120],
                    "effects": town.describe_effects(rec["executed_action"]["effects"]), "actual_profit": actual[m],
                    "horizon_months": len(actual)}
            if rec["status"] != "executed" or rec["executed_action"]["action_type"] == "hold":
                rows.append({**base, "counterfactual_profit_1m": actual[m], "value_1m": 0.0, "value_h": 0.0,
                             "note": "no action to value"})
                continue
            cf_world, cf_values = start, {}
            for k in range(m, min(m + horizon, len(events)) + 1):
                cf_world, cf_ev = replay_month(cf_world, events[k - 1], {sid}, scenario)
                cf_values[k] = next(r for r in cf_ev["ledger"] if r["store_id"] == sid)["net_profit"]
            rows.append({**base, "counterfactual_profit_1m": cf_values[m], "value_1m": round(actual[m] - cf_values[m], 2),
                         "value_h": round(sum(actual.values()) - sum(cf_values.values()), 2), "note": ""})
    return rows


def write_rows(rows: list[dict], out: Path) -> None:
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)


def summary_lines(rows: list[dict], horizon: int) -> list[str]:
    valued = [r for r in rows if not r["note"]]
    L = [f"{len(rows)} store-months, {len(valued)} with an action to value"]
    if not valued:
        return L
    pos = sum(1 for r in valued if r["value_1m"] > 0)
    L.append(f"1-month value: {pos}/{len(valued)} positive; mean {sum(r['value_1m'] for r in valued) / len(valued):,.0f}")
    pos_h = sum(1 for r in valued if r["value_h"] > 0)
    L.append(f"{horizon}-month value: {pos_h}/{len(valued)} positive; mean {sum(r['value_h'] for r in valued) / len(valued):,.0f}")
    by_month: dict[int, list] = {}
    for r in valued:
        by_month.setdefault(r["month"], []).append(r["value_1m"] > 0)
    L.append("share of positive 1-month decisions by month: " + ", ".join(f"m{m}: {sum(v)}/{len(v)}" for m, v in sorted(by_month.items())))
    for r in sorted(valued, key=lambda r: -abs(r["value_1m"]))[:8]:
        L.append(f"  m{r['month']} {r['store_id']}: {r['value_1m']:+,.0f} (1m) {r['value_h']:+,.0f} ({horizon}m)  {r['effects']}  <- {r['action'][:60]!r}")
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--horizon", type=int, default=3)
    ap.add_argument("--csv", default=None)
    a = ap.parse_args()
    d = Path(a.run_dir)
    initial = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
    if initial.get("version") != town.VERSION:
        print(f"[warning] run made with v{initial.get('version')}; engine is v{town.VERSION}; replay may differ")
    try:
        rows = compute(d, a.horizon)
    except ReplayError as e:
        sys.exit(str(e))
    out = Path(a.csv) if a.csv else d / "decision_values.csv"
    write_rows(rows, out)
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"written to {out}")
    print("\n".join(summary_lines(rows, a.horizon)))


if __name__ == "__main__":
    main()
