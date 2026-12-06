"""v0.9 tests: capability cards (profile validation, public view, catalogue, the hourly share outside the dayparts a
store serves, the window cap), the books by daypart, the working-card memory (decision ledger, two-stage review,
system_sync, checkpoint and resume), the two-step judge prompt and schema, and the byte-identity of the v0.8.0
real-place prompts with the v0.9 features off. Run: python -m unittest test_town_v09"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import town

HERE = Path(__file__).resolve().parent
DC = str(HERE / "profiles" / "dc_foggy_dupont_2025.json")
DC_SCENARIO = str(HERE / "scenarios" / "dc_2025.json")
FROZEN_V080 = json.loads((HERE / "prompts" / "frozen_prompts_v080.json").read_text(encoding="utf-8"))["prompts"]
V08_OFF = {"capability_cards_enabled": False, "report_dayparts_pnl": False}


def dc_world(**overrides) -> dict:
    return town.new_world(profiles=DC, rule_overrides={"env_shocks_source": "scripted", **overrides})


def hold_month(world: dict):
    engine, env = town.WorldEngine(), town.RuleEnvironment(world["rules"])
    nxt, snap = engine.begin_month(world)
    props = [town._hold_proposal(s["id"], snap["month"]) for s in nxt["stores"]]
    return engine.settle(nxt, snap, props, env.adjudicate(snap, props))


def store(world: dict, sid: str) -> dict:
    return next(s for s in world["stores"] if s["id"] == sid)


class FakeEnvLLM:
    """Records the payload it is given and approves every plan as a hold."""
    strict_schema = False

    def __init__(self):
        self.payloads = []

    def json(self, system, payload, context=None):
        self.payloads.append({"system": system, "payload": payload, "context": context})
        decisions = [{"agent_id": p["agent_id"], "approved": True, "reason": "fine", "check": "all measures admissible",
                      "public_summary": "holds", "effects": {}} for p in payload["proposals"]]
        return {"public_explanation": "quiet month", "decisions": decisions}, {"usage": {}}


# ---------------------------------------------------------------------------------------------
class FrozenPromptTests(unittest.TestCase):
    def test_v080_real_place_prompts_are_byte_identical_with_the_v09_features_off(self):
        rules = town.new_world(profiles=DC, rule_overrides=V08_OFF)["rules"]
        self.assertEqual(town.real_place_role_prompt(rules, disclosure="hidden", brand_shown=True, plan_detail="specific"),
                         FROZEN_V080["real_place_role_hidden_brand_specific_dc"])
        self.assertEqual(town.real_place_role_prompt(rules, disclosure="told", brand_shown=True, plan_detail="specific"),
                         FROZEN_V080["real_place_role_told_brand_specific_dc"])
        self.assertEqual(town.real_place_env_prompt(rules, style="free", shocks=True, strict=True),
                         FROZEN_V080["real_place_env_free_shocks_strict_dc"])
        self.assertEqual(town.real_place_env_prompt(rules, style="free", shocks=True, strict=False),
                         FROZEN_V080["real_place_env_free_shocks_dc"])
        self.assertEqual(town.real_place_env_prompt(rules, style="descriptive", shocks=False, strict=False),
                         FROZEN_V080["real_place_env_descriptive_scripted_dc"])
        self.assertEqual(town.reflection_system_prompt(None, rules=rules), FROZEN_V080["reflection_dc"])
        self.assertEqual(town.reflection_system_prompt(), FROZEN_V080["reflection_legacy"])
        # the run1 / run2 judge prompt was the strict variant
        saved = (HERE / "outputs" / "v08_dc" / "run1" / "judge_system_prompt.txt")
        if saved.exists():
            self.assertEqual(saved.read_text(encoding="utf-8"), FROZEN_V080["real_place_env_free_shocks_strict_dc"])

    def test_hold_month_is_unchanged_by_capability_cards_when_nobody_opens_outside_its_dayparts(self):
        _, ev_on = hold_month(dc_world())
        _, ev_off = hold_month(dc_world(**V08_OFF))
        self.assertEqual(ev_on["ledger"], ev_off["ledger"])
        self.assertEqual(ev_on["hourly"]["units_served"], ev_off["hourly"]["units_served"])


class CapabilityCardTests(unittest.TestCase):
    def test_profile_cards_load_and_are_public(self):
        cfg = town.load_restaurant_profiles(DC)
        by_id = {r["restaurant_id"]: r for r in cfg["restaurants"]}
        self.assertIn("breakfast", by_id["MCD-1"]["capabilities"]["dayparts_served"])
        self.assertNotIn("breakfast", by_id["MCD-2"]["capabilities"]["dayparts_served"])
        self.assertEqual(by_id["MCD-4"]["capabilities"]["max_daily_hours"], 16)
        self.assertTrue(cfg["world"]["rules"]["capability_cards_enabled"])
        w = dc_world()
        self.assertEqual(town.public_store_view(store(w, "MCD-2"))["capabilities"]["seats"], 33)
        self.assertEqual(town.store_max_daily_hours(store(w, "MCD-4"), w["rules"]), 16)
        self.assertEqual(town.store_max_daily_hours(store(w, "MCD-4"), {**w["rules"], **V08_OFF}), 24)
        f = town.capability_hour_factors(store(w, "MCD-2"), w["rules"])
        self.assertEqual((f[7], f[12], f[23]), (0.2, 1.0, 1.0))
        self.assertEqual(town.capability_hour_factors(store(w, "MCD-1"), w["rules"]), [1.0] * 24)
        self.assertEqual(town.capability_hour_factors(store(w, "MCD-2"), {**w["rules"], **V08_OFF}), [1.0] * 24)

    def test_capability_validation(self):
        for bad in ({"dayparts_served": ["brunch"]}, {"max_daily_hours": 30}, {"delivery": "yes"}, {"seats": -1}, {"menu": "x"},
                    {"dayparts_served": []}):
            with self.assertRaises(ValueError):
                town.validate_capabilities(bad, "x")
        self.assertEqual(town.validate_capabilities({"dayparts_served": ["lunch", "breakfast"]}, "x")["dayparts_served"],
                         ["breakfast", "lunch"])
        self.assertEqual(town.daypart_of_hour(23), "late_evening")
        self.assertEqual(town.daypart_of_hour(6), "breakfast")

    def test_snapshot_carries_the_catalogue_only_when_enabled(self):
        w = dc_world()
        nxt, snap = town.WorldEngine().begin_month(w)
        cat = snap["catalogue"]
        self.assertEqual(len(cat["restaurants"]), 5)
        self.assertIn("buy another restaurant", cat["no_channel_for"])
        self.assertIn("hiring needs cash above 50,000", cat["every_restaurant_may_adjust"]["staffing"])
        cava = next(c for c in cat["restaurants"] if c["id"] == "MCD-4")
        self.assertEqual(cava["format"]["max_daily_hours"], 16)
        self.assertIn("4 to 16 hours", cava["opening_window"])
        self.assertIn("late_morning, lunch", cava["opening_window"])
        self.assertEqual(cava["now"]["average_check"], 15.5)
        self.assertEqual(cava["neighbourhood"], "North")                                 # slot; localized at the boundary
        self.assertEqual(town.localize(snap, w["rules"])["catalogue"]["restaurants"][3]["neighbourhood"], "Dupont Circle")
        _, snap_off = town.WorldEngine().begin_month(dc_world(**V08_OFF))
        self.assertNotIn("catalogue", snap_off)

    def test_a_store_without_a_breakfast_menu_draws_a_small_share_before_ten(self):
        w_on, w_off = dc_world(), dc_world(**V08_OFF)
        for w in (w_on, w_off):
            s = store(w, "MCD-2")
            s["open_from"], s["opening_hours"] = 6, 17                                     # 06:00-23:00
        _, ev_on = hold_month(w_on)
        _, ev_off = hold_month(w_off)
        u_on, u_off = ev_on["hourly"]["units_served"], ev_off["hourly"]["units_served"]
        bf_on, bf_off = sum(u_on["MCD-2"][6:10]), sum(u_off["MCD-2"][6:10])
        self.assertGreater(bf_on, 0)
        self.assertLess(bf_on, 0.5 * bf_off)
        self.assertGreater(sum(u_on["MCD-1"][6:10]), sum(u_off["MCD-1"][6:10]))         # McDonald's keeps more breakfast
        self.assertAlmostEqual(sum(u_on["MCD-2"][12:15]), sum(u_off["MCD-2"][12:15]), places=6)   # lunch unchanged

    def test_window_is_capped_at_the_formats_longest_day(self):
        w = dc_world()
        cava = store(w, "MCD-4")
        effects = {**town.empty_effects(), "open_from": 6, "open_to": 23}                  # 17 hours
        ok, code, msg, _, _ = town.check_effects(cava, effects, w["rules"], w["stores"])
        self.assertFalse(ok)
        self.assertEqual(code, "HOURS_OUT_OF_RANGE")
        self.assertIn("format allows", msg)
        ok2, _, _, applied, _ = town.check_effects(cava, effects, {**w["rules"], **V08_OFF}, w["stores"])
        self.assertTrue(ok2)
        self.assertEqual(applied["open_from"], 6)


class DaypartBooksTests(unittest.TestCase):
    def test_books_by_daypart_add_up_to_the_ledger(self):
        cur, ev = hold_month(dc_world())
        rows = {r["store_id"]: r for r in ev["ledger"]}
        for s in cur["stores"]:
            pnl = town.daypart_pnl(s, cur["rules"])
            row = rows[s["id"]]
            self.assertAlmostEqual(pnl["total"]["meals"], row["units_sold"], delta=0.6)
            self.assertAlmostEqual(pnl["total"]["revenue"], row["revenue"], delta=5.0)
            self.assertAlmostEqual(pnl["total"]["wages"], row["wages"], delta=1.0)
            self.assertAlmostEqual(pnl["total"]["utilities"], row["utilities"], delta=0.05)
            self.assertAlmostEqual(pnl["total"]["food_packaging_other"], row["variable_cost"], delta=5.0)
            self.assertAlmostEqual(pnl["total"]["contribution"],
                                   row["revenue"] - row["variable_cost"] - row["wages"] - row["utilities"], delta=10.0)
        chipotle = town.daypart_pnl(store(cur, "MCD-2"), cur["rules"])
        self.assertTrue(chipotle["bands"]["breakfast 06-09"]["closed"])
        self.assertFalse(chipotle["bands"]["lunch 12-14"].get("closed"))
        self.assertEqual(chipotle["bands"]["night 00-05"]["hours_open"], 0)
        mcd = town.daypart_pnl(store(cur, "MCD-1"), cur["rules"])
        self.assertEqual(mcd["bands"]["night 00-05"]["hours_open"], 6)
        self.assertIsNone(town.daypart_pnl(store(dc_world(), "MCD-1"), cur["rules"]))      # no month settled yet
        self.assertIn("last_month_books_by_daypart", town.private_view(cur, "MCD-1", [])["store"]["operations"])
        self.assertNotIn("last_month_books_by_daypart",
                         town.private_view({**cur, "rules": {**cur["rules"], **V08_OFF}}, "MCD-1", [])["store"]["operations"])


class JudgePromptTests(unittest.TestCase):
    def test_two_step_review_and_check_field(self):
        rules = dc_world()["rules"]
        text = town.real_place_env_prompt(rules, style="free", shocks=True, strict=False)
        for needle in ("Step one, admissibility", "'catalogue'", "'check'", "Step two, translation",
                       "never a restaurant's private notes"):
            self.assertIn(needle, text)
        self.assertIn("check", town.real_place_adjudication_schema(rules)["decisions"][0])
        self.assertNotIn("check", town.real_place_adjudication_schema({**rules, **V08_OFF})["decisions"][0])
        strict = town.adjudication_json_schema(True, "dayparts", cost_index=True, check=True)
        self.assertIn("check", strict["properties"]["decisions"]["items"]["required"])
        self.assertNotIn("check", town.adjudication_json_schema(True, "dayparts", cost_index=True)["properties"]["decisions"]["items"]["required"])
        env = town.EnvironmentAgent(FakeEnvLLM(), "hybrid_env", rules)
        self.assertIn("Step one", env.prompt)

    def test_validate_adjudication_keeps_the_check(self):
        w = dc_world()
        nxt, snap = town.WorldEngine().begin_month(w)
        props = [town._hold_proposal(s["id"], snap["month"]) for s in nxt["stores"]]
        raw = {"public_explanation": "ok", "decisions": [{"agent_id": p["agent_id"], "approved": True, "reason": "fine",
                                                          "check": f"{p['agent_id']}: nothing to check", "effects": {}}
                                                         for p in props]}
        adj = town.validate_adjudication(raw, snap, props, "hybrid_env", w["rules"], "llm")
        self.assertEqual(adj.decisions["MCD-1"]["environment_check"], "MCD-1: nothing to check")


class OwnerPromptTests(unittest.TestCase):
    def test_card_mode_and_catalogue_are_described(self):
        rules = dc_world()["rules"]
        card = town.real_place_role_prompt(rules, memory_mode="card")
        for needle in ("'working_card'", "'system_sync'", "decision ledger", "'catalogue'", "books by daypart",
                       "carried out only through this month's plan"):
            self.assertIn(needle, card)
        plain = town.real_place_role_prompt(rules)
        self.assertIn("'catalogue'", plain)
        self.assertNotIn("'working_card'", plain)
        with self.assertRaises(ValueError):
            town.real_place_role_prompt(rules, memory_mode="scratchpad")
        with self.assertRaises(ValueError):
            town.RestaurantAgent(town.MockRestaurantLLM(1), "MCD-1", rules=town.new_world()["rules"], memory_mode="card")
        agent = town.RestaurantAgent(town.MockRestaurantLLM(1), "MCD-1", rules=rules, memory_mode="card", brand_shown=True,
                                     plan_detail="specific")
        self.assertIn("'working_card'", agent.system_prompt)
        self.assertIn("ledger_review", agent.review_prompt)
        self.assertIn("sections_to_rewrite", agent.update_prompt)
        self.assertIn('"read"', agent.system_prompt)                                  # v0.9.1: records by address
        self.assertIn("\"read\": \"optional", agent.system_prompt)
        self.assertIn('"read"', agent.review_prompt)
        self.assertNotIn('"read"', town.real_place_role_prompt(rules))


class CardMemoryTests(unittest.TestCase):
    def test_ledger_entries_and_review_parsing(self):
        rules = dc_world()["rules"]
        settled = {"price": {"before": 11.0, "delta": 1.0, "after": 12.0}, "employees": {"before": 18, "delta": 2, "after": 20},
                   "opening_hours": {"before": 24, "delta": -7, "after": 17}, "open_from": {"before": 0, "delta": 6, "after": 6},
                   "quality": {"before": 1.0, "delta": 0.03, "after": 1.03}, "appeal_bonus_this_month": {"value": 0.0},
                   "flows": {"investment": 33000.0, "advertising_spend": 3000.0, "solicitation_spend": 0.0}}
        ex = {"status": "executed", "executed_action": {"effects": {"advertising": {"spend": 3000.0, "district": "South"}}}}
        prop = {"reasoning": "night trade is thin", "expected_effect": "lower costs"}
        entries = town.ledger_entries_from_month(1, ex, settled, prop, rules)
        kinds = [e["kind"] for e in entries]
        self.assertEqual(kinds, ["average_check", "staffing", "opening_window", "quality_investment", "advertising"])
        self.assertEqual(entries[2]["what"], "opens from 06:00 for 17 hours a day (was from 00:00 for 24 hours)")
        self.assertIn("Foggy Bottom", entries[4]["what"])
        self.assertEqual(entries[0]["review_month"], 3)
        self.assertEqual(entries[0]["reason"], "night trade is thin")
        nope = town.ledger_entries_from_month(2, {"status": "rejected_by_environment", "reason": "no channel for a branch",
                                                  "proposed": {"action": "open a second branch"}}, settled, prop, rules)
        self.assertEqual((nope[0]["kind"], nope[0]["status"], nope[0]["area_reason"]),
                         ("plan_not_carried_out", "not_carried_out", "no channel for a branch"))
        out, errors = town._card_review_from({"lesson": "ok", "ledger_review": [{"id": "D01-1", "verdict": "Keep", "evidence": "x"},
                                                                                {"id": "D01-9", "verdict": "drop"}],
                                              "affected_sections": ["tested_facts", "recent_experiences"]}, ["D01-1", "D01-2"])
        self.assertEqual(out["ledger_review"], [{"id": "D01-1", "verdict": "keep", "evidence": "x"}])
        self.assertEqual(out["affected_sections"], ["tested_facts"])
        self.assertTrue(any("D01-9" in e for e in errors) and any("D01-2" in e for e in errors))
        self.assertIsNone(town._card_review_from({"lesson": ""}, [])[0])
        upd, errs = town._card_update_from({"sections": {"tested_facts": "a" * 900, "market_and_rivals": "b"}}, ["tested_facts"])
        self.assertEqual(len(upd["sections"]["tested_facts"]), town.CARD_SECTION_MAX_CHARS)
        self.assertNotIn("market_and_rivals", upd["sections"])
        notes = town.empty_card_notes("keep the night shift")
        notes["ledger"] = entries
        changed = town.apply_ledger_review(notes, [{"id": "D01-1", "verdict": "drop", "evidence": "sales fell"},
                                                   {"id": "D01-2", "verdict": "need_more_data", "evidence": ""}], 3)
        by_id = {e["id"]: e for e in notes["ledger"]}
        self.assertEqual(by_id["D01-1"]["status"], "dropped")
        self.assertEqual(by_id["D01-2"]["review_month"], 4)
        self.assertEqual(by_id["D01-3"]["unanswered"], 1)
        self.assertIn("D01-1", changed)
        self.assertEqual(town.card_view(notes)["sections"]["standing_decisions_and_open_questions"], "keep the night shift")
        summary = town.ledger_summary(notes, 4)
        self.assertEqual(summary["due_for_review_this_month"], ["D01-2", "D01-3", "D01-4", "D01-5"])

    def test_card_run_writes_ledger_card_and_system_sync_and_survives_resume(self):
        d = tempfile.mkdtemp()
        rules = town.new_world(profiles=DC)["rules"]
        env = town.MockEnvironmentLLM(1, rules=rules)
        w = town.simulate(months=3, mode="mock", seed=1, output_dir=d, quiet=True, scenario=DC_SCENARIO, profiles=DC,
                          role_llm=town.MockRestaurantLLM(1), env_llm=env, brand_stories=True, plan_detail="specific",
                          memory_mode="card")
        ckpt = json.loads((Path(d) / "checkpoint.json").read_text(encoding="utf-8"))
        self.assertEqual(ckpt["memory_mode"], "card")
        self.assertEqual(ckpt["notes"], {})                                          # v0.9.1: the record files are canonical
        rs = town.RunStore(Path(d))
        notes = {s["id"]: rs.load_notes(s["id"]) for s in w["stores"]}
        self.assertTrue(all(town.is_card_notes(n) for n in notes.values()))
        all_entries = [e for n in notes.values() for e in n["ledger"]]
        self.assertTrue(all_entries, "the mock restaurants act, so the ledger has entries")
        self.assertTrue(any(e["status"] in ("kept", "dropped") or e["review_month"] >= 4 for e in all_entries if e["month"] == 1))
        events = [json.loads(l) for l in (Path(d) / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        last = events[-1]["reflections"]
        sid = next(s for s, r in last.items() if r.get("sections_written"))
        self.assertTrue(notes[sid]["card"]["tested_facts"].startswith("mock tested_facts"))
        self.assertEqual(notes[sid]["card_versions"]["tested_facts"], len([h for h in notes[sid]["card_history"] if h["section"] == "tested_facts"]))
        self.assertIn("M3:", notes[sid]["card"]["recent_experiences"])
        self.assertTrue(any(r.get("ledger_review") for r in last.values()))
        meta = json.loads((Path(d) / "run_metadata.json").read_text(encoding="utf-8"))
        self.assertEqual((meta["memory_mode"], meta["reflection_enabled"], meta["capability_cards_enabled"]), ("card", True, True))
        pv = town.private_view(w, "MCD-1", [], notes["MCD-1"], memory_mode="card", month=4)
        self.assertNotIn("my_notes", pv)
        self.assertEqual(set(pv["working_card"]["sections"]), set(town.CARD_SECTIONS))
        sync = pv["system_sync"]
        self.assertEqual(sync["official_state"]["month_being_planned"], 4)
        self.assertEqual(len(sync["competitors_now"]), 4)
        self.assertIn("decision_ledger", sync)
        self.assertIn("last_month_books_by_daypart", pv["store"]["operations"])
        init = json.loads((Path(d) / "initial_world.json").read_text(encoding="utf-8"))
        self.assertEqual(len(init["stores"][0]["prior_hourly_units"]), 24)
        first = town.private_view(init, "MCD-1", [], town.empty_card_notes(), memory_mode="card", month=1)
        self.assertIn("reference_month_books_by_daypart", first["store"]["operations"])
        self.assertNotIn("prior_hourly_units", first["store"])
        town.simulate(months=1, resume=True, mode="mock", output_dir=d, quiet=True, role_llm=town.MockRestaurantLLM(1), env_llm=env)
        ckpt2 = json.loads((Path(d) / "checkpoint.json").read_text(encoding="utf-8"))
        self.assertEqual((ckpt2["memory_mode"], ckpt2["world"]["month"]), ("card", 4))
        self.assertTrue(town.is_card_notes(rs.load_notes("MCD-1")))

    def test_both_review_stages_receive_the_public_report_and_the_rivals(self):
        seen = []

        class Spy(town.MockRestaurantLLM):
            def reflect(self, info, stage=None):
                seen.append((stage, info))
                return super().reflect(info, stage)

        d = tempfile.mkdtemp()
        town.simulate(months=1, mode="mock", seed=1, output_dir=d, quiet=True, scenario=DC_SCENARIO, profiles=DC,
                      role_llm=Spy(1), env_llm=FakeEnvLLM(), brand_stories=True, plan_detail="specific", memory_mode="card")
        stages = {s for s, _ in seen}
        self.assertEqual(stages, {"review", "update"})
        for stage, info in seen:
            self.assertIn("competitors_now", info)
            self.assertEqual(len(info["competitors_now"]), 4)
            self.assertIn("Month 1 status report", info["public_status_report"])
            self.assertNotIn("working_card", json.dumps(info["competitors_now"]))
        review = next(i for s, i in seen if s == "review")
        self.assertIn("books_by_daypart", review)
        self.assertIn("ledger_due", review)

    def test_the_judge_sees_the_catalogue_but_never_the_cards(self):
        d = tempfile.mkdtemp()
        env = FakeEnvLLM()
        town.simulate(months=1, mode="mock", seed=1, output_dir=d, quiet=True, scenario=DC_SCENARIO, profiles=DC,
                      role_llm=town.MockRestaurantLLM(1), env_llm=env, brand_stories=True, plan_detail="specific", memory_mode="card")
        payload = env.payloads[0]["payload"]
        self.assertEqual([c["neighbourhood"] for c in payload["snapshot"]["catalogue"]["restaurants"]][:2],
                         ["Golden Triangle", "Foggy Bottom"])
        self.assertNotIn("working_card", json.dumps(payload))
        self.assertNotIn("system_sync", json.dumps(payload))
        self.assertIn("Step one", env.payloads[0]["system"])
        events = [json.loads(l) for l in (Path(d) / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(events[0]["adjudication"]["decisions"]["MCD-1"]["environment_check"], "all measures admissible")


class RecordStoreTests(unittest.TestCase):
    """v0.9.1: one record directory per restaurant, the judge and the area; references by address; the read round;
    resume from the files alone."""

    def test_read_requests_are_bounded_and_deduplicated(self):
        self.assertEqual(town._requested_reads({"read": ["a", "a", "b", "c", "d"]}), ["a", "b", "c"])
        self.assertEqual(town._requested_reads({"read": " x "}), ["x"])
        self.assertEqual(town._requested_reads({"read": 5}), [])
        self.assertEqual(town._requested_reads("nope"), [])
        self.assertTrue(town.REF_PATTERN.match("ledger/D01-3") and town.REF_PATTERN.match("books/M00"))
        self.assertIsNone(town.REF_PATTERN.match("books/M1"))
        self.assertIsNone(town.REF_PATTERN.match("../MCD-2/card.json"))

    def test_layout_references_reads_and_resume_from_files(self):
        d = tempfile.mkdtemp()
        root = Path(d)
        rules = town.new_world(profiles=DC)["rules"]
        env = town.MockEnvironmentLLM(1, rules=rules)
        w = town.simulate(months=3, mode="mock", seed=1, output_dir=d, quiet=True, scenario=DC_SCENARIO, profiles=DC,
                          role_llm=town.MockRestaurantLLM(1), env_llm=env, brand_stories=True, plan_detail="specific",
                          memory_mode="card")
        rs = town.RunStore(root)
        for sid in ("MCD-1", "MCD-2", "MCD-3", "MCD-4", "MCD-5"):
            rd = root / "restaurants" / sid
            for name in ("profile.json", "card.json", "books/M00.json", "books/M01.json", "books/M03.json",
                         "plans/M01.json", "plans/M03.json", "lessons/M01.md", "lessons/M03.md", "sections/tested_facts.jsonl"):
                self.assertTrue((rd / name).exists(), f"{sid}/{name}")
        self.assertTrue((root / "restaurants" / "MCD-1" / "ledger" / "decisions.jsonl").exists())   # a store that acted
        for name in ("judge/prompt.txt", "judge/M01.json", "judge/M03.json", "public/status_reports.jsonl", "public/history.jsonl",
                     "public/catalogue.json"):
            self.assertTrue((root / name).exists(), name)
        prof = json.loads((root / "restaurants" / "MCD-2" / "profile.json").read_text(encoding="utf-8"))
        self.assertEqual(prof["neighbourhood"], "Foggy Bottom")
        self.assertNotIn("breakfast", prof["capabilities"]["dayparts_served"])
        self.assertIn("business_philosophy", prof["brand"])
        self.assertEqual(prof["calibration"]["monthly_revenue_target"], 267750.0)
        card = json.loads((root / "restaurants" / "MCD-1" / "card.json").read_text(encoding="utf-8"))
        self.assertEqual(card["month_being_planned"], 4)
        self.assertEqual(card["sections"]["tested_facts"]["ref"], "sections/tested_facts")
        self.assertTrue(card["sections"]["tested_facts"]["text"].startswith("mock tested_facts"))
        refs = card["references"]
        self.assertEqual([x["ref"] for x in refs["lessons"]], ["lessons/M01", "lessons/M02", "lessons/M03"])
        self.assertEqual(refs["books"][0]["ref"], "books/M00")
        self.assertIn("reference month", refs["books"][0]["overview"])
        self.assertIn("net profit", refs["books"][1]["overview"])
        self.assertTrue(refs["ledger"] and all(x["ref"].startswith("ledger/D") for x in refs["ledger"]))
        self.assertIn("decision_ledger", card["system_sync"])
        # reads: only the restaurant's own records, only the known address forms
        self.assertIsNone(rs.read_ref("MCD-1", "../MCD-2/profile.json"))
        self.assertIsNone(rs.read_ref("MCD-1", "restaurants/MCD-2/card.json"))
        self.assertIsNone(rs.read_ref("MCD-1", "lessons/M09"))
        self.assertEqual(rs.read_ref("MCD-1", "books/M01")["month"], 1)
        self.assertEqual(rs.read_ref("MCD-1", "profile")["restaurant_id"], "MCD-1")
        self.assertTrue(rs.read_ref("MCD-1", "sections/tested_facts")["text"].startswith("mock tested_facts"))
        self.assertIn("Month 1", rs.read_ref("MCD-1", "lessons/M01"))
        self.assertEqual(rs.read_ref("MCD-1", "ledger/D01-1")["id"], "D01-1")
        # the mock asked to read in its month-2 plan (two real addresses, one bad) and in its month-3 review
        plan2 = json.loads((root / "restaurants" / "MCD-1" / "plans" / "M02.json").read_text(encoding="utf-8"))
        self.assertEqual(plan2["proposal"]["reads"][0]["requested"], ["books/M00", "ledger/D01-1", "../other"])
        self.assertEqual(plan2["proposal"]["reads"][0]["returned"], ["books/M00", "ledger/D01-1"])
        self.assertIn("environment_check", plan2["decision"])
        self.assertEqual(plan2["outcome"]["status"], "executed")
        plan3 = json.loads((root / "restaurants" / "MCD-1" / "plans" / "M03.json").read_text(encoding="utf-8"))
        self.assertEqual(plan3["review"]["reads"][0]["requested"], ["lessons/M01"])
        self.assertIn("tested_facts", plan3["card_update"]["sections_written"])
        events = [json.loads(l) for l in (root / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        rec2 = next(r for r in events[1]["proposals"] if r["agent_id"] == "MCD-1")
        self.assertEqual(rec2["reads"][0]["returned"], ["books/M00", "ledger/D01-1"])
        ledger_entry = rs.read_ref("MCD-1", "ledger/D01-1")
        self.assertEqual(ledger_entry["evidence_refs"][:2], ["plans/M01", "books/M01"])
        # the judge's pack and the public records
        j1 = json.loads((root / "judge" / "M01.json").read_text(encoding="utf-8"))
        self.assertIn("catalogue", j1["received"]["snapshot"])
        self.assertEqual(j1["received"]["snapshot"]["stores"][0]["district"], "Golden Triangle")
        self.assertIn("decisions", j1["answered"])
        self.assertNotIn("working_card", json.dumps(j1["received"]))
        reports = [json.loads(l) for l in (root / "public" / "status_reports.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual([r["month"] for r in reports], [1, 2, 3])
        self.assertIn("Month 1 status report", reports[0]["text"])
        # resume from the files alone: the checkpoint names the root and carries no notes
        ckpt = json.loads((root / "checkpoint.json").read_text(encoding="utf-8"))
        self.assertEqual(ckpt["notes"], {})
        self.assertEqual(ckpt["memory"]["mode"], "card")
        before = rs.load_notes("MCD-1")
        self.assertEqual(len(before["lessons"]), 3)
        town.simulate(months=1, resume=True, mode="mock", output_dir=d, quiet=True, role_llm=town.MockRestaurantLLM(1), env_llm=env)
        after = rs.load_notes("MCD-1")
        self.assertEqual(len(after["lessons"]), 4)
        self.assertGreaterEqual(after["card_versions"]["tested_facts"], before["card_versions"]["tested_facts"])
        self.assertEqual(json.loads((root / "restaurants" / "MCD-1" / "card.json").read_text(encoding="utf-8"))["month_being_planned"], 5)
        self.assertTrue((root / "restaurants" / "MCD-1" / "books" / "M04.json").exists())
        events = [json.loads(l) for l in (root / "events.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(len(events), 4)
        self.assertTrue(events[3]["reflections"]["MCD-1"].get("ledger_review") is not None)

    def test_frozen_v090_prompts_match_the_run3_record(self):
        frozen = json.loads((HERE / "prompts" / "frozen_prompts_v090.json").read_text(encoding="utf-8"))["prompts"]
        log = HERE / "outputs" / "v09_dc" / "run3_card_3m" / "prompts.jsonl"
        if not log.exists():
            self.skipTest("run3 record not present")
        seen = {}
        for line in log.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                seen.setdefault(r["role"], [m for m in r["messages"] if m["role"] == "system"][0]["content"])
        self.assertEqual(seen["restaurant"], frozen["run3_restaurant_card"])
        self.assertEqual(seen["environment"], frozen["run3_environment_strict_cards"])
        self.assertEqual(seen["restaurant_review"], frozen["run3_card_review"])
        self.assertEqual(seen["restaurant_card_update"], frozen["run3_card_update"])
        rules = town.new_world(profiles=DC)["rules"]
        self.assertNotEqual(town.card_review_prompt(rules), frozen["run3_card_review"])        # v0.9.1 texts moved on


if __name__ == "__main__":
    unittest.main()
