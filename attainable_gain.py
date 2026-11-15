"""Share of the attainable gain captured by every store of a finished run (v0.6.12).

For each store i, three replays of the recorded months in the capped world (service capacity cap forced on),
all under the run's own recorded environment shocks and with the OTHER stores doing what they actually did
(their recorded executed effects), so the three are comparable with each other even when the environment model
raised the index on its own:

  hold_i     store i holds every month                                      (the floor: doing nothing)
  actual_i   store i's recorded decisions                                   (what the owner did)
  oracle_i   store i runs the rule-aware lookahead policy (`town.oracle_plan`, horizon H, the recorded shocks and
             the rivals' recorded moves known to it)                        (the ceiling we can compute)

  share_i = (actual_i - hold_i) / (oracle_i - hold_i)        town share = sum of numerators / sum of denominators

The oracle is greedy (one measure a month, scored H months ahead), so oracle_i is a reachable result, not the true
optimum: shares are measured against a lower bound of the ceiling. Runs recorded before v0.6.12 were played
without the cap; `actual` here is the capped replay of the same decisions (`recorded` = the run's own total).

Usage: python attainable_gain.py RUN_DIR [RUN_DIR ...] [--horizon 3] [--md out.md] [--csv out.csv]
"""
from __future__ import annotations

import argparse
import copy
import csv
import json
import sys
from pathlib import Path

import decision_value as dv
import town

COLUMNS = ["run", "store_id", "months", "recorded", "actual", "hold", "oracle", "gain", "share", "final_index",
           "oracle_measures", "actual_turned_away_units", "oracle_turned_away_units"]


def _capped(world: dict) -> dict:
    w = copy.deepcopy(world)
    w["rules"]["service_capacity_cap_enabled"] = True
    w["rules"].setdefault("capacity_overload_max", town.DEFAULT_RULES["capacity_overload_max"])
    return w


def _shocks(events: list[dict]) -> dict:
    return {ev["month"]: {"macro_shock": ev["adjudication"]["macro_shock"],
                          "district_shocks": ev["adjudication"]["district_shocks"]} for ev in events}


def _others(events: list[dict]) -> dict:
    """month -> {store_id: executed effects} for every store-month that was executed with an effect."""
    out = {}
    for ev in events:
        out[ev["month"]] = {r["agent_id"]: r["executed_action"]["effects"] for r in ev["executed_actions"]
                            if r["status"] == "executed" and not town.is_noop(r["executed_action"]["effects"])}
    return out


def _measure_key(action: str) -> str:
    return action.split(" to ")[0] if action.startswith("Set the menu price") else action[:40]


def replay_store(initial: dict, events: list[dict], scenario: dict, sid: str, mode: str, horizon: int = 3) -> dict:
    """Replay with store ``sid`` holding ('hold'), as recorded ('actual') or run by the oracle ('oracle'); the other
    stores as recorded. Returns the store's profit, its turned-away meals and the oracle's measures."""
    engine = town.WorldEngine()
    shocks, others = _shocks(events), _others(events)
    world, profit, away, measures = _capped(initial), 0.0, 0.0, {}
    for ev in events:
        nxt, snap = engine.begin_month(world, scenario)
        props, adj = [], copy.deepcopy(ev["adjudication"])
        rec_by = {r["agent_id"]: r for r in ev["executed_actions"]}
        for p in ev["proposals"]:
            aid, month = p["agent_id"], snap["month"]
            rec = rec_by[aid]
            if aid == sid and mode == "oracle":
                plan, _ = town.oracle_plan(nxt, snap, scenario, aid, horizon, shocks, others)
                props.append(plan)
                adj["decisions"][aid] = town.RuleEnvironment(nxt["rules"]).adjudicate(snap, [plan])["decisions"][aid]
                key = _measure_key(plan["action"])
                measures[key] = measures.get(key, 0) + 1
            elif (aid == sid and mode == "hold") or rec["status"] != "executed":
                props.append(town._hold_proposal(aid, month))
                adj["decisions"][aid] = dv.hold_decision(aid)
            else:
                prop, dec = town._replay_pair(aid, month, rec["executed_action"]["effects"])
                props.append(prop)
                adj["decisions"][aid] = dec
        world, out = engine.settle(nxt, snap, props, adj)
        row = next(r for r in out["ledger"] if r["store_id"] == sid)
        profit += row["net_profit"]
        away += row.get("units_turned_away", 0.0)
    return {"profit": round(profit, 2), "turned_away": round(away, 2), "measures": measures}


def compute(run_dir: Path, horizon: int = 3, verify: bool = True) -> list[dict]:
    d = Path(run_dir)
    initial = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
    events = dv.read_jsonl(d / "events.jsonl")
    scenario = initial["scenario"]
    if verify:
        dv.verify(initial, dv.read_jsonl(d / "snapshots.jsonl"), events, scenario)
    final_index = events[-1]["shocks_applied"]["macro"]["economic_index_after"]
    rows = []
    for s in initial["stores"]:
        sid = s["id"]
        recorded = round(sum(r["net_profit"] for ev in events for r in ev["ledger"] if r["store_id"] == sid), 2)
        actual = replay_store(initial, events, scenario, sid, "actual")
        hold = replay_store(initial, events, scenario, sid, "hold")
        oracle = replay_store(initial, events, scenario, sid, "oracle", horizon)
        gain = round(oracle["profit"] - hold["profit"], 2)
        rows.append({"run": d.name, "store_id": sid, "months": len(events), "recorded": recorded,
                     "actual": actual["profit"], "hold": hold["profit"], "oracle": oracle["profit"], "gain": gain,
                     "share": round((actual["profit"] - hold["profit"]) / gain, 4) if gain > 0 else None,
                     "final_index": final_index,
                     "oracle_measures": json.dumps(dict(sorted(oracle["measures"].items(), key=lambda kv: -kv[1])),
                                                   ensure_ascii=False),
                     "actual_turned_away_units": actual["turned_away"], "oracle_turned_away_units": oracle["turned_away"]})
    num = sum(r["actual"] - r["hold"] for r in rows)
    den = sum(r["gain"] for r in rows if r["gain"] > 0)
    rows.append({"run": d.name, "store_id": "town", "months": len(events),
                 "recorded": round(sum(r["recorded"] for r in rows), 2), "actual": round(sum(r["actual"] for r in rows), 2),
                 "hold": round(sum(r["hold"] for r in rows), 2), "oracle": round(sum(r["oracle"] for r in rows), 2),
                 "gain": round(sum(r["gain"] for r in rows), 2), "share": round(num / den, 4) if den > 0 else None,
                 "final_index": final_index, "oracle_measures": "", "actual_turned_away_units": round(sum(r["actual_turned_away_units"] for r in rows), 2),
                 "oracle_turned_away_units": round(sum(r["oracle_turned_away_units"] for r in rows), 2)})
    return rows


def _pct(x) -> str:
    return f"{x * 100:+.0f}%" if x is not None else "-"


def markdown(rows: list[dict], horizon: int) -> str:
    L = ["# Share of the attainable gain (per store)", "",
         f"Capped world (service capacity cap on), each run under its own recorded shocks, the other stores as recorded. "
         f"Per store: `hold` = it holds all year; `actual` = its recorded decisions; `oracle` = the rule-aware lookahead "
         f"policy (horizon {horizon} months). `share` = (actual - hold) / (oracle - hold): 0 = as good as doing nothing, "
         "1 = as good as the oracle, negative = worse than doing nothing. `recorded` is the run's own figure (played "
         "without the cap). The town row sums the stores (share = sum of gains captured / sum of attainable gains).", "",
         "| run | store | recorded | actual (capped) | hold | oracle | attainable gain | share | oracle's measures |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['run']} | {r['store_id']} | {r['recorded']:,.0f} | {r['actual']:,.0f} | {r['hold']:,.0f} | "
                 f"{r['oracle']:,.0f} | {r['gain']:+,.0f} | {_pct(r['share'])} | {r['oracle_measures']} |")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dirs", nargs="+")
    ap.add_argument("--horizon", type=int, default=3)
    ap.add_argument("--md", default=None)
    ap.add_argument("--csv", default=None)
    ap.add_argument("--no-verify", action="store_true", help="skip the replay fidelity check")
    a = ap.parse_args()
    rows = []
    for run in a.run_dirs:
        try:
            rows.extend(compute(Path(run), a.horizon, verify=not a.no_verify))
        except dv.ReplayError as e:
            print(f"{run}: cannot replay: {e}", file=sys.stderr)
            continue
        for r in rows[-6:]:
            print(f"{r['run']:26s} {r['store_id']:5s} recorded {r['recorded']:>9,.0f}  actual {r['actual']:>9,.0f}  "
                  f"hold {r['hold']:>9,.0f}  oracle {r['oracle']:>9,.0f}  gain {r['gain']:>+8,.0f}  share {_pct(r['share'])}")
    if a.csv:
        with open(a.csv, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            w.writeheader()
            for r in rows:
                w.writerow(r)
    if a.md:
        Path(a.md).write_text(markdown(rows, a.horizon), encoding="utf-8")
    return 0 if rows else 1


if __name__ == "__main__":
    sys.exit(main())
