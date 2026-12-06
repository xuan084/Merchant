"""Calibration and deterministic baselines of the v0.7 world (no model calls).

Writes to --out (default outputs/v07_baselines):
  CALIBRATION.md   1. hold for 12 months at every profile rotation (location effect: which brand sits in which district)
                   2. per-store value of single measures in month 1 (hire 1, +2 hours, quality tiers, home advertising,
                      home contract) scored by the engine's own lookahead (town.oracle_score, horizon H, rivals holding)
                   3. quality-investment tiers: gain, lookahead value and the month in which the investment pays back
  BASELINES.md     12-month runs at rotation 0 with the scripted policies hold / random / heuristic / oracle / oracle_solo
                   (town and per-store cumulative profit, cash, reputation; the oracle's measures)
  one run directory per baseline (town.simulate output files)

Usage: python calibrate_v07.py [--profiles profiles/restaurants_v07.json] [--decay 0.95] [--quality-mode diminishing]
                               [--months 12] [--horizon 3] [--skip-oracle] [--out outputs/v07_baselines]
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import town

HERE = Path(__file__).resolve().parent


def world_for(profiles: str, rotation: int, decay: float | None, quality_mode: str, hours_model: str = "legacy") -> dict:
    overrides = {"quality_investment_mode": quality_mode, "env_shocks_source": "scripted", "brand_stories_shown": False,
                 "hours_model": hours_model}
    if decay is not None:
        overrides["distance_decay"] = float(decay)
    return town.new_world(profiles=profiles, profile_rotation=rotation, rule_overrides=overrides)


def hold_run(world: dict, months: int) -> dict:
    """Every store holds for ``months`` months under rule_env; returns per-store cumulative profit, final cash, reputation."""
    engine, env = town.WorldEngine(), town.RuleEnvironment(world["rules"])
    cur = world
    for _ in range(months):
        nxt, snap = engine.begin_month(cur)
        props = [town._hold_proposal(s["id"], snap["month"]) for s in nxt["stores"]]
        cur, _ = engine.settle(nxt, snap, props, env.adjudicate(snap, props))
    return {s["id"]: {"profile": s.get("profile_id"), "district": s["district"], "cumulative_profit": s["cumulative_profit"],
                      "cash": s["cash"], "reputation": s["reputation"], "status": s["status"],
                      "last_revenue": s["last_revenue"], "last_units": s["last_units"]} for s in cur["stores"]}


def measure_values(world: dict, horizon: int) -> dict:
    """Lookahead value (horizon months, rivals holding) of single measures for every store in month 1."""
    engine = town.WorldEngine()
    nxt, snap = engine.begin_month(world)
    rules = nxt["rules"]
    out = {}
    for s in nxt["stores"]:
        sid = s["id"]
        hold = town.oracle_score(nxt, snap, None, sid, town._hold_proposal(sid, snap["month"]), horizon)
        cands = [("hire 1", "Hire 1 employee", {"hire": 1}), ("lay off 1", "Lay off 1 employee", {"layoff": 1}),
                 ("hours +2", "Extend daily opening hours by 2", {"hours_delta": 2}),
                 ("hours -2", "Shorten daily opening hours by 2", {"hours_delta": -2}),
                 ("price -0.5", f"Set the menu price to {round(s['price'] - 0.5, 2)}", {"price": round(s["price"] - 0.5, 2)}),
                 ("price +0.5", f"Set the menu price to {round(s['price'] + 0.5, 2)}", {"price": round(s["price"] + 0.5, 2)}),
                 ("advertising home 500", f"Run an advertising campaign with flyers and posters in {s['district']}", {"advertising_spend": 500}),
                 ("advertising home 1500", f"Run an advertising campaign with flyers and posters in {s['district']}", {"advertising_spend": 1500}),
                 ("promotion 500", "Run a one-month promotion with meal deals", {"spend": 500})]
        if town.dayparts_enabled(rules):                   # v0.7.2: whole windows
            cands += [("open 7-22", "Open from 7 to 22", {"open_from": 7, "open_to": 22}),
                      ("open 7-23", "Open from 7 to 23", {"open_from": 7, "open_to": 23}),
                      ("open 11-23", "Open from 11 to 23", {"open_from": 11, "open_to": 23}),
                      ("open 6-24", "Open from 6 to 24", {"open_from": 6, "open_to": 24}),
                      ("open 0-24 (all day)", "Open all day, from 0 to 24", {"open_from": 0, "open_to": 24}),
                      ("open 11-21 (10 h)", "Open from 11 to 21", {"open_from": 11, "open_to": 21})]
        for spend in (1000, 2500, 5000, 10000):
            cands.append((f"quality {spend}", f"Invest {spend} in kitchen equipment and staff training to raise quality",
                          {"spend": spend, "quality": 0.03}))
        inst = town.institution_by(rules, s["district"])
        if inst is not None:
            d = float(inst["min_discount"])
            cands.append(("contract home (min discount)", f"Offer {inst['name']} a supply contract at a {int(round(d * 100))}% discount", {"discount": d}))
        vals = {"hold": hold}
        for label, text, params in cands:
            prop, errors = town.validate_proposal({"agent_id": sid, "month": snap["month"], "action": text, "parameters": params,
                                                   "reasoning": "calibration"}, sid, snap["month"])
            if errors:
                vals[label] = None
                continue
            score = town.oracle_score(nxt, snap, None, sid, prop.to_dict(), horizon)
            vals[label] = round(score - hold, 2)
        out[sid] = {"profile": s.get("profile_id"), "district": s["district"], "values": vals}
    return out


def quality_payback(world: dict, max_months: int = 24) -> dict:
    """For each store and spend tier: quality gain, monthly profit uplift (rivals holding) and the payback month."""
    engine = town.WorldEngine()
    rules = world["rules"]
    out = {}
    for s0 in world["stores"]:
        sid = s0["id"]
        rows = {}
        for spend in (1000, 2500, 5000, 10000):
            gain = town.quality_gain(spend, rules) if rules.get("quality_investment_mode") == "diminishing" else rules["quality_step"]
            cum_hold, cum_inv, payback = 0.0, 0.0, None
            cur_h, cur_i = world, world
            for m in range(1, max_months + 1):
                nxt_h, snap_h = engine.begin_month(cur_h)
                nxt_i, snap_i = engine.begin_month(cur_i)
                env = town.RuleEnvironment(rules)
                props_h = [town._hold_proposal(s["id"], snap_h["month"]) for s in nxt_h["stores"]]
                props_i = []
                for s in nxt_i["stores"]:
                    if s["id"] == sid and m == 1:
                        prop, _ = town.validate_proposal({"agent_id": sid, "month": 1, "parameters": {"spend": spend, "quality": 0.03},
                                                          "action": f"Invest {spend} in kitchen equipment and staff training to raise quality",
                                                          "reasoning": "calibration"}, sid, 1)
                        props_i.append(prop.to_dict())
                    else:
                        props_i.append(town._hold_proposal(s["id"], snap_i["month"]))
                cur_h, ev_h = engine.settle(nxt_h, snap_h, props_h, env.adjudicate(snap_h, props_h))
                cur_i, ev_i = engine.settle(nxt_i, snap_i, props_i, env.adjudicate(snap_i, props_i))
                cum_hold += next(r["net_profit"] for r in ev_h["ledger"] if r["store_id"] == sid)
                cum_inv += next(r["net_profit"] for r in ev_i["ledger"] if r["store_id"] == sid)
                if payback is None and cum_inv >= cum_hold - 1e-6:
                    payback = m
                if m == 2:
                    uplift = round(next(r["net_profit"] for r in ev_i["ledger"] if r["store_id"] == sid)
                                   - next(r["net_profit"] for r in ev_h["ledger"] if r["store_id"] == sid), 2)
            rows[spend] = {"quality_gain": gain, "monthly_profit_uplift_month2": uplift, "payback_month": payback,
                           "value_24m": round(cum_inv - cum_hold, 2)}
        out[sid] = {"profile": s0.get("profile_id"), "tiers": rows}
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profiles", default=str(HERE / "profiles" / "restaurants_v07.json"))
    ap.add_argument("--decay", type=float, default=None, help="distance decay (default: the profile file's world rule)")
    ap.add_argument("--quality-mode", choices=list(town.QUALITY_MODES), default="diminishing")
    ap.add_argument("--hours-model", choices=list(town.HOURS_MODELS), default="legacy")
    ap.add_argument("--months", type=int, default=12)
    ap.add_argument("--horizon", type=int, default=3)
    ap.add_argument("--skip-oracle", action="store_true")
    ap.add_argument("--out", default=str(HERE / "outputs" / "v07_baselines"))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    sys.stdout.reconfigure(encoding="utf-8")
    base = world_for(a.profiles, 0, a.decay, a.quality_mode, a.hours_model)
    decay = base["rules"]["distance_decay"]
    L = ["# v0.7 world calibration", "", f"Profiles `{a.profiles}`, distance_decay {decay}, quality mode `{a.quality_mode}`, hours model `{a.hours_model}`, "
         f"rule_env, no shocks. Deterministic engine runs; no model.", "", "## 1. Hold for 12 months at every profile rotation", "",
         "Store slot i (MCD-(i+1), district i) runs profile (i + rotation) mod 5; every store holds all year.", ""]
    rot_rows = {r: hold_run(world_for(a.profiles, r, a.decay, a.quality_mode, a.hours_model), a.months) for r in range(5)}
    L += ["| rotation | " + " | ".join(f"{sid} ({d})" for sid, d in zip(town.AGENT_IDS, town.DISTRICT_NAMES)) + " | town |", "|---|" + "---|" * 6]
    for r, rows in rot_rows.items():
        cells = [f"{v['profile']}: {v['cumulative_profit']:,.0f} (rep {v['reputation']:.2f})" for v in rows.values()]
        L.append(f"| {r} | " + " | ".join(cells) + f" | {sum(v['cumulative_profit'] for v in rows.values()):,.0f} |")
    L += ["", "Per profile across its five locations (12-month hold profit):", "", "| profile | " + " | ".join(town.DISTRICT_NAMES) + " | mean |", "|---|" + "---|" * 6]
    profiles = sorted({v["profile"] for rows in rot_rows.values() for v in rows.values()}, key=str)
    for p in profiles:
        by_d = {}
        for rows in rot_rows.values():
            for v in rows.values():
                if v["profile"] == p:
                    by_d[v["district"]] = v["cumulative_profit"]
        L.append(f"| {p} | " + " | ".join(f"{by_d.get(d, 0):,.0f}" for d in town.DISTRICT_NAMES) + f" | {sum(by_d.values()) / len(by_d):,.0f} |")
    L += ["", f"## 2. Value of single measures in month 1 (lookahead {a.horizon} months, rivals holding; value = profit minus holding)", ""]
    mv = measure_values(base, a.horizon)
    labels = [k for k in next(iter(mv.values()))["values"] if k != "hold"]
    L += ["| measure | " + " | ".join(f"{sid} ({v['profile']})" for sid, v in mv.items()) + " |", "|---|" + "---|" * len(mv)]
    for lab in labels:
        L.append(f"| {lab} | " + " | ".join(("-" if v["values"].get(lab) is None else f"{v['values'][lab]:+,.0f}") for v in mv.values()) + " |")
    L += ["", "## 3. Quality investment tiers (rivals holding; uplift = monthly profit difference in month 2; payback = first month in "
          "which cumulative profit catches up with holding; value_24m = cumulative difference after 24 months)", ""]
    qp = quality_payback(base)
    L += ["| store | spend | quality gain | monthly uplift | payback month | value 24m |", "|---|---|---|---|---|---|"]
    for sid, v in qp.items():
        for spend, t in v["tiers"].items():
            L.append(f"| {sid} ({v['profile']}) | {spend:,} | +{t['quality_gain']:.4f} | {t['monthly_profit_uplift_month2']:+,.0f} | "
                     f"{t['payback_month'] if t['payback_month'] else '>24'} | {t['value_24m']:+,.0f} |")
    (out / "CALIBRATION.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (out / "calibration.json").write_text(json.dumps({"decay": decay, "rotations": rot_rows, "measure_values": mv, "quality_payback": qp},
                                                     ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(L[:14]))
    # --- baselines ---
    B = ["# v0.7 deterministic baselines (rotation 0)", "", f"Profiles `{a.profiles}`, distance_decay {decay}, quality mode "
         f"`{a.quality_mode}`, hours model `{a.hours_model}`, rule_env, scripted (no) shocks, {a.months} months, seed 1. Scripted policies, no model.", "",
         "| policy | town profit | " + " | ".join(town.AGENT_IDS) + " |", "|---|---|" + "---|" * 5]
    policies = ["hold", "random", "heuristic"] + ([] if a.skip_oracle else ["oracle", "oracle_solo"])
    details = {}
    for pol in policies:
        d = out / f"base_{pol}_r0_s1"
        w = town.simulate(months=a.months, mode="mock", seed=1, output_dir=str(d), scenario="baseline", env_kind="rule_env", quiet=True,
                          role_policy=pol, profiles=a.profiles, distance_decay=a.decay, quality_mode=a.quality_mode, env_shocks="scripted",
                          hours_model=a.hours_model,
                          oracle_horizon=a.horizon, command=f"calibrate_v07 {pol}")
        summ = json.loads((d / "summary.json").read_text(encoding="utf-8"))
        details[pol] = summ
        B.append(f"| {pol} | {summ['ledger_totals']['net_profit']:,.0f} | " + " | ".join(
            f"{s['cumulative_profit']:,.0f} (cash {s['cash']:,.0f}, rep {s['reputation']:.2f}, {s['status']})" for s in summ["stores"]) + " |")
        print(f"{pol:12s} town {summ['ledger_totals']['net_profit']:>10,.0f}  " + "  ".join(f"{s['id']} {s['cumulative_profit']:>8,.0f}" for s in summ["stores"]))
    if "oracle" in details:
        B += ["", "Oracle measures (rotation 0, all five stores optimising):", ""]
        ev = [json.loads(l) for l in (out / "base_oracle_r0_s1" / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        counts: dict[str, int] = {}
        for e in ev:
            for r in e["executed_actions"]:
                key = r["proposed"]["action"].split(" to ")[0] if r["proposed"]["action"].startswith("Set the menu price") else r["proposed"]["action"][:48]
                counts[key] = counts.get(key, 0) + 1
        B += ["| measure | store-months |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(counts.items(), key=lambda kv: -kv[1])]
    (out / "BASELINES.md").write_text("\n".join(B) + "\n", encoding="utf-8")
    print(f"written {out / 'CALIBRATION.md'} and {out / 'BASELINES.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
