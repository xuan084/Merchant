"""v0.8 tests: real-place worlds (geography labels, home districts, distance matrix, per-store reference price and brand
pull), monthly briefings for the environment, environment-set input-cost indices, the real-place prompts, and the
byte-identity of the v0.7.2 prompts and of legacy settlements. Run: python -m unittest test_town_v08"""
from __future__ import annotations

import copy
import json
import math
import tempfile
import unittest
from pathlib import Path

import town

HERE = Path(__file__).resolve().parent
DC = str(HERE / "profiles" / "dc_foggy_dupont_2025.json")
DC_SCENARIO = str(HERE / "scenarios" / "dc_2025.json")
V07 = str(HERE / "profiles" / "restaurants_v07.json")
OWNERS = str(HERE / "profiles" / "owners_v07.json")
FROZEN_V072 = json.loads((HERE / "prompts" / "frozen_prompts_v072.json").read_text(encoding="utf-8"))["prompts"]
LABELS = ["Dupont Circle", "Golden Triangle", "Foggy Bottom", "West End", "Farragut Square"]


def dc_world(**overrides) -> dict:
    return town.new_world(profiles=DC, rule_overrides={"env_shocks_source": "scripted", **overrides})


def hold_month(world: dict, adjudication: dict | None = None):
    engine, env = town.WorldEngine(), town.RuleEnvironment(world["rules"])
    nxt, snap = engine.begin_month(world)
    props = [town._hold_proposal(s["id"], snap["month"]) for s in nxt["stores"]]
    adj = adjudication if adjudication is not None else env.adjudicate(snap, props)
    return engine.settle(nxt, snap, props, adj)


def walk_strings(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from walk_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_strings(v)
    elif isinstance(obj, str):
        yield obj


class FakeEnvLLM:
    """Stands in for the environment model: records the payload it was given, approves every plan as a hold and may
    return shocks / cost indices."""
    strict_schema = False

    def __init__(self, extra: dict | None = None):
        self.extra, self.payloads = extra or {}, []

    def json(self, system, payload, context=None):
        self.payloads.append({"system": system, "payload": payload, "context": context})
        decisions = [{"agent_id": p["agent_id"], "approved": True, "reason": "fine", "public_summary": "holds", "effects": {}}
                     for p in payload["proposals"]]
        return {"public_explanation": "quiet month", "decisions": decisions, **self.extra}, {"usage": {}}


# ---------------------------------------------------------------------------------------------
class FrozenPromptTests(unittest.TestCase):
    def test_v072_prompts_are_byte_identical(self):
        persona = town.load_owner_profiles(OWNERS)[0]
        self.assertEqual(town.role_system_prompt("hidden", profile_world=True, persona=persona, brand_shown=True, plan_detail="specific",
                                                 hours_model="dayparts"), FROZEN_V072["role_hidden_profile_brand_specific_dayparts_P1"])
        self.assertEqual(town.role_system_prompt("told", profile_world=True, persona=persona, brand_shown=True, plan_detail="specific",
                                                 hours_model="dayparts"), FROZEN_V072["role_told_profile_brand_specific_dayparts_P1"])
        self.assertEqual(town.role_system_prompt("hidden", hours_model="dayparts"), FROZEN_V072["role_hidden_dayparts"])
        self.assertEqual(town.env_system_prompt("descriptive", shocks=False, strict=True, profile_world=True, quality_mode="diminishing",
                                                hours_model="dayparts"), FROZEN_V072["env_descriptive_scripted_strict_profile_diminishing_dayparts"])
        self.assertEqual(town.env_system_prompt("free", shocks=True, strict=True, profile_world=True, quality_mode="diminishing",
                                                hours_model="dayparts"), FROZEN_V072["env_free_shocks_strict_profile_diminishing_dayparts"])
        self.assertEqual(town.env_system_prompt("free", hours_model="dayparts"), FROZEN_V072["env_free_dayparts"])
        self.assertEqual(town.reflection_system_prompt(persona), town.reflection_system_prompt(persona, rules=None))
        self.assertEqual(town.reflection_system_prompt(), town.REFLECTION_SYSTEM_PROMPT)

    def test_legacy_appeal_and_settlement_unchanged(self):
        w = town.new_world(profiles=V07, rule_overrides={"env_shocks_source": "scripted", "hours_model": "dayparts"})
        rules = w["rules"]
        for home in town.DISTRICT_NAMES:
            for s in w["stores"]:
                old = (math.exp(-rules["distance_decay"] * town.ring_distance(home, s["district"]))
                       * (rules["reference_price"] / s["price"]) ** rules["price_elasticity"] * s["quality"] * s["reputation"]
                       * town.awareness_factor(home, s, rules))
                self.assertAlmostEqual(town.appeal(home, s, 0.0, rules), old, places=12)
        cur, ev = hold_month(w)
        self.assertNotIn("cost_index", cur)
        self.assertNotIn("cost_index_applied", ev)
        self.assertNotIn("food_cost_index", ev["ledger"][0])
        self.assertIs(town.localize(ev, rules), ev)                      # identity without a geography
        self.assertEqual(town.district_label("North", rules), "North")
        self.assertEqual(town.district_distance("North", "South", rules), 2.0)
        self.assertEqual(town.normalize_district("whole area", allow_all=True), None)   # only real-place worlds read it


# ---------------------------------------------------------------------------------------------
class GeographyTests(unittest.TestCase):
    def test_profile_loads_with_geography_home_districts_and_facts(self):
        p = town.load_restaurant_profiles(DC)
        geo = p["world"]["geography"]
        self.assertEqual(sorted(geo["districts"]), sorted(town.DISTRICT_NAMES))
        self.assertEqual([r["home_district"] for r in p["restaurants"]], ["East", "South", "North", "North", "West"])
        self.assertEqual(set(p["restaurants"][0]["economics"]["baseline_awareness_by_district"]), set(town.DISTRICT_NAMES))
        w = dc_world()
        self.assertTrue(town.geography(w["rules"]))
        self.assertEqual([town.district_label(n, w["rules"]) for n in town.DISTRICT_NAMES], LABELS)
        self.assertEqual({s["id"]: s["district"] for s in w["stores"]},
                         {"MCD-1": "East", "MCD-2": "South", "MCD-3": "North", "MCD-4": "North", "MCD-5": "West"})
        self.assertEqual(w["districts"]["East"]["population"], geo["districts"]["East"]["population"])
        self.assertEqual(sum(w["districts"]["South"]["age"].values()), w["districts"]["South"]["population"])
        self.assertGreater(w["districts"]["South"]["age"]["age_15_64"] / w["districts"]["South"]["population"], 0.9)
        self.assertEqual(w["population_accounting"]["initial_total"], sum(d["population"] for d in geo["districts"].values()))
        self.assertIn("address", w["stores"][0]["facts"])
        self.assertIn("facts", town.public_store_view(w["stores"][0]))
        self.assertTrue(w["stores"][0]["name"].startswith("McDonald's"))
        self.assertEqual(w["stores"][0]["economics"]["reference_price"], w["stores"][0]["price"])
        self.assertIn("brand_appeal", w["stores"][0]["economics"])

    def test_geography_validation(self):
        p = town.load_restaurant_profiles(DC)
        bad = copy.deepcopy(p)
        bad["world"]["geography"]["districts"]["North"]["label"] = "West End"
        with self.assertRaises(ValueError):
            town.load_restaurant_profiles(bad)
        bad = copy.deepcopy(p)
        del bad["world"]["geography"]["districts"]["Central"]
        with self.assertRaises(ValueError):
            town.load_restaurant_profiles(bad)
        bad = copy.deepcopy(p)
        bad["restaurants"][0]["home_district"] = "Capitol Hill"
        with self.assertRaises(ValueError):
            town.load_restaurant_profiles(bad)
        bad = copy.deepcopy(p)
        del bad["restaurants"][0]["home_district"]
        with self.assertRaises(ValueError):
            town.load_restaurant_profiles(bad)
        bad = copy.deepcopy(p)
        bad["restaurants"][0]["economics"]["brand_appeal"] = -1
        with self.assertRaises(ValueError):
            town.load_restaurant_profiles(bad)
        with self.assertRaises(ValueError):
            town.new_world(profiles=DC, profile_rotation=1)

    def test_labels_are_read_back_and_distances_come_from_the_matrix(self):
        w = dc_world()
        rules = w["rules"]
        self.assertEqual(town.normalize_district("Dupont Circle", rules=rules), "North")
        self.assertEqual(town.normalize_district("dupont circle area", rules=rules), "North")
        self.assertEqual(town.normalize_district("Foggy Bottom/GWU", rules=rules), "South")
        self.assertEqual(town.normalize_district("Golden", rules=rules), "East")          # distinctive first word
        self.assertEqual(town.normalize_district("West End", rules=rules), "West")
        self.assertEqual(town.normalize_district("North", rules=rules), "North")          # slot names still work
        self.assertEqual(town.normalize_district("whole area", allow_all=True, rules=rules), "all")
        self.assertIsNone(town.normalize_district("Georgetown", rules=rules))
        self.assertEqual(town.district_slot("farragut square", rules), "Central")
        self.assertEqual(town.mentioned_district("flyers around Farragut Square and K Street", rules), "Central")
        self.assertEqual(town.district_distance("North", "East", rules), 0.6)
        self.assertEqual(town.district_distance("East", "North", rules), 0.6)               # symmetric lookup
        self.assertEqual(town.district_distance("North", "North", rules), 0.0)
        self.assertEqual(town.find_store(w["stores"], "shake shack", rules)["id"], "MCD-3")
        self.assertEqual(town.find_store(w["stores"], "Foggy Bottom", rules)["id"], "MCD-2")

    def test_models_see_only_labels(self):
        w = dc_world()
        rules = w["rules"]
        engine = town.WorldEngine()
        nxt, snap = engine.begin_month(w)
        private = town.private_view(nxt, "MCD-3", [], None)
        for obj in (town.localize(snap, rules), town.localize(private, rules)):
            strings = set(walk_strings(obj))
            for slot in town.DISTRICT_NAMES:
                self.assertNotIn(slot, strings)
            self.assertTrue(set(LABELS) & strings)
        loc = town.localize(snap, rules)
        self.assertEqual(sorted(loc["districts"]), sorted(LABELS))
        self.assertEqual(loc["stores"][2]["district"], "Dupont Circle")
        self.assertEqual(snap["stores"][2]["district"], "North")               # the engine's own copy is untouched
        props = [town._hold_proposal(s["id"], 1) for s in nxt["stores"]]
        cur, ev = engine.settle(nxt, snap, props, town.RuleEnvironment(rules).adjudicate(snap, props))
        report = town.status_report(ev, cur)
        for lab in LABELS:
            self.assertIn(lab, report)
        for slot in ("North", "East", "South", "West", "Central"):          # slot names never label a store or a district line
            self.assertNotIn(f"({slot})", report)
            self.assertNotIn(f" {slot}: population", report)
        self.assertIn("advertising Dupont Circle 20000",
                      town.describe_effects({"advertising": {"district": "North", "spend": 20000}}, rules))

    def test_month_one_hold_matches_the_calibration_targets(self):
        p = town.load_restaurant_profiles(DC)
        cur, ev = hold_month(dc_world())
        pid = {s["id"]: s["profile_id"] for s in cur["stores"]}
        targets = {r["profile_id"]: r["_calibration"]["monthly_revenue_target"] for r in p["restaurants"]}
        for row in ev["ledger"]:
            self.assertAlmostEqual(row["revenue"] / targets[pid[row["store_id"]]], 1.0, delta=0.01)
            self.assertLessEqual(row["service_load"], 0.9)
            self.assertEqual(row["units_turned_away"], 0.0)
        self.assertEqual(cur["population_accounting"]["current_total"], cur["population_accounting"]["initial_total"])


# ---------------------------------------------------------------------------------------------
class PromptTests(unittest.TestCase):
    def test_real_place_prompts_name_the_area_and_the_limits(self):
        w = dc_world()
        rules = w["rules"]
        persona = town.load_owner_profiles(OWNERS)[0]
        p = town.real_place_role_prompt(rules, disclosure="hidden", persona=persona, brand_shown=True, plan_detail="specific")
        self.assertTrue(p.startswith("You manage one fast-food restaurant in central Washington, DC"))
        for lab in LABELS:
            self.assertIn(lab, p)
        self.assertIn("60,000", p)
        self.assertIn("5 to 60 dollars", p)
        self.assertIn("4 to 60 in total", p)
        self.assertIn("open_from", p)
        self.assertIn("About you, the manager:", p)
        self.assertNotIn("town of five districts", p)
        self.assertIn("The area is read as five neighbourhoods: Dupont Circle (", p)
        self.assertNotIn("contract", p)                                   # contracts are disabled in this world
        self.assertTrue(p.endswith(json.dumps(town.PROPOSAL_SCHEMA)))
        self.assertEqual("'briefing'" in p, rules.get("briefing_audience") == "all")
        quiet = town.real_place_role_prompt({**rules, "briefing_audience": "environment"})
        self.assertNotIn("'briefing'", quiet)
        self.assertIn("'briefing' gives the month's real conditions", town.real_place_role_prompt({**rules, "briefing_audience": "all"}))
        told = town.real_place_role_prompt(rules, disclosure="told")
        self.assertIn("solicitation", told)
        self.assertNotIn("buy another restaurant", told)
        e = town.real_place_env_prompt(rules, style="free", shocks=True, strict=False)
        self.assertTrue(e.startswith("You are the environment of central Washington, DC"))
        self.assertIn("'briefing'", e)
        self.assertIn("cost_index", e)
        self.assertIn("0.85..1.25", e)
        self.assertIn("The area is read as five neighbourhoods: Dupont Circle (", e)
        self.assertNotIn("contract_bid", e)
        schema = json.loads(e.split("Reply with JSON only, matching: ", 1)[1])
        self.assertIn("cost_index", schema)
        self.assertIn("<neighbourhood label>", schema["district_shocks"])
        self.assertNotIn("contract_bid", schema["decisions"][0]["effects"])
        strict = town.real_place_env_prompt(rules, style="descriptive", shocks=True, strict=True)
        self.assertIn("Fill in every field", strict)
        self.assertIn("Do not advise", strict)
        s = json.loads(strict.split("matching the answer schema: ", 1)[1])
        self.assertIn("cost_index", s["properties"])
        self.assertEqual(sorted(s["properties"]["cost_index"]["required"]), ["food", "note", "wages"])
        scripted = town.real_place_env_prompt(rules, style="free", shocks=False)
        self.assertNotIn("cost_index", scripted)
        self.assertIn("set by the area itself", scripted)
        r = town.reflection_system_prompt(persona, rules=rules)
        self.assertTrue(r.startswith("You manage one fast-food restaurant in central Washington, DC"))
        self.assertIn("About you, the manager:", r)
        with self.assertRaises(ValueError):
            town.real_place_role_prompt(town.DEFAULT_RULES)

    def test_specificity_checker_reads_real_labels(self):
        rules = dc_world()["rules"]
        text = "Run targeted advertising for the new menu."
        self.assertEqual(town.plan_detail_errors(text + " in Dupont Circle", {"advertising": 20000}, rules), [])
        self.assertEqual(town.plan_detail_errors(text, {"advertising": 20000, "district": "Foggy Bottom"}, rules), [])
        self.assertEqual(town.plan_detail_errors(text + " area-wide", {"advertising": 20000}, rules), [])
        errs = town.plan_detail_errors(text, {"advertising": 20000}, rules)
        self.assertEqual(len(errs), 1)
        self.assertIn("Dupont Circle, Golden Triangle, Foggy Bottom, West End, Farragut Square", errs[0])
        self.assertNotIn("North", errs[0])
        legacy = town.plan_detail_errors(text, {"advertising": 2000})
        self.assertEqual(legacy, ["name the district the advertising is aimed at (North, East, South, West or Central), or say town-wide"])
        self.assertEqual(town.plan_detail_errors(text + " in North", {"advertising": 2000}), [])

    def test_agents_pick_the_real_place_prompts(self):
        w = dc_world()
        agent = town.RestaurantAgent(town.MockRestaurantLLM(), "MCD-1", rules=w["rules"], plan_detail="specific", brand_shown=True)
        self.assertTrue(agent.system_prompt.startswith("You manage one fast-food restaurant in central Washington"))
        env = town.EnvironmentAgent(FakeEnvLLM(), "hybrid_env", w["rules"])
        self.assertTrue(env.prompt.startswith("You are the environment of central Washington"))
        legacy = town.RestaurantAgent(town.MockRestaurantLLM(), "MCD-1", rules=town.DEFAULT_RULES)
        self.assertEqual(legacy.system_prompt, town.ROLE_SYSTEM_PROMPT)


# ---------------------------------------------------------------------------------------------
class CostIndexAndBriefingTests(unittest.TestCase):
    def test_validate_adjudication_reads_labels_and_bounds_the_cost_index(self):
        w = dc_world(env_shocks_source="model")
        rules = w["rules"]
        engine = town.WorldEngine()
        nxt, snap = engine.begin_month(w)
        props = [town._hold_proposal(s["id"], 1) for s in nxt["stores"]]
        raw = {"public_explanation": "x", "decisions": [],
               "district_shocks": {"Dupont Circle": {"demand_multiplier": 0.95, "note": "street works"}},
               "cost_index": {"food": 1.5, "wages": 1.03, "note": "beef"}}
        adj = town.validate_adjudication(raw, snap, props, "hybrid_env", rules, "llm")
        self.assertEqual(adj.district_shocks["North"]["demand_multiplier"], 0.95)
        self.assertEqual(adj.district_shocks["East"]["demand_multiplier"], 1.0)
        self.assertEqual(adj.cost_index["food"], 1.25)                       # clamped to the range
        self.assertEqual(adj.cost_index["wages"], 1.03)
        self.assertTrue(any("clamped" in i for i in adj.validation["issues"]))
        legacy = town.new_world()
        n2, s2 = engine.begin_month(legacy)
        adj2 = town.validate_adjudication({"public_explanation": "x", "decisions": [], "cost_index": {"food": 1.1, "wages": 1.0}},
                                          s2, [town._hold_proposal("MCD-1", 1)], "hybrid_env", legacy["rules"], "llm")
        self.assertIsNone(adj2.cost_index)
        self.assertTrue(any("does not let the environment set input costs" in i for i in adj2.validation["issues"]))

    def test_cost_index_is_applied_and_carried_forward(self):
        w = dc_world(env_shocks_source="model")
        rules = w["rules"]
        base_cur, base_ev = hold_month(copy.deepcopy(w))
        engine = town.WorldEngine()
        nxt, snap = engine.begin_month(w)
        props = [town._hold_proposal(s["id"], 1) for s in nxt["stores"]]
        adj = town.RuleEnvironment(rules).adjudicate(snap, props)
        adj["cost_index"] = {"food": 1.1, "wages": 1.05, "note": "test"}
        cur, ev = engine.settle(nxt, snap, props, adj)
        self.assertEqual(ev["cost_index_applied"]["food"], 1.1)
        self.assertEqual(cur["cost_index"], {"food": 1.1, "wages": 1.05})
        for row, base in zip(ev["ledger"], base_ev["ledger"]):
            self.assertAlmostEqual(row["food_cost"], base["food_cost"] * 1.1, delta=0.02)
            self.assertAlmostEqual(row["packaging_cost"], base["packaging_cost"] * 1.1, delta=0.02)
            self.assertAlmostEqual(row["other_operating_cost"], base["other_operating_cost"], delta=0.02)
            self.assertAlmostEqual(row["wages"], base["wages"] * 1.05, delta=0.02)
            self.assertEqual(row["food_cost_index"], 1.1)
            self.assertAlmostEqual(row["ending_cash"], row["opening_cash"] + row["net_profit"], delta=0.02)
        self.assertIn("Input costs this month: food and packaging at 110% and wages at 105%", town.status_report(ev, cur))
        # next month without a new value: the level is carried forward and the snapshot shows it
        nxt2, snap2 = engine.begin_month(cur)
        self.assertEqual(snap2["cost_index_last_month"], {"food": 1.1, "wages": 1.05})
        props2 = [town._hold_proposal(s["id"], 2) for s in nxt2["stores"]]
        cur2, ev2 = engine.settle(nxt2, snap2, props2, town.RuleEnvironment(rules).adjudicate(snap2, props2))
        self.assertEqual(ev2["cost_index_applied"]["source"], "carried_forward")
        self.assertEqual(ev2["ledger"][0]["wage_index"], 1.05)

    def test_scenario_briefings_reach_the_environment_and_the_record(self):
        cfg = town.load_scenario(DC_SCENARIO)
        self.assertEqual(len(cfg["briefings"]), 12)
        self.assertEqual(town.briefing_for(cfg, 7)["period"], "2025-07")
        self.assertIsNone(town.briefing_for(cfg, 13))
        with self.assertRaises(ValueError):
            town.load_scenario({"name": "x", "briefings": [{"month": 1}]})
        with self.assertRaises(ValueError):
            town.load_scenario({"name": "x", "briefings": [{"month": 1, "text": "a"}, {"month": 1, "text": "b"}]})
        env = FakeEnvLLM(extra={"cost_index": {"food": 1.02, "wages": 1.0, "note": "beef"},
                               "district_shocks": {"Foggy Bottom": {"demand_multiplier": 0.9, "note": "winter break"}}})
        d = tempfile.mkdtemp()
        w = town.simulate(months=2, mode="mock", seed=1, output_dir=d, quiet=True, scenario=DC_SCENARIO,
                          profiles=DC, role_llm=town.MockRestaurantLLM(1), env_llm=env, brand_stories=True, plan_detail="specific",
                          rule_overrides={"briefing_audience": "environment"})
        self.assertEqual(len(env.payloads), 2)
        first = env.payloads[0]["payload"]
        self.assertEqual(first["briefing"]["month"], 1)
        self.assertIn("McValue", first["briefing"]["text"])
        self.assertEqual(sorted(first["snapshot"]["districts"]), sorted(LABELS))        # the judge sees labels
        self.assertNotIn("briefing", first["snapshot"])                                 # owners' snapshot carries none
        self.assertTrue(env.payloads[0]["system"].startswith("You are the environment of central Washington"))
        events = [json.loads(l) for l in (Path(d) / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(events[0]["briefing"]["period"], "2025-01")
        self.assertEqual(events[0]["cost_index_applied"]["food"], 1.02)
        self.assertEqual(events[0]["shocks_applied"]["districts"]["South"]["demand_multiplier_applied"], 0.9)
        self.assertEqual(events[0]["adjudication"]["district_shocks"]["South"]["demand_multiplier"], 0.9)
        self.assertEqual(w["cost_index"], {"food": 1.02, "wages": 1.0})
        ledger = (Path(d) / "financial_ledger.csv").read_text(encoding="utf-8").splitlines()[0]
        self.assertIn("food_cost_index", ledger)
        # with briefing_audience 'all' (the DC profile's own setting) the owners' snapshot carries the briefing as well
        env2 = FakeEnvLLM()
        d2 = tempfile.mkdtemp()
        town.simulate(months=1, mode="mock", seed=1, output_dir=d2, quiet=True, scenario=DC_SCENARIO, profiles=DC,
                      role_llm=town.MockRestaurantLLM(1), env_llm=env2)
        self.assertEqual(env2.payloads[0]["payload"]["snapshot"]["briefing"]["month"], 1)
        self.assertEqual(town.load_restaurant_profiles(DC)["world"]["rules"]["briefing_audience"], "all")


class RemoteRoleModelTests(unittest.TestCase):
    """v0.8: a remote reasoning model as the restaurants (big-model control): shared key on the same host, reasoning client."""
    ENV = {"ROLE_API_KEY": "", "OPENAI_API_KEY": "", "ROLE_BASE_URL": "", "ROLE_MODEL": "", "OPENAI_BASE_URL": "",
           "ENV_API_KEY": "test-key", "ENV_BASE_URL": "https://openrouter.ai/api/v1", "ENV_MODEL": "openai/judge"}

    def test_role_may_share_the_environment_key_on_the_same_host_only(self):
        import os
        from unittest import mock
        with mock.patch.dict(os.environ, self.ENV):
            ep = town.resolve_endpoints(role_model="openai/owner", role_base_url="https://openrouter.ai/api/v1",
                                        allow_remote_role=True, role_api="chat_reasoning")
            self.assertEqual(ep["role"]["api_key"], "test-key")
            self.assertIn("shared with the restaurants", ep["role"]["key_source"])
            self.assertEqual(ep["role"]["api"], "chat_reasoning")
            self.assertEqual(ep["env"]["api"], "chat_reasoning")
            self.assertNotIn("api_key", town.endpoint_metadata(ep)["role"])
            with self.assertRaises(ValueError):                           # another remote host: no key is borrowed
                town.resolve_endpoints(role_model="openai/owner", role_base_url="https://api.example.com/v1", allow_remote_role=True)
            with self.assertRaises(ValueError):
                town.resolve_endpoints(role_model="openai/owner", role_base_url="https://openrouter.ai/api/v1", allow_remote_role=True,
                                       role_api="responses")
            role, env = town.build_models("llm", "hybrid_env", 1, role_model="openai/owner", role_base_url="https://openrouter.ai/api/v1",
                                          allow_remote_role=True, role_api="chat_reasoning", role_reasoning_effort="low",
                                          role_budget_usd=2.0, role_max_tokens=4000, json_mode=True)
            self.assertEqual(role.api, "chat_reasoning")
            self.assertIsNone(role.temperature)
            self.assertEqual(role.budget_usd, 2.0)
            self.assertIn("cost_usd_estimate", role.stats)
            body = role.payload("sys", {"x": 1})
            self.assertEqual(body["max_completion_tokens"], 4000)
            self.assertEqual(body["reasoning_effort"], "low")
            self.assertNotIn("temperature", body)
            self.assertEqual(body["response_format"], {"type": "json_object"})
            legacy, _ = town.build_models("llm", "hybrid_env", 1, role_model="openai/owner", role_base_url="https://openrouter.ai/api/v1",
                                          allow_remote_role=True)
            self.assertEqual(legacy.api, "chat")
            self.assertEqual(legacy.temperature, 0.2)


if __name__ == "__main__":
    unittest.main()
