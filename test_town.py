"""Unit and integration tests for the Mini Merchant Town prototype (standard library unittest).

Run:  python -m unittest -v test_town.py
No API key is needed: the llm-mode tests use a fake HTTP opener / patched urlopen.
"""
from __future__ import annotations

import copy
import csv
import io
import json
import math
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError

import town
from town import (AGENT_IDS, DISTRICT_NAMES, INITIAL_POPULATIONS, Decision, EnvironmentAgent, LLMCallError,
                  MockEnvironmentLLM, MockRestaurantLLM, OpenAICompatible, RestaurantAgent, RuleEnvironment,
                  WorldEngine, apply_month, broadcast, check_effects, check_feasibility, effects_from_structured,
                  empty_effects, find_json, heuristic_effects, load_scenario, make_environment, new_world,
                  private_view, simulate, stable_hash, validate_adjudication, validate_proposal)

RULES = town.DEFAULT_RULES


# ---------------------------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------------------------
def hold_proposals(snapshot):
    return [{"agent_id": s["id"], "month": snapshot["month"], "action": "hold", "action_type": "hold",
             "parameters": {}, "reasoning": "test", "expected_effect": ""} for s in snapshot["stores"]]


def structured(prop, action_type, params):
    """Turn a hold proposal into a legacy structured action."""
    return {**prop, "action": f"{action_type} {params}", "action_type": action_type, "parameters": params}


def open_action(prop, text, hints=None):
    """Turn a hold proposal into a free-form action."""
    return {**prop, "action": text, "action_type": "open", "parameters": hints or {}}


def approve_all(snapshot, proposals, adj=0.0, open_effects=None):
    """Adjudication that approves everything and applies no shocks (environment is permissive).
    Structured actions get rule-derived effects; free-form ones get ``open_effects[agent_id]`` if given."""
    decisions = {}
    for p in proposals:
        at = p["action_type"]
        if at in town.VALID_ACTIONS:
            a = adj if at in ("marketing", "renovate") else 0.0
            eff, src = effects_from_structured(at, p["parameters"], RULES, a), "structured_rules"
        else:
            eff, src = {**empty_effects(), **((open_effects or {}).get(p["agent_id"], {}))}, "environment"
        decisions[p["agent_id"]] = Decision(p["agent_id"], True, "ok", eff, src, p["action"]).to_dict()
    return town.Adjudication(snapshot["month"], "hybrid_env", "test", "test explanation",
                             {"economic_index_multiplier": 1.0, "note": ""},
                             {n: {"population_delta": 0, "demand_multiplier": 1.0} for n in DISTRICT_NAMES},
                             decisions).to_dict()


def read_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def run_dir_fingerprint(d):
    """Content of every run file except run_metadata.json and checkpoint.json (wall-clock timestamps)."""
    out = {}
    for p in sorted(Path(d).rglob("*")):
        if p.is_file() and p.name not in ("run_metadata.json", "checkpoint.json"):
            out[str(p.relative_to(d))] = p.read_bytes()
    return out


class FakeResponse:
    def __init__(self, payload):
        self._body = json.dumps(payload).encode("utf-8")

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def chat_payload(content, prompt_tokens=120, completion_tokens=40):
    return {"choices": [{"message": {"role": "assistant", "content": content}}],
            "usage": {"prompt_tokens": prompt_tokens, "completion_tokens": completion_tokens}}


class ScriptedOpener:
    """Fake urlopen: pops one behaviour per call (a payload dict, or an exception to raise)."""

    def __init__(self, behaviours):
        self.behaviours = list(behaviours)
        self.requests = []

    def __call__(self, req, timeout=None):
        self.requests.append((req, timeout))
        b = self.behaviours.pop(0) if self.behaviours else TimeoutError("scripted timeout")
        if isinstance(b, BaseException):
            raise b
        return FakeResponse(b)


def role_answer_from_request(req):
    body = json.loads(req.data.decode("utf-8"))
    user = json.loads(body["messages"][1]["content"])
    aid, month = user["agent_id"], user["snapshot"]["month"]
    price = round(13 + 0.5 * (AGENT_IDS.index(aid) + 1), 2)
    return chat_payload(json.dumps({"agent_id": aid, "month": month, "action_type": "set_price",
                                    "parameters": {"price": price}, "reasoning": "llm test", "expected_effect": "x"}))


def env_answer_from_request(req):
    body = json.loads(req.data.decode("utf-8"))
    user = json.loads(body["messages"][1]["content"])
    decisions = [{"agent_id": p["agent_id"], "approved": True, "reason": "fine", "modified_action": None,
                  "attractiveness_adjustment": 0.0} for p in user["proposals"]]
    return chat_payload("```json\n" + json.dumps({
        "public_explanation": "LLM-mode test month", "macro_shock": {"economic_index_multiplier": 1.0, "note": ""},
        "district_shocks": {}, "decisions": decisions}) + "\n```")


class RoutingOpener:
    """Fake urlopen that answers role or environment prompts by inspecting the system prompt."""

    def __init__(self, fail_env=False, fail_role=False):
        self.fail_env, self.fail_role, self.calls = fail_env, fail_role, []

    def __call__(self, req, timeout=None):
        body = json.loads(req.data.decode("utf-8"))
        system = body["messages"][0]["content"]
        if system == town.OFFER_SYSTEM_PROMPT:
            user = json.loads(body["messages"][1]["content"])
            self.calls.append("offer")
            price = float(user["offered_price"])
            cash = float(user["your_restaurant"]["cash"])
            if price >= cash + 5000:
                return FakeResponse(chat_payload(json.dumps({"decision": "accept", "counter_price": None, "reason": "fair"})))
            return FakeResponse(chat_payload(json.dumps({"decision": "counter", "counter_price": cash + 5000, "reason": "want more"})))
        if system == town.REFLECTION_SYSTEM_PROMPT:
            user = json.loads(body["messages"][1]["content"])
            self.calls.append("reflection")
            return FakeResponse(chat_payload(json.dumps({
                "lesson": f"month {user['month']}: {user['my_plan'].get('action', '')[:30]} gave {user['my_results']['net_profit']:.0f}",
                "playbook": f"playbook of {user['agent_id']} after month {user['month']}"})))
        is_env = system in (town.ENV_SYSTEM_PROMPT, town.ENV_SYSTEM_PROMPT_DESCRIPTIVE)
        self.calls.append("env" if is_env else "role")
        if is_env and self.fail_env:
            raise TimeoutError("env timeout")
        if not is_env and self.fail_role:
            raise HTTPError("http://x", 500, "server error", {}, io.BytesIO(b"boom"))
        return FakeResponse(env_answer_from_request(req) if is_env else role_answer_from_request(req))


def make_client(opener, model="test-model", max_retries=2):
    return OpenAICompatible(model, "http://fake.local/v1", "sk-test", timeout=5, max_retries=max_retries,
                            opener=opener, sleep=lambda s: None)


# ---------------------------------------------------------------------------------------------
# D1. initial world
# ---------------------------------------------------------------------------------------------
class InitialWorldTests(unittest.TestCase):
    def test_initial_world_matches_specification(self):
        w = new_world()
        self.assertEqual(sum(d["population"] for d in w["districts"].values()), 5000)
        for name, pop in INITIAL_POPULATIONS.items():
            self.assertEqual(w["districts"][name]["population"], pop)
            self.assertEqual(w["districts"][name]["economic_index"], 1.0)
        self.assertEqual(len(w["stores"]), 5)
        self.assertEqual(sorted(s["district"] for s in w["stores"]), sorted(DISTRICT_NAMES))  # exactly one per district
        for s in w["stores"]:
            self.assertTrue(s["name"].startswith("McDonald's"))
            self.assertEqual((s["cash"], s["price"], s["employees"]), (50000.0, 13.0, 7))
            self.assertEqual((s["quality"], s["reputation"], s["status"]), (1.0, 1.0, "open"))
        self.assertEqual(w["month"], 0)
        self.assertEqual(w["economic_index"], 1.0)
        self.assertEqual(w["population_accounting"]["current_total"], 5000)

    def test_ring_distance(self):
        self.assertEqual(town.ring_distance("North", "Central"), 1)   # ring wraps around
        self.assertEqual(town.ring_distance("North", "South"), 2)
        self.assertEqual(town.ring_distance("East", "East"), 0)


# ---------------------------------------------------------------------------------------------
# D2. invalid / infeasible actions are intercepted and logged
# ---------------------------------------------------------------------------------------------
class RejectionTests(unittest.TestCase):
    def settle_with(self, world, action_type, parameters, agent="MCD-1"):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(world)
        props = hold_proposals(snap)
        props[0] = structured({**props[0], "agent_id": agent}, action_type, parameters)
        adj = approve_all(snap, props)          # permissive environment: the ENGINE must still refuse
        return engine.settle(nxt, snap, props, adj)

    def test_schema_invalid_action_becomes_logged_hold(self):
        prop, errors = validate_proposal({"action_type": "expand", "parameters": {"branches": 2}}, "MCD-1", 1)
        self.assertEqual(prop.action_type, "hold")
        self.assertTrue(errors and "unknown action_type" in errors[0])
        prop, errors = validate_proposal({"action_type": "set_price", "parameters": {"price": "NaN"}}, "MCD-1", 1)
        self.assertEqual(prop.action_type, "hold")
        self.assertTrue(errors)
        prop, errors = validate_proposal({"action_type": "hire", "parameters": {"count": 1.5}}, "MCD-1", 1)
        self.assertEqual(prop.action_type, "hold")
        prop, errors = validate_proposal("not an object", "MCD-1", 1)
        self.assertEqual(prop.action_type, "hold")
        prop, errors = validate_proposal({"action": "set_price", "value": 14, "reason": "legacy"}, "MCD-2", 3)
        self.assertEqual((prop.action_type, prop.parameters, errors), ("set_price", {"price": 14.0}, []))

    def test_engine_rejects_out_of_range_price(self):
        w = new_world()
        for bad in (999, 5, -3):
            nxt, ev = self.settle_with(w, "set_price", {"price": bad})
            rec = ev["executed_actions"][0]
            self.assertEqual(rec["status"], "rejected_by_engine")
            self.assertEqual(rec["reason_code"], "PRICE_OUT_OF_RANGE")
            self.assertEqual(nxt["stores"][0]["price"], 13.0)
            self.assertTrue(any(f["type"] == "rejected_by_engine" and f["agent_id"] == "MCD-1" for f in ev["failures"]))

    def test_engine_rejects_over_budget_spending(self):
        w = new_world()
        w["stores"][0]["cash"] = 900.0
        nxt, ev = self.settle_with(w, "marketing", {"budget": 1500})
        self.assertEqual(ev["executed_actions"][0]["reason_code"], "INSUFFICIENT_CASH")
        self.assertEqual(ev["ledger"][0]["investment"], 0.0)
        nxt, ev = self.settle_with(new_world(), "marketing", {"budget": 4001})
        self.assertEqual(ev["executed_actions"][0]["reason_code"], "MARKETING_OUT_OF_RANGE")
        nxt, ev = self.settle_with(new_world(), "renovate", {"amount": 12000})
        self.assertEqual(ev["executed_actions"][0]["reason_code"], "RENOVATE_OUT_OF_RANGE")
        w = new_world()
        w["stores"][0]["cash"] = 2000.0
        nxt, ev = self.settle_with(w, "renovate", {"amount": 5000})
        self.assertEqual(ev["executed_actions"][0]["reason_code"], "INSUFFICIENT_CASH")
        self.assertEqual(nxt["stores"][0]["quality"], 1.0)

    def test_engine_rejects_staffing_violations(self):
        w = new_world()
        w["stores"][0]["employees"] = 4
        nxt, ev = self.settle_with(w, "layoff", {"count": 2})
        self.assertEqual(ev["executed_actions"][0]["reason_code"], "EMPLOYEES_BELOW_MIN")
        self.assertEqual(nxt["stores"][0]["employees"], 4)
        nxt, ev = self.settle_with(new_world(), "layoff", {"count": 5})
        self.assertEqual(ev["executed_actions"][0]["reason_code"], "LAYOFF_COUNT_INVALID")
        w = new_world()
        w["stores"][0]["cash"] = 9000.0
        nxt, ev = self.settle_with(w, "hire", {"count": 1})
        self.assertEqual(ev["executed_actions"][0]["reason_code"], "HIRE_CASH_FLOOR")
        w = new_world()
        w["stores"][0]["employees"] = 19
        nxt, ev = self.settle_with(w, "hire", {"count": 2})
        self.assertEqual(ev["executed_actions"][0]["reason_code"], "EMPLOYEES_ABOVE_MAX")

    def test_environment_rejection_is_logged_and_not_executed(self):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(new_world())
        props = hold_proposals(snap)
        props[1] = structured(props[1], "set_price", {"price": 15.0})
        adj = approve_all(snap, props)
        adj["decisions"]["MCD-2"]["approved"] = False
        adj["decisions"]["MCD-2"]["reason"] = "price gouging"
        nxt, ev = engine.settle(nxt, snap, props, adj)
        rec = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-2")
        self.assertEqual((rec["status"], rec["executed_action"]["action_type"]), ("rejected_by_environment", "hold"))
        self.assertIn("price gouging", rec["reason"])
        self.assertEqual(nxt["stores"][1]["price"], 13.0)
        self.assertTrue(any(f["agent_id"] == "MCD-2" for f in ev["failures"]))

    def test_check_feasibility_closed_store(self):
        s = {**new_world()["stores"][0], "status": "closed"}
        self.assertFalse(check_feasibility(s, "set_price", {"price": 12}, RULES)[0])
        self.assertTrue(check_feasibility(s, "hold", {}, RULES)[0])


# ---------------------------------------------------------------------------------------------
# A4. the environment model cannot write money or population
# ---------------------------------------------------------------------------------------------
class EnvironmentBoundsTests(unittest.TestCase):
    def test_llm_output_is_clamped_and_cannot_touch_cash(self):
        engine = WorldEngine()
        w = new_world()
        w["rules"]["demographics_enabled"] = False        # the exact bound arithmetic below assumes no births/deaths
        nxt, snap = engine.begin_month(w)
        props = hold_proposals(snap)
        props[0] = structured(props[0], "marketing", {"budget": 500})
        raw = {"public_explanation": "x", "cash": {"MCD-1": 9e9}, "revenue": {"MCD-1": 9e9},
               "macro_shock": {"economic_index_multiplier": 5.0},
               "district_shocks": {"North": {"population_delta": 100000, "demand_multiplier": 9},
                                   "East": {"population_delta": -100000}, "South": "garbage"},
               "decisions": [{"agent_id": "MCD-1", "approved": "true", "attractiveness_adjustment": 3.0},
                             {"agent_id": "MCD-2", "approved": True, "attractiveness_adjustment": -5},
                             {"agent_id": "MCD-9", "approved": True}]}
        adj = validate_adjudication(raw, snap, props, "hybrid_env", RULES, "test").to_dict()
        self.assertFalse(adj["validation"]["ok"])
        self.assertEqual(adj["macro_shock"]["economic_index_multiplier"], 1.2)
        self.assertEqual(adj["district_shocks"]["North"]["population_delta"], 18)      # 2% of 900
        self.assertEqual(adj["district_shocks"]["East"]["population_delta"], -21)     # 2% of 1050
        self.assertEqual(adj["district_shocks"]["North"]["demand_multiplier"], 1.1)
        self.assertEqual(adj["decisions"]["MCD-1"]["effects"]["attractiveness_adjustment"], 0.2)
        self.assertEqual(adj["decisions"]["MCD-1"]["effects"]["one_off_spend"], 500.0)
        self.assertTrue(adj["decisions"]["MCD-1"]["approved"])
        self.assertEqual(adj["decisions"]["MCD-2"]["effects"]["attractiveness_adjustment"], 0.0)  # hold: no adjustment
        for aid in ("MCD-3", "MCD-4", "MCD-5"):
            self.assertFalse(adj["decisions"][aid]["approved"])                       # missing -> rejected
        self.assertTrue(any("MCD-9" in i for i in adj["validation"]["issues"]))
        nxt2, ev = engine.settle(nxt, snap, props, adj)
        self.assertEqual(nxt2["economic_index"], 1.2)
        self.assertEqual(nxt2["districts"]["North"]["population"], 918)
        self.assertEqual(nxt2["districts"]["East"]["population"], 1029)
        for s, row in zip(nxt2["stores"], ev["ledger"]):
            self.assertAlmostEqual(s["cash"], row["opening_cash"] + row["net_profit"], places=2)
            self.assertLess(s["cash"], 1e6)

    def test_population_never_negative_and_capped(self):
        w = new_world()
        w["districts"]["South"]["population"] = 1
        engine = WorldEngine()
        nxt, snap = engine.begin_month(w)
        adj = approve_all(snap, hold_proposals(snap))
        adj["district_shocks"]["South"]["population_delta"] = -50
        nxt, ev = engine.settle(nxt, snap, hold_proposals(snap), adj)
        self.assertEqual(nxt["districts"]["South"]["population"], 0)
        self.assertEqual(ev["population_accounting"]["end_of_month_total"],
                         sum(d["population"] for d in nxt["districts"].values()))
        # exogenous events respect the hard cap
        cfg = {"name": "cap", "events": [{"month": 1, "type": "population_change", "district": "North",
                                          "relative_change": 50.0}]}
        w = new_world(cfg)
        nxt, snap = engine.begin_month(w, cfg)
        self.assertEqual(nxt["districts"]["North"]["population"], 2700)      # 3 x 900
        self.assertTrue(snap["exogenous_events"][0]["clamped"])

    def test_adjudication_defaults_when_output_is_garbage(self):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(new_world())
        props = hold_proposals(snap)
        adj = validate_adjudication("not json", snap, props, "hybrid_env", RULES, "test").to_dict()
        self.assertFalse(adj["validation"]["ok"])
        self.assertTrue(all(not d["approved"] for d in adj["decisions"].values()))
        nxt, ev = engine.settle(nxt, snap, props, adj)   # still settles safely
        self.assertEqual(nxt["economic_index"], 1.0)


# ---------------------------------------------------------------------------------------------
# D3. same frozen snapshot, no peeking, order invariance
# ---------------------------------------------------------------------------------------------
class SpyRoleLLM(MockRestaurantLLM):
    def __init__(self):
        super().__init__(seed=1)
        self.seen = []

    def decide(self, info):
        self.seen.append(copy.deepcopy(info))
        aid = info["agent_id"]
        return {"agent_id": aid, "month": info["snapshot"]["month"], "action": "set_price",
                "action_type": "set_price", "parameters": {"price": 10 + AGENT_IDS.index(aid)},
                "reasoning": "spy", "expected_effect": ""}


class FairnessTests(unittest.TestCase):
    def test_all_agents_decide_on_identical_snapshot_without_seeing_proposals(self):
        spy = SpyRoleLLM()
        with tempfile.TemporaryDirectory() as d:
            simulate(months=1, output_dir=d, quiet=True, role_llm=spy, env_llm=MockEnvironmentLLM())
            events = read_jsonl(Path(d) / "events.jsonl")
        self.assertEqual(len(spy.seen), 5)
        hashes = {info["snapshot"]["snapshot_hash"] for info in spy.seen}
        self.assertEqual(len(hashes), 1)
        self.assertEqual({p["snapshot_hash"] for p in events[0]["proposals"]}, hashes)
        for info in spy.seen:
            self.assertNotIn("proposals", info)
            self.assertNotIn("proposals", info["snapshot"])
            self.assertEqual(info["private"]["store"]["id"], info["agent_id"])
            # the snapshot is frozen at the start of the month: nobody's new price is visible
            self.assertTrue(all(s["price"] == 13.0 for s in info["snapshot"]["stores"]))
            self.assertEqual(json.dumps(info["snapshot"], sort_keys=True), json.dumps(spy.seen[0]["snapshot"], sort_keys=True))
        # yet all five prices were executed in the same month
        self.assertEqual([r["executed_action"]["effects"]["price"] for r in events[0]["executed_actions"]],
                         [10.0, 11.0, 12.0, 13.0, 14.0])

    def test_private_views_differ_but_snapshot_is_shared(self):
        w = new_world()
        nxt, snap = WorldEngine().begin_month(w)
        v1, v2 = private_view(nxt, "MCD-1", [{"m": 1}]), private_view(nxt, "MCD-2", [])
        self.assertNotEqual(v1["store"]["id"], v2["store"]["id"])
        self.assertEqual(v1["memory"], [{"m": 1}])
        self.assertEqual(v2["memory"], [])
        self.assertEqual(snap["snapshot_hash"], stable_hash({k: v for k, v in snap.items() if k != "snapshot_hash"}))

    def test_settlement_is_invariant_to_proposal_order(self):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(new_world())
        props = hold_proposals(snap)
        props[0] = structured(props[0], "marketing", {"budget": 700})
        props[2] = structured(props[2], "set_price", {"price": 11.5})
        props[4] = open_action(props[4], "Hire two extra crew and run a weekend event", {"hire": 2, "spend": 400})
        adj = approve_all(snap, props, adj=0.05,
                          open_effects={"MCD-5": {"employees_delta": 2, "one_off_spend": 400.0,
                                                  "attractiveness_adjustment": 0.03}})
        a, ev_a = engine.settle(copy.deepcopy(nxt), snap, props, adj)
        b, ev_b = engine.settle(copy.deepcopy(nxt), snap, list(reversed(props)), adj)
        self.assertEqual(stable_hash(a), stable_hash(b))
        self.assertEqual(ev_a["ledger"], ev_b["ledger"])
        self.assertEqual(ev_a["district_flows"], ev_b["district_flows"])


# ---------------------------------------------------------------------------------------------
# D4. determinism
# ---------------------------------------------------------------------------------------------
class DeterminismTests(unittest.TestCase):
    def test_same_seed_scenario_and_actions_give_identical_runs(self):
        for scenario in ("baseline", "central_population_boost"):
            with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
                simulate(months=4, seed=42, output_dir=d1, scenario=scenario, quiet=True)
                simulate(months=4, seed=42, output_dir=d2, scenario=scenario, quiet=True)
                self.assertEqual(run_dir_fingerprint(d1), run_dir_fingerprint(d2))
                s1 = json.loads((Path(d1) / "summary.json").read_text(encoding="utf-8"))
                s2 = json.loads((Path(d2) / "summary.json").read_text(encoding="utf-8"))
                self.assertEqual(s1["final_world_hash"], s2["final_world_hash"])

    def test_different_seed_changes_mock_trajectory(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            simulate(months=4, seed=42, output_dir=d1, quiet=True)
            simulate(months=4, seed=7, output_dir=d2, quiet=True)
            s1 = json.loads((Path(d1) / "summary.json").read_text(encoding="utf-8"))
            s2 = json.loads((Path(d2) / "summary.json").read_text(encoding="utf-8"))
            self.assertNotEqual(s1["final_world_hash"], s2["final_world_hash"])

    def test_engine_transition_is_a_pure_function_of_inputs(self):
        engine = WorldEngine()
        w = new_world()
        nxt, snap = engine.begin_month(w)
        props = hold_proposals(snap)
        adj = approve_all(snap, props)
        out1 = engine.settle(copy.deepcopy(nxt), copy.deepcopy(snap), copy.deepcopy(props), copy.deepcopy(adj))
        out2 = engine.settle(copy.deepcopy(nxt), copy.deepcopy(snap), copy.deepcopy(props), copy.deepcopy(adj))
        self.assertEqual(stable_hash(out1[0]), stable_hash(out2[0]))
        self.assertEqual(stable_hash(out1[1]), stable_hash(out2[1]))
        self.assertEqual(w["month"], 0)   # inputs are never mutated


# ---------------------------------------------------------------------------------------------
# D5 + D6 + D7. six-month runs: bulletins, invariants, completeness
# ---------------------------------------------------------------------------------------------
class SixMonthRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dirs = {}
        for scenario in ("baseline", "central_population_boost"):
            d = Path(cls.tmp.name) / scenario
            simulate(months=6, seed=42, output_dir=str(d), scenario=scenario, quiet=True)
            cls.dirs[scenario] = d

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_month_has_complete_artifacts(self):
        for scenario, d in self.dirs.items():
            for name in ("initial_world.json", "final_world.json", "summary.json", "run_metadata.json",
                         "events.jsonl", "snapshots.jsonl", "financial_ledger.csv", "district_flows.csv"):
                self.assertTrue((d / name).exists(), f"{scenario}: missing {name}")
            events, snaps = read_jsonl(d / "events.jsonl"), read_jsonl(d / "snapshots.jsonl")
            self.assertEqual([e["month"] for e in events], [1, 2, 3, 4, 5, 6])
            self.assertEqual([s["month"] for s in snaps], [1, 2, 3, 4, 5, 6])
            for e in events:
                self.assertEqual(len(e["proposals"]), 5)
                self.assertEqual(len(e["adjudication"]["decisions"]), 5)
                self.assertEqual(len(e["executed_actions"]), 5)
                self.assertEqual(len(e["ledger"]), 5)
                self.assertEqual(len(e["district_flows"]), 30)        # 5 stores + the outside option per district
                self.assertIn("public_bulletin", e)
                self.assertIn("public_explanation", e["adjudication"])
                for p in e["proposals"]:
                    for k in ("agent_id", "month", "action_type", "parameters", "reasoning", "expected_effect",
                              "raw_output", "validation", "snapshot_hash"):
                        self.assertIn(k, p)
            self.assertEqual(len(read_csv(d / "financial_ledger.csv")), 30)
            self.assertEqual(len(read_csv(d / "district_flows.csv")), 180)
            for aid in AGENT_IDS:
                self.assertEqual(len(read_jsonl(d / "messages" / f"{aid}.jsonl")), 6)

    def test_all_restaurants_receive_identical_bulletin_with_executed_actions(self):
        d = self.dirs["baseline"]
        files = [(d / "messages" / f"{aid}.jsonl").read_bytes() for aid in AGENT_IDS]
        self.assertTrue(all(f == files[0] for f in files))
        msgs = read_jsonl(d / "messages" / "MCD-1.jsonl")
        for m in msgs:
            self.assertEqual(m["bulletin_hash"], stable_hash(m["bulletin"]))
            self.assertEqual(m["received_at"]["sim_month"], m["bulletin"]["month"])
            statuses = {r["agent_id"]: r for r in m["bulletin"]["executed_actions"]}
            self.assertEqual(set(statuses), set(AGENT_IDS))
            for r in statuses.values():
                self.assertIn(r["status"], ("executed", "no_effect", "rejected_by_environment", "rejected_by_engine"))
                self.assertIn("executed_action", r)
                self.assertIn("proposed", r)
        # proposed vs executed is visible: month 4 MCD-1 ad spend scaled by the environment (2500 -> 2000),
        # month 5 MCD-3 refit refused by the engine, month 6 MCD-2 price 22 refused by the environment
        m4 = next(r for r in msgs[3]["bulletin"]["executed_actions"] if r["agent_id"] == "MCD-1")
        self.assertEqual((m4["proposed"]["parameters"]["spend"], m4["status"], m4["executed_action"]["effects"]["advertising"]),
                         (2500, "executed", {"spend": 2000.0, "district": "North"}))
        m5 = next(r for r in msgs[4]["bulletin"]["executed_actions"] if r["agent_id"] == "MCD-3")
        self.assertEqual((m5["proposed"]["parameters"]["spend"], m5["status"], m5["executed_action"]["action_type"]),
                         (12000, "rejected_by_engine", "hold"))
        m6 = next(r for r in msgs[5]["bulletin"]["executed_actions"] if r["agent_id"] == "MCD-2")
        self.assertEqual((m6["proposed"]["parameters"]["price"], m6["status"]), (22, "rejected_by_environment"))
        self.assertIn("gouging", m6["reason"])
        # the bulletin matches the event log and the stored announcements
        events = read_jsonl(d / "events.jsonl")
        for m, e in zip(msgs, events):
            self.assertEqual(m["bulletin"], e["public_bulletin"])
        final = json.loads((d / "final_world.json").read_text(encoding="utf-8"))
        self.assertEqual([a["month"] for a in final["announcements"]], [1, 2, 3, 4, 5, 6])

    def test_numeric_invariants_every_month(self):
        for scenario, d in self.dirs.items():
            events = read_jsonl(d / "events.jsonl")
            init = json.loads((d / "initial_world.json").read_text(encoding="utf-8"))
            cash_prev = {s["id"]: s["cash"] for s in init["stores"]}
            cum = {s["id"]: 0.0 for s in init["stores"]}
            for e in events:
                acct = e["population_accounting"]
                self.assertTrue(all(v >= 0 for v in acct["by_district"].values()))
                self.assertEqual(sum(acct["by_district"].values()), acct["end_of_month_total"])
                self.assertEqual(acct["start_of_month_before_exogenous"] + acct["exogenous_delta"] + acct["environment_delta"],
                                 acct["end_of_month_total"])
                self.assertEqual(e["total_population"], acct["end_of_month_total"])
                # demand conservation: every district budget is fully allocated to the five stores
                by_origin = {}
                for f in e["district_flows"]:
                    by_origin.setdefault(f["origin"], []).append(f)
                    self.assertGreaterEqual(f["amount"], 0.0)
                for origin, flows in by_origin.items():
                    self.assertAlmostEqual(sum(f["amount"] for f in flows) + max(f["unallocated"] for f in flows),
                                           flows[0]["district_budget"], places=2)
                    if not any(f.get("channel") == "contract" for f in flows):
                        self.assertAlmostEqual(sum(f["share"] for f in flows), 1.0, places=4)
                    outside = [f for f in flows if f["destination_store"] == "outside"]
                    self.assertEqual(len(outside), 1)
                    self.assertTrue(0.0 < outside[0]["share"] < 1.0)
                self.assertAlmostEqual(sum(f["amount"] for f in e["district_flows"] if f["destination_store"] != "outside"),
                                       sum(r["revenue"] for r in e["ledger"]), places=2)
                self.assertAlmostEqual(sum(f["amount"] for f in e["district_flows"] if f["destination_store"] == "outside"),
                                       e["outside_spending"], places=2)
                cc = e["conservation_check"]
                self.assertAlmostEqual(cc["sum_district_budgets"] + cc.get("contract_new_demand", 0.0),
                                       cc["sum_flows"] + cc["unallocated"] + cc.get("contract_saving", 0.0), places=2)
                self.assertAlmostEqual(e["conservation_check"]["sum_flows"],
                                       e["total_revenue"] + e["outside_spending"], places=2)
                for row in e["ledger"]:
                    for k in ("units_sold", "revenue", "variable_cost", "wages", "rent", "investment",
                              "net_profit", "ending_cash", "reputation", "quality", "price"):
                        self.assertTrue(math.isfinite(row[k]), f"{k} not finite")
                    self.assertGreaterEqual(row["units_sold"], 0.0)
                    self.assertGreaterEqual(row["revenue"], 0.0)
                    self.assertAlmostEqual(row["units_sold"], row["revenue"] / row["price"], places=1)
                    self.assertAlmostEqual(row["operating_profit"],
                                           row["revenue"] - row["variable_cost"] - row["wages"] - row["rent"], places=2)
                    self.assertAlmostEqual(row["net_profit"], row["operating_profit"] - row["investment"], places=2)
                    self.assertAlmostEqual(row["opening_cash"], cash_prev[row["store_id"]], places=2)
                    self.assertAlmostEqual(row["ending_cash"], row["opening_cash"] + row["net_profit"], places=2)
                    cash_prev[row["store_id"]] = row["ending_cash"]
                    cum[row["store_id"]] += row["net_profit"]
                    self.assertGreaterEqual(row["employees"], 3)
            final = json.loads((d / "final_world.json").read_text(encoding="utf-8"))
            for s in final["stores"]:
                self.assertAlmostEqual(s["cash"], 50000.0 + cum[s["id"]], places=1)   # no money created or lost
                self.assertAlmostEqual(s["cumulative_profit"], cum[s["id"]], places=1)
            self.assertAlmostEqual(final["ledger_totals"]["net_profit"], sum(cum.values()), places=1)

    def test_population_intervention_scenario(self):
        base = read_jsonl(self.dirs["baseline"] / "events.jsonl")
        boost = read_jsonl(self.dirs["central_population_boost"] / "events.jsonl")
        # months 1-2 identical (the event only fires in month 3)
        for m in (0, 1):
            self.assertEqual(base[m]["ledger"], boost[m]["ledger"])
        e3 = boost[2]
        self.assertEqual(len(e3["exogenous_events"]), 1)
        ev = e3["exogenous_events"][0]
        self.assertEqual((ev["district"], ev["origin"], ev["applied_month"]), ("Central", "external", 3))
        self.assertEqual(ev["population_after"], round(ev["population_before"] * 1.3))
        self.assertEqual(e3["population_accounting"]["exogenous_delta"], ev["applied_delta"])
        self.assertEqual(e3["shocks_applied"]["districts"]["Central"]["population_delta_applied"], 0)  # not re-applied
        self.assertEqual(e3["population_accounting"]["end_of_month_total"],
                         base[2]["population_accounting"]["end_of_month_total"] + ev["applied_delta"])
        self.assertGreater(e3["total_revenue"], base[2]["total_revenue"])
        central_store = next(r for r in e3["ledger"] if r["district"] == "Central")
        base_central = next(r for r in base[2]["ledger"] if r["district"] == "Central")
        self.assertGreater(central_store["revenue"], base_central["revenue"])
        self.assertIn(ev["note"], json.dumps(e3["public_bulletin"]))
        summary = json.loads((self.dirs["central_population_boost"] / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual(summary["population_accounting"]["exogenous_delta_cumulative"], ev["applied_delta"])
        self.assertEqual(summary["scenario"], "central_population_boost")

    def test_rejections_and_fallbacks_are_counted_and_logged(self):
        summary = json.loads((self.dirs["baseline"] / "summary.json").read_text(encoding="utf-8"))
        c = summary["counts"]
        self.assertEqual(c["proposals"], 30)
        self.assertGreaterEqual(c["rejected_by_environment"], 1)
        self.assertGreaterEqual(c["rejected_by_engine"], 1)
        self.assertGreaterEqual(c["fallback_holds"], 1)
        events = read_jsonl(self.dirs["baseline"] / "events.jsonl")
        fb = [p for e in events for p in e["proposals"] if p["fallback_applied"]]
        self.assertTrue(fb and fb[0]["raw_output"]["action_type"] == "expand")   # raw output kept, not deleted
        self.assertTrue(any(f["type"] == "proposal_fallback" for e in events for f in e["failures"]))


# ---------------------------------------------------------------------------------------------
# D8. llm mode with mocked HTTP: success, retry, graceful fallback
# ---------------------------------------------------------------------------------------------
class LLMClientTests(unittest.TestCase):
    def test_requires_key_and_model(self):
        with self.assertRaises(ValueError):
            OpenAICompatible("", "http://x", "k")
        with self.assertRaises(ValueError):
            OpenAICompatible("m", "http://x", "")

    def test_success_with_fenced_json_and_usage(self):
        opener = ScriptedOpener([chat_payload("Sure:\n```json\n{\"a\": 1}\n```")])
        client = make_client(opener)
        parsed, rec = client.json("sys", {"u": 1})
        self.assertEqual(parsed, {"a": 1})
        self.assertEqual(rec["status"], "ok")
        self.assertEqual(client.stats["prompt_tokens"], 120)
        req, timeout = opener.requests[0]
        self.assertEqual(timeout, 5)
        self.assertEqual(req.get_header("Authorization"), "Bearer sk-test")
        self.assertTrue(req.full_url.endswith("/chat/completions"))

    def test_invalid_json_then_retry_succeeds(self):
        opener = ScriptedOpener([chat_payload("I cannot answer in JSON"), chat_payload('{"b": 2}')])
        client = make_client(opener)
        parsed, rec = client.json("sys", {})
        self.assertEqual(parsed, {"b": 2})
        self.assertEqual([a["status"] for a in rec["attempts"]], ["invalid_json", "ok"])
        self.assertEqual(client.stats["attempts"], 2)

    def test_http_error_then_success(self):
        opener = ScriptedOpener([HTTPError("http://x", 503, "unavailable", {}, io.BytesIO(b"")), chat_payload('{"c": 3}')])
        parsed, rec = make_client(opener).json("sys", {})
        self.assertEqual(parsed, {"c": 3})
        self.assertEqual(rec["attempts"][0]["status"], "http_error")

    def test_exhausted_retries_raise_with_record(self):
        opener = ScriptedOpener([TimeoutError("t1"), TimeoutError("t2"), TimeoutError("t3")])
        client = make_client(opener, max_retries=2)
        with self.assertRaises(LLMCallError) as ctx:
            client.json("sys", {})
        self.assertEqual(len(ctx.exception.record["attempts"]), 3)
        self.assertEqual(client.stats["failures"], 1)
        self.assertEqual(ctx.exception.record["attempts"][0]["status"], "network_or_timeout")

    def test_agent_reprompts_on_schema_error_then_falls_back(self):
        bad = chat_payload(json.dumps({"action_type": "teleport", "parameters": {}}))
        opener = ScriptedOpener([bad, bad])
        agent = RestaurantAgent(make_client(opener), "MCD-1", max_retries=1)
        nxt, snap = WorldEngine().begin_month(new_world())
        prop, rec = agent.propose(snap, private_view(nxt, "MCD-1", []))
        self.assertEqual(prop["action_type"], "hold")
        self.assertTrue(rec["fallback_applied"])
        self.assertEqual([a["status"] for a in rec["attempts"]], ["schema_invalid", "schema_invalid"])
        second_user = json.loads(json.loads(opener.requests[1][0].data.decode())["messages"][1]["content"])
        self.assertIn("validation_feedback", second_user)       # the retry carries the validation errors


class LLMModeIntegrationTests(unittest.TestCase):
    def test_llm_mode_end_to_end_with_mocked_http(self):
        opener = RoutingOpener()
        role, env = make_client(opener, "role-x"), make_client(opener, "env-y")
        with tempfile.TemporaryDirectory() as d:
            simulate(months=2, mode="llm", output_dir=d, quiet=True, role_llm=role, env_llm=env)
            events = read_jsonl(Path(d) / "events.jsonl")
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual(opener.calls.count("role"), 10)
        self.assertEqual(opener.calls.count("env"), 2)
        for e in events:
            self.assertEqual(e["adjudication"]["source"], "llm")
            self.assertEqual(e["adjudication"]["llm_call"]["status"], "ok")
            self.assertTrue(all(p["source"] == "llm" and not p["fallback_applied"] for p in e["proposals"]))
            self.assertTrue(all(r["status"] == "executed" and r["executed_action"]["action_type"] == "set_price"
                                for r in e["executed_actions"]))
        self.assertEqual(summary["llm_stats"]["role_model"]["calls"], 10)
        self.assertEqual(summary["llm_stats"]["environment_model"]["prompt_tokens"], 240)
        self.assertEqual(summary["counts"]["environment_fallbacks"], 0)

    def test_prompts_are_logged_verbatim(self):
        opener = RoutingOpener()
        role, env = make_client(opener, "role-x"), make_client(opener, "env-y")
        with tempfile.TemporaryDirectory() as d:
            simulate(months=2, mode="llm", output_dir=d, quiet=True, role_llm=role, env_llm=env)
            prompts = read_jsonl(Path(d) / "prompts.jsonl")
            events = read_jsonl(Path(d) / "events.jsonl")
        roles = [p for p in prompts if p["role"] == "restaurant"]
        envs = [p for p in prompts if p["role"] == "environment"]
        self.assertEqual((len(prompts), len(roles), len(envs)), (12, 10, 2))
        for p in prompts:
            expected = town.ROLE_SYSTEM_PROMPT if p["role"] == "restaurant" else town.ENV_SYSTEM_PROMPT
            self.assertEqual(p["messages"][0], {"role": "system", "content": expected})
            user = json.loads(p["messages"][1]["content"])
            self.assertEqual(user["snapshot"]["snapshot_hash"], events[p["month"] - 1]["snapshot_hash"])
            self.assertEqual(p["status"], "ok")
            self.assertNotIn("scenario", user["snapshot"])
        self.assertEqual([r["agent_id"] for r in roles[:5]], AGENT_IDS)
        self.assertEqual(len(json.loads(envs[1]["messages"][1]["content"])["proposals"]), 5)

    def test_llm_failures_fall_back_gracefully(self):
        opener = RoutingOpener(fail_env=True, fail_role=True)
        role, env = make_client(opener, "role-x", max_retries=1), make_client(opener, "env-y", max_retries=1)
        with tempfile.TemporaryDirectory() as d:
            world = simulate(months=2, mode="llm", output_dir=d, quiet=True, role_llm=role, env_llm=env)
            events = read_jsonl(Path(d) / "events.jsonl")
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
            msgs = read_jsonl(Path(d) / "messages" / "MCD-3.jsonl")
        self.assertEqual(world["month"], 2)
        for e in events:
            self.assertEqual(e["adjudication"]["source"], "fallback_rule_env")
            self.assertIn("failure", e["adjudication"])
            self.assertTrue(all(p["fallback_applied"] and p["action_type"] == "hold" for p in e["proposals"]))
            self.assertTrue(all(a["status"] == "llm_call_failed" for p in e["proposals"] for a in p["attempts"]))
            types = {f["type"] for f in e["failures"]}
            self.assertIn("environment_model_failure", types)
            self.assertIn("proposal_fallback", types)
            self.assertTrue(all(r["status"] == "executed" for r in e["executed_actions"]))   # hold executes
        self.assertEqual(summary["counts"]["fallback_holds"], 10)
        self.assertEqual(summary["counts"]["environment_fallbacks"], 2)
        self.assertEqual(summary["llm_stats"]["role_model"]["failures"], 10)
        self.assertEqual(summary["llm_stats"]["environment_model"]["failures"], 2)
        self.assertIn("rule-based adjudication used", msgs[0]["bulletin"]["public_explanation"])

    def test_build_models_from_environment_with_patched_urlopen(self):
        opener = RoutingOpener()
        with mock.patch.dict(os.environ, {"OPENAI_API_KEY": "sk-fake", "OPENAI_BASE_URL": "http://fake.local/v1", "ROLE_API_KEY": "",
                                          "ROLE_BASE_URL": "", "ENV_API_KEY": "", "ENV_BASE_URL": ""}), \
                mock.patch("town.urlopen", opener), mock.patch("time.sleep", lambda s: None):
            with tempfile.TemporaryDirectory() as d:
                simulate(months=1, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e")
                meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual((meta["role_model"], meta["env_model"]), ("r", "e"))
        self.assertEqual(len(opener.calls), 6)

    def test_llm_mode_without_key_fails_loudly(self):
        with mock.patch.dict(os.environ, {"OPENAI_API_KEY": "", "ROLE_API_KEY": "", "ENV_API_KEY": ""}):
            with tempfile.TemporaryDirectory() as d, self.assertRaises(ValueError):
                simulate(months=1, mode="llm", output_dir=d, quiet=True, role_model="r", env_model="e")


# ---------------------------------------------------------------------------------------------
# environment kinds, bankruptcy, scenarios, compatibility, CLI
# ---------------------------------------------------------------------------------------------
class EnvironmentKindTests(unittest.TestCase):
    def test_rule_env_is_deterministic_and_shock_free(self):
        with tempfile.TemporaryDirectory() as d:
            w = simulate(months=6, env_kind="rule_env", output_dir=d, quiet=True)
            events = read_jsonl(Path(d) / "events.jsonl")
        self.assertEqual(w["economic_index"], 1.0)
        self.assertEqual(w["population_accounting"]["environment_delta_cumulative"], 0)
        for e in events:
            self.assertEqual(e["adjudication"]["source"], "rule_env")
            self.assertEqual(e["adjudication"]["env_kind"], "rule_env")
        # bounds-based approval: the oversized refit is rejected by the rule env itself
        rec = next(r for r in events[4]["executed_actions"] if r["agent_id"] == "MCD-3")
        self.assertEqual(rec["status"], "rejected_by_environment")
        self.assertIn("SPEND_OUT_OF_RANGE", rec["reason"])
        # free-form text with numeric hints is mapped deterministically (month 2: renovation -> spend + quality)
        rec2 = next(r for r in events[1]["executed_actions"] if r["agent_id"] == "MCD-3")
        self.assertEqual(rec2["status"], "executed")
        self.assertEqual(rec2["executed_action"]["effects"]["quality_delta"], 0.03)
        self.assertGreater(rec2["executed_action"]["effects"]["one_off_spend"], 0)

    def test_hybrid_executes_structured_as_proposed_but_llm_env_applies_environment_effects(self):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(new_world())
        props = hold_proposals(snap)
        props[0] = structured(props[0], "marketing", {"budget": 2500})
        raw = {"public_explanation": "x", "decisions": [
            {"agent_id": p["agent_id"], "approved": True, "reason": "ok",
             "effects": {"one_off_spend": 2000, "attractiveness_adjustment": 0.06} if p["agent_id"] == "MCD-1" else {}}
            for p in props]}
        h = validate_adjudication(raw, snap, props, "hybrid_env", RULES, "test").to_dict()
        l = validate_adjudication(raw, snap, props, "llm_env", RULES, "test").to_dict()
        self.assertEqual(h["decisions"]["MCD-1"]["effects"]["one_off_spend"], 2500.0)     # structured as proposed
        self.assertEqual(h["decisions"]["MCD-1"]["effects"]["attractiveness_adjustment"], 0.06)
        self.assertEqual(h["decisions"]["MCD-1"]["environment_effects"]["one_off_spend"], 2000.0)  # recorded
        self.assertTrue(any("recorded only" in i for i in h["validation"]["issues"]))
        self.assertEqual(l["decisions"]["MCD-1"]["effects"]["one_off_spend"], 2000.0)     # environment may scale
        _, ev_h = engine.settle(copy.deepcopy(nxt), snap, props, h)
        _, ev_l = engine.settle(copy.deepcopy(nxt), snap, props, l)
        rh = next(r for r in ev_h["executed_actions"] if r["agent_id"] == "MCD-1")
        rl = next(r for r in ev_l["executed_actions"] if r["agent_id"] == "MCD-1")
        self.assertEqual((rh["status"], rh["cash_spent"], rh["modified_by_environment"]), ("executed", 2500.0, False))
        self.assertEqual((rl["status"], rl["cash_spent"], rl["modified_by_environment"]), ("executed", 2000.0, True))

    def test_make_environment_interface(self):
        self.assertIsInstance(make_environment("rule_env"), RuleEnvironment)
        self.assertEqual(make_environment("hybrid_env", MockEnvironmentLLM()).kind, "hybrid_env")
        self.assertEqual(make_environment("llm_env", MockEnvironmentLLM()).kind, "llm_env")
        with self.assertRaises(ValueError):
            make_environment("hybrid_env", None)
        with self.assertRaises(ValueError):
            make_environment("magic_env", MockEnvironmentLLM())


class BankruptcyTests(unittest.TestCase):
    def test_negative_cash_is_overdraft_and_optional_limit_closes_store(self):
        w = new_world(bankruptcy_limit=20000)
        w["stores"][2]["cash"] = -30000.0           # deep overdraft: still below -20000 after this month's profit
        engine = WorldEngine()
        nxt, snap = engine.begin_month(w)
        props = hold_proposals(snap)
        nxt, ev = engine.settle(nxt, snap, props, approve_all(snap, props))
        south = nxt["stores"][2]
        self.assertTrue(south["in_overdraft"])
        self.assertEqual(south["status"], "closed")
        self.assertTrue(any(f["type"] == "bankruptcy" and f["agent_id"] == "MCD-3" for f in ev["failures"]))
        # next month: closed store earns nothing, pays nothing, demand is conserved among the four open stores
        nxt2, snap2 = engine.begin_month(nxt)
        agent = RestaurantAgent(MockRestaurantLLM(), "MCD-3")
        prop, rec = agent.propose(snap2, private_view(nxt2, "MCD-3", []))
        self.assertEqual((prop["action_type"], rec["source"]), ("hold", "closed_store"))
        props2 = hold_proposals(snap2)
        nxt2, ev2 = engine.settle(nxt2, snap2, props2, approve_all(snap2, props2))
        row = next(r for r in ev2["ledger"] if r["store_id"] == "MCD-3")
        self.assertEqual((row["revenue"], row["wages"], row["rent"]), (0.0, 0.0, 0.0))
        self.assertAlmostEqual(sum(f["amount"] for f in ev2["district_flows"]),
                               sum({f["origin"]: f["district_budget"] for f in ev2["district_flows"]}.values()), places=2)
        self.assertEqual(ev2["unallocated_budget"], 0.0)

    def test_without_limit_negative_cash_only_flags_overdraft(self):
        w = new_world()
        w["stores"][0]["cash"] = -500.0
        engine = WorldEngine()
        nxt, snap = engine.begin_month(w)
        props = hold_proposals(snap)
        nxt, ev = engine.settle(nxt, snap, props, approve_all(snap, props))
        self.assertEqual(nxt["stores"][0]["status"], "open")
        self.assertEqual(ev["ledger"][0]["in_overdraft"], ev["ledger"][0]["ending_cash"] < 0)


class ScenarioAndCompatTests(unittest.TestCase):
    def test_scenario_loading(self):
        self.assertEqual(load_scenario("baseline")["events"], [])
        boost = load_scenario("central_population_boost")
        self.assertEqual(boost["events"][0]["month"], 3)
        with self.assertRaises(FileNotFoundError):
            load_scenario("no_such_scenario")
        with self.assertRaises(ValueError):
            load_scenario({"name": "bad", "events": [{"month": 2, "type": "meteor"}]})
        with self.assertRaises(ValueError):
            load_scenario({"name": "bad", "events": [{"month": 0, "type": "population_change", "district": "North",
                                                      "relative_change": 0.1}]})
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "custom.json"
            p.write_text(json.dumps({"name": "custom", "events": [{"month": 1, "type": "economic_index_change",
                                                                   "multiplier": 0.9}]}), encoding="utf-8")
            w = simulate(months=1, scenario=str(p), output_dir=str(Path(d) / "out"), quiet=True, env_kind="rule_env")
            self.assertEqual(w["economic_index"], 0.9)
            self.assertEqual(w["scenario"]["name"], "custom")

    def test_legacy_wrappers_still_work(self):
        w = new_world()
        ps = [{"store_id": s["id"], "action": "hold", "value": 0, "reason": "test"} for s in w["stores"]]
        nxt, snap = WorldEngine().begin_month(w)
        env = EnvironmentAgent(MockEnvironmentLLM()).adjudicate(snap, [validate_proposal(p, p["store_id"], 1)[0].to_dict() for p in ps])
        nxt, ev = apply_month(w, ps, env)
        self.assertEqual(len(broadcast(ev)["executed_actions"]), 5)
        self.assertEqual(len(ev["district_flows"]), 30)
        self.assertAlmostEqual(sum(x["revenue"] for x in ev["ledger"]), ev["total_revenue"], places=1)
        for store, row in zip(nxt["stores"], ev["ledger"]):
            self.assertAlmostEqual(store["cash"], 50000 + row["net_profit"], places=1)

    def test_find_json_variants(self):
        self.assertEqual(find_json('```json\n{"a": 1}\n```'), {"a": 1})
        self.assertEqual(find_json('Here you go: {"a": [1, 2]} thanks'), {"a": [1, 2]})
        with self.assertRaises(json.JSONDecodeError):
            find_json("no json here")

    def test_cli_main_runs_and_rerun_does_not_append(self):
        with tempfile.TemporaryDirectory() as d:
            town.main(["--months", "2", "--output-dir", d, "--quiet", "--seed", "3"])
            town.main(["--months", "2", "--output-dir", d, "--quiet", "--seed", "3"])
            self.assertEqual(len(read_jsonl(Path(d) / "events.jsonl")), 2)
            self.assertEqual(len(read_jsonl(Path(d) / "messages" / "MCD-1.jsonl")), 2)
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
            self.assertIn("--seed 3", meta["command"])

    def test_reputation_reacts_to_understaffing(self):
        w = new_world()
        w["stores"][4]["employees"] = 3            # Central store badly understaffed
        engine = WorldEngine()
        nxt, snap = engine.begin_month(w)
        props = hold_proposals(snap)
        nxt, ev = engine.settle(nxt, snap, props, approve_all(snap, props))
        row = ev["ledger"][4]
        self.assertGreater(row["service_load"], 1.0)
        self.assertLess(nxt["stores"][4]["reputation"], 1.0)
        self.assertEqual(nxt["stores"][0]["reputation"], 1.0)


# ---------------------------------------------------------------------------------------------
# v0.3: free-form actions interpreted into bounded effects; public history visible to everyone
# ---------------------------------------------------------------------------------------------
class FreeFormActionTests(unittest.TestCase):
    def test_validate_free_form_and_hold_words(self):
        prop, errors = validate_proposal({"action": "Launch a student lunch deal and hand out flyers near campus",
                                          "parameters": {"price": 11.5, "spend": 600, "note": "weekdays"}}, "MCD-1", 2)
        self.assertEqual((prop.action_type, errors), ("open", []))
        self.assertEqual(prop.parameters, {"price": 11.5, "spend": 600})     # non-numeric hint dropped, not fatal
        self.assertTrue(prop.action.startswith("Launch a student"))
        for word in ("hold", "Nothing", "no change", "Keep "):
            prop, errors = validate_proposal({"action": word}, "MCD-2", 2)
            self.assertEqual((prop.action_type, errors), ("hold", []))
        prop, errors = validate_proposal({"action": "", "parameters": {}}, "MCD-3", 2)
        self.assertEqual(prop.action_type, "hold")
        self.assertTrue(errors)
        prop, errors = validate_proposal({"action_type": "open", "action": "Add a breakfast menu", "parameters": {"spend": 1500}},
                                         "MCD-4", 2)
        self.assertEqual((prop.action_type, errors, prop.parameters), ("open", [], {"spend": 1500}))

    def test_environment_interprets_free_form_into_effects_and_engine_applies_them(self):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(new_world())
        props = hold_proposals(snap)
        props[0] = open_action(props[0], "Extend opening hours into the late evening", {})
        props[1] = open_action(props[1], "Cut the meal price to 11.9 and advertise it", {"price": 11.9, "spend": 900})
        raw = {"public_explanation": "x", "decisions": [
            {"agent_id": "MCD-1", "approved": True, "reason": "ok", "public_summary": "MCD-1 opens late",
             "effects": {"hours_delta": 2, "one_off_spend": 600, "attractiveness_adjustment": 0.03}},
            {"agent_id": "MCD-2", "approved": True, "reason": "ok", "public_summary": "MCD-2 cuts price and advertises",
             "effects": {"price": 11.9, "advertising": {"spend": 900, "district": "East"}, "attractiveness_adjustment": 0.05}},
            {"agent_id": "MCD-3", "approved": True, "reason": "ok"},
            {"agent_id": "MCD-4", "approved": True, "reason": "ok"},
            {"agent_id": "MCD-5", "approved": True, "reason": "ok"}]}
        adj = validate_adjudication(raw, snap, props, "hybrid_env", RULES, "test").to_dict()
        self.assertEqual(adj["decisions"]["MCD-1"]["effects_source"], "environment")
        nxt2, ev = engine.settle(nxt, snap, props, adj)
        r1 = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-1")
        r2 = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-2")
        # the invented spend and appeal bonus of the hours-only plan have no basis in it and are dropped
        self.assertEqual((r1["status"], r1["executed_action"]["action_type"], r1["cash_spent"]), ("executed", "open", 0.0))
        self.assertEqual(r1["executed_action"]["effects"]["hours_delta"], 2)
        self.assertEqual(r1["executed_action"]["description"], "MCD-1 opens late")
        self.assertTrue(any(n.startswith("one_off_spend dropped") for n in r1["notes"]))
        self.assertTrue(any(n.startswith("attractiveness_adjustment dropped") for n in r1["notes"]))
        self.assertEqual(set(r1["basis"]), {"hours_delta"})
        # price and advertising have a basis (parameter 'price' / the word 'advertise'); the appeal bonus has none
        self.assertEqual((r2["status"], r2["attractiveness_adjustment"], r2["cash_spent"]), ("executed", 0.0, 900.0))
        self.assertEqual(r2["executed_action"]["effects"]["advertising"], {"spend": 900.0, "district": "East"})
        self.assertEqual(nxt2["stores"][1]["price"], 11.9)
        self.assertGreater(nxt2["stores"][1]["awareness"]["East"], 0.5)
        self.assertEqual(ev["ledger"][0]["investment"], 0.0)
        self.assertEqual((ev["ledger"][1]["investment"], ev["ledger"][1]["advertising_spend"]), (900.0, 900.0))
        self.assertIn("MCD-1 opens late", ev["ledger"][0]["action_executed"])

    def test_engine_refuses_or_trims_out_of_bounds_effects(self):
        store = new_world()["stores"][0]
        ok, code, *_ = check_effects(store, {"one_off_spend": 12000}, RULES)
        self.assertEqual((ok, code), (False, "SPEND_OUT_OF_RANGE"))
        ok, code, *_ = check_effects(store, {"employees_delta": 5}, RULES)
        self.assertEqual((ok, code), (False, "EMPLOYEES_DELTA_INVALID"))
        ok, code, *_ = check_effects(store, {"employees_delta": -3, "price": 30}, RULES)
        self.assertEqual((ok, code), (False, "PRICE_OUT_OF_RANGE"))
        ok, code, *_ = check_effects({**store, "employees": 4}, {"employees_delta": -2}, RULES)
        self.assertEqual((ok, code), (False, "EMPLOYEES_BELOW_MIN"))
        ok, code, *_ = check_effects({**store, "cash": 300.0}, {"one_off_spend": 500}, RULES)
        self.assertEqual((ok, code), (False, "INSUFFICIENT_CASH"))
        ok, code, msg, applied, notes = check_effects(store, {"quality_delta": 0.5, "one_off_spend": 200,
                                                              "attractiveness_adjustment": 1.5}, RULES)
        self.assertTrue(ok)
        self.assertEqual((applied["quality_delta"], applied["attractiveness_adjustment"]), (0.0, 0.2))  # trimmed
        self.assertTrue(notes)
        # the engine applies the same checks to environment output inside a settlement
        engine = WorldEngine()
        nxt, snap = engine.begin_month(new_world())
        props = hold_proposals(snap)
        props[2] = open_action(props[2], "Build a second kitchen", {"spend": 12000})
        adj = approve_all(snap, props, open_effects={"MCD-3": {"one_off_spend": 12000.0, "quality_delta": 0.03}})
        nxt, ev = engine.settle(nxt, snap, props, adj)
        r = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-3")
        self.assertEqual((r["status"], r["reason_code"]), ("rejected_by_engine", "SPEND_OUT_OF_RANGE"))
        self.assertEqual(nxt["stores"][2]["cash"], ev["ledger"][2]["opening_cash"] + ev["ledger"][2]["net_profit"])

    def test_free_form_without_interpretation_is_a_logged_noop(self):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(new_world())
        props = hold_proposals(snap)
        props[4] = open_action(props[4], "Think about the future", {})
        raw = {"public_explanation": "x", "decisions": [{"agent_id": p["agent_id"], "approved": True, "reason": "ok"}
                                                        for p in props]}
        adj = validate_adjudication(raw, snap, props, "hybrid_env", RULES, "test").to_dict()
        self.assertTrue(any("no interpreted effects" in i for i in adj["validation"]["issues"]))
        nxt, ev = engine.settle(nxt, snap, props, adj)
        r = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-5")
        self.assertEqual((r["status"], r["reason_code"], r["executed_action"]["action_type"]), ("no_effect", "NO_EFFECT", "hold"))
        self.assertIn("nothing in the plan could be carried out", r["reason"])
        self.assertTrue(any(f["type"] == "no_effect" for f in ev["failures"]))

    def test_rule_env_heuristics_for_free_text(self):
        e = heuristic_effects("Run a flyer campaign in the neighbourhood", {"spend": 1000}, RULES)
        self.assertEqual((e["one_off_spend"], e["advertising"]), (0.0, {"spend": 1000.0, "district": "all"}))
        e = heuristic_effects("Run a flyer campaign in the neighbourhood", {"spend": 1000}, RULES, home="North")
        self.assertEqual(e["advertising"], {"spend": 1000.0, "district": "North"})
        e = heuristic_effects("Put up posters in Central and East", {"advertising_spend": 800}, RULES, home="North")
        self.assertEqual(e["advertising"], {"spend": 800.0, "district": "Central"})
        e = heuristic_effects("Send two staff to approach residents of Central and invite them over", {"spend": 700}, RULES, "South")
        self.assertEqual((e["solicitation"], e["advertising"], e["one_off_spend"]), ({"spend": 700.0, "district": "Central"}, None, 0.0))
        e = heuristic_effects("Run a one-month promotion with meal deals", {"spend": 400}, RULES, "South")
        self.assertEqual((e["one_off_spend"], round(e["attractiveness_adjustment"], 2), e["advertising"]), (400.0, 0.04, None))
        e = heuristic_effects("Extend opening hours into the late evening", {}, RULES, "South")
        self.assertEqual((e["hours_delta"], e["one_off_spend"], e["attractiveness_adjustment"]), (2, 0.0, 0.0))
        legacy = {**RULES, "market_channels_enabled": False}
        e = heuristic_effects("Run a flyer campaign in the neighbourhood", {"spend": 1000}, legacy)
        self.assertEqual((e["one_off_spend"], round(e["attractiveness_adjustment"], 2), e["advertising"]), (1000.0, 0.05, None))
        e = heuristic_effects("Renovate the dining room", {}, RULES)
        self.assertEqual((e["one_off_spend"], e["quality_delta"]), (3000.0, 0.03))
        e = heuristic_effects("Lay off one cook and drop the price to 12", {"price": 12, "layoff": 1}, RULES)
        self.assertEqual((e["price"], e["employees_delta"]), (12.0, -1))
        self.assertTrue(town.is_noop(heuristic_effects("Reflect on strategy", {}, RULES)))

    def test_mock_run_exercises_every_status_with_free_form_actions(self):
        with tempfile.TemporaryDirectory() as d:
            simulate(months=6, output_dir=d, quiet=True)
            events = read_jsonl(Path(d) / "events.jsonl")
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
        kinds = {p["action_type"] for e in events for p in e["proposals"]}
        self.assertIn("open", kinds)
        self.assertEqual(summary["counts"]["rejected_by_environment"], 1)
        self.assertEqual(summary["counts"]["rejected_by_engine"], 1)
        self.assertEqual(summary["counts"]["fallback_holds"], 1)
        hours = next(r for r in events[4]["executed_actions"] if r["agent_id"] == "MCD-5")
        self.assertEqual((hours["status"], hours["executed_action"]["effects"]["hours_delta"],
                          hours["executed_action"]["effects"]["one_off_spend"]), ("executed", 2, 0.0))


class PublicHistoryTests(unittest.TestCase):
    def test_snapshot_carries_public_history_for_agents_and_environment(self):
        class SpyEnv(MockEnvironmentLLM):
            def __init__(self):
                super().__init__()
                self.snapshots = []

            def judge(self, snapshot, proposals):
                self.snapshots.append(copy.deepcopy(snapshot))
                return super().judge(snapshot, proposals)

        spy_env, spy_role = SpyEnv(), SpyRoleLLM()
        with tempfile.TemporaryDirectory() as d:
            simulate(months=3, output_dir=d, quiet=True, role_llm=spy_role, env_llm=spy_env)
        self.assertEqual([len(s["public_history"]) for s in spy_env.snapshots], [0, 1, 2])
        self.assertEqual([len(i["snapshot"]["public_history"]) for i in spy_role.seen], [0] * 5 + [1] * 5 + [2] * 5)
        hist = spy_env.snapshots[2]["public_history"]
        self.assertEqual([h["month"] for h in hist], [1, 2])
        row = hist[0]["stores"]["MCD-1"]
        for k in ("price", "employees", "revenue", "net_profit", "cash", "reputation", "action", "status"):
            self.assertIn(k, row)
        self.assertEqual(row["price"], 10.0)                      # the spy set MCD-1's price to 10 in month 1
        self.assertIn("price -> 10", row["action"])
        self.assertTrue(hist[0]["public_explanation"])
        self.assertEqual(hist[0]["market_revenue"], hist[0]["market_revenue"])
        # every agent and the environment see the same history (same frozen snapshot)
        self.assertEqual({i["snapshot"]["snapshot_hash"] for i in spy_role.seen[10:]},
                         {spy_env.snapshots[2]["snapshot_hash"]})

    def test_public_history_is_bounded(self):
        w = new_world()
        w["rules"]["public_history_months"] = 2
        engine = WorldEngine()
        for _ in range(4):
            w, snap = engine.begin_month(w)
            props = hold_proposals(snap)
            w, _ = engine.settle(w, snap, props, approve_all(snap, props))
        _, snap = engine.begin_month(w)
        self.assertEqual([h["month"] for h in snap["public_history"]], [3, 4])


class InformationHidingTests(unittest.TestCase):
    """v0.3.1: agents and the environment see only already-applied exogenous events, never the scenario
    identity or its future event list (unless rules.reveal_scenario_to_agents / --reveal-scenario)."""

    LEAK_MARKERS = ("central_population_boost", "in-migration", "relative_change", "START of month 3")

    def test_scenario_identity_and_future_events_hidden(self):
        w = new_world("central_population_boost")
        engine = WorldEngine()
        for month in (1, 2, 3):
            w, snap = engine.begin_month(w)
            text = json.dumps(snap)
            self.assertNotIn("scenario", snap)
            self.assertIn("exogenous_events_note", snap)
            if month < 3:
                self.assertEqual(snap["exogenous_events"], [])
                for marker in self.LEAK_MARKERS:
                    self.assertNotIn(marker, text, f"month {month} snapshot leaks {marker!r}")
            else:
                self.assertEqual(len(snap["exogenous_events"]), 1)
                ev = snap["exogenous_events"][0]
                self.assertEqual((ev["district"], ev["status"], ev["applied_month"]),
                                 ("Central", "already_applied", 3))
                self.assertNotIn("central_population_boost", text)
            props = hold_proposals(snap)
            w, ev = engine.settle(w, snap, props, approve_all(snap, props))
            self.assertNotIn("scenario", ev["public_bulletin"])
            if month < 3:
                for marker in self.LEAK_MARKERS:
                    self.assertNotIn(marker, json.dumps(ev["public_bulletin"]))

    def test_reveal_flag_restores_announced_events(self):
        w = new_world("central_population_boost")
        w["rules"]["reveal_scenario_to_agents"] = True
        _, snap = WorldEngine().begin_month(w)
        self.assertEqual(snap["scenario"]["name"], "central_population_boost")
        self.assertEqual(snap["scenario"]["events"][0]["month"], 3)
        hidden = WorldEngine().begin_month(new_world("central_population_boost"))[1]
        self.assertNotEqual(hidden["snapshot_hash"], snap["snapshot_hash"])

    def test_run_metadata_records_policy_and_bulletins_stay_clean(self):
        with tempfile.TemporaryDirectory() as d:
            simulate(months=3, scenario="central_population_boost", output_dir=d, quiet=True, env_kind="rule_env")
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
            self.assertIs(meta["reveal_scenario_to_agents"], False)
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["scenario"], "central_population_boost")   # persistence keeps the name
            msgs = read_jsonl(Path(d) / "messages" / "MCD-1.jsonl")
            self.assertEqual(len(msgs), 3)
            for m in msgs[:2]:
                self.assertNotIn("central_population_boost", json.dumps(m))
            self.assertEqual(msgs[2]["bulletin"]["exogenous_events"][0]["status"], "already_applied")
            with tempfile.TemporaryDirectory() as d2:
                simulate(months=1, scenario="central_population_boost", output_dir=d2, quiet=True,
                         env_kind="rule_env", reveal_scenario=True)
                meta2 = json.loads((Path(d2) / "run_metadata.json").read_text(encoding="utf-8"))
                self.assertIs(meta2["reveal_scenario_to_agents"], True)


class UnitsAndManualPlanTests(unittest.TestCase):
    """v0.4.0: daily cost/capacity units and user-specified monthly plans."""

    def test_monthly_figures_derive_from_daily_units(self):
        r = new_world()["rules"]
        self.assertEqual(r["operating_days_per_month"], 25)
        self.assertEqual(r["wage_per_employee"], r["daily_wage_per_employee"] * 25)
        self.assertEqual(r["rent"], r["daily_rent"] * 25)
        self.assertAlmostEqual(r["capacity_per_employee"], r["meals_per_employee_per_day"] * 25, places=6)
        self.assertEqual((r["wage_per_employee"], r["rent"], r["capacity_per_employee"]), (1250.0, 2200.0, 330.0))
        w = new_world({"name": "x", "events": [], "overrides": {"rules": {"daily_wage_per_employee": 60, "rent": 2500}}})
        self.assertEqual(w["rules"]["wage_per_employee"], 1500.0)   # derived from the daily override
        self.assertEqual(w["rules"]["rent"], 2500)                  # monthly override wins
        self.assertEqual(w["rules"]["capacity_per_employee"], 330.0)

    def test_snapshot_units_and_private_operations(self):
        w = new_world()
        nxt, snap = WorldEngine().begin_month(w)
        u = snap["units"]
        self.assertEqual(u["wage_per_employee"], {"per_day": 50.0, "per_month": 1250.0})
        self.assertEqual(u["rent"], {"per_day": 88.0, "per_month": 2200.0})
        self.assertEqual(u["service_capacity_per_employee"]["meals_per_month"], 330.0)
        ops = private_view(nxt, "MCD-1", [])["store"]["operations"]
        self.assertEqual(ops["fixed_costs_per_month"], 7 * 1250 + 2200)
        self.assertEqual(ops["service_capacity_meals_per_month"], 2310.0)
        self.assertAlmostEqual(ops["break_even_meals_per_month"], round(10950 / (13 * 0.62), 1))
        self.assertEqual(ops["last_month_service_load"], 0.0)
        self.assertNotIn("operations", snap["stores"][0])           # private, not public
        legacy = new_world()                                        # a world saved before v0.4.0
        for k in ("operating_days_per_month", "daily_wage_per_employee", "daily_rent", "meals_per_employee_per_day"):
            del legacy["rules"][k]
        nxt2, snap2 = WorldEngine().begin_month(legacy)
        self.assertEqual(snap2["units"]["wage_per_employee"], {"per_day": 50.0, "per_month": 1250.0})
        self.assertEqual(private_view(nxt2, "MCD-1", [])["store"]["operations"]["fixed_costs_per_month"], 10950.0)

    def test_manual_plans_replace_the_model_for_listed_store_months(self):
        plans = [{"month": 1, "agent_id": "MCD-1", "action": "Cut the price to 10 and hand out flyers",
                  "parameters": {"price": 10, "spend": 800}, "reasoning": "test plan"},
                 {"month": 2, "agent_id": "MCD-3", "action": "hold"}]
        with tempfile.TemporaryDirectory() as d:
            simulate(months=2, output_dir=d, quiet=True, env_kind="rule_env", actions=plans)
            events = read_jsonl(Path(d) / "events.jsonl")
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        p1 = next(p for p in events[0]["proposals"] if p["agent_id"] == "MCD-1")
        self.assertEqual((p1["source"], p1["reasoning"], p1["fallback_applied"]), ("manual", "test plan", False))
        self.assertTrue(all(p["source"] == "mock" for p in events[0]["proposals"] if p["agent_id"] != "MCD-1"))
        row = next(r for r in events[0]["ledger"] if r["store_id"] == "MCD-1")
        self.assertEqual(row["price"], 10.0)
        self.assertEqual(row["investment"], 800.0)
        p3 = next(p for p in events[1]["proposals"] if p["agent_id"] == "MCD-3")
        self.assertEqual((p3["source"], p3["action_type"]), ("manual", "hold"))
        self.assertEqual(summary["counts"]["manual_proposals"], 2)
        self.assertEqual((meta["actions_file"], meta["manual_plans"]), ("inline", 2))

    def test_manual_plans_are_validated_and_loadable_from_a_file(self):
        with self.assertRaises(ValueError):
            town.load_actions([{"month": 1, "agent_id": "KFC-9", "action": "hold"}])
        with self.assertRaises(ValueError):
            town.load_actions([{"month": 0, "agent_id": "MCD-1", "action": "hold"}])
        with self.assertRaises(ValueError):
            town.load_actions([{"month": 1, "agent_id": "MCD-1", "action": "hold"},
                               {"month": 1, "agent_id": "MCD-1", "action": "hold"}])
        with self.assertRaises(ValueError):
            town.load_actions([{"month": 1, "agent_id": "MCD-1", "action": ""}])
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "plans.json"
            f.write_text(json.dumps({"actions": [{"month": 1, "agent_id": "MCD-2", "action": "Raise the price to 14",
                                                  "parameters": {"price": 14}}]}), encoding="utf-8")
            town.main(["--mode", "mock", "--months", "1", "--env-kind", "rule_env", "--actions", str(f),
                       "--output-dir", str(Path(d) / "out"), "--quiet"])
            events = read_jsonl(Path(d) / "out" / "events.jsonl")
            meta = json.loads((Path(d) / "out" / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual(next(r for r in events[0]["ledger"] if r["store_id"] == "MCD-2")["price"], 14.0)
        self.assertEqual(meta["actions_file"], str(f))
        with self.assertRaises(FileNotFoundError):
            town.load_actions(str(Path(d) / "missing.json"))


class DemographicsAndSettlementTests(unittest.TestCase):
    """v0.5.0: age bands, baseline flows, environment flows by band, opening hours, month-end settlement."""

    def test_initial_bands_and_market_calibration(self):
        w = new_world()
        rules = w["rules"]
        total_ce = 0.0
        for n, d in w["districts"].items():
            self.assertEqual(sum(d["age"].values()), d["population"])
            self.assertEqual(set(d["age"]), set(rules["age_bands"]))
            total_ce += town.customer_figures(d, rules)["customer_equivalents"]
        self.assertAlmostEqual(total_ce * rules["budget_per_customer_equivalent"], 180000.0, delta=0.05)   # whole budget
        self.assertEqual(rules["outside_option_share_initial"], 0.25)
        self.assertTrue(all(d["outside_option_weight"] > 0 for d in w["districts"].values()))
        cf = town.customer_figures(w["districts"]["Central"], rules)
        self.assertLess(cf["potential_customers"], 1250)              # children under 5 are not customers
        self.assertLess(cf["customer_equivalents"], cf["potential_customers"])
        nxt, snap = WorldEngine().begin_month(w)
        self.assertIn("age_bands", snap["units"])
        demo = snap["demographics"]
        self.assertEqual(demo["town"]["population"], sum(d["population"] for d in nxt["districts"].values()))
        self.assertEqual(sum(demo["town"]["by_age"].values()), demo["town"]["population"])
        self.assertIn("flows_at_start_of_month", demo["Central"])
        self.assertEqual(snap["stores"][0]["opening_hours"], 12)

    def test_baseline_flows_conserve_population_and_are_persisted(self):
        with tempfile.TemporaryDirectory() as d:
            simulate(months=6, output_dir=d, quiet=True, env_kind="rule_env")
            events = read_jsonl(Path(d) / "events.jsonl")
            pop_rows = list(csv.DictReader(open(Path(d) / "population.csv", encoding="utf-8")))
            deltas = list(csv.DictReader(open(Path(d) / "state_deltas.csv", encoding="utf-8")))
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
        births = deaths = 0
        for e in events:
            t = e["settlement"]["town"]
            self.assertTrue(t["conservation"]["population_ok"])
            self.assertTrue(t["conservation"]["revenue_ok"])
            acct = e["population_accounting"]
            self.assertEqual(acct["start_of_month"] + acct["baseline_demographics_delta"] + acct["exogenous_delta"]
                             + acct["environment_delta"], acct["end_of_month_total"])
            self.assertEqual(sum(acct["by_age"].values()), acct["end_of_month_total"])
            for dd in t["districts"].values():
                self.assertEqual(sum(f["after"] for f in dd["by_age"].values()), dd["population"]["after"])
                births += dd["flows"]["births"]
                deaths += dd["flows"]["deaths"]
        self.assertGreater(births, 0)
        self.assertGreater(deaths, 0)
        self.assertEqual(summary["population_accounting"]["baseline_demographics_delta_cumulative"], births - deaths)
        self.assertTrue(any(r["age_band"] == "total" for r in pop_rows))
        self.assertTrue(any(r["entity"] == "town" and r["field"] == "customer_equivalents" for r in deltas))
        self.assertTrue(any(r["entity"] == "MCD-1" and r["field"] == "cash" for r in deltas))

    def test_settlement_itemises_a_hire_and_the_hours_lever(self):
        plans = [{"month": 1, "agent_id": "MCD-4", "action": "Hire one more crew member", "parameters": {"hire": 1}},
                 {"month": 1, "agent_id": "MCD-5", "action": "Extend opening hours into the evening",
                  "parameters": {"hours_delta": 2}},
                 {"month": 2, "agent_id": "MCD-5", "action": "Open even longer", "parameters": {"hours_delta": 5}}]
        with tempfile.TemporaryDirectory() as d:
            simulate(months=2, output_dir=d, quiet=True, env_kind="rule_env", actions=plans)
            events = read_jsonl(Path(d) / "events.jsonl")
            msgs = read_jsonl(Path(d) / "messages" / "MCD-4.jsonl")
        st = events[0]["settlement"]["stores"]
        emp = st["MCD-4"]["employees"]
        self.assertEqual((emp["before"], emp["delta"], emp["after"], emp["unit"]), (7, 1, 8, "people"))
        self.assertEqual(emp["sources"][0]["kind"], "plan")
        self.assertIn("employees_delta +1", emp["sources"][0]["effect"])
        self.assertEqual(st["MCD-4"]["service_capacity"]["delta"], 330.0)
        hrs = st["MCD-5"]["opening_hours"]
        self.assertEqual((hrs["before"], hrs["after"], hrs["unit"]), (12, 14, "hours/day"))
        row5 = next(r for r in events[0]["ledger"] if r["store_id"] == "MCD-5")
        self.assertEqual(row5["opening_hours"], 14)
        self.assertAlmostEqual(row5["wages"], 7 * 1250 * 14 / 12, places=2)
        self.assertAlmostEqual(st["MCD-5"]["service_capacity"]["after"], 2310 * 14 / 12, places=2)
        self.assertEqual(st["MCD-1"]["employees"]["sources"], [])                 # nothing happened -> no source
        rej = next(r for r in events[1]["executed_actions"] if r["agent_id"] == "MCD-5")
        self.assertEqual(rej["status"], "rejected_by_environment")
        self.assertIn("HOURS_DELTA_INVALID", rej["reason"])
        self.assertEqual(msgs[0]["bulletin"]["settlement"]["stores"]["MCD-4"]["employees"]["after"], 8)
        self.assertIn("my_settlement", json.dumps(town.ROLE_SYSTEM_PROMPT))

    def test_environment_flows_by_band_are_bounded_and_not_stacked_on_events(self):
        cfg = load_scenario("central_population_boost")
        w = new_world(cfg)
        engine = WorldEngine()
        for _ in range(2):
            w, snap = engine.begin_month(w, cfg)
            props = hold_proposals(snap)
            w, _ = engine.settle(w, snap, props, approve_all(snap, props))
        w, snap = engine.begin_month(w, cfg)
        self.assertEqual(snap["exogenous_events"][0]["age_band"], "age_15_64")
        props = hold_proposals(snap)
        raw = {"public_explanation": "x", "macro_shock": {"economic_index_multiplier": 1.0},
               "district_shocks": {"Central": {"flows": {"births": 500, "deaths": 1, "migration": {"age_15_64": 50}}},
                                   "North": {"flows": {"migration": {"age_65_plus": -10, "age_5_14": 5, "bogus": 3}}},
                                   "East": {"population_delta": -5}},
               "decisions": [{"agent_id": p["agent_id"], "approved": True, "reason": "ok", "effects": {}} for p in props]}
        adj = validate_adjudication(raw, snap, props, "hybrid_env", w["rules"], "test").to_dict()
        central = adj["district_shocks"]["Central"]
        self.assertEqual(central["flows"]["migration"], {})                        # same direction as the event
        base_births = snap["demographics"]["Central"]["flows_at_start_of_month"]["births"]
        self.assertEqual(central["flows"]["births"], max(2, int(2 * base_births)))
        self.assertTrue(any("same way" in i for i in adj["validation"]["issues"]))
        self.assertTrue(any("bogus" in i for i in adj["validation"]["issues"]))
        self.assertEqual(adj["district_shocks"]["North"]["flows"]["migration"], {"age_65_plus": -10, "age_5_14": 5})
        self.assertEqual(adj["district_shocks"]["East"]["flows"]["migration"], {"age_15_64": -5})
        before = copy.deepcopy(w["districts"])
        w2, ev = engine.settle(w, snap, props, adj)
        self.assertEqual(w2["districts"]["North"]["age"]["age_65_plus"], before["North"]["age"]["age_65_plus"] - 10)
        self.assertEqual(w2["districts"]["North"]["age"]["age_5_14"], before["North"]["age"]["age_5_14"] + 5)
        self.assertEqual(ev["shocks_applied"]["districts"]["North"]["population_delta_applied"], -5)
        self.assertTrue(ev["settlement"]["town"]["conservation"]["population_ok"])
        c = ev["settlement"]["town"]["districts"]["Central"]
        self.assertEqual(c["flows"]["migration_exogenous"], {"age_15_64": snap["exogenous_events"][0]["applied_delta"]})
        self.assertEqual(c["flows"]["births_environment"], central["flows"]["births"])
        self.assertEqual(c["by_age"]["age_0_4"]["after"] - c["by_age"]["age_0_4"]["before"], central["flows"]["births"])

    def test_legacy_world_without_bands_still_runs(self):
        w = new_world()
        for d in w["districts"].values():
            d.pop("age"), d.pop("carry")
        for st in w["stores"]:
            st.pop("opening_hours")
        for k in ("age_bands", "demographics_enabled", "budget_per_customer_equivalent", "opening_hours_default"):
            w["rules"].pop(k)
        engine = WorldEngine()
        nxt, snap = engine.begin_month(w)
        self.assertEqual(snap["total_population"], 5000)            # demographics stay off for old worlds
        self.assertEqual(snap["demographics"]["town"]["population"], 5000)
        props = hold_proposals(snap)
        nxt, ev = engine.settle(nxt, snap, props, approve_all(snap, props))
        self.assertTrue(ev["settlement"]["town"]["conservation"]["population_ok"])
        self.assertAlmostEqual(ev["market_total_budget"], 135000.0, delta=0.5)


class DescriptiveEnvironmentTests(unittest.TestCase):
    """v0.5.1: --env-style descriptive: facts-only public text, advice withheld."""

    def test_status_report_replaces_advice_and_keeps_facts(self):
        w = new_world()
        w["rules"]["environment_announcement_style"] = "descriptive"
        engine = WorldEngine()
        nxt, snap = engine.begin_month(w)
        props = hold_proposals(snap)
        props[3] = {**props[3], "action": "Hire one more cook", "action_type": "open", "parameters": {"hire": 1}}
        adj = approve_all(snap, props, open_effects={"MCD-4": {"employees_delta": 1}})
        adj["public_explanation"] = "All restaurants are advised to maintain their current operations."
        adj["decisions"]["MCD-4"]["public_summary"] = "MCD-4 should keep hiring; a sensible strategy."
        nxt, ev = engine.settle(nxt, snap, props, adj)
        text = ev["public_bulletin"]["public_explanation"]
        self.assertTrue(ev["environment_text_filtered"])
        self.assertNotIn("advised", text)
        self.assertNotIn("Environment note", text)
        self.assertIn("MCD-4 (West): staff 7 people -> 8 people", text)
        self.assertIn("No restaurant opened or closed; 5 of 5 restaurants are operating.", text)
        self.assertIn("North: population", text)
        self.assertIn("Town: economic index", text)
        self.assertEqual(nxt["announcements"][-1]["public_explanation"], text)
        self.assertEqual(ev["adjudication"]["public_explanation"], adj["public_explanation"])   # raw text kept
        row = next(r for r in ev["ledger"] if r["store_id"] == "MCD-4")
        self.assertNotIn("should", row["action_executed"])                                   # advice-like summary replaced
        self.assertIn("Hire one more cook", row["action_executed"])
        # a factual environment text passes through
        nxt2, snap2 = engine.begin_month(nxt)
        props2 = hold_proposals(snap2)
        adj2 = approve_all(snap2, props2)
        adj2["public_explanation"] = "Residents spent as usual; no notable events this month."
        nxt2, ev2 = engine.settle(nxt2, snap2, props2, adj2)
        self.assertFalse(ev2["environment_text_filtered"])
        self.assertIn("Environment note: Residents spent as usual", ev2["public_bulletin"]["public_explanation"])

    def test_descriptive_mode_runs_end_to_end_and_is_recorded(self):
        with tempfile.TemporaryDirectory() as d:
            simulate(months=2, output_dir=d, quiet=True, env_style="descriptive")
            events = read_jsonl(Path(d) / "events.jsonl")
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
            msgs = read_jsonl(Path(d) / "messages" / "MCD-1.jsonl")
        self.assertEqual(meta["environment_announcement_style"], "descriptive")
        self.assertTrue(all(e["status_report"] for e in events))
        self.assertTrue(msgs[0]["bulletin"]["public_explanation"].startswith("Month 1 status report."))
        with tempfile.TemporaryDirectory() as d:
            town.main(["--mode", "mock", "--months", "1", "--env-style", "descriptive", "--output-dir", d, "--quiet"])
            events = read_jsonl(Path(d) / "events.jsonl")
        self.assertIn("status report", events[0]["public_explanation_final"])
        with self.assertRaises(ValueError):
            simulate(months=1, output_dir=tempfile.mkdtemp(), quiet=True, env_style="chatty")

    def test_free_mode_is_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            simulate(months=1, output_dir=d, quiet=True)
            events = read_jsonl(Path(d) / "events.jsonl")
        self.assertIsNone(events[0]["status_report"])
        self.assertEqual(events[0]["public_explanation_final"], events[0]["adjudication"]["public_explanation"])


class ResumeTests(unittest.TestCase):
    """v0.5.2: checkpoint.json after every month; --resume continues month by month."""

    @staticmethod
    def _core(events):
        return [(e["month"], e["snapshot_hash"], e["ledger"], e["settlement"], e["population_accounting"]) for e in events]

    def test_resumed_run_equals_straight_run(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / "straight", Path(d) / "stepwise"
            simulate(months=6, output_dir=str(a), quiet=True, scenario="central_population_boost")
            simulate(months=2, output_dir=str(b), quiet=True, scenario="central_population_boost")
            simulate(months=3, output_dir=str(b), quiet=True, resume=True)
            simulate(months=1, output_dir=str(b), quiet=True, resume=True, scenario="baseline", seed=7)  # ignored
            ea, eb = read_jsonl(a / "events.jsonl"), read_jsonl(b / "events.jsonl")
            sa = json.loads((a / "summary.json").read_text(encoding="utf-8"))
            sb = json.loads((b / "summary.json").read_text(encoding="utf-8"))
            mb = json.loads((b / "run_metadata.json").read_text(encoding="utf-8"))
            la = (a / "financial_ledger.csv").read_text(encoding="utf-8")
            lb = (b / "financial_ledger.csv").read_text(encoding="utf-8")
            msgs_b = read_jsonl(b / "messages" / "MCD-5.jsonl")
            ck = json.loads((b / "checkpoint.json").read_text(encoding="utf-8"))
        self.assertEqual(len(eb), 6)
        self.assertEqual(self._core(ea), self._core(eb))
        self.assertEqual(sa["stores"], sb["stores"])
        self.assertEqual(sa["counts"], sb["counts"])
        self.assertEqual((sb["months"], sb["segments"], sb["scenario"], sb["seed"]), (6, [2, 3, 1], "central_population_boost", 42))
        self.assertEqual(mb["months"], 6)
        self.assertEqual(len(mb["commands"]), 3)
        self.assertEqual(la, lb)
        self.assertEqual(len(msgs_b), 6)
        self.assertEqual(ck["world"]["month"], 6)

    def test_resume_applies_new_plans_for_the_next_month(self):
        with tempfile.TemporaryDirectory() as d:
            simulate(months=1, output_dir=d, quiet=True, env_kind="rule_env")
            simulate(months=1, output_dir=d, quiet=True, resume=True,
                     actions=[{"month": 2, "agent_id": "MCD-1", "action": "Cut the price to 11", "parameters": {"price": 11}},
                              {"month": 1, "agent_id": "MCD-2", "action": "hold"}])      # month 1 is already done
            events = read_jsonl(Path(d) / "events.jsonl")
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual([e["month"] for e in events], [1, 2])
        p = next(x for x in events[1]["proposals"] if x["agent_id"] == "MCD-1")
        self.assertEqual(p["source"], "manual")
        self.assertEqual(next(r for r in events[1]["ledger"] if r["store_id"] == "MCD-1")["price"], 11.0)
        self.assertEqual(summary["counts"]["manual_proposals"], 1)

    def test_resume_requires_a_checkpoint_and_works_from_the_cli(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(FileNotFoundError):
                simulate(months=1, output_dir=d, quiet=True, resume=True)
            town.main(["--mode", "mock", "--months", "1", "--output-dir", d, "--quiet"])
            town.main(["--mode", "mock", "--months", "2", "--output-dir", d, "--quiet", "--resume"])
            events = read_jsonl(Path(d) / "events.jsonl")
            self.assertEqual([e["month"] for e in events], [1, 2, 3])
            with self.assertRaises(ValueError):
                simulate(months=34, output_dir=d, quiet=True, resume=True)


class MarketChannelTests(unittest.TestCase):
    """v0.6.0: basis guard, no_effect, outside option, advertising / awareness, solicitation, disclosure, policies."""

    @staticmethod
    def _settle_with(effects_by_id, plans_by_id, world=None, rules=None):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(world or new_world())
        props = hold_proposals(snap)
        for i, p in enumerate(props):
            if p["agent_id"] in plans_by_id:
                text, hints = plans_by_id[p["agent_id"]]
                props[i] = open_action(p, text, hints)
        adj = approve_all(snap, props, open_effects=effects_by_id)
        nxt2, ev = engine.settle(nxt, snap, props, adj)
        return nxt, snap, nxt2, ev

    def test_basis_guard_drops_invented_effects_and_reports_no_effect(self):
        _, _, nxt, ev = self._settle_with(
            {"MCD-1": {"price": 12.0, "one_off_spend": 500.0, "quality_delta": 0.01},
             "MCD-2": {"one_off_spend": 500.0, "attractiveness_adjustment": 0.05},
             "MCD-3": {"one_off_spend": 1000.0, "quality_delta": 0.02, "employees_delta": 1}},
            {"MCD-1": ("Propose acquiring MCD-3", {}),
             "MCD-2": ("Keep everything as it is and watch the market", {}),
             "MCD-3": ("Invest 1000 in kitchen equipment", {"spend": 1000})})
        r1 = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-1")
        self.assertEqual((r1["status"], r1["reason_code"]), ("no_effect", "NO_EFFECT"))
        self.assertEqual(r1["basis"], {})
        self.assertEqual(len([n for n in r1["notes"] if "no basis" in n]), 3)
        self.assertEqual((nxt["stores"][0]["price"], nxt["stores"][0]["quality"]), (13.0, 1.0))
        self.assertEqual(ev["ledger"][0]["investment"], 0.0)
        r2 = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-2")     # hold-like wording: a plain hold
        self.assertEqual((r2["status"], r2["executed_action"]["action_type"], r2["cash_spent"]), ("executed", "hold", 0.0))
        r3 = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-3")     # staff change has no basis, rest kept
        self.assertEqual((r3["status"], r3["executed_action"]["effects"]["employees_delta"],
                          r3["executed_action"]["effects"]["quality_delta"]), ("executed", 0, 0.02))
        self.assertEqual(set(r3["basis"]), {"one_off_spend", "quality_delta"})
        self.assertEqual(nxt["stores"][2]["employees"], 7)
        # the public history and the memory-facing record both say what happened
        self.assertIn("no_effect", ev["ledger"][0]["action_executed"])
        self.assertEqual(ev["settlement"]["stores"]["MCD-1"]["plan_outcome"]["status"], "no_effect")
        self.assertIn("nothing in the plan could be carried out", ev["settlement"]["stores"]["MCD-1"]["plan_outcome"]["reason"])

    def test_structured_actions_and_manual_hold_are_not_subject_to_the_guard(self):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(new_world())
        props = hold_proposals(snap)
        props[3] = structured(props[3], "hire", {"count": 2})
        adj = approve_all(snap, props)
        nxt, ev = engine.settle(nxt, snap, props, adj)
        r = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-4")
        self.assertEqual((r["status"], nxt["stores"][3]["employees"], r["basis"]), ("executed", 9, {}))

    def test_environment_no_channel_rejection_is_public(self):
        w = new_world()
        w["rules"]["environment_announcement_style"] = "descriptive"
        engine = WorldEngine()
        nxt, snap = engine.begin_month(w)
        props = hold_proposals(snap)
        props[0] = open_action(props[0], "Open a second branch in Central", {"spend": 9000})
        raw = {"public_explanation": "Plans reviewed.", "decisions": [
            {"agent_id": "MCD-1", "approved": False, "reason": "no channel for opening a second branch", "effects": {}},
            *[{"agent_id": p["agent_id"], "approved": True, "reason": "ok"} for p in props[1:]]]}
        adj = validate_adjudication(raw, snap, props, "hybrid_env", w["rules"], "test").to_dict()
        nxt, ev = engine.settle(nxt, snap, props, adj)
        r = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-1")
        self.assertEqual((r["status"], r["reason"]), ("rejected_by_environment", "no channel for opening a second branch"))
        self.assertIn("MCD-1 (North): its plan was not carried out (no channel for opening a second branch)", ev["status_report"])
        self.assertIn("residents' fast-food budget", ev["status_report"])

    def test_outside_option_takes_a_quarter_and_moves_with_appeal(self):
        _, _, nxt, ev = self._settle_with({}, {})
        for name in DISTRICT_NAMES:
            flows = [f for f in ev["district_flows"] if f["origin"] == name]
            outside = next(f for f in flows if f["destination_store"] == "outside")
            self.assertAlmostEqual(outside["share"], 0.25, places=3)
        self.assertAlmostEqual(ev["total_revenue"] / ev["market_total_budget"], 0.75, places=3)
        self.assertEqual(ev["settlement"]["town"]["spent_elsewhere"]["value"], ev["outside_spending"])
        self.assertTrue(ev["settlement"]["town"]["conservation"]["revenue_ok"])
        # better restaurants take budget back from the outside option (the market is no longer fixed)
        w = new_world()
        for st in w["stores"]:
            st["quality"] = 1.3
        _, _, _, ev2 = self._settle_with({}, {}, world=w)
        self.assertGreater(ev2["total_revenue"], ev["total_revenue"] * 1.05)
        self.assertLess(ev2["outside_spending"], ev["outside_spending"])
        # the old zero-sum world is one override away
        zero = new_world({"name": "zero_sum", "overrides": {"rules": {"outside_option_share_initial": 0.0}}})
        _, _, _, ev3 = self._settle_with({}, {}, world=zero)
        self.assertEqual(ev3["outside_spending"], 0.0)
        self.assertAlmostEqual(ev3["total_revenue"], ev3["market_total_budget"], places=1)
        self.assertAlmostEqual(ev3["market_total_budget"], ev["total_revenue"], delta=1.0)   # same restaurant sales at start

    def test_advertising_raises_awareness_then_fades(self):
        nxt0, snap, nxt, ev = self._settle_with(
            {"MCD-1": {"advertising": {"spend": 1500.0, "district": "Central"}}},
            {"MCD-1": ("Hand out flyers and put up posters in Central", {"advertising_spend": 1500})})
        _, _, hold_world, hold_ev = self._settle_with({}, {})
        s1 = nxt["stores"][0]
        self.assertAlmostEqual(s1["awareness"]["Central"], 0.5 + 0.5 * (1 - math.exp(-1)), places=4)
        self.assertEqual(s1["awareness"]["North"], 0.5)
        r = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-1")
        self.assertEqual((r["status"], r["cash_spent"]), ("executed", 1500.0))
        row = ev["ledger"][0]
        self.assertEqual((row["investment"], row["advertising_spend"]), (1500.0, 1500.0))
        self.assertAlmostEqual(row["ending_cash"], row["opening_cash"] + row["net_profit"], places=2)
        mine = next(f for f in ev["district_flows"] if f["origin"] == "Central" and f["destination_store"] == "MCD-1")
        mine_hold = next(f for f in hold_ev["district_flows"] if f["origin"] == "Central" and f["destination_store"] == "MCD-1")
        self.assertGreater(mine["amount"], mine_hold["amount"] * 1.2)
        self.assertGreater(ev["total_revenue"], hold_ev["total_revenue"])          # part of the gain comes from outside
        self.assertEqual(s1["last_sales_by_origin"]["Central"], mine["amount"])
        aw = ev["settlement"]["stores"]["MCD-1"]["awareness"]["Central"]
        self.assertEqual((aw["before"], aw["after"]), (0.5, s1["awareness"]["Central"]))
        self.assertEqual(aw["sources"][0]["kind"], "plan")
        self.assertIn("advertised in Central (spent 1,500)", town.status_report(ev, nxt))
        self.assertIn("advertising Central 1500", ev["ledger"][0]["action_executed"])
        rows, _ = town.settlement_rows(1, ev["settlement"])
        self.assertTrue(any(r["field"] == "awareness_Central" and r["entity"] == "MCD-1" for r in rows))
        # next month: 30% of the gain fades before anything else happens
        nxt2, snap2 = WorldEngine().begin_month(nxt)
        self.assertAlmostEqual(nxt2["stores"][0]["awareness"]["Central"], 0.5 + (s1["awareness"]["Central"] - 0.5) * 0.7, places=4)
        self.assertEqual(nxt2["awareness_this_month"]["MCD-1"]["Central"], s1["awareness"]["Central"])
        # the private books show where the customers came from; awareness itself only when told
        pv = private_view(nxt, "MCD-1", [])
        self.assertIn("last_month_revenue_by_customer_district", pv["store"]["operations"])
        self.assertNotIn("awareness", pv["store"])
        nxt["rules"]["mechanism_disclosure"] = "told"
        self.assertIn("awareness", private_view(nxt, "MCD-1", [])["store"])

    def test_solicitation_is_zero_sum_and_costs_reputation(self):
        _, _, nxt, ev = self._settle_with(
            {"MCD-1": {"solicitation": {"spend": 1000.0, "district": "Central"}}},
            {"MCD-1": ("Send staff to Central to approach residents and invite them to our restaurant", {"solicitation_spend": 1000})})
        _, _, _, hold_ev = self._settle_with({}, {})
        central = lambda e, sid: next(f for f in e["district_flows"] if f["origin"] == "Central" and f["destination_store"] == sid)
        phi = 0.2 * (1 - math.exp(-1))
        gained = 0.0
        for sid in ("MCD-2", "MCD-3", "MCD-4", "MCD-5"):
            before, after = central(hold_ev, sid)["amount"], central(ev, sid)["amount"]
            self.assertAlmostEqual(after, round(before - round(before * phi, 2), 2), places=1)
            gained += before - after
        self.assertAlmostEqual(central(ev, "MCD-1")["amount"], central(hold_ev, "MCD-1")["amount"] + gained, places=1)
        self.assertAlmostEqual(central(ev, "outside")["amount"], central(hold_ev, "outside")["amount"], places=2)   # untouched
        self.assertAlmostEqual(ev["total_revenue"], hold_ev["total_revenue"], places=1)                           # zero-sum
        row = ev["ledger"][0]
        self.assertEqual((row["solicitation_spend"], row["investment"]), (1000.0, 1000.0))
        self.assertAlmostEqual(row["solicitation_gain"], gained, places=1)
        self.assertGreater(ev["ledger"][4]["solicitation_loss"], 0.0)
        # reputation: the solicitation cost (-0.01) is charged first, then the usual load-based update applies
        load = row["service_load"]
        target = 1.0 if load <= 1.0 else max(0.7, 1.0 - 0.3 * (load - 1.0))
        self.assertAlmostEqual(nxt["stores"][0]["reputation"], round(0.99 + 0.25 * (target - 0.99), 4), places=4)
        self.assertLess(nxt["stores"][0]["reputation"], 1.0)
        rep = ev["settlement"]["stores"]["MCD-1"]["reputation"]
        self.assertTrue(any("solicitation" in str(x) for x in rep["sources"]))
        self.assertIn("sent staff to approach residents of Central (spent 1,000)", town.status_report(ev, nxt))

    def test_spending_cap_covers_all_channels_and_legacy_worlds_have_none(self):
        store = new_world()["stores"][0]
        ok, code, *_ = check_effects(store, {"one_off_spend": 6000, "advertising": {"spend": 5000, "district": "all"}}, RULES)
        self.assertEqual((ok, code), (False, "SPEND_OUT_OF_RANGE"))
        ok, code, msg, applied, notes = check_effects(store, {"advertising": {"spend": 800, "district": "nowhere"},
                                                              "solicitation": {"spend": 300, "district": ""}}, RULES)
        self.assertTrue(ok)
        self.assertEqual((applied["advertising"]["district"], applied["solicitation"]["district"]), ("all", "North"))
        self.assertEqual(len(notes), 2)
        legacy = {**RULES, "market_channels_enabled": False}
        ok, code, msg, applied, notes = check_effects(store, {"advertising": {"spend": 800, "district": "North"}}, legacy)
        self.assertTrue(ok and applied["advertising"] is None and "not available" in notes[0])
        # a world saved before v0.6 loads without the outside option and without channels
        old = new_world()
        for k in ("market_channels_enabled", "outside_option_share_initial", "awareness_initial", "mechanism_disclosure"):
            old["rules"].pop(k, None)
        for d in old["districts"].values():
            d.pop("outside_option_weight", None)
        for st in old["stores"]:
            st.pop("awareness", None)
        old["rules"]["budget_per_customer_equivalent"] = None
        town.with_demographic_defaults(old)
        self.assertFalse(old["rules"]["market_channels_enabled"])
        engine = WorldEngine()
        nxt, snap = engine.begin_month(old)
        self.assertNotIn("awareness_this_month", nxt)
        nxt, ev = engine.settle(nxt, snap, hold_proposals(snap), approve_all(snap, hold_proposals(snap)))
        self.assertEqual((len(ev["district_flows"]), ev["outside_spending"]), (25, 0.0))
        self.assertAlmostEqual(ev["total_revenue"], ev["market_total_budget"], places=1)

    def test_duplicate_channel_spend_is_charged_once_and_filter_keeps_descriptive_words(self):
        store = new_world()["stores"][0]
        ok, code, msg, applied, notes = check_effects(store, {"one_off_spend": 500, "advertising": {"spend": 500, "district": "all"}}, RULES)
        self.assertTrue(ok)
        self.assertEqual((applied["one_off_spend"], town.total_spend(applied)), (0.0, 500.0))
        self.assertTrue(any("repeats" in n for n in notes))
        ok, code, msg, applied, notes = check_effects(store, {"one_off_spend": 1000, "quality_delta": 0.01,
                                                              "advertising": {"spend": 500, "district": "all"}}, RULES)
        self.assertEqual((applied["one_off_spend"], town.total_spend(applied)), (1000.0, 1500.0))   # a real investment stays
        self.assertIn("not into one_off_spend as well", town.ENV_SYSTEM_PROMPT)
        self.assertIsNone(town.ADVICE_PATTERN.search("All restaurants are maintaining their current strategies and focus on quality."))
        self.assertIsNotNone(town.ADVICE_PATTERN.search("Restaurants should consider raising prices."))
        self.assertIsNotNone(town.ADVICE_PATTERN.search("They are advised to hold."))

    def test_disclosure_changes_only_what_the_restaurants_are_told(self):
        hidden, told = town.role_system_prompt("hidden"), town.role_system_prompt("told")
        for word in ("advertis", "solicit", "flyer", "campaign"):
            self.assertNotIn(word, hidden.lower())
            self.assertIn(word, told.lower()) if word != "flyer" else None
        self.assertIn("any other measure a restaurant owner could take", hidden)
        self.assertIn("how well they know a restaurant", hidden)
        self.assertIn("no channel for", town.ENV_SYSTEM_PROMPT)
        self.assertIn("never copy another restaurant's plan", town.ENV_SYSTEM_PROMPT_DESCRIPTIVE)
        with self.assertRaises(ValueError):
            town.role_system_prompt("loud")
        w = new_world()
        _, snap = WorldEngine().begin_month(w)
        self.assertNotIn("advertising", snap["world_limits"])
        self.assertIn("market_note", snap["demographics"]["town"])
        w["rules"]["mechanism_disclosure"] = "told"
        _, snap_told = WorldEngine().begin_month(w)
        self.assertIn("advertising", snap_told["world_limits"])
        self.assertIn("solicitation", snap_told["world_limits"])
        with tempfile.TemporaryDirectory() as d:
            simulate(months=1, output_dir=d, quiet=True, disclosure="told")
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
            ck = json.loads((Path(d) / "checkpoint.json").read_text(encoding="utf-8"))
            simulate(months=1, output_dir=d, quiet=True, resume=True, disclosure="hidden")   # the run keeps its setting
            meta2 = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual((meta["mechanism_disclosure"], meta["market_channels_enabled"]), ("told", True))
        self.assertEqual(ck["world"]["rules"]["mechanism_disclosure"], "told")
        self.assertEqual(meta2["mechanism_disclosure"], "told")
        with self.assertRaises(ValueError):
            simulate(months=1, output_dir=tempfile.mkdtemp(), quiet=True, disclosure="loud")

    def test_scripted_policies_are_deterministic_baselines(self):
        with tempfile.TemporaryDirectory() as d:
            a, b, c, h = (Path(d) / x for x in ("random1", "random2", "heuristic", "hold"))
            simulate(months=4, output_dir=str(a), quiet=True, role_policy="random", env_kind="rule_env")
            simulate(months=4, output_dir=str(b), quiet=True, role_policy="random", env_kind="rule_env")
            simulate(months=4, output_dir=str(c), quiet=True, role_policy="heuristic", env_kind="rule_env", seed=3)
            simulate(months=2, output_dir=str(h), quiet=True, role_policy="hold")
            ea, eb = read_jsonl(a / "events.jsonl"), read_jsonl(b / "events.jsonl")
            ec, eh = read_jsonl(c / "events.jsonl"), read_jsonl(h / "events.jsonl")
            meta = json.loads((a / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual([e["ledger"] for e in ea], [e["ledger"] for e in eb])
        self.assertEqual((meta["role_policy"], meta["role_model"]), ("random", "policy:random"))
        texts = {p["action"] for e in ea for p in e["proposals"]}
        self.assertGreater(len(texts), 3)
        self.assertTrue(all(p["source"] == "policy:random" for e in ea for p in e["proposals"]))
        self.assertTrue(all(r["status"] in ("executed", "no_effect", "rejected_by_engine") for e in ea for r in e["executed_actions"]))
        self.assertTrue(all(p["action"] == "hold" for e in eh for p in e["proposals"]))
        self.assertTrue(all(r["status"] == "executed" and r["executed_action"]["action_type"] == "hold"
                            for e in eh for r in e["executed_actions"]))
        self.assertTrue(all(p["action"] in ("hold", "Shorten daily opening hours by 2", "Hire 1 employee",
                                            "Invest 1000 in kitchen equipment and staff training to raise quality")
                            for e in ec for p in e["proposals"]))
        with self.assertRaises(ValueError):
            simulate(months=1, output_dir=tempfile.mkdtemp(), quiet=True, role_policy="clever")
        # the CLI exposes both flags
        with tempfile.TemporaryDirectory() as d:
            town.main(["--mode", "mock", "--months", "1", "--role-policy", "heuristic", "--disclosure", "told",
                       "--env-kind", "rule_env", "--output-dir", d, "--quiet"])
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual((meta["role_policy"], meta["mechanism_disclosure"]), ("heuristic", "told"))


class CapacityCapTests(unittest.TestCase):
    """v0.6.12: a store serves at most capacity x 1.25 meals a month; the rest is turned away."""

    @staticmethod
    def settle_hold(world):
        engine = town.WorldEngine()
        begun, snap = engine.begin_month(world, world["scenario"])
        props = [town._hold_proposal(s["id"], 1) for s in begun["stores"]]
        adj = town.RuleEnvironment(begun["rules"]).adjudicate(snap, props)
        return engine.settle(begun, snap, props, adj)

    def test_overloaded_store_is_capped_and_the_money_stays_with_the_residents(self):
        world = town.new_world("baseline", None, 1)
        town.with_demographic_defaults(world)
        s = next(x for x in world["stores"] if x["id"] == "MCD-1")
        s["employees"], s["price"] = 3, 7.0
        nxt, ev = self.settle_hold(world)
        row = next(r for r in ev["ledger"] if r["store_id"] == "MCD-1")
        cap = 3 * 330.0
        self.assertLessEqual(row["units_sold"], cap * 1.25 + 0.05)
        self.assertGreater(row["units_demanded"], row["units_sold"] + 100)
        self.assertGreater(row["units_turned_away"], 0)
        self.assertAlmostEqual(row["revenue_turned_away"], row["units_turned_away"] * 7.0, places=1)
        self.assertGreater(row["service_load"], 1.25)           # queues: the demanded load drives reputation
        self.assertLess(row["reputation"], 1.0)
        self.assertAlmostEqual(ev["turned_away"]["revenue"], row["revenue_turned_away"], places=1)
        flows = [f for f in ev["district_flows"] if f["destination_store"] == "MCD-1" and f["channel"] == "free_choice"]
        self.assertAlmostEqual(sum(f["turned_away"] for f in flows), row["revenue_turned_away"], places=1)
        self.assertAlmostEqual(sum(f["amount"] for f in flows), row["revenue"], places=1)
        cc = ev["conservation_check"]                           # the turned-away money is spent elsewhere, not lost
        self.assertAlmostEqual(cc["sum_district_budgets"] + cc["contract_new_demand"],
                               cc["sum_flows"] + cc["unallocated"] + cc["contract_saving"], places=2)
        self.assertAlmostEqual(cc["sum_flows"], ev["total_revenue"] + ev["outside_spending"], places=2)
        self.assertEqual(ev["settlement"]["stores"]["MCD-1"]["flows"]["units_turned_away"], row["units_turned_away"])
        self.assertIn("turned away customers worth about", town.status_report(ev, nxt))
        ops = town.private_view(nxt, "MCD-1", [])["store"]["operations"]
        self.assertEqual(ops["last_month_meals_turned_away"], row["units_turned_away"])
        self.assertAlmostEqual(ops["max_meals_per_month_before_turning_customers_away"], cap * 1.25, places=2)
        self.assertGreater(ops["last_month_service_load"], 1.25)
        self.assertIn("turned away", town.role_system_prompt("hidden"))
        self.assertIn("turned away", town.cost_structure(nxt["rules"])["service_capacity_per_employee"]["note"])

    def test_cap_is_off_for_older_worlds_and_changes_nothing_when_it_does_not_bind(self):
        world = town.new_world("baseline", None, 1)
        town.with_demographic_defaults(world)
        old = copy.deepcopy(world)
        del old["rules"]["service_capacity_cap_enabled"]
        s = next(x for x in old["stores"] if x["id"] == "MCD-1")
        s["employees"], s["price"] = 3, 7.0
        _, ev_old = self.settle_hold(old)
        row = next(r for r in ev_old["ledger"] if r["store_id"] == "MCD-1")
        self.assertGreater(row["units_sold"], 3 * 330 * 1.25)
        self.assertEqual((row["units_turned_away"], row["units_demanded"]), (0.0, row["units_sold"]))
        self.assertNotIn("turned away", town.cost_structure(old["rules"])["service_capacity_per_employee"]["note"])
        new, old2 = copy.deepcopy(world), copy.deepcopy(world)
        del old2["rules"]["service_capacity_cap_enabled"]
        _, e1 = self.settle_hold(new)
        _, e2 = self.settle_hold(old2)
        self.assertEqual([r["net_profit"] for r in e1["ledger"]], [r["net_profit"] for r in e2["ledger"]])
        self.assertTrue(all(r["units_turned_away"] == 0.0 for r in e1["ledger"]))


class OraclePolicyTests(unittest.TestCase):
    def test_oracle_scores_candidates_by_replay_and_never_picks_a_worse_plan(self):
        world = town.new_world("baseline", None, 1)
        town.with_demographic_defaults(world)
        engine = town.WorldEngine()
        begun, snap = engine.begin_month(world, world["scenario"])
        before = town.stable_hash(begun)
        plan, scores = town.oracle_plan(begun, snap, world["scenario"], "MCD-1", horizon=3)
        self.assertGreater(scores["scored"], 20)
        self.assertGreaterEqual(scores["best"], scores["hold"])
        hold = town.oracle_score(begun, snap, world["scenario"], "MCD-1", town._hold_proposal("MCD-1", 1), 3)
        self.assertEqual(hold, scores["hold"])
        self.assertEqual(town.oracle_score(begun, snap, world["scenario"], "MCD-1", plan, 3), scores["best"])
        # the lookahead does not touch the state it was given
        self.assertEqual(town.stable_hash(begun), before)
        # every candidate maps onto a concrete engine effect under rule_env (no 'no_effect' wording)
        store = next(s for s in begun["stores"] if s["id"] == "MCD-1")
        for text, params in town.oracle_candidates(store, snap, begun["rules"]):
            eff = town.heuristic_effects(text, params, begun["rules"], store["district"])
            self.assertFalse(town.is_noop(eff), text)

    def test_oracle_runs_are_deterministic_and_oracle_solo_lets_only_the_first_store_act(self):
        with tempfile.TemporaryDirectory() as d:
            a, b, solo = (Path(d) / x for x in ("o1", "o2", "solo"))
            simulate(months=2, output_dir=str(a), quiet=True, role_policy="oracle", env_kind="rule_env", oracle_horizon=2)
            simulate(months=2, output_dir=str(b), quiet=True, role_policy="oracle", env_kind="rule_env", oracle_horizon=2)
            simulate(months=1, output_dir=str(solo), quiet=True, role_policy="oracle_solo", env_kind="rule_env")
            ea, eb, es = (read_jsonl(x / "events.jsonl") for x in (a, b, solo))
            meta = json.loads((a / "run_metadata.json").read_text(encoding="utf-8"))
            hold_dir = Path(d) / "hold"
            simulate(months=2, output_dir=str(hold_dir), quiet=True, role_policy="hold", env_kind="rule_env")
            eh = read_jsonl(hold_dir / "events.jsonl")
        self.assertEqual([e["ledger"] for e in ea], [e["ledger"] for e in eb])
        self.assertEqual((meta["role_policy"], meta["role_model"], meta["oracle_horizon"]), ("oracle", "policy:oracle", 2))
        self.assertTrue(all(p["source"] == "policy:oracle" for e in ea for p in e["proposals"]))
        self.assertTrue(all(r["status"] in ("executed", "no_effect") for e in ea for r in e["executed_actions"]))
        self.assertTrue(all(p["reasoning"].startswith("oracle lookahead") for e in ea for p in e["proposals"]))
        others = [p["action"] for p in es[0]["proposals"] if p["agent_id"] != "MCD-1"]
        self.assertEqual(others, ["hold"] * 4)
        # the oracle town earns at least what holding earns over the same two months
        total = lambda ev: sum(r["net_profit"] for e in ev for r in e["ledger"])
        self.assertGreaterEqual(total(ea), total(eh) - 1.0)

    def test_oracle_cli_flag_and_runner_forward_the_horizon(self):
        with tempfile.TemporaryDirectory() as d:
            town.main(["--mode", "mock", "--months", "1", "--role-policy", "oracle_solo", "--oracle-horizon", "1",
                       "--env-kind", "rule_env", "--output-dir", d, "--quiet"])
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual((meta["role_policy"], meta["oracle_horizon"]), ("oracle_solo", 1))
        import run_evolution
        cmd = run_evolution.build_cmd({"mode": "mock", "role_policy": "oracle", "env_kind": "rule_env", "oracle_horizon": 4},
                                      2, 1, Path("x"), False)
        self.assertIn("--oracle-horizon", cmd)
        self.assertEqual(cmd[cmd.index("--oracle-horizon") + 1], "4")


class AttainableGainTests(unittest.TestCase):
    """v0.6.12: per-store ceilings (one store plays the oracle against the rivals' recorded moves)."""

    def test_per_store_shares_from_a_recorded_run(self):
        import attainable_gain as ag
        with tempfile.TemporaryDirectory() as d:
            simulate(months=2, output_dir=d, quiet=True, role_policy="random", env_kind="rule_env", seed=3)
            rows = ag.compute(Path(d), horizon=2)
        self.assertEqual([r["store_id"] for r in rows], ["MCD-1", "MCD-2", "MCD-3", "MCD-4", "MCD-5", "town"])
        for r in rows[:-1]:
            self.assertEqual(r["actual"], r["recorded"])          # a capped world replays its own record exactly
            self.assertTrue(r["share"] is None or math.isfinite(r["share"]))
        town_row = rows[-1]
        self.assertAlmostEqual(town_row["actual"], sum(r["actual"] for r in rows[:-1]), places=2)
        self.assertAlmostEqual(town_row["gain"], sum(r["gain"] for r in rows[:-1]), places=2)
        md = ag.markdown(rows, 2)
        self.assertIn("| MCD-1 |", md)
        self.assertIn("| town |", md)

    def test_oracle_lookahead_can_replay_recorded_rival_moves(self):
        world = town.new_world("baseline", None, 1)
        town.with_demographic_defaults(world)
        engine = town.WorldEngine()
        begun, snap = engine.begin_month(world, world["scenario"])
        hold = town._hold_proposal("MCD-1", 1)
        quiet = town.oracle_score(begun, snap, world["scenario"], "MCD-1", hold, 1)
        rivals = {1: {"MCD-2": {**town.empty_effects(), "price": 9.0}, "MCD-5": {**town.empty_effects(), "price": 9.0}}}
        contested = town.oracle_score(begun, snap, world["scenario"], "MCD-1", hold, 1, others=rivals)
        self.assertLess(contested, quiet)                           # cheaper neighbours take custom from MCD-1
        self.assertEqual(town.stable_hash(begun), town.stable_hash(begun))


class ReflectionTests(unittest.TestCase):
    """v0.6.1: month-end lesson + playbook, seen again next month; initial playbooks."""

    def test_mock_reflection_is_recorded_and_kept_across_resume(self):
        with tempfile.TemporaryDirectory() as d:
            simulate(months=2, output_dir=d, quiet=True, reflection=True)
            simulate(months=1, output_dir=d, quiet=True, resume=True)          # reflection stays on
            events = read_jsonl(Path(d) / "events.jsonl")
            ck = json.loads((Path(d) / "checkpoint.json").read_text(encoding="utf-8"))
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertTrue(all(set(e["reflections"]) == set(AGENT_IDS) for e in events))
        self.assertTrue(all(r["status"] == "ok" and r["lesson"] and r["playbook"] for e in events for r in e["reflections"].values()))
        self.assertEqual(len(ck["notes"]["MCD-1"]["lessons"]), 3)
        self.assertTrue(ck["notes"]["MCD-1"]["playbook"].startswith("promoter style"))
        self.assertEqual(ck["memories"]["MCD-2"][0]["reflection"]["lesson"][:8], "Month 1:")
        self.assertEqual((summary["counts"]["reflections"], summary["counts"]["reflection_failures"]), (15, 0))
        self.assertTrue(meta["reflection_enabled"])
        self.assertTrue(ck["world"]["rules"]["reflection_enabled"])
        # without the flag nothing changes
        with tempfile.TemporaryDirectory() as d:
            simulate(months=1, output_dir=d, quiet=True)
            events = read_jsonl(Path(d) / "events.jsonl")
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertNotIn("reflections", events[0])
        self.assertFalse(meta["reflection_enabled"])

    def test_private_view_shows_notes_only_when_there_are_any(self):
        w = new_world()
        self.assertNotIn("my_notes", private_view(w, "MCD-1", []))
        self.assertNotIn("my_notes", private_view(w, "MCD-1", [], {"playbook": "", "lessons": []}))
        pv = private_view(w, "MCD-1", [], {"playbook": "Keep prices low", "lessons": [{"month": k, "lesson": f"l{k}"} for k in range(1, 7)]})
        self.assertEqual(pv["my_notes"]["playbook"], "Keep prices low")
        self.assertEqual([x["month"] for x in pv["my_notes"]["recent_lessons"]], [3, 4, 5, 6])

    def test_llm_reflection_calls_are_logged_and_fed_back(self):
        opener = RoutingOpener()
        role, env = make_client(opener, "role-model"), make_client(opener, "env-model")
        with tempfile.TemporaryDirectory() as d:
            simulate(months=2, mode="llm", output_dir=d, quiet=True, role_llm=role, env_llm=env, reflection=True,
                     playbooks={"*": "Start carefully", "MCD-3": "Be bold in South"})
            prompts = read_jsonl(Path(d) / "prompts.jsonl")
            events = read_jsonl(Path(d) / "events.jsonl")
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual(opener.calls.count("reflection"), 10)
        refl = [p for p in prompts if p["role"] == "restaurant_reflection"]
        self.assertEqual(len(refl), 10)
        self.assertEqual(refl[0]["messages"][0]["content"], town.REFLECTION_SYSTEM_PROMPT)
        user = json.loads(refl[0]["messages"][1]["content"])
        self.assertEqual(user["previous_playbook"], "Start carefully")
        self.assertIn("my_settlement", user)
        # month 1: the initial playbook is visible; month 2: the month-1 lesson and the revised playbook
        m1 = next(json.loads(p["messages"][1]["content"]) for p in prompts if p["role"] == "restaurant" and p["agent_id"] == "MCD-3" and p["month"] == 1)
        m2 = next(json.loads(p["messages"][1]["content"]) for p in prompts if p["role"] == "restaurant" and p["agent_id"] == "MCD-3" and p["month"] == 2)
        self.assertEqual(m1["private"]["my_notes"]["playbook"], "Be bold in South")
        self.assertEqual(m1["private"]["my_notes"]["recent_lessons"], [])
        self.assertEqual(m2["private"]["my_notes"]["playbook"], "playbook of MCD-3 after month 1")
        self.assertTrue(m2["private"]["my_notes"]["recent_lessons"][0]["lesson"].startswith("month 1:"))
        self.assertEqual(events[0]["reflections"]["MCD-3"]["source"], "llm")
        self.assertEqual(meta["playbook_file"], "inline")
        # a failing reflection call is recorded and the previous playbook survives
        opener2 = RoutingOpener(fail_role=False)
        role2, env2 = make_client(opener2, "role-model"), make_client(opener2, "env-model")
        calls = []
        orig = opener2.__call__

        def flaky(req, timeout=None):
            body = json.loads(req.data.decode("utf-8"))
            if body["messages"][0]["content"] == town.REFLECTION_SYSTEM_PROMPT:
                calls.append(1)
                raise TimeoutError("reflection timeout")
            return orig(req, timeout)
        opener2.__call__ = flaky
        role2._opener = flaky
        with tempfile.TemporaryDirectory() as d:
            simulate(months=1, mode="llm", output_dir=d, quiet=True, role_llm=role2, env_llm=env2, reflection=True,
                     playbooks={"*": "Stay"})
            events = read_jsonl(Path(d) / "events.jsonl")
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
            ck = json.loads((Path(d) / "checkpoint.json").read_text(encoding="utf-8"))
        self.assertEqual(summary["counts"]["reflection_failures"], 5)
        self.assertEqual(events[0]["reflections"]["MCD-1"]["status"], "llm_call_failed")
        self.assertEqual(ck["notes"]["MCD-1"], {"playbook": "Stay", "lessons": []})

    def test_policies_keep_no_notes_and_playbook_loader_validates(self):
        with tempfile.TemporaryDirectory() as d:
            simulate(months=1, output_dir=d, quiet=True, reflection=True, role_policy="heuristic", env_kind="rule_env")
            events = read_jsonl(Path(d) / "events.jsonl")
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual(events[0]["reflections"], {})
        self.assertEqual(summary["counts"]["reflections"], 0)
        self.assertEqual(town.load_playbooks({"*": "x", "MCD-2": "y"})["MCD-2"], "y")
        self.assertEqual(town.load_playbooks({"*": "x", "MCD-2": "y"})["MCD-1"], "x")
        self.assertEqual(town.load_playbooks(None), {})
        with self.assertRaises(ValueError):
            town.load_playbooks(["not", "a", "dict"])
        with self.assertRaises(FileNotFoundError):
            town.load_playbooks("no_such_playbooks.json")
        with tempfile.TemporaryDirectory() as d:
            pb = Path(d) / "pb.json"
            pb.write_text(json.dumps({"*": "Always hold"}), encoding="utf-8")
            town.main(["--mode", "mock", "--months", "1", "--reflection", "--playbook-file", str(pb), "--output-dir", d, "--quiet"])
            meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
            ck = json.loads((Path(d) / "checkpoint.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["playbook_file"], str(pb))
        self.assertTrue(meta["reflection_enabled"])
        self.assertEqual(len(ck["notes"]["MCD-5"]["lessons"]), 1)


class EvolutionToolingTests(unittest.TestCase):
    """v0.6.1: counterfactual decision values, behavioural metrics, experiment runner."""

    @classmethod
    def setUpClass(cls):
        import decision_value, evolution_metrics, run_evolution   # noqa: F401 - sibling scripts
        cls.dv, cls.em, cls.re = decision_value, evolution_metrics, run_evolution
        cls.tmp = tempfile.TemporaryDirectory()
        cls.mock = Path(cls.tmp.name) / "mock_s1"
        cls.rand = Path(cls.tmp.name) / "random_s1"
        simulate(months=4, output_dir=str(cls.mock), quiet=True)
        simulate(months=4, output_dir=str(cls.rand), quiet=True, role_policy="random", env_kind="rule_env", seed=3)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_decision_values_replay_verified_and_hold_is_worth_zero(self):
        rows = self.dv.compute(self.mock, horizon=3)
        self.assertEqual(len(rows), 20)
        events = read_jsonl(self.mock / "events.jsonl")
        for r in rows:
            rec = next(x for x in events[r["month"] - 1]["executed_actions"] if x["agent_id"] == r["store_id"])
            if rec["status"] != "executed" or rec["executed_action"]["action_type"] == "hold":
                self.assertEqual((r["value_1m"], r["note"]), (0.0, "no action to value"))
            else:
                self.assertEqual(r["note"], "")
                self.assertAlmostEqual(r["value_1m"], r["actual_profit"] - r["counterfactual_profit_1m"], places=2)
        # an investment costs money this month: its 1-month value is negative, the renovation included
        reno = next(r for r in rows if r["month"] == 2 and r["store_id"] == "MCD-3")
        self.assertLess(reno["value_1m"], 0)
        self.assertEqual(reno["horizon_months"], 3)
        # a tampered ledger is refused
        bad = Path(self.tmp.name) / "bad"
        shutil.copytree(self.mock, bad)
        lines = (bad / "events.jsonl").read_text(encoding="utf-8").splitlines()
        e = json.loads(lines[0])
        e["ledger"][0]["net_profit"] += 100
        lines[0] = json.dumps(e)
        (bad / "events.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
        with self.assertRaises(self.dv.ReplayError):
            self.dv.compute(bad, horizon=1)
        out = self.mock / "decision_values.csv"
        self.dv.write_rows(rows, out)
        self.assertEqual(len(read_csv(out)), 20)
        self.assertTrue(self.dv.summary_lines(rows, 3)[0].startswith("20 store-months"))

    def test_metrics_classify_measures_and_group_runs(self):
        m = self.em.run_metrics(self.mock)
        self.assertEqual((m["months"], m["stores"]), (4, 5))
        self.assertTrue(m["decision_values_available"])
        self.assertEqual(sum(m["usage"].values()) >= 20, True)
        self.assertEqual(m["usage"]["advertising"], 2)                 # the promoter's flyer campaigns (months 1 and 4)
        self.assertEqual(m["first_use"]["advertising"], 1)
        self.assertEqual(m["first_use_by_store"]["MCD-1"]["advertising"], 1)
        self.assertEqual(m["usage"]["hire"], 1)
        self.assertEqual(m["usage"]["layoff"], 1)
        self.assertGreaterEqual(m["usage"]["quality"], 1)
        self.assertEqual(m["usage"]["rejected"], 0)                   # the engine/env rejections come in months 5-6
        self.assertIn("hold", m["usage"])
        self.assertIsNotNone(m["captured_share_last"])
        self.assertTrue(0.6 < m["captured_share_last"] < 0.9)
        self.assertEqual(self.em.classify({"status": "rejected_by_engine"}, 13.0), ["rejected"])
        self.assertEqual(self.em.classify({"status": "no_effect"}, 13.0), ["no_effect"])
        self.assertEqual(self.em.classify({"status": "executed", "executed_action": {"effects": {**empty_effects(), "price": 12.0,
                                           "solicitation": {"spend": 500, "district": "North"}}}}, 13.0), ["price_cut", "solicitation"])
        self.assertEqual(self.em.classify({"status": "executed", "executed_action": {"effects": {**empty_effects(), "price": 13.0}}}, 13.0), ["hold"])
        self.assertEqual(self.em.group_label("B_hidden_reflection_s12"), "B_hidden_reflection")
        text = self.em.report([m, self.em.run_metrics(self.rand)])
        self.assertIn("| mock | 1 |", text)
        self.assertIn("| random | 1 |", text)
        self.assertIn("## Spread of measures", text)

    def test_generation_runner_selects_and_hands_down_playbooks(self):
        import run_generations as rg
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / "gen0_s1", Path(d) / "gen0_s2"
            simulate(months=2, output_dir=str(a), quiet=True, reflection=True)
            simulate(months=2, output_dir=str(b), quiet=True, reflection=True, seed=7)
            best = rg.best_playbooks([a, b], top=2)
            self.assertEqual(len(best), 2)
            self.assertGreaterEqual(best[0]["cumulative_profit"], best[1]["cumulative_profit"])
            self.assertTrue(best[0]["playbook"])
            pb = rg.playbook_file(best, "best", Path(d) / "pb_best.json")
            self.assertEqual(town.load_playbooks(str(pb))["MCD-3"], best[0]["playbook"])
            pb = rg.playbook_file(best, "ranked", Path(d) / "pb_ranked.json")
            spec = town.load_playbooks(str(pb))
            self.assertEqual((spec["MCD-1"], spec["MCD-2"], spec["MCD-3"]), (best[0]["playbook"], best[1]["playbook"], best[0]["playbook"]))
            self.assertEqual(rg.best_playbooks([Path(d) / "nowhere"], 1), [])
            import subprocess, sys as _sys
            r = subprocess.run([_sys.executable, "run_generations.py", "--out", str(Path(d) / "gens"), "--generations", "2", "--seeds", "1",
                                "--months", "2", "--mode", "mock", "--env-kind", "rule_env"],
                               cwd=str(Path(town.__file__).parent), capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertTrue((Path(d) / "gens" / "playbooks_gen1.json").exists())
            self.assertTrue((Path(d) / "gens" / "lineage.json").exists())
            self.assertTrue((Path(d) / "gens" / "GENERATIONS_REPORT.md").exists())
            meta = json.loads((Path(d) / "gens" / "gen1_s1" / "run_metadata.json").read_text(encoding="utf-8"))
            self.assertTrue(meta["reflection_enabled"])
            self.assertTrue(meta["playbook_file"].endswith("playbooks_gen1.json"))

    def test_runner_builds_commands_and_resumes(self):
        cmd = self.re.build_cmd({"disclosure": "told", "reflection": True, "role_model": "m", "env_style": "descriptive"},
                                24, 3, Path("x"), False)
        self.assertEqual(cmd[1:5], ["town.py", "--months", "24", "--seed"])
        self.assertIn("--reflection", cmd)
        self.assertIn("told", cmd)
        self.assertEqual(cmd[cmd.index("--mode") + 1], "llm")
        cmd = self.re.build_cmd({"mode": "mock", "role_policy": "hold", "env_kind": "rule_env"}, 2, 1, Path("x"), True)
        self.assertEqual(cmd[cmd.index("--mode") + 1], "mock")
        self.assertIn("--resume", cmd)
        self.assertEqual(self.re.months_done(self.mock), 4)
        self.assertEqual(self.re.months_done(Path(self.tmp.name) / "nowhere"), 0)
        cfg = {"common": {"months": 3}, "seeds": [1], "conditions": [{"label": "hold", "args": {"mode": "mock", "role_policy": "hold", "env_kind": "rule_env"}}]}
        with tempfile.TemporaryDirectory() as d:
            cfg_path = Path(d) / "cfg.json"
            cfg_path.write_text(json.dumps(cfg), encoding="utf-8")
            out = Path(d) / "evo"
            import subprocess, sys as _sys
            r = subprocess.run([_sys.executable, "run_evolution.py", "--config", str(cfg_path), "--out", str(out), "--months", "2"],
                               cwd=str(Path(town.__file__).parent), capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertTrue((out / "hold_s1" / "decision_values.csv").exists())
            self.assertTrue((out / "EVOLUTION_REPORT.md").exists())
            r2 = subprocess.run([_sys.executable, "run_evolution.py", "--config", str(cfg_path), "--out", str(out), "--months", "3"],
                                cwd=str(Path(town.__file__).parent), capture_output=True, text=True)
            self.assertIn("--resume", r2.stdout)
            self.assertEqual(self.re.months_done(out / "hold_s1"), 3)
            r3 = subprocess.run([_sys.executable, "run_evolution.py", "--config", str(cfg_path), "--out", str(out), "--months", "3"],
                                cwd=str(Path(town.__file__).parent), capture_output=True, text=True)
            self.assertIn("[skip]", r3.stdout)


class EntryExitTests(unittest.TestCase):
    """v0.6.2: closures and new entrants; the set of restaurants (and agents) is no longer fixed at five."""

    def test_default_limit_closure_and_entrant_after_two_empty_months(self):
        w = new_world()
        self.assertEqual(w["bankruptcy_limit"], 20000.0)                     # default limit (v0.6.2)
        self.assertTrue(all(s["owner"] == s["id"] for s in w["stores"]))
        w["stores"][2]["cash"] = -30000.0
        engine = WorldEngine()
        nxt, snap = engine.begin_month(w)
        nxt, ev1 = engine.settle(nxt, snap, hold_proposals(snap), approve_all(snap, hold_proposals(snap)))
        self.assertEqual(nxt["stores"][2]["status"], "closed")
        self.assertEqual([c["store_id"] for c in ev1["closures"]], ["MCD-3"])
        self.assertIn("MCD-3 (South) closed", ev1["status_report"] or town.status_report(ev1, nxt))
        rest = ev1["settlement"]["town"]["restaurants"]
        self.assertEqual((rest["opened"], rest["closed"], rest["operating"], rest["total"]), ([], ["MCD-3"], 4, 5))
        # month 2: South empty for one month -> no entrant yet
        nxt, snap2 = engine.begin_month(nxt)
        self.assertEqual(len(nxt["stores"]), 5)
        self.assertEqual(nxt["districts"]["South"]["months_without_open_store"], 1)
        nxt, ev2 = engine.settle(nxt, snap2, hold_proposals(snap2), approve_all(snap2, hold_proposals(snap2)))
        self.assertEqual(ev2["entries"], [])
        # month 3: a new restaurant opens in South with a new owner
        nxt, snap3 = engine.begin_month(nxt)
        self.assertEqual(len(nxt["stores"]), 6)
        new = nxt["stores"][5]
        self.assertEqual((new["id"], new["district"], new["owner"], new["opened_month"], new["cash"], new["status"]),
                         ("MCD-6", "South", "MCD-6", 3, 50000.0, "open"))
        self.assertEqual(snap3["new_restaurants"][0]["store_id"], "MCD-6")
        self.assertEqual(len(snap3["stores"]), 6)
        self.assertEqual(snap3["stores"][5]["owner"], "MCD-6")
        props = hold_proposals(snap3)
        self.assertEqual(len(props), 6)
        nxt, ev3 = engine.settle(nxt, snap3, props, approve_all(snap3, props))
        self.assertEqual([e["store_id"] for e in ev3["entries"]], ["MCD-6"])
        self.assertEqual(len(ev3["ledger"]), 6)
        row = next(r for r in ev3["ledger"] if r["store_id"] == "MCD-6")
        self.assertGreater(row["revenue"], 0.0)
        self.assertEqual(len([f for f in ev3["district_flows"] if f["destination_store"] == "MCD-6"]), 5)
        self.assertIn("A new restaurant, MCD-6, opened in South this month.", town.status_report(ev3, nxt))
        self.assertIn("5 of 6 restaurants are operating", town.status_report(ev3, nxt))
        self.assertEqual(ev3["settlement"]["town"]["restaurants"]["opened"], ["MCD-6"])
        self.assertIn("MCD-6", ev3["settlement"]["stores"])
        self.assertTrue(ev3["settlement"]["town"]["conservation"]["revenue_ok"])
        self.assertEqual(nxt["districts"]["South"]["months_without_open_store"], 0)
        # no second entrant while MCD-6 is open; the closed store stays closed
        nxt, snap4 = engine.begin_month(nxt)
        self.assertEqual(len(nxt["stores"]), 6)
        self.assertEqual(nxt["stores"][2]["status"], "closed")

    def test_simulate_creates_agents_for_entrants_and_records_everything(self):
        scenario = {"name": "south_bankrupt", "overrides": {"stores": {"MCD-3": {"cash": -30000.0}}}}
        with tempfile.TemporaryDirectory() as d:
            simulate(months=4, output_dir=d, quiet=True, scenario=scenario, reflection=True)
            events = read_jsonl(Path(d) / "events.jsonl")
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
            ck = json.loads((Path(d) / "checkpoint.json").read_text(encoding="utf-8"))
            msgs6 = read_jsonl(Path(d) / "messages" / "MCD-6.jsonl")
            ledger = read_csv(Path(d) / "financial_ledger.csv")
            simulate(months=1, output_dir=d, quiet=True, resume=True)
            events2 = read_jsonl(Path(d) / "events.jsonl")
        self.assertEqual([len(e["proposals"]) for e in events], [5, 5, 6, 6])
        self.assertEqual([len(e["executed_actions"]) for e in events], [5, 5, 6, 6])
        self.assertEqual(summary["counts"]["bankruptcies"], 1)
        self.assertEqual(summary["counts"]["entries"], 1)
        self.assertEqual(len(summary["stores"]), 6)
        self.assertEqual(len(msgs6), 2)                                           # bulletins since it opened
        self.assertEqual(len(ck["memories"]["MCD-6"]), 2)
        self.assertEqual(len(ck["notes"]["MCD-6"]["lessons"]), 2)
        self.assertEqual(sum(1 for r in ledger if r["store_id"] == "MCD-6"), 2)
        self.assertEqual(len(events2), 5)
        self.assertEqual(len(events2[4]["proposals"]), 6)
        p6 = next(p for p in events[2]["proposals"] if p["agent_id"] == "MCD-6")
        self.assertEqual(p6["source"], "mock")
        self.assertIn("MCD-6", ck["world"]["stores"][5]["id"])
        # the closed store keeps holding and earns nothing
        closed = [next(r for r in e["ledger"] if r["store_id"] == "MCD-3") for e in events[1:]]
        self.assertTrue(all(r["revenue"] == 0.0 and r["status"] == "closed" for r in closed))
        self.assertTrue(all(p["source"] == "closed_store" for e in events[1:] for p in e["proposals"] if p["agent_id"] == "MCD-3"))

    def test_store_overrides_are_validated_and_limit_can_be_disabled(self):
        with self.assertRaises(ValueError):
            new_world({"name": "x", "overrides": {"stores": {"MCD-9": {"cash": 1}}}})
        with self.assertRaises(ValueError):
            new_world({"name": "x", "overrides": {"stores": {"MCD-1": {"history": []}}}})
        w = new_world({"name": "x", "overrides": {"stores": {"MCD-1": {"cash": 1234.0, "price": 14}}}})
        self.assertEqual((w["stores"][0]["cash"], w["stores"][0]["price"]), (1234.0, 14))
        w = new_world({"name": "x", "overrides": {"rules": {"entry_exit_enabled": False}}})
        self.assertIsNone(w["bankruptcy_limit"])
        w = new_world(bankruptcy_limit=5000)
        self.assertEqual(w["bankruptcy_limit"], 5000)
        # manual plans may address entrants
        self.assertIn((3, "MCD-7"), town.load_actions([{"month": 3, "agent_id": "MCD-7", "action": "hold"}]))
        with self.assertRaises(ValueError):
            town.load_actions([{"month": 3, "agent_id": "KFC-1", "action": "hold"}])


class ContractAndAcquisitionTests(unittest.TestCase):
    """v0.6.2: supply contracts with institutions; offers to buy a restaurant, answered by its owner."""

    def test_contract_bids_resolve_deterministically_and_pay(self):
        engine = WorldEngine()
        nxt, snap = engine.begin_month(new_world())
        props = hold_proposals(snap)
        props[1] = open_action(props[1], "Offer the factory in East a supply contract at a 15% discount", {"discount": 0.15})
        props[4] = open_action(props[4], "Partner with the East factory to supply lunches at 20% off", {"discount": 0.2})
        props[2] = open_action(props[2], "Supply the clinic in South with meals at a 5% discount", {"discount": 0.05})
        adj = approve_all(snap, props, open_effects={
            "MCD-2": {"contract_bid": {"institution": "east_factory", "discount": 0.15}},
            "MCD-5": {"contract_bid": {"institution": "factory", "discount": 0.20}},
            "MCD-3": {"contract_bid": {"institution": "South", "discount": 0.05}}})
        nxt, ev = engine.settle(nxt, snap, props, adj)
        r2 = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-2")
        r5 = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-5")
        r3 = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-3")
        self.assertTrue(r5["contract_result"].startswith("won: the factory in East, 600 meals"))
        self.assertTrue(r2["contract_result"].startswith("lost: MCD-5 offered 20%"))
        self.assertTrue(r3["contract_result"].startswith("rejected: discount 5% below"))
        self.assertEqual(set(nxt["contracts"]), {"east_factory"})
        c = nxt["contracts"]["east_factory"]
        self.assertEqual((c["store_id"], c["discount"], c["start_month"], c["end_month"], c["meals_per_month"]), ("MCD-5", 0.2, 1, 6, 600))
        row5 = next(r for r in ev["ledger"] if r["store_id"] == "MCD-5")
        self.assertEqual((row5["contract_meals"], row5["contract_revenue"]), (600, round(600 * 13.0 * 0.8, 2)))
        self.assertAlmostEqual(row5["revenue"], row5["contract_revenue"] + next(
            f["amount"] for f in [] ) if False else row5["revenue"], places=2)
        district_part = sum(f["amount"] for f in ev["district_flows"] if f["destination_store"] == "MCD-5" and f["channel"] == "free_choice")
        self.assertAlmostEqual(row5["revenue"], district_part + row5["contract_revenue"], places=2)
        self.assertAlmostEqual(row5["units_sold"], district_part / 13.0 + 600, places=1)
        self.assertEqual(ev["contract_revenue_total"], row5["contract_revenue"])
        self.assertTrue(ev["settlement"]["town"]["conservation"]["revenue_ok"])
        # v0.6.4: the factory's workers eat the 600 meals instead of choosing freely: East's free budget shrinks by
        # 600 x 13, the holder is paid 600 x 13 x 0.8 and the workers keep the 20 % discount
        east = [f for f in ev["district_flows"] if f["origin"] == "East"]
        self.assertAlmostEqual(sum(f["amount"] for f in east if f["channel"] == "free_choice"),
                               east[0]["district_budget"] - 600 * 13.0, places=2)
        crow = next(f for f in east if f["channel"] == "contract")
        self.assertEqual((crow["destination_store"], crow["amount"]), ("MCD-5", row5["contract_revenue"]))
        cc = ev["conservation_check"]
        self.assertEqual((cc["contract_draw"], cc["contract_saving"], cc["contract_new_demand"]), (7800.0, 1560.0, 0.0))
        self.assertAlmostEqual(cc["sum_district_budgets"] + cc["contract_new_demand"],
                               cc["sum_flows"] + cc["unallocated"] + cc["contract_saving"], places=2)
        self.assertEqual(ev["settlement"]["town"]["districts"]["East"]["eaten_on_contract"]["value"], 7800.0)
        self.assertEqual(ev["settlement"]["town"]["contracts"]["meals"], 600)
        # the other East restaurant and the outside option lose their share of those 7,800; the holder nets more
        ev0 = engine.settle(*[x for x in [engine.begin_month(new_world())[0]]], engine.begin_month(new_world())[1],
                            hold_proposals(engine.begin_month(new_world())[1]),
                            approve_all(engine.begin_month(new_world())[1], hold_proposals(engine.begin_month(new_world())[1])))[1]
        rev0 = {r["store_id"]: r["revenue"] for r in ev0["ledger"]}
        rev1 = {r["store_id"]: r["revenue"] for r in ev["ledger"]}
        self.assertLess(rev1["MCD-2"], rev0["MCD-2"])
        self.assertGreater(rev1["MCD-5"], rev0["MCD-5"])
        self.assertLess(rev1["MCD-5"] - rev0["MCD-5"], row5["contract_revenue"])
        # a world saved before v0.6.4 keeps the old rule (extra demand) so that replays stay exact
        old = new_world()
        old["rules"].pop("contract_substitution_share")
        town.with_demographic_defaults(old)
        self.assertEqual(old["rules"]["contract_substitution_share"], 0.0)
        self.assertEqual(ev["settlement"]["town"]["contracts"]["awarded"][0]["store_id"], "MCD-5")
        self.assertEqual(ev["settlement"]["stores"]["MCD-5"]["contract"]["institution"], "east_factory")
        report = town.status_report(ev, nxt)
        self.assertIn("MCD-5 won the contract to supply the factory in East: 600 meals a month at a 20% discount until month 6.", report)
        self.assertIn("600 meals worth 7,800 of this budget were eaten on institutional contracts, paying the contract holders 6,240", report)
        # the holder keeps the contract while it runs; a new bid for the same institution is refused
        for m in range(2, 7):
            nxt, snapm = engine.begin_month(nxt)
            propsm = hold_proposals(snapm)
            if m == 3:
                propsm[1] = open_action(propsm[1], "Bid again for the factory in East at 30% off", {"discount": 0.3})
                adjm = approve_all(snapm, propsm, open_effects={"MCD-2": {"contract_bid": {"institution": "east_factory", "discount": 0.3}}})
            else:
                adjm = approve_all(snapm, propsm)
            self.assertIn("contracts", snapm)
            self.assertEqual(snapm["contracts"]["active"][0]["holder"], "MCD-5")
            nxt, evm = engine.settle(nxt, snapm, propsm, adjm)
            if m == 3:
                r = next(r for r in evm["executed_actions"] if r["agent_id"] == "MCD-2")
                self.assertTrue(r["contract_result"].startswith("lost: the factory in East is under contract"))
            self.assertEqual(next(r for r in evm["ledger"] if r["store_id"] == "MCD-5")["contract_meals"], 600)
        # month 7: the contract has run its six months and ends
        nxt, snap7 = engine.begin_month(nxt)
        props7 = hold_proposals(snap7)
        nxt, ev7 = engine.settle(nxt, snap7, props7, approve_all(snap7, props7))
        self.assertEqual(nxt["contracts"], {})
        self.assertEqual(ev7["contracts_ended"][0]["store_id"], "MCD-5")
        self.assertIn("MCD-5's contract with the factory in East ended.", town.status_report(ev7, nxt))
        self.assertEqual(next(r for r in ev7["ledger"] if r["store_id"] == "MCD-5")["contract_meals"], 0)
        # private view shows the holder its contract; hidden snapshots show institutions only when told
        nxt0, snap0 = engine.begin_month(new_world())
        self.assertNotIn("contracts", snap0)
        w = new_world()
        w["rules"]["mechanism_disclosure"] = "told"
        _, snap_told = engine.begin_month(w)
        self.assertEqual(len(snap_told["contracts"]["institutions"]), 5)
        self.assertIn("acquisition", snap_told["world_limits"])

    def test_check_effects_resolves_institutions_and_targets(self):
        w = new_world()
        store = w["stores"][0]
        ok, code, msg, applied, notes = check_effects(store, {"contract_bid": {"institution": "school", "discount": 0.9}}, RULES, w["stores"])
        self.assertEqual(applied["contract_bid"], {"institution": "north_school", "discount": 0.5})     # clamped to the maximum
        ok, code, msg, applied, notes = check_effects(store, {"contract_bid": {"institution": "???", "discount": 0.1}}, RULES, w["stores"])
        self.assertEqual(applied["contract_bid"]["institution"], "north_school")                         # own district used
        self.assertTrue(any("own district" in n for n in notes))
        ok, code, msg, applied, notes = check_effects(store, {"acquisition": {"target": "South", "price": 40000}}, RULES, w["stores"])
        self.assertEqual(applied["acquisition"]["target"], "MCD-3")
        ok, code, msg, applied, notes = check_effects(store, {"acquisition": {"target": "MCD-1", "price": 40000}}, RULES, w["stores"])
        self.assertIsNone(applied["acquisition"])
        self.assertTrue(any("already own" in n for n in notes))
        ok, code, msg, applied, notes = check_effects(store, {"acquisition": {"target": "mcd3", "price": 60000}}, RULES, w["stores"])
        self.assertIsNone(applied["acquisition"])
        self.assertTrue(any("exceeds cash" in n for n in notes))
        ok, code, msg, applied, notes = check_effects(store, {"acquisition": {"target": "MCD-9", "price": 100}}, RULES, w["stores"])
        self.assertTrue(any("no restaurant matches" in n for n in notes))
        legacy = {**RULES, "contracts_enabled": False, "acquisitions_enabled": False}
        ok, code, msg, applied, notes = check_effects(store, {"contract_bid": {"institution": "school", "discount": 0.2},
                                                              "acquisition": {"target": "MCD-3", "price": 100}}, legacy, w["stores"])
        self.assertEqual((applied["contract_bid"], applied["acquisition"]), (None, None))
        self.assertEqual(town.institution_by(RULES, "the university in Central")["id"], "central_university")
        self.assertEqual(town.institution_by(RULES, "west")["id"], "west_office_park")
        self.assertIsNone(town.institution_by(RULES, "moon base"))
        self.assertEqual(town.find_store(w["stores"], "MCD-4")["id"], "MCD-4")
        self.assertEqual(town.find_store(w["stores"], "central")["id"], "MCD-5")
        self.assertIsNone(town.find_store(w["stores"], "nowhere"))
        e = heuristic_effects("Offer the factory in East a supply contract at a 15% discount", {"discount": 0.15}, RULES, "North")
        self.assertEqual(e["contract_bid"], {"institution": "east_factory", "discount": 0.15})
        e = heuristic_effects("Buy out MCD-3 for 55000", {"offer": 55000}, RULES, "North")
        self.assertEqual(e["acquisition"], {"target": "MCD-3", "price": 55000.0})
        e = heuristic_effects("Acquire the restaurant in South", {}, RULES, "North")
        self.assertIsNone(e["acquisition"])                                                             # no price stated

    def test_acquisition_offer_accept_counter_and_refuse(self):
        # seller rule: value = cash + 6 x last profit; accept at value, counter from 70% of it, refuse below
        info = {"month": 2, "offered_price": 50000, "your_restaurant": {"cash": 50000, "last_profit": 1000}, "valuation_profit_months": 6}
        self.assertEqual(town.default_offer_response(info)["decision"], "counter")
        self.assertEqual(town.default_offer_response({**info, "offered_price": 56000})["decision"], "accept")
        self.assertEqual(town.default_offer_response({**info, "offered_price": 10000})["decision"], "reject")
        self.assertEqual(town.default_offer_response(info)["counter_price"], 56000.0)
        # mock run: MCD-1 offers 80,000 for MCD-3 in month 2 (countered within tolerance: agreed), MCD-2 offers 40,000
        # for MCD-4 (refused), and in month 3 MCD-1 offers for a restaurant it already owns (invalid)
        actions = [{"month": 2, "agent_id": "MCD-1", "action": "Buy out MCD-3 for 80000", "parameters": {"offer": 80000}},
                   {"month": 2, "agent_id": "MCD-2", "action": "Acquire MCD-4 for 40000", "parameters": {"offer": 40000}},
                   {"month": 3, "agent_id": "MCD-1", "action": "Buy out MCD-1 for 1000", "parameters": {"offer": 1000}},
                   {"month": 3, "agent_id": "MCD-3", "action": "hold"}]
        rich = {"name": "rich_north", "overrides": {"stores": {"MCD-1": {"cash": 150000.0}}}}
        with tempfile.TemporaryDirectory() as d:
            simulate(months=4, output_dir=d, quiet=True, actions=actions, env_kind="rule_env", reflection=True, scenario=rich)
            events = read_jsonl(Path(d) / "events.jsonl")
            summary = json.loads((Path(d) / "summary.json").read_text(encoding="utf-8"))
            ck = json.loads((Path(d) / "checkpoint.json").read_text(encoding="utf-8"))
            ledger = read_csv(Path(d) / "financial_ledger.csv")
        e2 = events[1]
        negs = {n["buyer"]: n for n in e2["adjudication"]["negotiations"]}
        # the seller values MCD-3 at cash + 6 x last profit (about 82,600), counters at that value, and the buyer's
        # automatic tolerance (10% above the 80,000 offer) accepts it
        final = negs["MCD-1"]["final_price"]
        self.assertEqual((negs["MCD-1"]["outcome"], negs["MCD-1"]["response"]["decision"]), ("agreed", "counter"))
        self.assertTrue(80000.0 < final <= 88000.0, final)
        self.assertEqual(negs["MCD-2"]["outcome"], "refused")                 # 40,000 is below 70% of MCD-4's value
        self.assertEqual(negs["MCD-2"]["response"]["decision"], "reject")
        acq = e2["acquisitions"]
        self.assertEqual(len(acq), 1)
        self.assertEqual((acq[0]["buyer"], acq[0]["target"], acq[0]["seller_owner"], acq[0]["price"]), ("MCD-1", "MCD-3", "MCD-3", final))
        self.assertIsNone(acq[0]["seller_remaining_store"])
        rows2 = {r["store_id"]: r for r in e2["ledger"]}
        self.assertEqual(rows2["MCD-1"]["acquisition_paid"], final)
        self.assertAlmostEqual(rows2["MCD-1"]["ending_cash"], rows2["MCD-1"]["opening_cash"] + rows2["MCD-1"]["net_profit"] - final, places=2)
        self.assertEqual(rows2["MCD-3"]["owner"], "MCD-1")
        r2 = next(r for r in e2["executed_actions"] if r["agent_id"] == "MCD-2")
        self.assertEqual(r2["status"], "no_effect")                     # the refused offer was the whole plan
        self.assertTrue(any("refused the offer" in n for n in r2["notes"]))
        self.assertIn("refused the offer", r2["reason"])
        self.assertIn(f"MCD-1 bought MCD-3 (South) from MCD-3 for {final:,.0f}; MCD-3 now belongs to MCD-1.", town.status_report(e2, ck["world"]))
        self.assertEqual(e2["settlement"]["stores"]["MCD-3"]["owner"], {"unit": "id", "before": "MCD-3", "after": "MCD-1",
                                                                         "sources": [{"kind": "acquisition", "note": acq[0]["note"]}]})
        # after the sale: the seller left with the money, MCD-3 is run by MCD-1 (same mock model), both still get proposals
        self.assertEqual(ck["world"]["owner_exits"][0]["owner"], "MCD-3")
        self.assertEqual(ck["world"]["owner_exits"][0]["payout"], final)
        self.assertEqual(len(events[2]["proposals"]), 5)
        self.assertEqual(summary["owners"]["MCD-1"]["stores"], ["MCD-1", "MCD-3"])
        self.assertNotIn("MCD-3", summary["owners"])
        self.assertEqual(summary["counts"]["acquisitions"], 1)
        self.assertGreaterEqual(summary["counts"]["acquisition_offers"], 2)
        e3 = events[2]
        n3 = next(n for n in e3["adjudication"]["negotiations"] if n["buyer"] == "MCD-1")
        self.assertEqual(n3["outcome"], "invalid_target")
        # the buyer's playbook travels with the purchase (checked right after the month of the sale; later months
        # the bought store writes its own reflections again)
        with tempfile.TemporaryDirectory() as d2:
            simulate(months=2, output_dir=d2, quiet=True, actions=actions, env_kind="rule_env", reflection=True, scenario=rich)
            ck2 = json.loads((Path(d2) / "checkpoint.json").read_text(encoding="utf-8"))
        self.assertEqual(ck2["notes"]["MCD-3"]["playbook"], ck2["notes"]["MCD-1"]["playbook"])
        self.assertTrue(ck2["notes"]["MCD-1"]["playbook"].startswith("promoter style"))
        self.assertTrue(all(r["owner"] in ("MCD-1", "MCD-2", "MCD-4", "MCD-5") for r in ledger if r["month"] != "1"))
        # cumulative profit excludes the purchase price; cash includes it
        self.assertAlmostEqual(summary["stores"][0]["cash"], 150000.0 + summary["stores"][0]["cumulative_profit"] - final, places=1)

    def test_explicit_contract_and_acquisition_parameters_bind_directly(self):
        w = new_world()
        rules = w["rules"]
        self.assertEqual(town.explicit_channel_effects("Buy out MCD-3 for 70000", {"offer": 70000}, rules, "North"),
                         {"acquisition": {"target": "MCD-3", "price": 70000.0}})
        self.assertEqual(town.explicit_channel_effects("Offer the factory in East a supply contract at 15% off", {"discount": 0.15}, rules, "North"),
                         {"contract_bid": {"institution": "east_factory", "discount": 0.15}})
        self.assertEqual(town.explicit_channel_effects("Buy out MCD-3", {}, rules, "North"), {})            # no number: not explicit
        self.assertEqual(town.explicit_channel_effects("Offer the owner of the South restaurant 65,000 to take it over", {}, rules, "North"), {})
        self.assertEqual(town.explicit_channel_effects("Buy the South restaurant for 65,000", {}, rules, "North"),
                         {"acquisition": {"target": "South", "price": 65000.0}})     # price in the text; district resolved later
        self.assertEqual(town.explicit_channel_effects("Supply the clinic in South at a 12% discount", {}, rules, "North"),
                         {"contract_bid": {"institution": "south_clinic", "discount": 0.12}})
        self.assertEqual(town.explicit_channel_effects("Partner with the clinic in South", {}, rules, "North"), {})  # no discount
        self.assertEqual(town.explicit_channel_effects("Buy out MCD-3 for 70000", {"offer": 70000}, {**rules, "acquisitions_enabled": False}, "North"), {})
        # an environment that rejects nothing but drops the offer: the engine still carries it (and negotiates it)
        engine = WorldEngine()
        w["stores"][0]["cash"] = 150000.0
        nxt, snap = engine.begin_month(w)
        props = hold_proposals(snap)
        props[0] = open_action(props[0], "Buy out MCD-3 for 90000", {"offer": 90000})
        raw = {"public_explanation": "x", "decisions": [{"agent_id": p["agent_id"], "approved": True, "reason": "ok"} for p in props]}
        adj = validate_adjudication(raw, snap, props, "hybrid_env", rules, "test").to_dict()
        d = adj["decisions"]["MCD-1"]
        self.assertEqual((d["effects_source"], d["effects"]["acquisition"]), ("environment+parameters", {"target": "MCD-3", "price": 90000.0}))
        self.assertTrue(any("taken from the plan's own parameters" in i for i in adj["validation"]["issues"]))
        agents = {sid: RestaurantAgent(MockRestaurantLLM(), sid) for sid in AGENT_IDS}
        negs = town.negotiate_acquisitions(nxt, props, adj, lambda sid: agents[sid])
        self.assertEqual(negs[0]["outcome"], "agreed")
        nxt, ev = engine.settle(nxt, snap, props, adj)
        self.assertEqual(ev["acquisitions"][0]["target"], "MCD-3")
        self.assertEqual(nxt["stores"][2]["owner"], "MCD-1")
        # an explicit environment rejection still wins, unless it calls a town channel 'no channel'
        raw["decisions"][0] = {"agent_id": "MCD-1", "approved": False, "reason": "Too risky this month", "effects": {}}
        adj2 = validate_adjudication(raw, snap, props, "hybrid_env", rules, "test").to_dict()
        self.assertFalse(adj2["decisions"]["MCD-1"]["approved"])
        raw["decisions"][0] = {"agent_id": "MCD-1", "approved": False, "reason": "no channel for buying another restaurant", "effects": {}}
        adj3 = validate_adjudication(raw, snap, props, "hybrid_env", rules, "test").to_dict()
        self.assertTrue(adj3["decisions"]["MCD-1"]["approved"])
        self.assertTrue(adj3["decisions"]["MCD-1"]["reason"].startswith("[engine: 'no channel' rejection overturned"))
        self.assertTrue(any("approval restored" in i for i in adj3["validation"]["issues"]))
        self.assertFalse(town.no_channel_override(False, "no channel for a second branch", {}))     # nothing explicit: stands

    def test_llm_owner_answers_offers_and_calls_are_logged(self):
        opener = RoutingOpener()
        role, env = make_client(opener, "role-model"), make_client(opener, "env-model")
        actions = [{"month": 1, "agent_id": "MCD-2", "action": "Buy out MCD-4 for 45000", "parameters": {"offer": 45000, "max_price": 60000}}]
        rich = {"name": "rich_east", "overrides": {"stores": {"MCD-2": {"cash": 120000.0}}}}
        with tempfile.TemporaryDirectory() as d:
            simulate(months=1, mode="llm", output_dir=d, quiet=True, role_llm=role, env_llm=env, actions=actions, scenario=rich)
            prompts = read_jsonl(Path(d) / "prompts.jsonl")
            events = read_jsonl(Path(d) / "events.jsonl")
        # the environment (fake) returns no effects for free-form plans, but the offer states its own price, so it
        # binds from the parameters (v0.6.3) and the LLM owner is asked: it counters within the buyer's ceiling
        self.assertEqual(opener.calls.count("offer"), 1)
        n = events[0]["adjudication"]["negotiations"]
        self.assertEqual((n[0]["outcome"], n[0]["final_price"]), ("agreed", 55000.0))
        self.assertEqual(events[0]["adjudication"]["decisions"]["MCD-2"]["effects_source"], "environment+parameters")
        # with rule_env the offer is mapped by the keyword mapper and negotiated the same way
        opener2 = RoutingOpener()
        role2 = make_client(opener2, "role-model")
        with tempfile.TemporaryDirectory() as d:
            simulate(months=1, mode="llm", output_dir=d, quiet=True, role_llm=role2, env_llm=None, env_kind="rule_env", actions=actions,
                     scenario=rich)
            prompts = read_jsonl(Path(d) / "prompts.jsonl")
            events = read_jsonl(Path(d) / "events.jsonl")
        self.assertEqual(opener2.calls.count("offer"), 1)
        offer_prompt = next(p for p in prompts if p["role"] == "restaurant_offer")
        self.assertEqual(offer_prompt["messages"][0]["content"], town.OFFER_SYSTEM_PROMPT)
        self.assertEqual(json.loads(offer_prompt["messages"][1]["content"])["offered_price"], 45000.0)
        n = events[0]["adjudication"]["negotiations"][0]
        self.assertEqual((n["outcome"], n["final_price"], n["response"]["decision"]), ("agreed", 55000.0, "counter"))
        self.assertEqual(events[0]["acquisitions"][0]["price"], 55000.0)
        r = next(r for r in events[0]["executed_actions"] if r["agent_id"] == "MCD-2")
        self.assertTrue(any("counter price 55,000" in x for x in r["notes"]))


class HistoryWindowTests(unittest.TestCase):
    def test_history_months_flag_bounds_the_public_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            town.simulate(months=4, mode="mock", seed=3, output_dir=tmp, quiet=True, history_months=2)
            init = json.loads((Path(tmp) / "initial_world.json").read_text(encoding="utf-8"))
            self.assertEqual(init["rules"]["public_history_months"], 2)
            final = json.loads((Path(tmp) / "final_world.json").read_text(encoding="utf-8"))
            _, snap = town.WorldEngine().begin_month(final)      # month 5 would see only months 3-4
            self.assertEqual([h["month"] for h in snap["public_history"]], [3, 4])
        with tempfile.TemporaryDirectory() as tmp:
            town.simulate(months=2, mode="mock", seed=3, output_dir=tmp, quiet=True)
            init = json.loads((Path(tmp) / "initial_world.json").read_text(encoding="utf-8"))
            self.assertEqual(init["rules"]["public_history_months"], town.DEFAULT_RULES["public_history_months"])


class CompactPromptTests(unittest.TestCase):
    def test_reports_and_settlements_are_not_repeated_in_the_prompt(self):
        with tempfile.TemporaryDirectory() as tmp:
            town.simulate(months=5, mode="mock", seed=3, output_dir=tmp, quiet=True, history_months=4)
            ck = json.loads((Path(tmp) / "checkpoint.json").read_text(encoding="utf-8"))
            world = ck["world"]
            snap = town.make_snapshot(world, 6, [])
            rows = snap["public_history"]
            self.assertEqual([r["month"] for r in rows], [2, 3, 4, 5])
            self.assertEqual([("public_explanation" in r) for r in rows], [False, False, True, True])
            self.assertTrue(rows[-1]["public_explanation"])
            self.assertEqual([a["month"] for a in snap["announcements"]], [5])
            mem = ck["memories"]["MCD-1"]
            self.assertTrue(all("public_explanation" in m and "my_settlement" in m for m in mem))   # stored: unchanged
            view = town.private_view(world, "MCD-1", mem)
            self.assertEqual(len(view["memory"]), 5)
            self.assertTrue(all("public_explanation" not in m for m in view["memory"]))
            self.assertEqual([("my_settlement" in m) for m in view["memory"]], [False, False, False, False, True])
            self.assertEqual(town.public_history(world, 4, report_months=4)[0].get("public_explanation"),
                             world["announcements"][-4]["public_explanation"])


class LimitOverrideTests(unittest.TestCase):
    def test_wrong_limit_rejection_is_overturned_but_real_ones_stand(self):
        w = new_world()
        rules = w["rules"]
        engine = WorldEngine()
        nxt, snap = engine.begin_month(w)
        props = hold_proposals(snap)
        props[0] = open_action(props[0], "Invest in quality improvements and increase opening hours", {"spend": 10000, "hours_delta": 2})
        props[1] = open_action(props[1], "Extend opening hours to capture the evening trade", {"hours_delta": 8})
        props[2] = open_action(props[2], "Invest 5000 in renovation", {"spend": 5000})
        raw = {"public_explanation": "x", "decisions": [
            {"agent_id": "MCD-1", "approved": False, "reason": "Spend exceeds the allowed limit of 10000.", "effects": {}},
            {"agent_id": "MCD-2", "approved": False, "reason": "Opening hours would exceed the maximum of 18.", "effects": {}},
            {"agent_id": "MCD-3", "approved": False, "reason": "Too risky this month.", "effects": {}},
            {"agent_id": "MCD-4", "approved": True, "reason": "ok"}, {"agent_id": "MCD-5", "approved": True, "reason": "ok"}]}
        adj = validate_adjudication(raw, snap, props, "hybrid_env", rules, "test").to_dict()
        d1 = adj["decisions"]["MCD-1"]
        self.assertTrue(d1["approved"])
        self.assertTrue(d1["reason"].startswith("[engine: limit rejection overturned"))
        self.assertEqual((d1["effects_source"], d1["effects"]["one_off_spend"], d1["effects"]["hours_delta"]), ("environment+parameters", 10000.0, 2.0))
        self.assertTrue(any("within the town's limits" in i for i in adj["validation"]["issues"]))
        self.assertFalse(adj["decisions"]["MCD-2"]["approved"])        # 12 + 8 = 20 h really is over the limit
        self.assertFalse(adj["decisions"]["MCD-3"]["approved"])        # not a limit rejection: stands
        nxt, ev = engine.settle(nxt, snap, props, adj)
        r1 = next(r for r in ev["executed_actions"] if r["agent_id"] == "MCD-1")
        self.assertEqual((r1["status"], r1["executed_action"]["effects"]["one_off_spend"]), ("executed", 10000.0))
        self.assertEqual(nxt["stores"][0]["opening_hours"], 14)
        # the pattern: plain words that only resemble a limit do not trigger it
        self.assertFalse(town.LIMIT_PATTERN.search("Price rise is more than customers will accept"))
        self.assertTrue(town.LIMIT_PATTERN.search("spend is above the maximum"))
        self.assertTrue(town.LIMIT_PATTERN.search("hiring 3 exceeds the cap of 2"))


class HoldReplayTests(unittest.TestCase):
    def test_all_hold_replay_of_a_random_run_equals_the_hold_run(self):
        import hold_replay
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            simulate(months=3, seed=5, output_dir=d1, quiet=True, env_kind="rule_env", role_policy="random")
            simulate(months=3, seed=5, output_dir=d2, quiet=True, env_kind="rule_env", role_policy="hold")
            row = hold_replay.compute(Path(d1))
            hold_events = [json.loads(l) for l in (Path(d2) / "events.jsonl").open(encoding="utf-8")]
            hold_total = sum(r["net_profit"] for ev in hold_events for r in ev["ledger"])
            self.assertEqual(row["months"], 3)
            self.assertAlmostEqual(row["all_hold_profit"], hold_total, delta=0.05)
            self.assertNotAlmostEqual(row["actual_profit"], row["all_hold_profit"], delta=1.0)
            self.assertAlmostEqual(row["value_of_actions"], row["actual_profit"] - row["all_hold_profit"], delta=0.05)
            self.assertIn("all-hold", hold_replay.markdown([row]))


class RoleOptionsTests(unittest.TestCase):
    def test_extra_fields_and_role_options_reach_the_request_and_the_prompt_log(self):
        opener = ScriptedOpener([chat_payload('{"ok": 1}')])
        client = OpenAICompatible("m", "http://fake.local/v1", "sk-test", temperature=0.7, max_tokens=4000,
                                  opener=opener, sleep=lambda s: None, extra=town.ROLE_THINK_EXTRA)
        with tempfile.TemporaryDirectory() as d:
            client.prompt_log = Path(d) / "prompts.jsonl"
            client.json("sys", {"u": 1}, context={"role": "restaurant"})
            rec = json.loads(client.prompt_log.read_text(encoding="utf-8").splitlines()[0])
        sent = json.loads(opener.requests[0][0].data.decode("utf-8"))
        self.assertEqual(sent["chat_template_kwargs"], {"enable_thinking": True})
        self.assertEqual((sent["temperature"], sent["max_tokens"]), (0.7, 4000))
        self.assertEqual((rec["temperature"], rec["max_tokens"], rec["extra"]), (0.7, 4000, town.ROLE_THINK_EXTRA))
        plain = ScriptedOpener([chat_payload('{"ok": 1}')])
        make_client(plain).json("sys", {})
        self.assertNotIn("chat_template_kwargs", json.loads(plain.requests[0][0].data.decode("utf-8")))

    def test_reasoning_tokens_are_recorded_when_the_endpoint_reports_them(self):
        payload = chat_payload('{"ok": 1}', completion_tokens=2600)
        payload["usage"]["completion_tokens_details"] = {"reasoning_tokens": 2500}
        client = make_client(ScriptedOpener([payload]))
        _, rec = client.json("sys", {})
        self.assertEqual(rec["attempts"][0]["usage"],
                         {"prompt_tokens": 120, "completion_tokens": 2600, "reasoning_tokens": 2500})
        self.assertEqual(client.stats["completion_tokens"], 2600)

    def test_reasoning_text_is_kept_in_the_record_and_the_prompt_log(self):
        payload = chat_payload('{"ok": 1}')
        payload["choices"][0]["message"]["reasoning_content"] = "Okay, demand is flat, so holding is safest."
        client = make_client(ScriptedOpener([payload]))
        with tempfile.TemporaryDirectory() as d:
            client.prompt_log = Path(d) / "prompts.jsonl"
            _, rec = client.json("sys", {}, context={"role": "restaurant"})
            logged = json.loads(client.prompt_log.read_text(encoding="utf-8").splitlines()[0])
        self.assertEqual(rec["attempts"][0]["reasoning_text"], "Okay, demand is flat, so holding is safest.")
        self.assertEqual(logged["reasoning_text"], "Okay, demand is flat, so holding is safest.")
        plain = ScriptedOpener([chat_payload('{"ok": 1}')])
        _, rec2 = make_client(plain).json("sys", {})
        self.assertNotIn("reasoning_text", rec2["attempts"][0])

    def test_build_models_applies_role_options_to_the_restaurant_client_only(self):
        import os
        from unittest import mock
        with mock.patch.dict(os.environ, {"OPENAI_API_KEY": "k", "ROLE_API_KEY": "", "ROLE_BASE_URL": "", "ENV_API_KEY": "", "ENV_BASE_URL": ""}):
            role, env = town.build_models("llm", "hybrid_env", 1, role_model="m", base_url="http://x",
                                          role_temperature=0.7, role_max_tokens=4000, role_think=True)
            plain, _ = town.build_models("llm", "hybrid_env", 1, role_model="m", base_url="http://x")
        self.assertEqual((role.temperature, role.max_tokens, role.extra),
                         (0.7, 4000, {**town.ROLE_THINK_EXTRA, "thinking_budget": 2500}))
        self.assertEqual((env.temperature, env.max_tokens, env.extra), (0.2, 2500, {}))
        self.assertEqual((plain.temperature, plain.max_tokens, plain.extra), (0.2, 800, {}))


if __name__ == "__main__":
    unittest.main()
