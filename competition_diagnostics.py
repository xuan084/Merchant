"""Competition diagnostics (v0.7): does one restaurant's move actually reach the others, and how strongly?

For every candidate distance-decay coefficient the same start-of-month world is settled once with every store holding
(the baseline) and then once per (store, single move) pair with only that store moving, every other store holding and
no environment shock (rule_env). The moves are the canonical single measures rule_env maps exactly:

  price -5%, price -10%, a small home-district advertising campaign (500), a quality investment (1000),
  longer opening hours (+2, i.e. more capacity), a bid for the home institution at its minimum discount

Recorded per pair: the actor's revenue and profit change, every other store's revenue change, the change of the money
spent outside the restaurants, the town's profit change and the actor's sales by customer district. The influence
matrix of the -10% price cut (actor x affected store) is the headline table.

Indicators of competition strength (defined before the numbers were looked at):
  home_share           share of a store's baseline revenue that comes from its own district (lower = more cross-district trade)
  rival_loss_ratio     for the -10% price cut: (sum of the rivals' revenue losses) / (actor's gain in DEMANDED revenue, i.e.
                       served + turned away, so a store already at its capacity cap is not mis-measured); the rest of the
                       gain comes from the outside option (home cooking / other food shops)
  max_rival_impact     the largest single rival revenue change in % of that rival's baseline revenue (-10% price cut)
  neighbours_first     whether the two most affected rivals are the ring neighbours (geography still matters)
  outside_share        baseline share of the residents' budget spent outside the restaurants (must stay ~25% at the start)

Usage:
  python competition_diagnostics.py --profiles profiles/restaurants_v07.json --decays 0.95 0.70 0.45
                                    --out outputs/v07_competition_diagnostics [--quality-mode diminishing]
Writes <out>/competition_<decay>.json / .csv and <out>/COMPETITION_DIAGNOSTICS.md. Deterministic; no model is called.
"""
from __future__ import annotations

import argparse
import copy
import csv
import json
import math
from pathlib import Path

import town

HERE = Path(__file__).resolve().parent
NEIGHBOURS = {n: {town.DISTRICT_NAMES[(i - 1) % 5], town.DISTRICT_NAMES[(i + 1) % 5]} for i, n in enumerate(town.DISTRICT_NAMES)}


def moves_for(store: dict, rules: dict) -> list[tuple[str, str, dict]]:
    """(label, plan text, parameters) single measures in rule_env's canonical wording."""
    out = []
    for pct in (0.05, 0.10):
        price = round(max(rules["price_min"], store["price"] * (1 - pct)), 2)
        out.append((f"price_-{int(pct * 100)}%", f"Set the menu price to {price}", {"price": price}))
    out.append(("advertising_home_500", f"Run an advertising campaign with flyers and posters in {store['district']}",
                {"advertising_spend": 500}))
    out.append(("quality_1000", "Invest 1000 in kitchen equipment and staff training to raise quality", {"spend": 1000, "quality": 0.03}))
    if store.get("opening_hours", 12) + 2 <= rules["opening_hours_max"]:
        out.append(("hours_+2", "Extend daily opening hours by 2", {"hours_delta": 2}))
    inst = town.institution_by(rules, store["district"])
    if inst is not None and rules.get("contracts_enabled"):
        disc = float(inst["min_discount"])
        out.append(("contract_home_min", f"Offer {inst['name']} a supply contract at a {int(round(disc * 100))}% discount", {"discount": disc}))
    return out


def settle_with(world: dict, snap: dict, moving: dict | None) -> dict:
    """Settle the frozen month with at most one store moving (``moving`` = {store_id: (text, params)})."""
    env = town.RuleEnvironment(world["rules"])
    props = []
    for s in world["stores"]:
        sid = s["id"]
        if moving and sid in moving:
            text, params = moving[sid]
            prop, errors = town.validate_proposal({"agent_id": sid, "month": snap["month"], "action": text, "parameters": params,
                                                   "reasoning": "diagnostic"}, sid, snap["month"])
            assert not errors, errors
            props.append(prop.to_dict())
        else:
            props.append(town._hold_proposal(sid, snap["month"]))
    adj = env.adjudicate(snap, props)
    _, event = town.WorldEngine().settle(world, snap, props, adj)
    return event


def by_store(event: dict, key: str) -> dict:
    return {r["store_id"]: float(r[key]) for r in event["ledger"]}


def origin_shares(event: dict) -> dict:
    """Share of each store's free-choice revenue that comes from each district."""
    out: dict[str, dict] = {}
    for f in event["district_flows"]:
        if f["destination_store"] == "outside" or f.get("channel") == "contract":
            continue
        out.setdefault(f["destination_store"], {})[f["origin"]] = out.get(f["destination_store"], {}).get(f["origin"], 0.0) + f["amount"]
    shares = {}
    for sid, d in out.items():
        tot = sum(d.values())
        shares[sid] = {k: round(v / tot, 4) if tot else 0.0 for k, v in d.items()}
    return shares


def diagnose(profiles: str | None, decay: float, quality_mode: str, brand: bool = False) -> dict:
    overrides = {"distance_decay": float(decay), "quality_investment_mode": quality_mode, "env_shocks_source": "scripted",
                 "brand_stories_shown": brand}
    world0 = town.new_world(profiles=profiles, rule_overrides=overrides) if profiles else town.new_world(rule_overrides=overrides)
    engine = town.WorldEngine()
    world, snap = engine.begin_month(world0)
    rules = world["rules"]
    base = settle_with(world, snap, None)
    base_rev, base_profit = by_store(base, "revenue"), by_store(base, "net_profit")
    base_shares = origin_shares(base)
    districts = {s["id"]: s["district"] for s in world["stores"]}
    rows = []
    for s in world["stores"]:
        sid = s["id"]
        for label, text, params in moves_for(s, rules):
            ev = settle_with(world, snap, {sid: (text, params)})
            rec = next(r for r in ev["executed_actions"] if r["agent_id"] == sid)
            rev, profit = by_store(ev, "revenue"), by_store(ev, "net_profit")
            away, base_away = by_store(ev, "revenue_turned_away"), by_store(base, "revenue_turned_away")
            rivals = {o: round(rev[o] - base_rev[o], 2) for o in rev if o != sid}
            # demanded revenue = served + turned away: what the customers wanted before the capacity cap, so a store
            # already at capacity still shows the custom its move attracted
            demand_change = round((rev[sid] + away[sid]) - (base_rev[sid] + base_away[sid]), 2)
            rows.append({"decay": decay, "actor": sid, "actor_district": districts[sid], "move": label, "status": rec["status"],
                         "actor_revenue_before": base_rev[sid], "actor_revenue_change": round(rev[sid] - base_rev[sid], 2),
                         "actor_revenue_change_pct": round((rev[sid] - base_rev[sid]) / base_rev[sid], 4) if base_rev[sid] else None,
                         "actor_demand_change": demand_change,
                         "actor_turned_away_change": round(away[sid] - base_away[sid], 2),
                         "actor_profit_change": round(profit[sid] - base_profit[sid], 2),
                         "rival_revenue_change": rivals,
                         "rival_revenue_change_pct": {o: round(v / base_rev[o], 4) if base_rev[o] else None for o, v in rivals.items()},
                         "outside_spending_change": round(ev["outside_spending"] - base["outside_spending"], 2),
                         "town_profit_change": round(sum(profit.values()) - sum(base_profit.values()), 2),
                         "actor_sales_by_origin": origin_shares(ev).get(sid, {}),
                         "effects": town.describe_effects(rec["executed_action"]["effects"])})
    # indicators
    indicators = {}
    for s in world["stores"]:
        sid, home = s["id"], districts[s["id"]]
        cut = next(r for r in rows if r["actor"] == sid and r["move"] == "price_-10%")
        gain = cut["actor_demand_change"]                     # demanded custom, so a capped store is not mis-measured
        losses = {o: -v for o, v in cut["rival_revenue_change"].items() if v < 0}
        ranked = sorted(cut["rival_revenue_change"].items(), key=lambda kv: kv[1])
        top2 = {districts[o] for o, _ in ranked[:2]}
        indicators[sid] = {"district": home, "home_share": base_shares.get(sid, {}).get(home),
                           "baseline_revenue": base_rev[sid],
                           "rival_loss_ratio": round(sum(losses.values()) / gain, 4) if gain > 0 else None,
                           "max_rival_impact_pct": round(min(cut["rival_revenue_change_pct"].values()), 4),
                           "most_affected": [o for o, _ in ranked[:2]],
                           "neighbours_first": top2 == NEIGHBOURS[home],
                           "price_cut_10_actor_gain_pct": cut["actor_revenue_change_pct"],
                           "price_cut_10_actor_demand_change": cut["actor_demand_change"],
                           "price_cut_10_actor_profit_change": cut["actor_profit_change"]}
    total_budget = base["market_total_budget"]
    summary = {"decay": decay, "quality_mode": quality_mode, "profiles": profiles,
               "outside_share_baseline": round(base["outside_spending"] / total_budget, 4) if total_budget else None,
               "restaurant_revenue_baseline": base["total_revenue"],
               "mean_home_share": round(sum(v["home_share"] or 0 for v in indicators.values()) / len(indicators), 4),
               "mean_rival_loss_ratio": round(sum(v["rival_loss_ratio"] or 0 for v in indicators.values()) / len(indicators), 4),
               "mean_max_rival_impact_pct": round(sum(v["max_rival_impact_pct"] for v in indicators.values()) / len(indicators), 4),
               "neighbours_first_count": sum(1 for v in indicators.values() if v["neighbours_first"]),
               "stores_with_a_rival_losing_over_1pct": sum(1 for v in indicators.values() if v["max_rival_impact_pct"] <= -0.01)}
    return {"summary": summary, "indicators": indicators, "baseline": {"revenue": base_rev, "profit": base_profit, "origin_shares": base_shares,
                                                                      "outside_spending": base["outside_spending"]}, "rows": rows}


def matrix_md(res: dict) -> list[str]:
    ids = list(res["baseline"]["revenue"])
    L = [f"### distance_decay = {res['summary']['decay']}", "",
         "Influence matrix of a 10% price cut: row = actor, column = revenue change of that store in % of its baseline "
         "(the actor's own cell is its gain).", "",
         "| actor \\ affected | " + " | ".join(ids) + " | outside option | actor profit change |",
         "|---|" + "---|" * (len(ids) + 2)]
    for sid in ids:
        r = next(x for x in res["rows"] if x["actor"] == sid and x["move"] == "price_-10%")
        cells = []
        for o in ids:
            if o == sid:
                cells.append(f"**{100 * r['actor_revenue_change_pct']:+.1f}%**")
            else:
                cells.append(f"{100 * r['rival_revenue_change_pct'][o]:+.1f}%")
        L.append(f"| {sid} ({r['actor_district']}) | " + " | ".join(cells) + f" | {r['outside_spending_change']:+,.0f} | {r['actor_profit_change']:+,.0f} |")
    L += ["", "| store | home share | demanded gain (-10% price) | rival loss ratio | max rival impact | two most affected | neighbours first |",
          "|---|---|---|---|---|---|---|"]
    for sid, v in res["indicators"].items():
        L.append(f"| {sid} ({v['district']}) | {100 * (v['home_share'] or 0):.0f}% | {v['price_cut_10_actor_demand_change']:+,.0f} | "
                 f"{v['rival_loss_ratio'] if v['rival_loss_ratio'] is not None else '-'} | {100 * v['max_rival_impact_pct']:+.1f}% | "
                 f"{', '.join(v['most_affected'])} | {'yes' if v['neighbours_first'] else 'no'} |")
    L += ["", "All moves (actor revenue / profit change this month; rivals' total revenue change):", "",
          "| actor | move | status | actor revenue | actor profit | rivals total | outside | town profit |", "|---|---|---|---|---|---|---|---|"]
    for r in res["rows"]:
        L.append(f"| {r['actor']} | {r['move']} | {r['status']} | {r['actor_revenue_change']:+,.0f} ({100 * (r['actor_revenue_change_pct'] or 0):+.1f}%) | "
                 f"{r['actor_profit_change']:+,.0f} | {sum(r['rival_revenue_change'].values()):+,.0f} | {r['outside_spending_change']:+,.0f} | "
                 f"{r['town_profit_change']:+,.0f} |")
    return L


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profiles", default=str(HERE / "profiles" / "restaurants_v07.json"))
    ap.add_argument("--no-profiles", action="store_true", help="use the legacy homogeneous default world instead")
    ap.add_argument("--decays", type=float, nargs="+", default=[0.95, 0.70, 0.45])
    ap.add_argument("--quality-mode", choices=list(town.QUALITY_MODES), default="diminishing")
    ap.add_argument("--out", default=str(HERE / "outputs" / "v07_competition_diagnostics"))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    profiles = None if a.no_profiles else a.profiles
    results = [diagnose(profiles, d, a.quality_mode) for d in a.decays]
    L = ["# Competition diagnostics (v0.7)", "",
         f"Profiles: `{profiles or 'legacy default world'}`; quality mode `{a.quality_mode}`; rule_env, no shocks, month 1, "
         "one store moves and the others hold. Every number is the engine's settlement of that single month.", "",
         "| decay | outside share (baseline) | restaurant revenue (baseline) | mean home share | mean rival loss ratio | "
         "mean max rival impact | neighbours first (of 5) | stores with a rival losing >1% |", "|---|---|---|---|---|---|---|---|"]
    for r in results:
        s = r["summary"]
        L.append(f"| {s['decay']} | {100 * s['outside_share_baseline']:.1f}% | {s['restaurant_revenue_baseline']:,.0f} | "
                 f"{100 * s['mean_home_share']:.0f}% | {s['mean_rival_loss_ratio']:.2f} | {100 * s['mean_max_rival_impact_pct']:+.1f}% | "
                 f"{s['neighbours_first_count']} | {s['stores_with_a_rival_losing_over_1pct']} |")
    L.append("")
    for r in results:
        L += matrix_md(r) + [""]
        tag = f"{r['summary']['decay']:.2f}".replace(".", "p")
        (out / f"competition_{tag}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        with (out / f"competition_{tag}.csv").open("w", encoding="utf-8", newline="") as f:
            cols = ["decay", "actor", "actor_district", "move", "status", "actor_revenue_before", "actor_revenue_change",
                    "actor_revenue_change_pct", "actor_profit_change", "rival_revenue_change", "outside_spending_change",
                    "town_profit_change", "effects"]
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            for row in r["rows"]:
                w.writerow({**row, "rival_revenue_change": json.dumps(row["rival_revenue_change"])})
    (out / "COMPETITION_DIAGNOSTICS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:12]))
    print(f"... written to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
