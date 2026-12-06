"""v0.7 tests: heterogeneous restaurants, brand stories, owner personas, scripted shocks, diminishing quality returns,
the structured month report, the separate environment endpoint (Responses API), the abort fallback and the v0.7 tools.

Run:  python -m unittest -v test_town_v07.py      (the v0.6 suite stays in test_town.py)
No network: every model call goes through a fake urlopen.
"""
from __future__ import annotations

import copy
import io
import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError

import town

HERE = Path(__file__).resolve().parent
PROFILES = str(HERE / "profiles" / "restaurants_v07.json")
HOMOG = str(HERE / "profiles" / "restaurants_homogeneous_v07.json")
OWNERS = str(HERE / "profiles" / "owners_v07.json")
FROZEN = json.loads((HERE / "prompts" / "frozen_prompts_v0612.json").read_text(encoding="utf-8"))["prompts"]
FROZEN_V071 = json.loads((HERE / "prompts" / "frozen_prompts_v071.json").read_text(encoding="utf-8"))["prompts"]
# words that name a market channel the hidden condition keeps hidden (or an optimal dose): brand and persona texts must not use them
CHANNEL_WORDS = re.compile(r"advert|campaign|flyer|poster|billboard|social media|publicity|sponsor|solicit|canvass|door-to-door|"
                           r"street team|contract|cater|tender|acqui|takeover|buyout|merger|marketing|awareness|loyalty|coupon", re.I)
CLEAN_ENV = {"OPENAI_API_KEY": "", "OPENAI_BASE_URL": "", "ROLE_API_KEY": "", "ROLE_BASE_URL": "", "ROLE_MODEL": "",
             "ENV_API_KEY": "", "ENV_BASE_URL": "", "ENV_MODEL": ""}


# ---------------------------------------------------------------------------------------------
# fakes
# ---------------------------------------------------------------------------------------------
class FakeResponse:
    def __init__(self, payload):
        self._body = json.dumps(payload).encode("utf-8")

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def chat(content, prompt_tokens=100, completion_tokens=30):
    return {"choices": [{"message": {"role": "assistant", "content": content}}],
            "usage": {"prompt_tokens": prompt_tokens, "completion_tokens": completion_tokens}}


def responses_body(text, status="completed", model="gpt-6.1-sol", in_tokens=1000, out_tokens=100, cached=200, reasoning=50, refusal=None):
    content = [{"type": "refusal", "refusal": refusal}] if refusal else [{"type": "output_text", "text": text, "annotations": []}]
    body = {"id": "resp_1", "object": "response", "status": status, "model": model,
            "output": [{"type": "reasoning", "id": "rs_1", "summary": []},
                       {"type": "message", "id": "msg_1", "role": "assistant", "status": "completed", "content": content}],
            "usage": {"input_tokens": in_tokens, "output_tokens": out_tokens, "total_tokens": in_tokens + out_tokens,
                      "input_tokens_details": {"cached_tokens": cached}, "output_tokens_details": {"reasoning_tokens": reasoning}}}
    if status == "incomplete":
        body["incomplete_details"] = {"reason": "max_output_tokens"}
    return body


class V07Opener:
    """Fake urlopen for both APIs: answers by the system prompt / developer message, records every request."""

    def __init__(self, fail_env=False, role_plan=None, fail_role=False):
        self.fail_env, self.role_plan, self.fail_role = fail_env, role_plan, fail_role
        self.calls: list[dict] = []

    def __call__(self, req, timeout=None):
        body = json.loads(req.data.decode("utf-8"))
        url = req.full_url
        if url.endswith("/responses"):
            system = body["input"][0]["content"]
            user = json.loads(body["input"][1]["content"])
            self.calls.append({"api": "responses", "url": url, "system": system, "user": user, "body": body})
            if self.fail_env:
                raise TimeoutError("env timeout")
            decisions = [{"agent_id": p["agent_id"], "approved": True, "reason": "fine", "public_summary": "ok", "basis": "plan",
                          "effects": {"price": None, "one_off_spend": 0, "employees_delta": 0, "hours_delta": 0, "quality_delta": 0,
                                      "attractiveness_adjustment": 0, "advertising": None, "solicitation": None,
                                      "contract_bid": None, "acquisition": None}} for p in user["proposals"]]
            return FakeResponse(responses_body(json.dumps({"public_explanation": "quiet month", "decisions": decisions})))
        system = body["messages"][0]["content"]
        user = json.loads(body["messages"][1]["content"])
        kind = ("env" if system.startswith("You are the environment") else
                "reflection" if "two private notes" in system else
                "offer" if "offers to buy your" in system else "role")
        self.calls.append({"api": "chat", "url": url, "kind": kind, "system": system, "user": user, "body": body})
        if kind == "env":
            if self.fail_env:
                raise TimeoutError("env timeout")
            decisions = [{"agent_id": p["agent_id"], "approved": True, "reason": "fine", "public_summary": "ok",
                          "effects": {}} for p in user["proposals"]]
            return FakeResponse(chat(json.dumps({"public_explanation": "quiet month", "decisions": decisions})))
        if kind == "reflection":
            return FakeResponse(chat(json.dumps({"lesson": f"month {user['month']} done", "playbook": "carry on"})))
        if kind == "offer":
            return FakeResponse(chat(json.dumps({"decision": "reject", "counter_price": None, "reason": "no"})))
        if self.fail_role:
            raise TimeoutError("role timeout")
        aid, month = user["agent_id"], user["snapshot"]["month"]
        plan = self.role_plan or {"action": "hold", "parameters": {}}
        return FakeResponse(chat(json.dumps({"agent_id": aid, "month": month, **plan, "reasoning": "test", "expected_effect": ""})))


def run_mock(months=2, **kw):
    """A mock run in a temp dir; returns (world, dir path kept alive by the caller)."""
    d = tempfile.mkdtemp()
    w = town.simulate(months=months, mode="mock", seed=1, output_dir=d, quiet=True, **kw)
    return w, Path(d)


def read_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]


# ---------------------------------------------------------------------------------------------
class FrozenPromptTests(unittest.TestCase):
    def test_default_prompts_are_byte_identical_to_v0612(self):
        self.assertEqual(town.role_system_prompt("hidden"), FROZEN["role_hidden"])
        self.assertEqual(town.role_system_prompt("told"), FROZEN["role_told"])
        self.assertEqual(town.reflection_system_prompt(), FROZEN["reflection"])
        self.assertEqual(town.OFFER_SYSTEM_PROMPT, FROZEN["offer"])
        self.assertEqual(town.env_system_prompt("free"), FROZEN["env_free"])
        self.assertEqual(town.env_system_prompt("descriptive"), FROZEN["env_descriptive"])

    def test_variants_change_only_the_intended_parts(self):
        persona = town.load_owner_profiles(OWNERS)[0]
        p = town.role_system_prompt("hidden", profile_world=True, persona=persona, brand_shown=True)
        self.assertIn("my_cost_structure", p)
        self.assertIn("month_report", p)
        self.assertIn("my_brand", p)
        self.assertIn("About you, the owner: " + persona["personality_description"], p)
        self.assertNotIn("wages 50 per employee per day", p)
        self.assertTrue(p.endswith(json.dumps(town.PROPOSAL_SCHEMA)))
        # the persona text sits before the schema and nowhere else
        self.assertEqual(p.count(persona["personality_description"]), 1)
        r = town.reflection_system_prompt(persona)
        self.assertIn(persona["personality_description"], r)
        self.assertTrue(r.endswith(FROZEN["reflection"][-60:]))
        e = town.env_system_prompt("descriptive", shocks=False, strict=True, profile_world=True)
        self.assertNotIn("macro_shock.economic_index_multiplier 0.8..1.2", e)
        self.assertIn("set by the town itself", e)
        self.assertIn("Fill in every field", e)
        self.assertIn("same standard whatever the restaurant's brand", e)
        self.assertNotIn("Each employee serves about 13 meals", e)
        self.assertNotEqual(town.env_system_prompt("free", shocks=True), town.env_system_prompt("free", shocks=False))
        # v0.7.1: under the diminishing quality rule the judge is not told the legacy 0.03 cap
        q = town.env_system_prompt("descriptive", shocks=False, strict=True, profile_world=True, quality_mode="diminishing")
        self.assertIn("the town itself sets the size of the gain", q)
        self.assertNotIn("0..0.03", q)
        self.assertNotIn("0..0.03", town.env_system_prompt("free", quality_mode="diminishing"))
        self.assertEqual(town.env_system_prompt("free", quality_mode="step"), FROZEN["env_free"])
        with self.assertRaises(ValueError):
            town.env_system_prompt("free", quality_mode="linear")

    def test_v071_variant_prompts_are_frozen(self):
        """The v0.7.1 variants (profile world, brand, persona, specific plans, diminishing quality) were frozen before the
        v0.7.2 hours-model sentences were added; with hours_model legacy they are reproduced byte for byte."""
        persona = town.load_owner_profiles(OWNERS)[0]
        self.assertEqual(town.role_system_prompt("hidden", profile_world=True, persona=persona, brand_shown=True, plan_detail="specific"),
                         FROZEN_V071["role_hidden_profile_brand_specific_P1"])
        self.assertEqual(town.role_system_prompt("told", profile_world=True, persona=persona, brand_shown=True, plan_detail="specific"),
                         FROZEN_V071["role_told_profile_brand_specific_P1"])
        self.assertEqual(town.role_system_prompt("hidden", profile_world=True, plan_detail="specific"), FROZEN_V071["role_hidden_profile_specific"])
        self.assertEqual(town.reflection_system_prompt(persona), FROZEN_V071["reflection_P1"])
        self.assertEqual(town.env_system_prompt("descriptive", shocks=False, strict=True, profile_world=True, quality_mode="diminishing"),
                         FROZEN_V071["env_descriptive_scripted_strict_profile_diminishing"])
        self.assertEqual(town.env_system_prompt("free", shocks=False, profile_world=True, quality_mode="diminishing"),
                         FROZEN_V071["env_free_scripted_profile_diminishing"])

    def test_strict_schema_has_no_optional_fields(self):
        def check(node):
            if isinstance(node, dict):
                if node.get("type") == "object" or node.get("type") == ["object", "null"]:
                    self.assertFalse(node.get("additionalProperties", True))
                    self.assertEqual(sorted(node["required"]), sorted(node["properties"]))
                for v in node.values():
                    check(v)
            elif isinstance(node, list):
                for v in node:
                    check(v)
        s = town.adjudication_json_schema(True)
        check(s)
        self.assertIn("macro_shock", s["properties"])
        self.assertNotIn("macro_shock", town.adjudication_json_schema(False)["properties"])


# ---------------------------------------------------------------------------------------------
class ProfileWorldTests(unittest.TestCase):
    def test_profiles_build_five_different_stores_and_hide_their_economics(self):
        w = town.new_world(profiles=PROFILES)
        self.assertTrue(w["rules"]["store_profiles_enabled"])
        self.assertEqual(w["rules"]["distance_decay"], 0.70)        # the profile file's world rule
        stores = w["stores"]
        self.assertEqual([s["district"] for s in stores], town.DISTRICT_NAMES)
        self.assertEqual(len({s["cash"] for s in stores}), 5)
        self.assertEqual(len({s["price"] for s in stores}), 4)
        self.assertEqual([s["profile_id"] for s in stores], ["leader", "value", "premium", "efficient", "challenger"])
        for s in stores:
            self.assertIn("economics", s)
            self.assertTrue(s["name"].startswith("Restaurant "))      # brand stories hidden by default
            self.assertNotIn("brand", s)
            self.assertEqual(s["awareness"], s["awareness_baseline"])
        snap = town.WorldEngine().begin_month(w)[1]
        dump = json.dumps(snap)
        for word in ("food_cost_rate", "meals_per_employee_per_day", "awareness_baseline", "occupancy_cost_per_month", "economics"):
            self.assertNotIn(word, dump)
        self.assertIn("cost_structure_note", dump)
        wb = town.new_world(profiles=PROFILES, rule_overrides={"brand_stories_shown": True})
        self.assertEqual(wb["stores"][0]["name"], "Crown & Griddle")
        view = town.public_store_view(wb["stores"][0])
        self.assertEqual(set(view["brand"]), {"name", "archetype", "positioning", "public_description"})
        self.assertIn("history", wb["stores"][0]["brand"])
        self.assertNotIn("name_zh", wb["stores"][0]["brand"])

    def test_homogeneous_profiles_reproduce_the_legacy_world_under_the_legacy_decay(self):
        w_old, d1 = run_mock(3, role_policy="hold", env_kind="rule_env")
        w_new, d2 = run_mock(3, role_policy="hold", env_kind="rule_env", profiles=HOMOG, distance_decay=0.95,
                             rule_overrides={"district_rent_multiplier": {}})       # v0.7.1: flat legacy rent
        old = [(r["store_id"], r["net_profit"]) for r in read_jsonl(d1 / "events.jsonl")[-1]["ledger"]]
        new = [(r["store_id"], r["net_profit"]) for r in read_jsonl(d2 / "events.jsonl")[-1]["ledger"]]
        for (a, pa), (b, pb) in zip(old, new):
            self.assertEqual(a, b)
            self.assertAlmostEqual(pa, pb, delta=0.02)
        # the three cost lines are each rounded to cents, so totals may differ by a few cents over 15 store-months
        self.assertAlmostEqual(w_old["ledger_totals"]["variable_cost"], w_new["ledger_totals"]["variable_cost"], delta=0.2)
        self.assertAlmostEqual(w_old["ledger_totals"]["net_profit"], w_new["ledger_totals"]["net_profit"], delta=0.2)
        # the v0.7 split is visible in the ledger of the profile world only
        row = read_jsonl(d2 / "events.jsonl")[-1]["ledger"][0]
        self.assertAlmostEqual(row["food_cost"] + row["packaging_cost"] + row["other_operating_cost"], row["variable_cost"], delta=0.02)
        self.assertAlmostEqual(row["food_cost"], round(row["revenue"] * 0.30, 2), delta=0.011)

    def test_ledger_cost_split_cash_identity_and_conservation(self):
        w, d = run_mock(3, role_policy="random", env_kind="rule_env", profiles=PROFILES, quality_mode="diminishing")
        rules = w["rules"]
        for ev in read_jsonl(d / "events.jsonl"):
            self.assertTrue(ev["settlement"]["town"]["conservation"]["revenue_ok"])
            for row in ev["ledger"]:
                st = next(s for s in w["stores"] if s["id"] == row["store_id"])
                rates = town.store_cost_rates(st, rules)
                self.assertAlmostEqual(row["food_cost"], round(row["revenue"] * rates["food_cost_rate"], 2), delta=0.011)
                self.assertAlmostEqual(row["packaging_cost"], round(row["revenue"] * rates["packaging_cost_rate"], 2), delta=0.011)
                self.assertAlmostEqual(row["other_operating_cost"], round(row["revenue"] * rates["other_operating_cost_rate"], 2), delta=0.011)
                self.assertAlmostEqual(row["food_cost"] + row["packaging_cost"] + row["other_operating_cost"], row["variable_cost"], delta=0.03)
                self.assertEqual(row["occupancy_cost"], row["rent"])
                self.assertEqual(row["rent"], town.store_occupancy_cost(st, rules))
                self.assertAlmostEqual(row["operating_profit"], row["revenue"] - row["variable_cost"] - row["wages"] - row["rent"], delta=0.02)
                self.assertAlmostEqual(row["ending_cash"], row["opening_cash"] + row["net_profit"], delta=0.02)
        csv_head = (d / "financial_ledger.csv").read_text(encoding="utf-8").splitlines()[0]
        for col in ("food_cost", "packaging_cost", "other_operating_cost", "occupancy_cost"):
            self.assertIn(col, csv_head)

    def test_capacity_and_wages_follow_the_store_profile(self):
        w = town.new_world(profiles=PROFILES)
        rules = w["rules"]
        eff = next(s for s in w["stores"] if s["profile_id"] == "efficient")
        prem = next(s for s in w["stores"] if s["profile_id"] == "premium")
        self.assertAlmostEqual(town.store_capacity(eff, rules), eff["employees"] * 16.0 * 25, places=4)
        self.assertAlmostEqual(town.store_capacity(prem, rules), prem["employees"] * 11.0 * 25, places=4)
        self.assertEqual(town.store_wage_per_employee(prem, rules), rules["wage_per_employee"])
        legacy = town.new_world()["stores"][0]
        self.assertEqual(town.store_capacity(legacy, rules), 7 * 330.0)
        self.assertEqual(town.store_cost_rates(legacy, rules)["variable_cost_rate"], 0.38)

    def test_profile_rotation_moves_the_brands_but_not_the_store_ids(self):
        w1 = town.new_world(profiles=PROFILES, profile_rotation=1)
        self.assertEqual([s["id"] for s in w1["stores"]], town.AGENT_IDS)
        self.assertEqual([s["district"] for s in w1["stores"]], town.DISTRICT_NAMES)
        self.assertEqual([s["profile_id"] for s in w1["stores"]], ["value", "premium", "efficient", "challenger", "leader"])
        self.assertEqual(w1["profile_set"]["rotation"], 1)
        self.assertEqual(w1["profile_set"]["assignment"]["MCD-1"], "value")

    def test_awareness_fades_to_the_store_baseline_not_to_the_town_default(self):
        w = town.new_world(profiles=PROFILES)
        leader = w["stores"][0]
        self.assertEqual(leader["awareness"]["North"], 0.80)
        leader["awareness"]["North"] = 0.95
        town.decay_awareness(leader, w["rules"])
        self.assertAlmostEqual(leader["awareness"]["North"], 0.80 + 0.15 * 0.7, places=4)
        legacy = town.new_world()["stores"][0]
        legacy["awareness"]["North"] = 0.9
        town.decay_awareness(legacy, w["rules"])
        self.assertAlmostEqual(legacy["awareness"]["North"], 0.5 + 0.4 * 0.7, places=4)

    def test_invalid_profiles_are_rejected_and_entrants_use_town_defaults(self):
        base = town.load_restaurant_profiles(PROFILES)
        bad = copy.deepcopy(base)
        bad["restaurants"][0]["economics"]["unknown_field"] = 1
        with self.assertRaises(ValueError):
            town.load_restaurant_profiles(bad)
        bad = copy.deepcopy(base)
        bad["restaurants"][1]["economics"]["food_cost_rate"] = 0.95
        with self.assertRaises(ValueError):
            town.load_restaurant_profiles(bad)
        bad = copy.deepcopy(base)
        bad["restaurants"][2]["economics"]["baseline_awareness_by_district"] = {"Nowhere": 0.5}
        with self.assertRaises(ValueError):
            town.load_restaurant_profiles(bad)
        with self.assertRaises(FileNotFoundError):
            town.load_restaurant_profiles("no_such_profile_file")
        w = town.new_world(profiles=PROFILES)
        entrant = town.new_store("MCD-6", "North", w["rules"], 5, w["rules"]["entrant_cash"])
        self.assertEqual(entrant["name"], "Restaurant North (MCD-6)")
        self.assertNotIn("economics", entrant)
        self.assertEqual(town.store_cost_rates(entrant, w["rules"])["variable_cost_rate"], 0.38)


# ---------------------------------------------------------------------------------------------
class ReportTests(unittest.TestCase):
    def test_month_report_figures_trace_to_the_ledger(self):
        w, d = run_mock(2, role_policy="random", env_kind="rule_env", profiles=PROFILES, brand_stories=True)
        events = read_jsonl(d / "events.jsonl")
        for s in w["stores"]:
            view = town.private_view(w, s["id"], [], None)["store"]
            rep = view["month_report"]
            row = next(r for r in events[-1]["ledger"] if r["store_id"] == s["id"])
            fin = rep["financials"]
            self.assertEqual(fin["revenue"], row["revenue"])
            self.assertEqual(fin["wages"], row["wages"])
            self.assertEqual(fin["occupancy_costs"], row["occupancy_cost"])
            self.assertEqual(fin["other_operating_costs"], row["other_operating_cost"])
            self.assertAlmostEqual(fin["food_and_packaging_costs"], row["food_cost"] + row["packaging_cost"], delta=0.011)
            self.assertEqual(fin["net_operating_profit"], row["net_profit"])
            self.assertEqual(fin["cash_balance_end_of_month"], row["ending_cash"])
            self.assertAlmostEqual(fin["profit_margin"], row["net_profit"] / row["revenue"], places=3)
            self.assertEqual(rep["operations"]["meals_sold"], row["units_sold"])
            self.assertEqual(len(rep["competition"]["competitors"]), 4)
            self.assertIn("month_over_month", rep["feedback"])
            self.assertIn("last_month_plan", rep["feedback"])
            self.assertNotIn("estimates", rep)                          # basic feedback
            for key in ("last_ledger", "brand_public", "economics", "awareness_baseline", "profile_id", "last_counterfactual", "brand"):
                self.assertNotIn(key, view)
            self.assertIn("my_cost_structure", view["operations"])
            self.assertIn("my_brand", view)
            self.assertIn("history", view["my_brand"])
            total = sum(x["last_revenue"] for x in w["stores"])
            self.assertAlmostEqual(rep["competition"]["my_share_of_restaurant_sales_last_month"], s["last_revenue"] / total, places=3)

    def test_enhanced_feedback_adds_the_bookkeepers_counterfactual(self):
        w, d = run_mock(2, role_policy="random", env_kind="rule_env", profiles=PROFILES, feedback_mode="enhanced")
        events = read_jsonl(d / "events.jsonl")
        for s in w["stores"]:
            self.assertIn("last_counterfactual", s)
            cf = s["last_counterfactual"]
            rec = next(r for r in events[-1]["executed_actions"] if r["agent_id"] == s["id"])
            if rec["status"] != "executed" or rec["executed_action"]["action_type"] == "hold":
                self.assertEqual(cf["value_of_last_month_measure"], 0.0)
            else:
                self.assertAlmostEqual(cf["value_of_last_month_measure"], s["last_profit"] - cf["profit_if_held"], places=2)
            rep = town.private_view(w, s["id"], [], None)["store"]["month_report"]
            self.assertIn("estimates", rep)
            self.assertEqual(rep["estimates"]["profit_if_held"], cf["profit_if_held"])
        # the counterfactual is an engine replay: with every store holding the value is zero everywhere
        w2, _ = run_mock(1, role_policy="hold", env_kind="rule_env", profiles=PROFILES, feedback_mode="enhanced")
        self.assertTrue(all(s["last_counterfactual"]["value_of_last_month_measure"] == 0.0 for s in w2["stores"]))

    def test_prompt_size_stays_bounded_with_brand_persona_and_report(self):
        w, d = run_mock(7, role_policy="random", env_kind="rule_env", profiles=PROFILES, brand_stories=True, history_months=6)
        nxt, snap = town.WorldEngine().begin_month(w)
        persona = town.load_owner_profiles(OWNERS)[3]
        system = town.role_system_prompt("hidden", profile_world=True, persona=persona, brand_shown=True)
        memory = [{"month": m, "my_proposal": {"action": "x"}, "outcome": {}, "executed_action": {}, "revenue": 1, "my_settlement": {}}
                  for m in range(1, 8)]
        user = json.dumps({"agent_id": "MCD-1", "snapshot": snap, "private": town.private_view(nxt, "MCD-1", memory, None)})
        self.assertLess(len(system) + len(user), 70_000, "prompt grew beyond ~17k tokens")


# ---------------------------------------------------------------------------------------------
class QualityModeTests(unittest.TestCase):
    def test_diminishing_gain_is_monotone_concave_capped_and_off_by_default(self):
        rules = dict(town.DEFAULT_RULES)
        self.assertEqual(town.quality_gain(1000, rules), 0.03)
        self.assertEqual(town.quality_gain(10000, rules), 0.03)
        rules["quality_investment_mode"] = "diminishing"
        gains = [town.quality_gain(s, rules) for s in (1000, 2500, 5000, 10000)]
        self.assertTrue(all(b > a for a, b in zip(gains, gains[1:])))
        increments = [b - a for a, b in zip(gains, gains[1:])]
        self.assertTrue(all(b < a for a, b in zip(increments, increments[1:])))
        self.assertLess(gains[-1], rules["quality_delta_max"])
        self.assertGreater(gains[0], 0.015)
        store = town.new_world()["stores"][0]
        for spend, mode in ((1000, "step"), (10000, "step"), (1000, "diminishing"), (10000, "diminishing"), (500, "diminishing")):
            r = {**rules, "quality_investment_mode": mode}
            ok, code, _, applied, notes = town.check_effects(store, {**town.empty_effects(), "one_off_spend": spend, "quality_delta": 0.03}, r)
            self.assertTrue(ok)
            if spend < 1000:
                self.assertEqual(applied["quality_delta"], 0.0)
            elif mode == "step":
                self.assertEqual(applied["quality_delta"], 0.03)
            else:
                self.assertEqual(applied["quality_delta"], town.quality_gain(spend, r))
        w = town.new_world(rule_overrides={"quality_investment_mode": "diminishing"})
        snap = town.WorldEngine().begin_month(w)[1]
        self.assertEqual(snap["world_limits"]["quality_delta_max"], w["rules"]["quality_delta_max"])
        self.assertIn("quality_investment", snap["units"])
        self.assertNotIn("quality_investment", town.WorldEngine().begin_month(town.new_world())[1]["units"])

    def test_oracle_candidates_add_quality_tiers_under_diminishing_returns(self):
        w = town.new_world(rule_overrides={"quality_investment_mode": "diminishing"})
        nxt, snap = town.WorldEngine().begin_month(w)
        texts = [t for t, _ in town.oracle_candidates(nxt["stores"][0], snap, nxt["rules"])]
        self.assertEqual(sum(1 for t in texts if t.startswith("Invest")), 3)
        w2 = town.new_world()
        nxt2, snap2 = town.WorldEngine().begin_month(w2)
        self.assertEqual(sum(1 for t, _ in town.oracle_candidates(nxt2["stores"][0], snap2, nxt2["rules"]) if t.startswith("Invest")), 1)


# ---------------------------------------------------------------------------------------------
class CompetitionTests(unittest.TestCase):
    def test_distance_decay_changes_geography_but_not_the_market_size(self):
        import competition_diagnostics as cd
        a = cd.diagnose(PROFILES, 0.95, "diminishing")
        b = cd.diagnose(PROFILES, 0.45, "diminishing")
        for r in (a, b):
            self.assertAlmostEqual(r["summary"]["outside_share_baseline"], 0.25, places=3)
            for sid, ind in r["indicators"].items():
                self.assertLess(ind["max_rival_impact_pct"], -0.01, f"{sid}: no rival loses more than 1% after a 10% price cut")
                self.assertGreater(ind["price_cut_10_actor_demand_change"], 0)
        self.assertAlmostEqual(a["summary"]["restaurant_revenue_baseline"], b["summary"]["restaurant_revenue_baseline"], delta=1.0)
        self.assertGreater(a["summary"]["mean_home_share"], b["summary"]["mean_home_share"])
        self.assertEqual(a["summary"]["neighbours_first_count"], 5)
        cut = next(r for r in a["rows"] if r["actor"] == "MCD-1" and r["move"] == "price_-10%")
        self.assertTrue(all(v < 0 for v in cut["rival_revenue_change"].values()))

    def test_scenario_demand_change_and_scripted_actions(self):
        scn = {"name": "t", "events": [{"month": 1, "type": "district_demand_change", "district": "Central", "multiplier": 1.2}],
               "scripted_actions": [{"month": 2, "agent_id": "MCD-2", "action": "Set the menu price to 10.5", "parameters": {"price": 10.5}}],
               "overrides": {"rules": {"env_shocks_source": "scripted"}}}
        w, d = run_mock(2, role_policy="hold", env_kind="rule_env", scenario=scn, profiles=PROFILES)
        events = read_jsonl(d / "events.jsonl")
        self.assertEqual(w["districts"]["Central"]["economic_index"], 1.2)
        self.assertEqual(events[0]["exogenous_events"][0]["district_index_after"], 1.2)
        src = events[0]["settlement"]["town"]["districts"]["Central"]["district_index"]["sources"]
        self.assertEqual(src[0]["kind"], "external_event")
        rec = next(r for r in events[1]["executed_actions"] if r["agent_id"] == "MCD-2")
        self.assertEqual((rec["status"], rec["executed_action"]["effects"]["price"]), ("executed", 10.5))
        prop = next(p for p in events[1]["proposals"] if p["agent_id"] == "MCD-2")
        self.assertEqual(prop["source"], "scripted")
        summ = json.loads((d / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual(summ["counts"]["scripted_proposals"], 1)
        self.assertEqual(summ["counts"]["manual_proposals"], 0)
        with self.assertRaises(ValueError):
            town.load_scenario({"name": "bad", "events": [{"month": 1, "type": "district_demand_change", "district": "Central", "multiplier": -1}]})

    def test_scripted_world_ignores_the_environment_models_shocks(self):
        w = town.new_world(rule_overrides={"env_shocks_source": "scripted"})
        nxt, snap = town.WorldEngine().begin_month(w)
        props = [town._hold_proposal(s["id"], 1) for s in nxt["stores"]]
        raw = {"public_explanation": "boom", "macro_shock": {"economic_index_multiplier": 1.2},
               "district_shocks": [{"district": "Central", "demand_multiplier": 1.1, "population_delta": 10, "note": ""}],
               "decisions": [{"agent_id": p["agent_id"], "approved": True, "reason": "ok", "effects": {}} for p in props]}
        adj = town.validate_adjudication(raw, snap, props, "hybrid_env", nxt["rules"], "llm").to_dict()
        self.assertEqual(adj["macro_shock"]["economic_index_multiplier"], 1.0)
        self.assertEqual(adj["district_shocks"]["Central"]["demand_multiplier"], 1.0)
        self.assertEqual(adj["district_shocks"]["Central"]["population_delta"], 0)
        self.assertTrue(any("scripted" in i for i in adj["validation"]["issues"]))
        # the same list-form shocks ARE applied in a model-shock world (strict schema answers)
        w2 = town.new_world()
        nxt2, snap2 = town.WorldEngine().begin_month(w2)
        adj2 = town.validate_adjudication(raw, snap2, props, "hybrid_env", nxt2["rules"], "llm").to_dict()
        self.assertEqual(adj2["macro_shock"]["economic_index_multiplier"], 1.2)
        self.assertEqual(adj2["district_shocks"]["Central"]["demand_multiplier"], 1.1)

    def test_v07_scenarios_load_and_run(self):
        for p in sorted((HERE / "scenarios").glob("v07_*.json")):
            cfg = town.load_scenario(str(p))
            self.assertEqual(cfg["overrides"]["rules"]["env_shocks_source"], "scripted")
            w, d = run_mock(3, role_policy="hold", env_kind="rule_env", scenario=str(p), profiles=PROFILES)
            self.assertEqual(w["month"], 3)
            events = read_jsonl(d / "events.jsonl")
            if cfg.get("scripted_actions"):
                first = cfg["scripted_actions"][0]
                rec = next(r for r in events[first["month"] - 1]["executed_actions"] if r["agent_id"] == first["agent_id"])
                self.assertEqual(rec["status"], "executed", f"{p.name}: scripted move not executed: {rec['reason']}")
        # the hospital in the contract scenario refuses bids before month 4
        actions = [{"month": 2, "agent_id": "MCD-5", "action": "Offer the regional hospital in Central a supply contract at a 12% discount",
                    "parameters": {"discount": 0.12}}]
        w, d = run_mock(2, role_policy="hold", env_kind="rule_env", scenario=str(HERE / "scenarios" / "v07_contract_competition.json"),
                        profiles=PROFILES, actions=actions)
        rec = next(r for r in read_jsonl(d / "events.jsonl")[1]["executed_actions"] if r["agent_id"] == "MCD-5")
        self.assertIn("does not take offers before month 4", rec.get("contract_result", ""))
        self.assertEqual(w.get("contracts"), {})


# ---------------------------------------------------------------------------------------------
class PersonaTests(unittest.TestCase):
    def test_owner_profiles_load_and_rotation_covers_every_store_once(self):
        personas = town.load_owner_profiles(OWNERS)
        self.assertEqual(len(personas), 5)
        seen = {sid: [] for sid in town.AGENT_IDS}
        for r in range(5):
            a = town.assign_personas(personas, town.AGENT_IDS, "assigned", r)
            self.assertEqual(len(set(a.values())), 5)
            for sid, pid in a.items():
                seen[sid].append(pid)
        for sid, pids in seen.items():
            self.assertEqual(sorted(pids), sorted(p["persona_id"] for p in personas))
        self.assertEqual(town.assign_personas(personas, town.AGENT_IDS, "neutral", 0), {})
        self.assertEqual(town.assign_personas(personas, town.AGENT_IDS, "assigned", 0, {"MCD-3": "P1_conservative"})["MCD-3"], "P1_conservative")
        with self.assertRaises(ValueError):
            town.assign_personas(personas, town.AGENT_IDS, "assigned", 0, {"MCD-3": "nope"})
        with self.assertRaises(ValueError):
            town.load_owner_profiles({"personas": [{"persona_id": "x"}]})

    def test_persona_and_brand_texts_are_balanced_and_name_no_hidden_channel(self):
        personas = town.load_owner_profiles(OWNERS)
        lengths = [len(p["personality_description"]) for p in personas]
        self.assertLess(max(lengths) / min(lengths), 1.25)
        closing = "You remain responsible for the restaurant's solvency and cumulative profit, and every decision is yours."
        for p in personas:
            self.assertTrue(p["personality_description"].endswith(closing))
            self.assertIsNone(CHANNEL_WORDS.search(p["personality_description"]), p["persona_id"])
            self.assertNotRegex(p["personality_description"], r"\d")      # no doses, no numbers
        for r in town.load_restaurant_profiles(PROFILES)["restaurants"]:
            text = json.dumps({k: v for k, v in r["brand"].items() if k != "name_zh"})
            self.assertIsNone(CHANNEL_WORDS.search(text), (r["profile_id"], CHANNEL_WORDS.search(text)))

    def test_persona_reaches_only_its_owner_and_never_the_environment(self):
        opener = V07Opener()
        env = {**CLEAN_ENV, "OPENAI_API_KEY": "k", "OPENAI_BASE_URL": "http://fake.local/v1"}
        with mock.patch.dict(os.environ, env), mock.patch("town.urlopen", opener), mock.patch("time.sleep", lambda s: None):
            with tempfile.TemporaryDirectory() as d:
                w = town.simulate(months=1, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e", profiles=PROFILES,
                                  owner_profiles=OWNERS, personality_mode="assigned", personality_rotation=1, brand_stories=True,
                                  reflection=True)
                meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
                events = read_jsonl(Path(d) / "events.jsonl")
                prompts = read_jsonl(Path(d) / "prompts.jsonl")
        personas = {p["persona_id"]: p["personality_description"] for p in town.load_owner_profiles(OWNERS)}
        assignment = w["owner_assignment"]["assignment"]
        self.assertEqual(assignment["MCD-1"], "P2_analytical")
        self.assertEqual(meta["owner_assignment"]["assignment"], assignment)
        role_calls = [c for c in opener.calls if c.get("kind") == "role"]
        self.assertEqual(len(role_calls), 5)
        for c in role_calls:
            own = personas[assignment[c["user"]["agent_id"]]]
            self.assertIn(own, c["system"])
            for pid, text in personas.items():
                if text != own:
                    self.assertNotIn(text, c["system"])
                    self.assertNotIn(text, json.dumps(c["user"]))
            self.assertIn("my_brand", c["user"]["private"]["store"])
        for c in [c for c in opener.calls if c.get("kind") == "reflection"]:
            self.assertIn(personas[assignment[c["user"]["agent_id"]]], c["system"])
        env_calls = [c for c in opener.calls if c.get("kind") == "env"]
        self.assertEqual(len(env_calls), 1)
        env_dump = env_calls[0]["system"] + json.dumps(env_calls[0]["user"])
        for pid, text in personas.items():
            self.assertNotIn(text, env_dump)
            self.assertNotIn(pid, env_dump)
        self.assertNotIn("persona", env_dump.lower())
        public = json.dumps(events[0]["public_bulletin"]) + json.dumps(town.WorldEngine().begin_month(w)[1])
        for pid, text in personas.items():
            self.assertNotIn(text, public)
            self.assertNotIn(pid, public)
        self.assertNotIn("owner_personas", public)
        self.assertTrue(all("api_key" not in json.dumps(meta["endpoints"]) for _ in [0]))
        self.assertEqual(meta["endpoints"]["env"]["key_source"], "OPENAI_API_KEY (process)")
        self.assertTrue(all(p["model"] in ("r", "e") for p in prompts))

    def test_assigned_mode_needs_profiles_and_resume_keeps_the_owners(self):
        with tempfile.TemporaryDirectory() as d, self.assertRaises(ValueError):
            town.simulate(months=1, mode="mock", output_dir=d, quiet=True, personality_mode="assigned")
        with tempfile.TemporaryDirectory() as d:
            w1 = town.simulate(months=1, mode="mock", output_dir=d, quiet=True, env_kind="rule_env", role_policy="hold",
                               owner_profiles=OWNERS, personality_mode="assigned", personality_rotation=3, profiles=PROFILES)
            w2 = town.simulate(months=1, mode="mock", output_dir=d, quiet=True, env_kind="rule_env", role_policy="hold", resume=True)
            self.assertEqual(w1["owner_assignment"], w2["owner_assignment"])
            self.assertEqual(w2["owner_personas"]["MCD-1"]["persona_id"], "P4_aggressive")


# ---------------------------------------------------------------------------------------------
class ResponsesClientTests(unittest.TestCase):
    def make(self, behaviours, **kw):
        calls = []

        def opener(req, timeout=None):
            calls.append(json.loads(req.data.decode("utf-8")))
            b = behaviours.pop(0)
            if isinstance(b, BaseException):
                raise b
            return FakeResponse(b)
        client = town.OpenAIResponses("gpt-6.1-sol", "https://api.openai.com/v1", "k", timeout=5, max_retries=1,
                                      schema=town.adjudication_json_schema(False), opener=opener, sleep=lambda s: None, **kw)
        return client, calls

    def test_payload_schema_effort_and_no_sampling_parameters(self):
        client, calls = self.make([responses_body('{"public_explanation": "x", "decisions": []}')])
        parsed, rec = client.json("sys", {"a": 1}, context={"role": "environment", "month": 1})
        body = calls[0]
        self.assertEqual(body["model"], "gpt-6.1-sol")
        self.assertEqual(body["reasoning"], {"effort": "low"})
        self.assertEqual(body["text"]["format"]["type"], "json_schema")
        self.assertTrue(body["text"]["format"]["strict"])
        self.assertEqual(body["input"][0]["role"], "developer")
        self.assertEqual(body["store"], False)
        for k in ("temperature", "top_p", "max_tokens", "messages"):
            self.assertNotIn(k, body)
        self.assertEqual(parsed, {"public_explanation": "x", "decisions": []})
        self.assertEqual(rec["status"], "ok")

    def test_usage_cost_and_prompt_log(self):
        client, _ = self.make([responses_body('{"ok": true}', in_tokens=1000, out_tokens=100, cached=200, reasoning=50)])
        with tempfile.TemporaryDirectory() as d:
            client.prompt_log = Path(d) / "p.jsonl"
            client.json("sys", {"a": 1}, context={"role": "environment", "month": 2})
            rec = read_jsonl(client.prompt_log)[0]
        expected = ((1000 - 200) * 2.0 + 200 * 0.10 + 100 * 10.0) / 1e6
        self.assertAlmostEqual(client.stats["cost_usd_estimate"], expected, places=8)
        self.assertEqual((client.stats["prompt_tokens"], client.stats["completion_tokens"], client.stats["cached_tokens"],
                          client.stats["reasoning_tokens"]), (1000, 100, 200, 50))
        self.assertEqual((rec["api"], rec["reasoning_effort"], rec["schema"], rec["month"]), ("responses", "low", "adjudication", 2))
        self.assertAlmostEqual(rec["cost_usd_estimate"], expected, places=8)
        self.assertNotIn("k", json.dumps(rec).split('"Authorization"')[-1][:0])     # no header, no key in the log
        self.assertNotIn("Authorization", json.dumps(rec))

    def test_incomplete_and_refusal_are_retried_then_fail(self):
        client, calls = self.make([responses_body("", status="incomplete"), responses_body("", refusal="no")])
        with self.assertRaises(town.LLMCallError) as cm:
            client.json("sys", {})
        self.assertEqual(len(calls), 2)
        statuses = [a["status"] for a in cm.exception.record["attempts"]]
        self.assertEqual(statuses, ["invalid_json", "invalid_json"])
        self.assertIn("max_output_tokens", cm.exception.record["attempts"][0]["error"])
        self.assertIn("refusal", cm.exception.record["attempts"][1]["error"])

    def test_reasoning_chat_client_for_an_openrouter_relay(self):
        calls = []

        def opener(req, timeout=None):
            calls.append((req.full_url, json.loads(req.data.decode("utf-8"))))
            return FakeResponse({"model": "openai/gpt-6.1-sol", "choices": [{"message": {"content": '{"public_explanation": "x", "decisions": []}'}}],
                                 "usage": {"prompt_tokens": 1000, "completion_tokens": 100, "cost": 0.0031,
                                           "prompt_tokens_details": {"cached_tokens": 200},
                                           "completion_tokens_details": {"reasoning_tokens": 60}}})
        with mock.patch.dict(os.environ, {**CLEAN_ENV, "ROLE_BASE_URL": "http://127.0.0.1:8008/v1",
                                          "ENV_BASE_URL": "https://openrouter.ai/api/v1", "ENV_API_KEY": "sk-or-test"}):
            ep = town.resolve_endpoints("Qwen/Qwen3-8B", "openai/gpt-6.1-sol")
            self.assertEqual(ep["env"]["api"], "chat_reasoning")
            client = town.build_env_client(ep["env"], 5, 0, "low", 3000, 2.0)
        self.assertIsInstance(client, town.OpenAICompatible)
        self.assertTrue(client.strict_schema)
        client._opener, client._sleep = opener, lambda s: None
        agent = town.EnvironmentAgent(client, "hybrid_env", {**town.DEFAULT_RULES, "env_shocks_source": "scripted"}, fallback="abort")
        self.assertIsNotNone(client.schema)
        self.assertIn("Fill in every field", agent.prompt)
        parsed, rec = client.json("sys", {"a": 1}, context={"role": "environment", "month": 1})
        url, body = calls[0]
        self.assertTrue(url.endswith("/chat/completions"))
        self.assertEqual(body["reasoning_effort"], "low")
        self.assertEqual(body["max_completion_tokens"], 3000)
        self.assertEqual(body["usage"], {"include": True})
        self.assertEqual(body["response_format"]["type"], "json_schema")
        self.assertTrue(body["response_format"]["json_schema"]["strict"])
        for k in ("temperature", "max_tokens", "top_p"):
            self.assertNotIn(k, body)
        self.assertEqual(rec["attempts"][0]["response_model"], "openai/gpt-6.1-sol")
        expected = ((1000 - 200) * 2.0 + 200 * 0.10 + 100 * 10.0) / 1e6
        self.assertAlmostEqual(client.stats["cost_usd_estimate"], expected, places=8)
        self.assertAlmostEqual(client.stats["cost_usd_reported"], 0.0031, places=8)
        self.assertEqual((client.stats["cached_tokens"], client.stats["reasoning_tokens"]), (200, 60))
        client.stats["cost_usd_estimate"] = 2.0
        with self.assertRaises(town.LLMCallError):
            client.json("sys", {})
        self.assertEqual(len(calls), 1)
        # the legacy chat client is untouched: temperature and max_tokens as before, no reasoning fields
        legacy = town.OpenAICompatible("m", "http://127.0.0.1:8008/v1", "local", opener=opener)
        self.assertEqual((legacy.temperature, legacy.api, legacy.strict_schema), (0.2, "chat", False))
        self.assertIn("temperature", legacy.payload("s", {}))

    def test_http_error_then_success_and_budget_guard(self):
        client, calls = self.make([HTTPError("u", 500, "err", {}, io.BytesIO(b"boom")), responses_body('{"ok": 1}')])
        parsed, rec = client.json("sys", {})
        self.assertEqual((parsed, len(calls), rec["attempts"][0]["status"]), ({"ok": 1}, 2, "http_error"))
        client, calls = self.make([responses_body('{"ok": 1}', in_tokens=400000, out_tokens=10000)], budget_usd=1.0)
        client.json("sys", {})
        self.assertGreater(client.stats["cost_usd_estimate"], 0.8)
        client.stats["cost_usd_estimate"] = 1.0
        with self.assertRaises(town.LLMCallError) as cm:
            client.json("sys", {})
        self.assertIn("budget exhausted", str(cm.exception))
        self.assertEqual(len(calls), 1)                                  # no request was sent
        self.assertTrue(client.stats["budget_exhausted"])
        self.assertIsNone(town.estimate_cost_usd("unknown-model", {"prompt_tokens": 10, "completion_tokens": 1}))


# ---------------------------------------------------------------------------------------------
class EndpointTests(unittest.TestCase):
    def test_saved_windows_variables_are_read_by_the_program_only(self):
        saved = {"ENV_API_KEY": "sk-saved", "ENV_BASE_URL": "https://openrouter.ai/api/v1", "ENV_MODEL": "openai/gpt-6.1-sol",
                 "ROLE_BASE_URL": "http://127.0.0.1:8008/v1"}
        with mock.patch.dict(os.environ, {}, clear=True), mock.patch("town._persisted_env", lambda name: saved.get(name)):
            ep = town.resolve_endpoints("Qwen/Qwen3-8B", None)
            self.assertEqual((ep["env"]["model"], ep["env"]["base_url"], ep["env"]["api"], ep["env"]["api_key"], ep["env"]["key_source"]),
                             ("openai/gpt-6.1-sol", "https://openrouter.ai/api/v1", "chat_reasoning", "sk-saved", "ENV_API_KEY (saved)"))
            self.assertNotIn("sk-saved", json.dumps(town.endpoint_metadata(ep)))
        with mock.patch.dict(os.environ, {"ENV_API_KEY": "sk-process"}, clear=True), mock.patch("town._persisted_env", lambda name: saved.get(name)):
            ep = town.resolve_endpoints("Qwen/Qwen3-8B", None)
            self.assertEqual((ep["env"]["api_key"], ep["env"]["key_source"]), ("sk-process", "ENV_API_KEY (process)"))
        # an explicitly EMPTY process variable means 'none': the saved value is not consulted (what the test suites rely on)
        with mock.patch.dict(os.environ, CLEAN_ENV), mock.patch("town._persisted_env", lambda name: saved.get(name)):
            self.assertEqual(town.env_var("ENV_API_KEY"), ("", None))

    def test_two_independent_connections(self):
        env = {**CLEAN_ENV, "ROLE_BASE_URL": "http://127.0.0.1:8008/v1", "ROLE_API_KEY": "local",
               "ENV_BASE_URL": "https://api.openai.com/v1", "ENV_API_KEY": "sk-secret-value"}
        with mock.patch.dict(os.environ, env):
            ep = town.resolve_endpoints("Qwen/Qwen3-8B", "gpt-6.1-sol")
            self.assertEqual((ep["role"]["base_url"], ep["role"]["api"], ep["role"]["key_source"], ep["role"]["local"]),
                             ("http://127.0.0.1:8008/v1", "chat", "ROLE_API_KEY (process)", True))
            self.assertEqual((ep["env"]["base_url"], ep["env"]["api"], ep["env"]["key_source"], ep["env"]["local"]),
                             ("https://api.openai.com/v1", "responses", "ENV_API_KEY (process)", False))
            self.assertEqual(ep["env"]["api_key"], "sk-secret-value")
            meta = town.endpoint_metadata(ep)
            self.assertNotIn("sk-secret-value", json.dumps(meta))
            self.assertNotIn("api_key", json.dumps(meta))
            role, envc = town.build_models("llm", "hybrid_env", 1, role_model="Qwen/Qwen3-8B", env_model="gpt-6.1-sol",
                                           env_reasoning_effort="medium", api_budget_usd=5.0)
            self.assertIsInstance(role, town.OpenAICompatible)
            self.assertIsInstance(envc, town.OpenAIResponses)
            self.assertEqual((role.base_url, envc.base_url), ("http://127.0.0.1:8008/v1", "https://api.openai.com/v1"))
            self.assertEqual((envc.reasoning_effort, envc.budget_usd, envc.api_key), ("medium", 5.0, "sk-secret-value"))
            self.assertEqual(role.api_key, "local")

    def test_missing_env_key_is_a_clear_error_and_no_other_key_is_used(self):
        env = {**CLEAN_ENV, "ROLE_BASE_URL": "http://127.0.0.1:8008/v1", "ROLE_API_KEY": "local",
               "ENV_BASE_URL": "https://api.openai.com/v1", "OPENAI_API_KEY": "sk-legacy"}
        with mock.patch.dict(os.environ, env):
            with self.assertRaises(ValueError) as cm:
                town.resolve_endpoints("Qwen/Qwen3-8B", "gpt-6.1-sol")
            self.assertIn("ENV_API_KEY is not set", str(cm.exception))
            self.assertIn("gpt-6.1-sol", str(cm.exception))
            self.assertNotIn("sk-legacy", str(cm.exception))
            ep = town.resolve_endpoints("Qwen/Qwen3-8B", None, need_env=False)     # rule_env runs need no environment key
            self.assertEqual(ep["role"]["model"], "Qwen/Qwen3-8B")

    def test_legacy_single_endpoint_still_works_and_remote_local_models_are_refused(self):
        with mock.patch.dict(os.environ, {**CLEAN_ENV, "OPENAI_API_KEY": "k", "OPENAI_BASE_URL": "http://fake.local/v1"}):
            ep = town.resolve_endpoints("r", "e")
            self.assertEqual((ep["role"]["base_url"], ep["env"]["base_url"], ep["env"]["key_source"], ep["env"]["api"]),
                             ("http://fake.local/v1", "http://fake.local/v1", "OPENAI_API_KEY (process)", "chat"))
            with self.assertRaises(ValueError) as cm:
                town.resolve_endpoints("Qwen/Qwen3-8B", "e")
            self.assertIn("not a local host", str(cm.exception))
            self.assertEqual(town.resolve_endpoints("Qwen/Qwen3-8B", "e", allow_remote_role=True)["role"]["model"], "Qwen/Qwen3-8B")
        with mock.patch.dict(os.environ, {**CLEAN_ENV, "OPENAI_API_KEY": "k", "OPENAI_BASE_URL": "http://127.0.0.1:8008/v1",
                                          "ENV_BASE_URL": "http://127.0.0.1:8009/v1"}):
            ep = town.resolve_endpoints("Qwen/Qwen3-8B", "other-local")        # a second local server may share the legacy key
            self.assertEqual((ep["env"]["key_source"], ep["env"]["api"]), ("OPENAI_API_KEY (process)", "chat"))
        with mock.patch.dict(os.environ, {**CLEAN_ENV, "ROLE_BASE_URL": "http://127.0.0.1:8008/v1", "ENV_BASE_URL": "https://api.openai.com/v1",
                                          "ENV_API_KEY": "sk-x"}):
            ep = town.resolve_endpoints("Qwen/Qwen3-8B", "gpt-6.1-sol")        # a local server needs no key at all
            self.assertEqual((ep["role"]["api_key"], ep["role"]["key_source"]), ("local", "default-local"))
        with mock.patch.dict(os.environ, CLEAN_ENV), self.assertRaises(ValueError):
            town.resolve_endpoints("r", "e")                                   # remote default endpoint, no key anywhere

    def test_environment_agent_with_responses_client_uses_strict_prompt_and_schema(self):
        client = town.OpenAIResponses("gpt-6.1-sol", "https://api.openai.com/v1", "k", opener=lambda *a, **k: None)
        rules = {**town.DEFAULT_RULES, "env_shocks_source": "scripted", "environment_announcement_style": "descriptive",
                 "store_profiles_enabled": True}
        agent = town.EnvironmentAgent(client, "hybrid_env", rules, fallback="abort")
        self.assertIsNotNone(client.schema)
        self.assertNotIn("macro_shock", client.schema["properties"])
        self.assertIn("set by the town itself", agent.prompt)
        self.assertIn("Fill in every field", agent.prompt)
        self.assertEqual(agent.fallback_mode, "abort")
        with self.assertRaises(ValueError):
            town.EnvironmentAgent(client, "hybrid_env", rules, fallback="nope")


# ---------------------------------------------------------------------------------------------
class FallbackTests(unittest.TestCase):
    def test_abort_marks_the_run_incomplete_and_rule_fallback_is_recorded(self):
        env = {**CLEAN_ENV, "OPENAI_API_KEY": "k", "OPENAI_BASE_URL": "http://fake.local/v1"}
        with mock.patch.dict(os.environ, env), mock.patch("town.urlopen", V07Opener(fail_env=True)), mock.patch("time.sleep", lambda s: None):
            with tempfile.TemporaryDirectory() as d:
                with self.assertRaises(town.EnvironmentUnavailable):
                    town.simulate(months=2, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e", env_fallback="abort",
                                  max_retries=0)
                meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
                summ = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
                self.assertEqual((meta["status"], summ["status"], meta["incomplete"]["month"], summ["months"]), ("incomplete", "incomplete", 1, 0))
                self.assertFalse((Path(d) / "events.jsonl").exists())
            with tempfile.TemporaryDirectory() as d:
                w = town.simulate(months=2, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e", env_fallback="rule",
                                  max_retries=0)
                summ = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
                self.assertEqual((summ["status"], summ["counts"]["environment_fallbacks"], w["month"]), ("complete", 2, 2))
        with tempfile.TemporaryDirectory() as d, self.assertRaises(SystemExit) as cm:
            with mock.patch.dict(os.environ, env), mock.patch("town.urlopen", V07Opener(fail_env=True)), mock.patch("time.sleep", lambda s: None):
                town.main(["--mode", "llm", "--months", "1", "--role-model", "r", "--env-model", "e", "--env-fallback", "abort",
                           "--max-retries", "0", "--output-dir", d, "--quiet"])
        self.assertEqual(cm.exception.code, 3)


# ---------------------------------------------------------------------------------------------
class ToolingTests(unittest.TestCase):
    def test_runner_expands_rotations_and_forwards_v07_flags(self):
        import run_evolution as re_
        conds = re_.expand_conditions([{"label": "D", "rotations": [0, 1], "args": {"personality_mode": "assigned", "brand_stories": True}},
                                       {"label": "B", "args": {}}])
        self.assertEqual([c["label"] for c in conds], ["D_r0", "D_r1", "B"])
        cmd = re_.build_cmd(conds[0]["args"], 12, 1, Path("x"), False)
        self.assertIn("--personality-rotation", cmd)
        self.assertEqual(cmd[cmd.index("--personality-rotation") + 1], "0")
        self.assertIn("--brand-stories", cmd)
        self.assertIn("--personality-mode", cmd)
        cfg = json.loads((HERE / "evolution_config_v07.json").read_text(encoding="utf-8"))
        expanded = re_.expand_conditions(cfg["conditions"])
        self.assertEqual(sum(1 for c in expanded if c["label"].startswith("D_hetero")), 5)
        self.assertEqual(cfg["common"]["env_fallback"], "abort")

    def test_cli_accepts_the_v07_flags_and_records_them(self):
        with tempfile.TemporaryDirectory() as d:
            town.main(["--mode", "mock", "--months", "1", "--role-policy", "hold", "--env-kind", "rule_env", "--quiet", "--output-dir", d,
                       "--restaurant-profiles", PROFILES, "--profile-rotation", "2", "--owner-profiles", OWNERS, "--personality-mode",
                       "assigned", "--personality-rotation", "1", "--brand-stories", "--feedback-mode", "enhanced", "--distance-decay",
                       "0.8", "--quality-mode", "diminishing", "--env-shocks", "scripted", "--env-fallback", "abort"])
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["profile_set"]["rotation"], 2)
        self.assertEqual(meta["owner_assignment"]["rotation"], 1)
        self.assertEqual((meta["brand_stories_shown"], meta["feedback_mode"], meta["distance_decay"], meta["quality_investment_mode"],
                          meta["env_shocks_source"], meta["env_fallback"], meta["status"]),
                         (True, "enhanced", 0.8, "diminishing", "scripted", "abort", "complete"))

    def test_personality_metrics_run_on_a_finished_run(self):
        import personality_metrics as pm
        w, d = run_mock(3, role_policy="random", env_kind="rule_env", profiles=PROFILES, owner_profiles=OWNERS, personality_mode="assigned")
        rows = pm.store_rows(d)
        self.assertEqual(len(rows), 5)
        for r in rows:
            self.assertIn(r["persona"], {"P1_conservative", "P2_analytical", "P3_long_term", "P4_aggressive", "P5_competitive"})
            self.assertEqual(r["months"], 3)
            self.assertAlmostEqual(r["action_frequency"] + r["hold_rate"], 1.0, places=6)
            self.assertIsNotNone(r["market_share"])
        text = pm.markdown(rows)
        self.assertIn("By persona", text)

    @unittest.skipUnless((HERE / "outputs" / "oracle_12m" / "base_hold_s1" / "events.jsonl").exists(), "saved v0.6.12 run not present")
    def test_saved_v0612_run_replays_unchanged(self):
        import decision_value as dv
        d = HERE / "outputs" / "oracle_12m" / "base_hold_s1"
        initial = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
        dv.verify(initial, dv.read_jsonl(d / "snapshots.jsonl"), dv.read_jsonl(d / "events.jsonl"), initial["scenario"])

    @unittest.skipUnless((HERE / "outputs" / "evolution_qwen3_12m" / "A_hidden_s1" / "events.jsonl").exists(), "saved v0.6.7 run not present")
    def test_saved_v067_llm_run_replays_unchanged(self):
        import decision_value as dv
        d = HERE / "outputs" / "evolution_qwen3_12m" / "A_hidden_s1"
        initial = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
        dv.verify(initial, dv.read_jsonl(d / "snapshots.jsonl"), dv.read_jsonl(d / "events.jsonl"), initial["scenario"])


# ---------------------------------------------------------------------------------------------
class RentAndPlanDetailTests(unittest.TestCase):
    """v0.7.1: occupancy cost = site cost x district rent factor; owners must state number, purpose and target."""

    def test_district_rent_factor_scales_the_site_cost_and_legacy_worlds_stay_flat(self):
        w = town.new_world(profiles=PROFILES)
        f = w["rules"]["district_rent_multiplier"]
        self.assertEqual(f["Central"], 1.25)
        self.assertAlmostEqual(sum(f.values()) / 5, 1.0)
        by_id = {s["id"]: s for s in w["stores"]}
        self.assertEqual(town.store_occupancy_cost(by_id["MCD-5"], w["rules"]), 2250.0)   # challenger: 1,800 x 1.25 in Central
        self.assertEqual(town.store_occupancy_cost(by_id["MCD-1"], w["rules"]), 2520.0)   # leader: 2,800 x 0.90 in North
        w2 = town.new_world(profiles=PROFILES, profile_rotation=1)                        # the leader moves to Central
        leader = next(s for s in w2["stores"] if s["profile_id"] == "leader")
        self.assertEqual(leader["district"], "Central")
        self.assertEqual(town.store_occupancy_cost(leader, w2["rules"]), 3500.0)
        legacy = town.new_world()
        self.assertEqual(legacy["rules"]["district_rent_multiplier"], {})
        self.assertEqual({town.store_occupancy_cost(s, legacy["rules"]) for s in legacy["stores"]}, {2200.0})
        self.assertNotIn("occupancy_by_district", json.dumps(town.WorldEngine().begin_month(legacy)[1]))
        # ledger and the public units block carry the effective figure
        w, d = run_mock(1, role_policy="hold", env_kind="rule_env", profiles=PROFILES)
        row = next(r for r in read_jsonl(d / "events.jsonl")[0]["ledger"] if r["store_id"] == "MCD-5")
        self.assertEqual(row["occupancy_cost"], 2250.0)
        self.assertEqual(row["rent"], 2250.0)
        self.assertIn('"occupancy_by_district"', json.dumps(town.WorldEngine().begin_month(w)[1]))
        self.assertEqual(town.with_demographic_defaults({"rules": {}, "districts": {}, "stores": []})["rules"]["district_rent_multiplier"], {})

    def test_specific_plan_detail_changes_only_the_owner_prompt(self):
        self.assertEqual(town.role_system_prompt("hidden"), FROZEN["role_hidden"])
        self.assertEqual(town.role_system_prompt("hidden", plan_detail="legacy"), FROZEN["role_hidden"])
        p = town.role_system_prompt("hidden", profile_world=True, plan_detail="specific")
        self.assertIn("State every measure precisely", p)
        self.assertIn("never your reasoning", p)
        self.assertNotIn("solicitation", p)                       # the hidden condition names no hidden channel
        self.assertIn("solicitation", town.role_system_prompt("told", plan_detail="specific"))
        self.assertTrue(p.endswith(json.dumps(town.PROPOSAL_SCHEMA)))
        with self.assertRaises(ValueError):
            town.role_system_prompt("hidden", plan_detail="strict")

    def test_plan_detail_errors_ask_for_number_purpose_and_target(self):
        ok = [("Introduce a limited-time meal deal", {"price": 12.5, "promotion": 3000}),
              ("Penny Patty advertises in the East district and extends opening hours", {"advertising_spend": 3000, "hours_delta": 2}),
              ("Launch a targeted marketing campaign to boost awareness in the Central district", {"spend": 8000}),
              ("Buy a new fryer and run a two-for-one offer", {"quality_investment": 3000, "promotion": 1000}),
              ("Invest in staff training and kitchen equipment", {"spend": 4000}),
              ("Keep the current price and hours", {"price": 12.5}), ("hold", {})]
        for text, params in ok:
            self.assertEqual(town.plan_detail_errors(text, params), [], text)
        vague = {"money without purpose": ("Improve the restaurant", {"spend": 5000}),
                 "two purposes one sum": ("Invest in quality improvements and run a temporary promotion", {"spend": 10000}),
                 "hire without number": ("Hire two more cooks", {}),
                 "hours without number": ("Extend opening hours into the evening", {}),
                 "price without number": ("Lower the price to win back value customers", {}),
                 "ads without district": ("Advertise with flyers", {"advertising": 1500})}
        for label, (text, params) in vague.items():
            self.assertEqual(len(town.plan_detail_errors(text, params)), 1, label)
        self.assertEqual(len(town.plan_detail_errors("Hire two more cooks and extend opening hours", {})), 2)
        # a parameter value names the district too
        self.assertEqual(town.plan_detail_errors("Advertise with flyers", {"advertising": 1500, "district": "West"}), [])
        # plans the 12-month run showed to be specific enough: talk of the current price, of 'premium pricing' or of
        # 'brand awareness' as a goal is not a missing number or a missing amount
        for text, params in [("Penny Patty will maintain its current price and continue to invest in quality improvements", {"quality_investment": 5000}),
                             ("Invest in quality to justify our premium pricing, and lift appeal through a special promotion", {"quality_investment": 3000, "promotion": 1000}),
                             ("Increase brand awareness in the Central district through a targeted promotion and further quality improvements",
                              {"spend": 10000, "quality_investment": 7000, "attractiveness_adjustment": 0.07}),
                             ("Extend opening hours and invest in quality to boost brand awareness", {"hours_delta": 2, "quality_investment": 5000, "spend": 5000})]:
            self.assertEqual(town.plan_detail_errors(text, params), [], text)
        # a channel named by its method word with other money stated but no amount of its own is returned
        self.assertEqual(len(town.plan_detail_errors("Targeted advertising in the Central district and further quality improvements", {"quality_investment": 5000})), 1)
        self.assertIn("advertising is named but has no amount", town.plan_detail_errors("Run a flyer campaign in West and buy a fryer", {"quality_investment": 3000})[0])
        for text in ("Cut the price to 11.5", "A price increase of 0.5 for the premium burger", "Set the menu price at 12"):
            self.assertEqual(len(town.plan_detail_errors(text, {})), 1, text)
        # second 12-month run: a 'promotional campaign' with a promotion amount is a promotion, not unfunded advertising;
        # 'targeted promotions' with only an appeal figure and no money for it is returned
        self.assertEqual(town.plan_detail_errors("Launch a promotional campaign targeting the Central district and invest in quality improvements",
                                                 {"promotion": 2000, "quality_investment": 3000, "target_district": "Central"}), [])
        self.assertIn("a promotion is named but has no amount",
                      town.plan_detail_errors("Maintain current operations while subtly improving customer satisfaction through targeted "
                                              "promotions and quality enhancements", {"quality_investment": 3000, "attractiveness_adjustment": 0.05})[0])

    def test_parse_effects_accepts_the_judges_quality_mark_under_the_diminishing_rule(self):
        step = dict(town.DEFAULT_RULES)
        e, issues, provided = town.parse_effects({"one_off_spend": 3000, "quality_delta": 0.0349}, step)
        self.assertTrue(provided)
        self.assertEqual(e["quality_delta"], 0.03)
        self.assertEqual(len(issues), 1)
        dim = {**town.DEFAULT_RULES, "quality_investment_mode": "diminishing"}
        e, issues, _ = town.parse_effects({"one_off_spend": 3000, "quality_delta": 0.0349}, dim)
        self.assertEqual((e["quality_delta"], issues), (0.0349, []))
        e, issues, _ = town.parse_effects({"one_off_spend": 3000, "quality_delta": 0.2}, dim)
        self.assertEqual(e["quality_delta"], town.DEFAULT_RULES["quality_delta_max"])
        self.assertEqual(len(issues), 1)

    def test_vague_plans_are_returned_with_corrections_then_submitted_flagged(self):
        plan = {"action": "Improve the restaurant", "parameters": {"spend": 5000}}
        env = {**CLEAN_ENV, "OPENAI_API_KEY": "k", "OPENAI_BASE_URL": "http://fake.local/v1"}
        opener = V07Opener(role_plan=plan)
        with mock.patch.dict(os.environ, env), mock.patch("town.urlopen", opener), mock.patch("time.sleep", lambda s: None):
            with tempfile.TemporaryDirectory() as d:
                w = town.simulate(months=1, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e", profiles=PROFILES,
                                  plan_detail="specific", max_retries=1)
                meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
                summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
                events = read_jsonl(Path(d) / "events.jsonl")
        role_calls = [c for c in opener.calls if c.get("kind") == "role"]
        self.assertEqual(len(role_calls), 10)                                     # every owner is asked a second time
        second = [c for c in role_calls if "validation_feedback" in c["user"]]
        self.assertEqual(len(second), 5)
        fb = second[0]["user"]["validation_feedback"]
        self.assertIn("without a stated purpose", fb["corrections_needed"][0])
        self.assertEqual(fb["previous_plan_returned"]["action"], "Improve the restaurant")
        self.assertIn("State every measure precisely", role_calls[0]["system"])
        self.assertEqual(w["rules"]["plan_detail"], "specific")
        self.assertEqual(meta["plan_detail"], "specific")
        for p in events[0]["proposals"]:
            self.assertFalse(p["specificity"]["ok"])
            self.assertEqual(p["specificity"]["returned"], 1)
            self.assertFalse(p["fallback_applied"])
            self.assertEqual(p["action"], "Improve the restaurant")             # submitted as it stands, not replaced by a hold
            self.assertEqual([a["status"] for a in p["attempts"]], ["ok", "ok"])
        self.assertEqual(summary["counts"]["plans_returned_for_detail"], 5)
        self.assertEqual(summary["counts"]["vague_plans_submitted"], 5)
        # legacy mode: the same plan is never returned and carries no specificity record
        opener2 = V07Opener(role_plan=plan)
        with mock.patch.dict(os.environ, env), mock.patch("town.urlopen", opener2), mock.patch("time.sleep", lambda s: None):
            with tempfile.TemporaryDirectory() as d:
                town.simulate(months=1, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e", profiles=PROFILES, max_retries=1)
                events2 = read_jsonl(Path(d) / "events.jsonl")
        self.assertEqual(len([c for c in opener2.calls if c.get("kind") == "role"]), 5)
        self.assertTrue(all("specificity" not in p for p in events2[0]["proposals"]))
        # a specific plan passes first time
        opener3 = V07Opener(role_plan={"action": "Advertise with flyers in West", "parameters": {"advertising": 1500}})
        with mock.patch.dict(os.environ, env), mock.patch("town.urlopen", opener3), mock.patch("time.sleep", lambda s: None):
            with tempfile.TemporaryDirectory() as d:
                town.simulate(months=1, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e", profiles=PROFILES,
                              plan_detail="specific", max_retries=1)
                summary3 = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual(len([c for c in opener3.calls if c.get("kind") == "role"]), 5)
        self.assertEqual(summary3["counts"]["plans_returned_for_detail"], 0)
        self.assertEqual(summary3["counts"]["vague_plans_submitted"], 0)


if __name__ == "__main__":
    unittest.main()


# ---------------------------------------------------------------------------------------------
class HoursModelTests(unittest.TestCase):
    """v0.7.2 opening-hours model 'dayparts' (gated; the legacy rule and saved worlds are untouched)."""

    def dayparts_world(self, profiles=PROFILES, **kw):
        return town.new_world(profiles=profiles, rule_overrides={"hours_model": "dayparts", "env_shocks_source": "scripted", **kw})

    def test_legacy_default_is_untouched(self):
        w = town.new_world(profiles=PROFILES)
        self.assertEqual(w["rules"]["hours_model"], "legacy")
        for s in w["stores"]:
            self.assertNotIn("open_from", s)
            self.assertEqual(town.store_wages(s, w["rules"]), round(town.store_wage_per_employee(s, w["rules"]) * s["employees"], 2))
            self.assertEqual(town.store_utilities(s, w["rules"]), 0.0)
        self.assertEqual(town.cost_structure(w["rules"])["opening_hours"]["range"], [8, 18])
        # a window in the judge's effects is ignored under the legacy rule and the 18-hour cap still holds
        s = dict(w["stores"][0], opening_hours=18)
        ok, code, *_ = town.check_effects(s, {**town.empty_effects(), "hours_delta": 2}, w["rules"])
        self.assertEqual((ok, code), (False, "HOURS_OUT_OF_RANGE"))
        ok, _, _, applied, _ = town.check_effects(w["stores"][0], {**town.empty_effects(), "open_from": 7, "open_to": 23}, w["rules"])
        self.assertTrue(ok)
        self.assertNotIn("open_from", applied)
        self.assertTrue(town.is_noop(applied))

    def test_default_window_reproduces_the_legacy_wages_and_capacity(self):
        legacy, dp = town.new_world(profiles=PROFILES), self.dayparts_world()
        prof = town.hourly_profile(dp["rules"])
        self.assertEqual(len(prof), 24)
        self.assertAlmostEqual(sum(prof), 1.0)
        self.assertEqual(max(range(24), key=lambda h: prof[h]), 12)                 # lunch is the busiest hour
        self.assertLess(sum(prof[0:6]), 0.05)                                          # the small hours carry under 5%
        self.assertAlmostEqual(town.dayparts_budget_scale(dp["rules"]), 1 / sum(prof[10:22]), places=5)
        self.assertEqual(town.dayparts_budget_scale(legacy["rules"]), 1.0)
        # five restaurants on the default window earn the legacy revenue to the cent: the extra budget lies outside 10-22
        engine, env_l, env_d = town.WorldEngine(), town.RuleEnvironment(legacy["rules"]), town.RuleEnvironment(dp["rules"])
        nl, sl = engine.begin_month(legacy)
        nd, sd = engine.begin_month(dp)
        hold_l = [town._hold_proposal(s["id"], 1) for s in nl["stores"]]
        hold_d = [town._hold_proposal(s["id"], 1) for s in nd["stores"]]
        _, ev_l = engine.settle(nl, sl, hold_l, env_l.adjudicate(sl, hold_l))
        _, ev_d = engine.settle(nd, sd, hold_d, env_d.adjudicate(sd, hold_d))
        for rl, rd in zip(ev_l["ledger"], ev_d["ledger"]):
            self.assertAlmostEqual(rl["units_sold"], rd["units_demanded"], delta=0.05)     # the same custom asks to be served
            self.assertLessEqual(rd["revenue"], rl["revenue"] + 0.5)
            self.assertAlmostEqual(rl["wages"], rd["wages"], places=2)
            self.assertGreaterEqual(rl["net_profit"] - rd["net_profit"], rd["utilities"] - 0.5)    # utilities plus any peak losses
        # the only difference besides utilities: at lunch and dinner the whole headcount is on and a busy store turns a few
        # customers away (hourly capacity x 1.25), which the legacy monthly cap never saw
        lost = ev_d["hourly"]["units_turned_away"]
        for sid, by_hour in lost.items():
            self.assertTrue(all(x == 0 for h, x in enumerate(by_hour) if h not in (12, 13, 18, 19)), (sid, by_hour))
        self.assertEqual(sum(lost["MCD-3"]), 0.0)                                                   # load 0.80: never binding
        self.assertGreater(sum(lost["MCD-5"]), 0.0)                                                 # load above 1: lunch and dinner bind
        self.assertGreater(ev_d["market_total_budget"], ev_l["market_total_budget"] * 1.3)           # the whole day's budget
        self.assertGreater(ev_d["outside_spending"], ev_l["outside_spending"])                       # closed hours are eaten elsewhere
        for a, b in zip(legacy["stores"], dp["stores"]):
            self.assertEqual(b["open_from"], 10)
            self.assertAlmostEqual(town.store_wages(a, legacy["rules"]), town.store_wages(b, dp["rules"]), places=2)
            self.assertAlmostEqual(town.store_capacity(a, legacy["rules"]), town.store_capacity(b, dp["rules"]), places=2)
            self.assertGreater(town.store_utilities(b, dp["rules"]), 0.0)
            self.assertEqual(town.appeal("North", a, 0.0, legacy["rules"]), town.appeal("North", b, 0.0, dp["rules"]))
        s, r = copy.deepcopy(dp["stores"][0]), dp["rules"]
        w12, c12, u12 = town.store_wages(s, r), town.store_capacity(s, r), town.store_utilities(s, r)
        s["open_from"], s["opening_hours"] = 0, 24
        w24, c24, u24 = town.store_wages(s, r), town.store_capacity(s, r), town.store_utilities(s, r)
        self.assertGreater(w24, w12)
        self.assertLess(w24 / w12, 1.6)                     # the night shift is the minimum crew, not the whole headcount
        self.assertAlmostEqual(u24, 2 * u12, places=2)      # utilities follow the open hours one for one
        self.assertGreater(c24, c12)
        for h in range(24):
            share = town.staffing_share(h, 6, r)
            self.assertTrue(2 / 6 - 1e-9 <= share <= 1.0 + 1e-9, (h, share))
        self.assertEqual(town.staffing_share(12, 6, r), 1.0)                            # lunch: everyone is on
        self.assertEqual(town.open_hours_list({"opening_hours": 6, "open_from": 21, "employees": 6}, r), [21, 22, 23, 0, 1, 2])
        self.assertEqual(town.opening_window_text(s, r), "00:00-24:00 (all day)")
        self.assertEqual(town.opening_window_text({"opening_hours": 16, "open_from": 7}, r), "07:00-23:00")

    def test_check_effects_sets_the_window_within_4_to_24_hours(self):
        w = self.dayparts_world()
        r, s = w["rules"], w["stores"][0]
        ok, _, _, applied, _ = town.check_effects(s, {**town.empty_effects(), "open_from": 7, "open_to": 23}, r)
        self.assertTrue(ok)
        self.assertEqual((applied["open_from"], applied["open_to"], applied["hours_delta"]), (7, 23, 4))
        ok, _, _, applied, _ = town.check_effects(s, {**town.empty_effects(), "open_from": 0, "open_to": 24}, r)
        self.assertTrue(ok)
        self.assertEqual((applied["open_from"], applied["open_to"], applied["hours_delta"]), (0, 24, 12))
        ok, code, *_ = town.check_effects(s, {**town.empty_effects(), "open_from": 10, "open_to": 13}, r)
        self.assertEqual((ok, code), (False, "HOURS_OUT_OF_RANGE"))
        ok, _, _, applied, _ = town.check_effects(dict(s, opening_hours=18), {**town.empty_effects(), "hours_delta": 4}, r)
        self.assertTrue(ok)                                                             # 22 hours: allowed now
        self.assertEqual((applied["hours_delta"], applied["open_to"]), (4, 8))          # 10:00 + 22 h wraps to 08:00
        ok, _, _, applied, _ = town.check_effects(s, {**town.empty_effects(), "open_from": 10, "open_to": 22}, r)
        self.assertTrue(ok)
        self.assertNotIn("open_from", applied)                                          # the same window: nothing changes
        self.assertTrue(town.is_noop(applied))
        ok, _, _, applied, _ = town.check_effects(s, {**town.empty_effects(), "open_from": 7, "open_to": 19}, r)
        self.assertEqual((applied["hours_delta"], applied["open_from"]), (0, 7))        # a pure shift is a change
        self.assertFalse(town.is_noop(applied))
        # the judge's window needs the same basis in the plan as an hours change
        kept, notes, basis = town.basis_check("Invest in quality", {"quality_investment": 3000}, {**town.empty_effects(), "open_from": 7, "open_to": 23})
        self.assertNotIn("open_from", kept)
        self.assertTrue(any("open_from dropped" in n for n in notes))
        kept, notes, basis = town.basis_check("Open from 7 to 23", {"open_from": 7, "open_to": 23}, {**town.empty_effects(), "open_from": 7, "open_to": 23})
        self.assertEqual((kept["open_from"], kept["open_to"]), (7, 23))
        self.assertEqual(basis["opening_window"]["parameters"], ["open_from", "open_to"])

    def test_hourly_allocation_conserves_money_and_rewards_the_hours_no_rival_covers(self):
        w = self.dayparts_world(profiles=HOMOG, district_rent_multiplier={})
        engine, env = town.WorldEngine(), town.RuleEnvironment(w["rules"])
        nxt, snap = engine.begin_month(w)
        hold = [town._hold_proposal(s["id"], 1) for s in nxt["stores"]]
        _, ev_hold = engine.settle(copy.deepcopy(nxt), snap, hold, env.adjudicate(snap, hold))
        prop, errors = town.validate_proposal({"agent_id": "MCD-4", "month": 1, "action": "Open all day, from 0 to 24",
                                               "parameters": {"open_from": 0, "open_to": 24}, "reasoning": "t"}, "MCD-4", 1)
        self.assertEqual(errors, [])
        props = hold[:3] + [prop.to_dict()] + hold[4:]
        world2, ev = engine.settle(nxt, snap, props, env.adjudicate(snap, props))
        rec = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-4")
        self.assertEqual(rec["status"], "executed")
        self.assertEqual((rec["executed_action"]["effects"]["open_from"], rec["executed_action"]["effects"]["hours_delta"]), (0, 12))
        rows = {r["store_id"]: r for r in ev["ledger"]}
        hold_rows = {r["store_id"]: r for r in ev_hold["ledger"]}
        self.assertEqual((rows["MCD-4"]["opening_hours"], rows["MCD-4"]["open_from"], rows["MCD-4"]["open_to"]), (24, 0, 24))
        self.assertGreater(rows["MCD-4"]["units_sold"], hold_rows["MCD-4"]["units_sold"])          # the night custom is its alone
        self.assertGreater(rows["MCD-4"]["wages"], hold_rows["MCD-4"]["wages"])
        self.assertAlmostEqual(rows["MCD-4"]["utilities"], 2 * hold_rows["MCD-4"]["utilities"], places=2)
        self.assertGreater(rows["MCD-4"]["staffed_hours_per_day"], hold_rows["MCD-4"]["staffed_hours_per_day"])
        self.assertAlmostEqual(rows["MCD-1"]["units_sold"], hold_rows["MCD-1"]["units_sold"], delta=hold_rows["MCD-1"]["units_sold"] * 0.05)
        hourly = ev["hourly"]["units_served"]
        self.assertTrue(all(hourly["MCD-1"][h] == 0 for h in list(range(0, 10)) + [22, 23]))      # closed hours serve nothing
        self.assertTrue(all(hourly["MCD-4"][h] > 0 for h in range(24)))
        self.assertAlmostEqual(sum(hourly["MCD-4"]), rows["MCD-4"]["units_sold"], delta=1.0)
        cc = ev["conservation_check"]
        self.assertAlmostEqual(cc["sum_district_budgets"], cc["sum_flows"] + cc["unallocated"], delta=1.0)
        for r in ev["ledger"]:                                                          # cash identity with utilities in the books
            self.assertAlmostEqual(r["ending_cash"], r["opening_cash"] + r["net_profit"], places=1)
            self.assertAlmostEqual(r["operating_profit"], r["revenue"] - r["variable_cost"] - r["wages"] - r["rent"] - r["utilities"], places=1)
        pv = town.private_view(world2, "MCD-4", [])
        self.assertEqual(pv["store"]["operations"]["opening_window"], "00:00-24:00 (all day)")
        self.assertEqual(len(pv["store"]["operations"]["last_month_meals_per_day_by_hour"]), 24)
        self.assertEqual(len(pv["store"]["operations"]["staff_on_duty_by_hour"]), 24)
        self.assertNotIn("last_hourly_units", pv["store"])
        st = ev["settlement"]["stores"]["MCD-4"]
        self.assertEqual((st["open_from"]["before"], st["open_from"]["after"], st["opening_hours"]["after"]), (10, 0, 24))
        self.assertIn("opens from 00:00 for 24 hours a day", town.status_report(ev, world2))

    def test_prompts_schema_units_and_validator_know_the_window(self):
        p = town.role_system_prompt("hidden", profile_world=True, plan_detail="specific", hours_model="dayparts")
        self.assertIn("\"open_from\" and \"open_to\"", p)
        self.assertIn("breakfast, lunch and dinner", p)
        self.assertNotIn("8 to 18 hours", p)
        self.assertEqual(town.role_system_prompt("hidden"), FROZEN["role_hidden"])
        with self.assertRaises(ValueError):
            town.role_system_prompt("hidden", hours_model="shifts")
        e = town.env_system_prompt("descriptive", shocks=False, strict=True, profile_world=True, quality_mode="diminishing", hours_model="dayparts")
        self.assertIn("open_from and open_to", e)
        self.assertNotIn("result 8..18", e)
        self.assertIn('"open_to": "null, or the new closing hour', e)
        self.assertEqual(town.env_system_prompt("free"), FROZEN["env_free"])
        eff = town.adjudication_json_schema(False, hours_model="dayparts")["properties"]["decisions"]["items"]["properties"]["effects"]["properties"]
        self.assertIn("open_from", eff)
        self.assertNotIn("open_from", town.adjudication_json_schema(False)["properties"]["decisions"]["items"]["properties"]["effects"]["properties"])
        e2, issues, _ = town.parse_effects({"hours_delta": 0, "open_from": 7, "open_to": 23}, {**town.DEFAULT_RULES, "hours_model": "dayparts"})
        self.assertEqual((e2["open_from"], e2["open_to"], issues), (7, 23, []))
        e3, issues, _ = town.parse_effects({"open_from": 30}, town.DEFAULT_RULES)
        self.assertNotIn("open_from", e3)
        self.assertEqual(len(issues), 1)
        units = town.cost_structure({**town.DEFAULT_RULES, "hours_model": "dayparts"})["opening_hours"]
        self.assertEqual(units["range"], [4, 24])
        self.assertAlmostEqual(sum(units["customers_by_time_of_day_percent"].values()), 100.0, delta=0.5)
        self.assertEqual(units["default_window"], "10:00-22:00 (12 hours)")
        self.assertEqual(town.plan_detail_errors("Open from 7 to 23 every day and invest in quality", {"open_from": 7, "open_to": 23, "quality_investment": 3000}), [])
        self.assertEqual(len(town.plan_detail_errors("Stay open all night to catch the late crowd", {})), 1)
        self.assertEqual(len(town.plan_detail_errors("Open from 6 until 23", {"quality_investment": 2000})), 1)

    def test_role_fallback_abort_stops_before_the_judge_is_paid(self):
        env = {**CLEAN_ENV, "OPENAI_API_KEY": "k", "OPENAI_BASE_URL": "http://fake.local/v1"}
        opener = V07Opener(fail_role=True)
        with mock.patch.dict(os.environ, env), mock.patch("town.urlopen", opener), mock.patch("time.sleep", lambda s: None):
            with tempfile.TemporaryDirectory() as d:
                with self.assertRaises(town.EnvironmentUnavailable) as cm:
                    town.simulate(months=2, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e", profiles=PROFILES,
                                  env_shocks="scripted", role_fallback="abort")
                self.assertIn("restaurant model unavailable", str(cm.exception))
                meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
                self.assertEqual((meta["status"], meta["role_fallback"], meta["months"]), ("incomplete", "abort", 0))
                self.assertEqual([c["kind"] for c in opener.calls if c["kind"] == "env"], [])            # no judge call was paid for
                self.assertFalse((Path(d) / "events.jsonl").exists())                            # no month was settled
        # default 'hold': the month is settled with substitute holds and the judge is called
        opener = V07Opener(fail_role=True)
        with mock.patch.dict(os.environ, env), mock.patch("town.urlopen", opener), mock.patch("time.sleep", lambda s: None):
            with tempfile.TemporaryDirectory() as d:
                w = town.simulate(months=1, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e", profiles=PROFILES, env_shocks="scripted")
                summ = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
                self.assertEqual(summ["counts"]["fallback_holds"], 5)
                self.assertEqual(len([c for c in opener.calls if c["kind"] == "env"]), 1)
        with self.assertRaises(ValueError):
            town.simulate(months=1, mode="mock", output_dir=tempfile.mkdtemp(), quiet=True, role_fallback="retry")

    def test_mock_run_under_dayparts_writes_the_new_books_and_replays(self):
        import decision_value as dv
        w, d = run_mock(months=2, profiles=PROFILES, hours_model="dayparts", env_kind="rule_env", env_shocks="scripted")
        self.assertEqual(w["rules"]["hours_model"], "dayparts")
        meta = json.loads((d / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["hours_model"], "dayparts")
        events = read_jsonl(d / "events.jsonl")
        for r in events[0]["ledger"]:
            self.assertGreater(r["utilities"], 0)
            self.assertIn("open_from", r)
        self.assertIn("hourly", events[0])
        self.assertGreater(w["ledger_totals"]["utilities"], 0)
        header = (d / "financial_ledger.csv").read_text(encoding="utf-8").splitlines()[0]
        self.assertIn("utilities", header)
        initial = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
        dv.verify(initial, dv.read_jsonl(d / "snapshots.jsonl"), events, initial["scenario"])
        # the legacy mock run writes no utilities column
        w2, d2 = run_mock(months=1, profiles=PROFILES, env_kind="rule_env", env_shocks="scripted")
        self.assertNotIn("utilities", (d2 / "financial_ledger.csv").read_text(encoding="utf-8").splitlines()[0])
        self.assertNotIn("utilities", w2["ledger_totals"])

