"""Calibrate a v0.8 real-place profile set and run its deterministic hold baseline (no model calls).

For every store the profile carries a ``_calibration`` block: the target monthly revenue (the chain's FY unit volume
/ 12), the labour share of revenue and the capacity utilisation at that volume. This tool
  1. sets rules.budget_per_person so that the five stores' month-1 sales equal the sum of the revenue targets
     (the engine builds the outside option so that the stores keep their configured share of the area's budget);
  2. sets each store's full-time-equivalent headcount so that its monthly wage bill at its real opening window is
     the labour share of its revenue target (wages are paid per staffed hour under the dayparts rule);
  3. sets each store's meals_per_employee_per_day so that its service capacity is revenue / price / utilisation;
  4. solves each store's brand_appeal (the pull of the brand beyond price, quality, awareness and distance) so that
     the month-1 hold revenue of every store equals its target, by fixed-point iteration;
  5. runs the hold baseline for --months months and writes CALIBRATION.md (targets vs. achieved, cost structure
     vs. the chains' reported margins, the 12-month hold ledger per store).

Usage: python calibrate_real.py profiles/dc_foggy_dupont_2025.json [--months 12] [--out outputs/v08_dc_calibration] [--write]
       --write stores the calibrated employees / meals_per_employee_per_day / brand_appeal / budget_per_person back
       into the profile file (the "_calibration" blocks record what was targeted).
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import town

HERE = Path(__file__).resolve().parent


def world_for(profile: dict) -> dict:
    return town.new_world(profiles=copy.deepcopy(profile), rule_overrides={"env_shocks_source": "scripted"})


def hold_month(world: dict) -> tuple[dict, dict]:
    engine, env = town.WorldEngine(), town.RuleEnvironment(world["rules"])
    nxt, snap = engine.begin_month(world)
    props = [town._hold_proposal(s["id"], snap["month"]) for s in nxt["stores"]]
    return engine.settle(nxt, snap, props, env.adjudicate(snap, props))


def store_template(profile: dict, rest: dict, rules: dict) -> dict:
    """A store record as new_store would build it (window, economics), used for wage and capacity arithmetic."""
    econ = rest["economics"]
    st = {"employees": int(econ["initial_employees"]), "opening_hours": int(econ.get("initial_opening_hours", rules["opening_hours_default"])),
          "open_from": int(econ.get("initial_open_from", rules.get("open_from_default", 10))) % 24,
          "economics": {k: econ[k] for k in town.STORE_ECON_KEYS if k in econ}, "status": "open"}
    return st


def calibrate(profile: dict, iterations: int = 60, tol: float = 0.002, log=print) -> dict:
    prof = copy.deepcopy(profile)
    rests = prof["restaurants"]
    targets = {r["profile_id"]: r["_calibration"] for r in rests}
    geo = prof["world"]["geography"]
    population = sum(int(d["population"]) for d in geo["districts"].values())
    total_target = sum(float(t["monthly_revenue_target"]) for t in targets.values())
    prof["world"]["rules"]["budget_per_person"] = round(total_target / population, 4)
    log(f"budget_per_person = {total_target:,.0f} / {population:,} = {prof['world']['rules']['budget_per_person']}")
    # rules as the engine will see them (defaults + profile rules), for the wage / capacity arithmetic
    rules = world_for(prof)["rules"]
    for r in rests:
        t, econ = targets[r["profile_id"]], r["economics"]
        rev, price = float(t["monthly_revenue_target"]), float(econ["initial_price"])
        labour_target = float(t["labor_share_target"]) * rev
        st = store_template(prof, r, rules)
        best = None
        for n in range(int(rules["employees_min"]), int(rules["employees_max"]) + 1):
            st["employees"] = n
            w = town.store_wages(st, rules)
            if best is None or abs(w - labour_target) < abs(best[1] - labour_target):
                best = (n, w)
        econ["initial_employees"] = best[0]
        st["employees"] = best[0]
        units_target = rev / price
        cap_target = units_target / float(t["utilization_target"])
        st["economics"]["meals_per_employee_per_day"] = 1.0
        cap_at_one = town.store_capacity(st, rules)
        mpd = round(cap_target / cap_at_one, 3)
        econ["meals_per_employee_per_day"] = mpd
        log(f"{r['profile_id']}: employees {best[0]} (wages {best[1]:,.0f} vs target {labour_target:,.0f}), "
            f"meals/employee/day {mpd} (capacity {cap_target:,.0f} meals/month for {units_target:,.0f} meals demanded)")
    # fixed point on brand_appeal (the stores' shares of each other) and budget_per_person (the level: under the dayparts
    # rule a store open longer than the reference window takes more of the area's budget from the outside option, so the
    # five stores' total is not exactly the configured share and the budget is rescaled to the sum of the targets)
    for it in range(iterations):
        w = world_for(prof)
        cur, ev = hold_month(w)
        rev = {row["store_id"]: float(row["revenue"]) for row in ev["ledger"]}
        pid_of = {s["id"]: s["profile_id"] for s in cur["stores"]}
        total_actual = sum(rev.values())
        prof["world"]["rules"]["budget_per_person"] = round(float(prof["world"]["rules"]["budget_per_person"]) * total_target / total_actual, 6)
        worst = abs(total_actual / total_target - 1.0)
        for sid, pid in pid_of.items():
            tgt = float(targets[pid]["monthly_revenue_target"])
            err = rev[sid] / tgt - 1.0
            worst = max(worst, abs(err))
            r = next(x for x in rests if x["profile_id"] == pid)
            r["economics"]["brand_appeal"] = round(float(r["economics"]["brand_appeal"]) * (tgt / rev[sid]) ** 0.9, 6)
        if worst < tol:
            log(f"converged after {it + 1} iterations (max relative error {100 * worst:.2f}%)")
            break
    else:
        log(f"stopped after {iterations} iterations (max relative error {100 * worst:.2f}%)")
    # normalise brand_appeal so that the geometric mean is 1 (the level is absorbed by budget_per_person anyway)
    import math
    g = math.exp(sum(math.log(float(r["economics"]["brand_appeal"])) for r in rests) / len(rests))
    for r in rests:
        r["economics"]["brand_appeal"] = round(float(r["economics"]["brand_appeal"]) / g, 4)
    # one more check after rounding / normalising
    w = world_for(prof)
    cur, ev = hold_month(w)
    return prof


def hold_report(profile: dict, months: int) -> tuple[list[dict], dict]:
    w = world_for(profile)
    rows, cur = [], w
    for _ in range(months):
        cur, ev = hold_month(cur)
        rows.extend(ev["ledger"])
    return rows, cur


def write_report(profile: dict, rows: list[dict], final: dict, out: Path, months: int) -> None:
    rests = {r["profile_id"]: r for r in profile["restaurants"]}
    rules = final["rules"]
    pid_of = {s["id"]: s["profile_id"] for s in final["stores"]}
    name_of = {s["id"]: s["name"] for s in final["stores"]}
    m1 = {r["store_id"]: r for r in rows if r["month"] == 1}
    lines = [f"# Real-place calibration: {profile['profile_set']}", "",
             f"World: {rules['geography']['name']}. Population (people who eat in the area) {sum(d['population'] for d in final['districts'].values()):,}; "
             f"budget_per_person {rules['budget_per_person']}; outside option share at the start {rules['outside_option_share_initial']}; "
             f"hours model {rules['hours_model']}; {rules['operating_days_per_month']} operating days; wage per FTE per month {rules['wage_per_employee']:,.0f}.", "",
             "## 1. Month-1 hold: targets vs. achieved", "",
             "| store | window | FTE | price | revenue target | revenue M1 | error | meals/month | capacity use | wages (share) | occupancy (share) | utilities (share) | food+pack (share) | other (share) | margin | reported chain margin |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for sid, row in m1.items():
        r = rests[pid_of[sid]]
        t = r["_calibration"]
        rev = row["revenue"]
        st = next(s for s in final["stores"] if s["id"] == sid)
        window = f"{row['open_from']:02d}-{row['open_to']:02d}" if "open_from" in row else f"{row['opening_hours']} h"
        margin = row["operating_profit"] / rev if rev else 0.0
        lines.append(f"| {name_of[sid]} | {window} | {row['employees']} | {row['price']} | {t['monthly_revenue_target']:,.0f} | {rev:,.0f} | "
                     f"{100 * (rev / t['monthly_revenue_target'] - 1):+.1f}% | {row['units_sold']:,.0f} | {row['service_load']:.2f} | "
                     f"{row['wages']:,.0f} ({100 * row['wages'] / rev:.1f}%) | {row['occupancy_cost']:,.0f} ({100 * row['occupancy_cost'] / rev:.1f}%) | "
                     f"{row.get('utilities', 0):,.0f} ({100 * row.get('utilities', 0) / rev:.1f}%) | "
                     f"{row['food_cost'] + row['packaging_cost']:,.0f} ({100 * (row['food_cost'] + row['packaging_cost']) / rev:.1f}%) | "
                     f"{row['other_operating_cost']:,.0f} ({100 * row['other_operating_cost'] / rev:.1f}%) | {100 * margin:.1f}% | {t.get('reported_margin', '-')} |")
    lines += ["", "## 2. Calibrated parameters", "", "| store | brand_appeal | meals per FTE per day | awareness (home) | quality |", "|---|---|---|---|---|"]
    for sid, pid in pid_of.items():
        e = rests[pid]["economics"]
        st = next(s for s in final["stores"] if s["id"] == sid)
        lines.append(f"| {name_of[sid]} | {e['brand_appeal']} | {e['meals_per_employee_per_day']} | {st['awareness_baseline'][st['district']]} | {e['quality']} |")
    lines += ["", f"## 3. Hold baseline, {months} months (every store holds; no environment shocks)", ""]
    by_store: dict[str, list[dict]] = {}
    for row in rows:
        by_store.setdefault(row["store_id"], []).append(row)
    lines += ["| store | revenue M1 | revenue M12 | cumulative net profit | cash end | reputation end | meals turned away (total) |", "|---|---|---|---|---|---|---|"]
    for sid, rs in by_store.items():
        st = next(s for s in final["stores"] if s["id"] == sid)
        lines.append(f"| {name_of[sid]} | {rs[0]['revenue']:,.0f} | {rs[-1]['revenue']:,.0f} | {st['cumulative_profit']:,.0f} | {st['cash']:,.0f} | "
                     f"{st['reputation']:.3f} | {sum(x['units_turned_away'] for x in rs):,.0f} |")
    town_total = sum(s["cumulative_profit"] for s in final["stores"])
    lines += ["", f"Town (five stores) cumulative net profit over {months} months: {town_total:,.0f}.", "",
              "## 4. Monthly net profit matrix", "", "| month | " + " | ".join(name_of[s] for s in by_store) + " |",
              "|---|" + "---|" * len(by_store)]
    for m in range(1, months + 1):
        lines.append(f"| {m} | " + " | ".join(f"{next(x['net_profit'] for x in rs if x['month'] == m):,.0f}" for rs in by_store.values()) + " |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "CALIBRATION.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    town.write_csv(out / "hold_ledger.csv", rows, town.LEDGER_COLUMNS + [c for c in ("utilities", "open_from", "open_to", "staffed_hours_per_day")
                                                                           if any(c in r for r in rows)])
    town.write_json(out / "final_world.json", final)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("profile")
    ap.add_argument("--months", type=int, default=12)
    ap.add_argument("--out", default="outputs/v08_dc_calibration")
    ap.add_argument("--write", action="store_true", help="store the calibrated numbers back into the profile file")
    a = ap.parse_args(argv)
    path = Path(a.profile)
    profile = json.loads(path.read_text(encoding="utf-8"))
    calibrated = calibrate(profile)
    if a.write:
        path.write_text(json.dumps(calibrated, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"profile updated: {path}")
    rows, final = hold_report(calibrated, a.months)
    write_report(calibrated, rows, final, Path(a.out), a.months)
    print(f"report: {Path(a.out) / 'CALIBRATION.md'}")
    for s in final["stores"]:
        print(f"  {s['name']}: {a.months}-month hold profit {s['cumulative_profit']:,.0f}, cash {s['cash']:,.0f}")


if __name__ == "__main__":
    main()
