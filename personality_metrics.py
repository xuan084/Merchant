"""Behavioural and economic metrics per store-year for the v0.7 personality / competition experiments.

Reads finished run directories (events.jsonl, initial_world.json, final_world.json, run_metadata.json) and writes one
row per (run, store) with the owner's persona and the store's profile, so the same persona can be compared across
stores and the same store across personas. Every metric is computed from recorded actions, effects and ledgers; no
model reads the text.

Behaviour (per store-year):
  months, action_frequency (store-months with an executed non-hold measure / months), hold_rate, invalid_proposal_rate
  (schema fallbacks + rejected + no_effect), repeated_failed_action_rate (a plan text repeated verbatim right after it
  was rejected or had no effect), mean_investment_spend (one-off + advertising + solicitation per month),
  investment_to_cash_ratio (total spend / opening cash), price_change_frequency, mean_abs_price_change,
  hire_frequency, layoff_frequency, hours_change_frequency, advertising_months, solicitation_months, contract_bids,
  acquisition_offers, action_diversity (distinct measure classes used / classes available)
Persona-related:
  risk_exposure (max monthly spend / opening cash), cash_drawdown (max fall of cash below its running peak / opening
  cash), response_to_profit_decline (share of months after a profit fall in which the store changed something),
  response_to_rival_price_cut (share of months after a rival's price cut >= 2% in which the store changed its own price
  or spent on a channel), response_to_rival_advertising (same after a rival advertised), behavioural_persistence
  (share of consecutive month pairs with the same measure class), behavioural_adaptation (share of measure classes
  dropped after a month in which that class was followed by a profit fall)
Economic:
  cumulative_profit, profit_margin (profit / revenue), final_cash, market_share (store revenue / restaurant revenue),
  mean_capacity_utilization, turned_away_meals
Optional (--attainable): attainable gain and share per store from attainable_gain.py (slow; replays the run).

Usage: python personality_metrics.py RUN_DIR [RUN_DIR ...] [--csv out.csv] [--md out.md] [--attainable]
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import town

CLASSES = ("price_cut", "price_raise", "quality", "hire", "layoff", "hours_up", "hours_down", "promotion", "advertising",
           "solicitation", "contract_bid", "acquisition")


def read_jsonl(p: Path):
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def classify(effects: dict, price_before: float) -> list[str]:
    out = []
    e = effects or {}
    if e.get("price") is not None and abs(float(e["price"]) - price_before) > 1e-9:
        out.append("price_cut" if float(e["price"]) < price_before else "price_raise")
    if e.get("quality_delta"):
        out.append("quality")
    elif e.get("one_off_spend") and e.get("attractiveness_adjustment"):
        out.append("promotion")
    elif e.get("one_off_spend") and not isinstance(e.get("advertising"), dict) and not isinstance(e.get("solicitation"), dict):
        out.append("promotion")
    if (e.get("employees_delta") or 0) > 0:
        out.append("hire")
    if (e.get("employees_delta") or 0) < 0:
        out.append("layoff")
    if (e.get("hours_delta") or 0) > 0:
        out.append("hours_up")
    if (e.get("hours_delta") or 0) < 0:
        out.append("hours_down")
    for k in ("advertising", "solicitation", "contract_bid", "acquisition"):
        if isinstance(e.get(k), dict):
            out.append(k)
    return out


def store_rows(run_dir: Path) -> list[dict]:
    d = Path(run_dir)
    initial = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
    final = json.loads((d / "final_world.json").read_text(encoding="utf-8"))
    meta = json.loads((d / "run_metadata.json").read_text(encoding="utf-8")) if (d / "run_metadata.json").exists() else {}
    events = read_jsonl(d / "events.jsonl")
    personas = (final.get("owner_assignment") or {}).get("assignment", {})
    profiles = (final.get("profile_set") or {}).get("assignment", {})
    classes_available = [c for c in CLASSES if (initial["rules"].get("market_channels_enabled") or c not in ("advertising", "solicitation"))
                         and (initial["rules"].get("contracts_enabled") or c != "contract_bid")
                         and (initial["rules"].get("acquisitions_enabled") or c != "acquisition")]
    rows = []
    for s0 in initial["stores"]:
        sid = s0["id"]
        opening_cash = float(s0["cash"])
        months, acted, holds, invalid, repeated_failed = 0, 0, 0, 0, 0
        spends, prices, abs_dp = [], [], []
        price_changes = hires = layoffs = hours_changes = ads = sols = bids = acqs = 0
        classes_used: set[str] = set()
        seq: list[list[str]] = []
        profits, cashes, revenues = [], [], []
        util, away = [], 0.0
        last_price = float(s0["price"])
        prev_text, prev_status = None, None
        rival_cut_months, rival_ad_months = set(), set()
        acted_month: dict[int, bool] = {}
        price_or_channel_month: dict[int, bool] = {}
        for ev in events:
            rec = next((r for r in ev["executed_actions"] if r["agent_id"] == sid), None)
            row = next((r for r in ev["ledger"] if r["store_id"] == sid), None)
            if rec is None or row is None or row["status"] != "open" and not rec.get("executed"):
                if row is not None:
                    profits.append(row["net_profit"]); cashes.append(row["ending_cash"]); revenues.append(row["revenue"])
                continue
            months += 1
            m = ev["month"]
            eff = rec["executed_action"]["effects"] if rec["status"] == "executed" else {}
            cls = classify(eff, last_price)
            seq.append(cls)
            classes_used |= set(cls)
            is_hold = not cls
            acted_month[m] = not is_hold
            if is_hold:
                holds += 1
            else:
                acted += 1
            if rec["status"] in ("rejected_by_environment", "rejected_by_engine", "no_effect") or \
                    any(f.get("type") == "proposal_fallback" and f.get("agent_id") == sid for f in ev.get("failures", [])):
                invalid += 1
            text = (rec.get("proposed") or {}).get("action", "")
            if prev_status in ("rejected_by_environment", "rejected_by_engine", "no_effect") and text == prev_text:
                repeated_failed += 1
            prev_text, prev_status = text, rec["status"]
            spend = float(row.get("investment", 0.0))
            spends.append(spend)
            if "price_cut" in cls or "price_raise" in cls:
                price_changes += 1
                abs_dp.append(abs(float(eff["price"]) - last_price))
            price_or_channel_month[m] = ("price_cut" in cls or "price_raise" in cls or "advertising" in cls or "solicitation" in cls
                                         or "promotion" in cls)
            hires += "hire" in cls
            layoffs += "layoff" in cls
            hours_changes += ("hours_up" in cls or "hours_down" in cls)
            ads += "advertising" in cls
            sols += "solicitation" in cls
            bids += "contract_bid" in cls
            acqs += "acquisition" in cls
            last_price = float(row["price"])
            profits.append(row["net_profit"]); cashes.append(row["ending_cash"]); revenues.append(row["revenue"])
            cap = row.get("units_demanded", row["units_sold"])
            if row.get("service_load") is not None:
                util.append(float(row["service_load"]))
            away += float(row.get("units_turned_away", 0.0))
            # rivals' moves this month
            for other in ev["executed_actions"]:
                if other["agent_id"] == sid or other["status"] != "executed":
                    continue
                oe = other["executed_action"]["effects"]
                orow = next((r for r in ev["ledger"] if r["store_id"] == other["agent_id"]), None)
                if oe.get("price") is not None and orow is not None:
                    # price before = the rival's price in the previous ledger row
                    prev_rows = [r for e2 in events if e2["month"] == m - 1 for r in e2["ledger"] if r["store_id"] == other["agent_id"]]
                    before = prev_rows[0]["price"] if prev_rows else None
                    if before and float(oe["price"]) <= before * 0.98:
                        rival_cut_months.add(m)
                if isinstance(oe.get("advertising"), dict):
                    rival_ad_months.add(m)
        # responses: a reaction is counted in the month AFTER the stimulus (the owner sees it in the next report)
        def response_rate(stimulus_months: set, flags: dict) -> float | None:
            nexts = [flags.get(m + 1) for m in stimulus_months if (m + 1) in flags]
            return round(sum(1 for x in nexts if x) / len(nexts), 4) if nexts else None
        falls = {i + 1 for i in range(1, len(profits)) if profits[i] < profits[i - 1]}     # month index (1-based) of a fall
        fall_months = {events[i]["month"] for i in range(1, len(profits)) if profits[i] < profits[i - 1]} if len(profits) == len(events) else set()
        persistence = (sum(1 for a, b in zip(seq, seq[1:]) if set(a) == set(b)) / (len(seq) - 1)) if len(seq) > 1 else None
        dropped, chances = 0, 0
        for i in range(1, len(seq) - 1):
            if seq[i] and i < len(profits) and profits[i] < profits[i - 1]:
                chances += 1
                if not (set(seq[i]) & set(seq[i + 1])):
                    dropped += 1
        peak, drawdown = -1e18, 0.0
        for c in [opening_cash] + cashes:
            peak = max(peak, c)
            drawdown = max(drawdown, peak - c)
        total_rev = sum(float(r["revenue"]) for ev in events for r in ev["ledger"])
        my_rev = sum(revenues)
        rows.append({
            "run": d.name, "store_id": sid, "district": s0["district"], "profile": profiles.get(sid, s0.get("profile_id")),
            "persona": personas.get(sid), "personality_mode": (final.get("owner_assignment") or {}).get("mode"),
            "personality_rotation": (final.get("owner_assignment") or {}).get("rotation"),
            "brand_stories": meta.get("brand_stories_shown"), "role_model": meta.get("role_model"), "env_model": meta.get("env_model"),
            "months": months, "action_frequency": round(acted / months, 4) if months else None, "hold_rate": round(holds / months, 4) if months else None,
            "invalid_proposal_rate": round(invalid / months, 4) if months else None,
            "repeated_failed_action_rate": round(repeated_failed / months, 4) if months else None,
            "mean_investment_spend": round(sum(spends) / len(spends), 2) if spends else None,
            "investment_to_cash_ratio": round(sum(spends) / opening_cash, 4) if opening_cash else None,
            "price_change_frequency": round(price_changes / months, 4) if months else None,
            "mean_abs_price_change": round(sum(abs_dp) / len(abs_dp), 3) if abs_dp else 0.0,
            "hire_frequency": round(hires / months, 4) if months else None, "layoff_frequency": round(layoffs / months, 4) if months else None,
            "hours_change_frequency": round(hours_changes / months, 4) if months else None,
            "advertising_months": ads, "solicitation_months": sols, "contract_bids": bids, "acquisition_offers": acqs,
            "action_diversity": round(len(classes_used) / len(classes_available), 4) if classes_available else None,
            "risk_exposure": round(max(spends) / opening_cash, 4) if spends and opening_cash else None,
            "cash_drawdown": round(drawdown / opening_cash, 4) if opening_cash else None,
            "response_to_profit_decline": response_rate(fall_months, acted_month),
            "response_to_rival_price_cut": response_rate(rival_cut_months, price_or_channel_month),
            "response_to_rival_advertising": response_rate(rival_ad_months, price_or_channel_month),
            "behavioural_persistence": round(persistence, 4) if persistence is not None else None,
            "behavioural_adaptation": round(dropped / chances, 4) if chances else None,
            "cumulative_profit": round(sum(profits), 2), "profit_margin": round(sum(profits) / my_rev, 4) if my_rev else None,
            "final_cash": cashes[-1] if cashes else opening_cash,
            "market_share": round(my_rev / total_rev, 4) if total_rev else None,
            "mean_capacity_utilization": round(sum(util) / len(util), 4) if util else None, "turned_away_meals": round(away, 1),
        })
    return rows


COLUMNS = ["run", "store_id", "district", "profile", "persona", "personality_mode", "personality_rotation", "brand_stories", "role_model",
           "env_model", "months", "action_frequency", "hold_rate", "invalid_proposal_rate", "repeated_failed_action_rate",
           "mean_investment_spend", "investment_to_cash_ratio", "price_change_frequency", "mean_abs_price_change", "hire_frequency",
           "layoff_frequency", "hours_change_frequency", "advertising_months", "solicitation_months", "contract_bids",
           "acquisition_offers", "action_diversity", "risk_exposure", "cash_drawdown", "response_to_profit_decline",
           "response_to_rival_price_cut", "response_to_rival_advertising", "behavioural_persistence", "behavioural_adaptation",
           "cumulative_profit", "profit_margin", "final_cash", "market_share", "mean_capacity_utilization", "turned_away_meals",
           "attainable_gain", "attainable_share"]


def markdown(rows: list[dict]) -> str:
    L = ["# Personality / competition metrics (per store-year)", "",
         "Every figure is computed from recorded actions, effects and ledgers (no model reads the text). Store-months of one run are "
         "not independent samples; compare runs, rotations and personas, not store-months.", ""]
    keys = ["run", "store_id", "profile", "persona", "action_frequency", "hold_rate", "invalid_proposal_rate", "mean_investment_spend",
            "price_change_frequency", "advertising_months", "contract_bids", "action_diversity", "risk_exposure", "cash_drawdown",
            "response_to_rival_price_cut", "behavioural_persistence", "cumulative_profit", "market_share", "attainable_share"]
    L.append("| " + " | ".join(keys) + " |")
    L.append("|" + "---|" * len(keys))
    for r in rows:
        L.append("| " + " | ".join("" if r.get(k) is None else (f"{r[k]:,.0f}" if k == "cumulative_profit" else str(r[k])) for k in keys) + " |")
    by_persona: dict[str, list] = {}
    for r in rows:
        if r.get("persona"):
            by_persona.setdefault(r["persona"], []).append(r)
    if by_persona:
        L += ["", "## By persona (mean over its store-years; runs are the unit of replication)", "",
              "| persona | store-years | action freq | invest/month | price changes | advertising months | risk exposure | drawdown | profit |",
              "|---|---|---|---|---|---|---|---|---|"]
        for p, rs in sorted(by_persona.items()):
            def mean(k):
                vals = [x[k] for x in rs if x.get(k) is not None]
                return sum(vals) / len(vals) if vals else None
            L.append(f"| {p} | {len(rs)} | {mean('action_frequency'):.2f} | {mean('mean_investment_spend'):,.0f} | {mean('price_change_frequency'):.2f} | "
                     f"{mean('advertising_months'):.1f} | {mean('risk_exposure'):.3f} | {mean('cash_drawdown'):.3f} | {mean('cumulative_profit'):,.0f} |")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dirs", nargs="+")
    ap.add_argument("--csv", default=None)
    ap.add_argument("--md", default=None)
    ap.add_argument("--attainable", action="store_true", help="also compute the attainable gain per store (slow replays)")
    a = ap.parse_args()
    rows = []
    for run in a.run_dirs:
        rs = store_rows(Path(run))
        if a.attainable:
            import attainable_gain
            ag = {r["store_id"]: r for r in attainable_gain.compute(Path(run))}
            for r in rs:
                g = ag.get(r["store_id"], {})
                r["attainable_gain"], r["attainable_share"] = g.get("gain"), g.get("share")
        rows.extend(rs)
    sys.stdout.reconfigure(encoding="utf-8")
    for r in rows:
        print(f"{r['run']:28s} {r['store_id']:5s} {str(r['profile'] or ''):11s} {str(r['persona'] or ''):16s} act {r['action_frequency']} "
              f"spend {r['mean_investment_spend']} price-chg {r['price_change_frequency']} profit {r['cumulative_profit']:,.0f}")
    if a.csv:
        with open(a.csv, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
    if a.md:
        Path(a.md).write_text(markdown(rows), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
