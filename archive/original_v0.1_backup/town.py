"""Mini Agentopia-inspired merchant town. Standard-library only. Python 3.10+."""
from __future__ import annotations
import argparse
import copy
import json
import math
import os
from pathlib import Path
import random
import re
from typing import Any
from urllib.request import Request, urlopen

DISTRICT_NAMES = ["North", "East", "South", "West", "Central"]
VALID_ACTIONS = {"set_price", "marketing", "hire", "layoff", "renovate", "hold"}


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def write_json(path: Path, obj: Any):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")


def append_jsonl(path: Path, item: Any):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")


def find_json(text: str):
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip(), flags=re.I)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        if start == -1:
            raise
        return json.JSONDecoder().raw_decode(text[start:])[0]


class OpenAICompatible:
    """Uses any OpenAI-compatible /chat/completions endpoint. No SDK required."""
    def __init__(self, model: str, base_url: str, api_key: str):
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        if not model or not api_key:
            raise ValueError("Missing model name or API key")

    def json(self, system: str, user: Any):
        req = Request(
            self.base_url + "/chat/completions",
            data=json.dumps({"model": self.model, "temperature": 0.2,
                             "messages": [{"role": "system", "content": system},
                                          {"role": "user", "content": json.dumps(user, ensure_ascii=False)}]}).encode(),
            headers={"Content-Type": "application/json", "Authorization": "Bearer " + self.api_key},
            method="POST",
        )
        with urlopen(req, timeout=100) as response:
            result = json.loads(response.read())
        return find_json(result["choices"][0]["message"]["content"])


class MockRestaurantLLM:
    """Deterministic policy only for offline smoke testing; not a research baseline."""
    def __init__(self, seed=42):
        self.seed = seed

    def decide(self, info):
        store = info["store"]
        month = info["month"]
        if store["last_profit"] < -1200 and store["price"] < 15:
            return {"action": "set_price", "value": round(store["price"] * 1.07, 2), "reason": "Protect margin after a loss"}
        if month % 3 == 1 and store["marketing"] < 1000 and store["cash"] > 15000:
            return {"action": "marketing", "value": 500, "reason": "Try a local promotion"}
        if month % 3 == 2 and store["price"] > 10:
            return {"action": "set_price", "value": round(store["price"] * 0.98, 2), "reason": "Test a modest price change"}
        return {"action": "hold", "value": 0, "reason": "Maintain operations"}


class MockEnvironmentLLM:
    def judge(self, snapshot, proposals):
        month = snapshot["month"]
        # deterministic narrative stress test: mild downturn at month 3
        shock = 0.92 if month == 3 else (1.04 if month == 4 else 1.0)
        changes = {d: (4 if month == 2 and d == "Central" else 0) for d in DISTRICT_NAMES}
        results = []
        for p in proposals:
            a = p["action"]
            results.append({"store_id": p["store_id"], "approved": True,
                            "impact": 1.07 if a == "marketing" else (1.02 if a == "renovate" else 1.0),
                            "reason": "Action is feasible within town operating rules"})
        return {"economic_index": round(snapshot["economic_index"] * shock, 3),
                "population_delta": changes,
                "news": "A modest demand downturn" if month == 3 else ("Economic conditions recover" if month == 4 else "Normal trading conditions"),
                "decisions": results}


class RestaurantAgent:
    def __init__(self, llm, store_id):
        self.llm = llm
        self.store_id = store_id

    def propose(self, snapshot, memory):
        store = next(s for s in snapshot["stores"] if s["id"] == self.store_id)
        district = snapshot["districts"][store["district"]]
        info = {"month": snapshot["month"], "economic_index": snapshot["economic_index"],
                "store": copy.deepcopy(store), "district": district,
                "other_stores": [{"id": s["id"], "district": s["district"], "price": s["price"],
                                  "last_revenue": s["last_revenue"]} for s in snapshot["stores"] if s["id"] != store["id"]],
                "public_news": snapshot["public_news"][-3:], "memory": memory[-4:]}
        if isinstance(self.llm, MockRestaurantLLM):
            proposal = self.llm.decide(info)
        else:
            system = ("You are the independent manager of one McDonald's-branded restaurant in a five-district toy town. "
                      "Your goal is to remain solvent and improve cumulative profit. You cannot change other stores. "
                      "Choose exactly ONE action for this month. JSON ONLY: "
                      '{"action":"hold|set_price|marketing|hire|layoff|renovate","value":number,"reason":string}. '
                      "set_price means new meal ticket price; marketing means one-off ad budget; "
                      "hire/layoff means number of employees; renovate means one-off investment. "
                      "Be economical. You see a limited local state and public reports, never hidden demand parameters.")
            proposal = self.llm.json(system, info)
        action = str(proposal.get("action", "hold")).lower()
        if action not in VALID_ACTIONS:
            action = "hold"
        try:
            value = float(proposal.get("value", 0))
        except (ValueError, TypeError):
            value = 0
        if not math.isfinite(value):
            value = 0
        return {"store_id": self.store_id, "action": action, "value": value,
                "reason": str(proposal.get("reason", ""))[:500]}


class EnvironmentAgent:
    def __init__(self, llm):
        self.llm = llm

    def adjudicate(self, snapshot, proposals):
        if isinstance(self.llm, MockEnvironmentLLM):
            raw = self.llm.judge(snapshot, proposals)
        else:
            system = ("You are the impartial Environment Model for an Agentopia-inspired toy town. "
                      "You do not own a restaurant. Given five store action proposals and the current town state, "
                      "(1) write one public economic update (2) decide whether each proposed action is feasible "
                      "(3) estimate a bounded temporary demand-attractiveness impact for marketing or renovation. "
                      "No knowledge of future outcomes. Do not invent customers or accounting outcomes. "
                      "Only program-side ledger determines revenue, profit and budgets. JSON ONLY with schema "
                      '{"news":string,"economic_index":number,"population_delta":{"North":integer,"East":integer,"South":integer,"West":integer,"Central":integer},'
                      '"decisions":[{"store_id":string,"approved":boolean,"impact":number,"reason":string}]}. '
                      "Economic index should be close to last month (0.8-1.2 multiplier), population changes modest (+/- 2%/district), "
                      "impact near 1.0 (0.8 to 1.2). Give a decision for EACH store. Base response on current town state and actions.")
            raw = self.llm.json(system, {"town": snapshot, "proposals": proposals})
        # All LLM outputs are validated and clamped; model cannot arbitrarily rewrite world state.
        prev_idx = snapshot["economic_index"]
        try:
            idx = float(raw.get("economic_index", prev_idx))
        except (TypeError, ValueError):
            idx = prev_idx
        if not math.isfinite(idx):
            idx = prev_idx
        idx = round(clamp(idx, max(0.6, prev_idx * .80), min(1.5, prev_idx * 1.20)), 4)
        population_delta = {}
        deltas = raw.get("population_delta", {})
        if not isinstance(deltas, dict):
            deltas = {}
        for name in DISTRICT_NAMES:
            pop = snapshot["districts"][name]["population"]
            try:
                delta = int(deltas.get(name, 0))
            except (ValueError, TypeError):
                delta = 0
            population_delta[name] = int(clamp(delta, -max(1, int(pop * .02)), max(1, int(pop * .02))))
        decisions = {}
        raw_ds = raw.get("decisions", [])
        for d in raw_ds if isinstance(raw_ds, list) else []:
            if not isinstance(d, dict) or d.get("store_id") not in {p["store_id"] for p in proposals}:
                continue
            try:
                impact = float(d.get("impact", 1))
            except (TypeError, ValueError):
                impact = 1
            if not math.isfinite(impact):
                impact = 1
            decisions[d["store_id"]] = {"approved": bool(d.get("approved", False)),
                                         "impact": round(clamp(impact, .8, 1.2), 3),
                                         "reason": str(d.get("reason", ""))[:500]}
        for p in proposals:
            decisions.setdefault(p["store_id"], {"approved": False, "impact": 1.0, "reason": "Missing environment judgment"})
        return {"news": str(raw.get("news", "No notable event"))[:500],
                "economic_index": idx, "population_delta": population_delta, "decisions": decisions}


def new_world():
    populations = [900, 1050, 850, 950, 1250]
    return {"month": 0, "economic_index": 1.0,
            "districts": {name: {"population": populations[i], "monthly_fastfood_budget_per_person": 27.0,
                                  "name": name} for i, name in enumerate(DISTRICT_NAMES)},
            "stores": [{"id": f"MCD-{i+1}", "name": f"McDonald's {name}", "district": name,
                        "price": 13.0, "cash": 50000.0, "staff": 7, "marketing": 0.0,
                        "quality": 1.0, "last_revenue": 0, "last_profit": 0,
                        "cumulative_profit": 0.0} for i, name in enumerate(DISTRICT_NAMES)],
            "public_news": [], "history": []}


def appeal(home: str, destination: str, store: dict, impact: float):
    i = DISTRICT_NAMES.index(home)
    j = DISTRICT_NAMES.index(destination)
    distance = min((i - j) % 5, (j - i) % 5)
    return math.exp(-0.95 * distance) * (13 / store["price"]) ** 1.35 * store["quality"] * impact


def apply_month(world: dict, proposals: list, adjudication: dict):
    """Trusted rule engine applies constrained judgments; simultaneous proposals."""
    next_state = copy.deepcopy(world)
    next_state["month"] += 1
    next_state["economic_index"] = adjudication["economic_index"]
    event = {"month": next_state["month"], "news": adjudication["news"],
             "population_delta": adjudication["population_delta"], "judgments": [], "ledger": [], "district_flows": []}
    for district, delta in adjudication["population_delta"].items():
        next_state["districts"][district]["population"] = max(0, world["districts"][district]["population"] + delta)
    impact = {s["id"]: 1.0 for s in next_state["stores"]}
    for p in proposals:
        store = next(s for s in next_state["stores"] if s["id"] == p["store_id"])
        jd = adjudication["decisions"][p["store_id"]]
        approved, reason = jd["approved"], jd["reason"]
        val = p["value"]
        # Cost, boundedness, physical feasibility are independently validated in trusted code.
        if approved:
            if p["action"] == "set_price" and 7 <= val <= 25:
                store["price"] = round(val, 2)
            elif p["action"] == "marketing" and 0 <= val <= 4000 and store["cash"] >= val:
                store["cash"] -= val
                store["marketing"] = val
                impact[store["id"]] = jd["impact"]
            elif p["action"] == "hire" and val.is_integer() and 1 <= val <= 3 and store["cash"] > 10000:
                store["staff"] += int(val)
            elif p["action"] == "layoff" and val.is_integer() and 1 <= val <= 3 and store["staff"] - val >= 3:
                store["staff"] -= int(val)
            elif p["action"] == "renovate" and 1000 <= val <= 10000 and store["cash"] >= val:
                store["cash"] -= val
                store["quality"] = round(min(1.4, store["quality"] + .03), 4)
                impact[store["id"]] = jd["impact"]
            elif p["action"] != "hold":
                approved, reason = False, "Rejected by program: infeasible cost or action value"
        event["judgments"].append({**p, "approved": approved, "impact": impact[store["id"]], "reason": reason})
    sales_by_store = {s["id"]: 0.0 for s in next_state["stores"]}
    for home, district in next_state["districts"].items():
        demand_budget = district["population"] * district["monthly_fastfood_budget_per_person"] * next_state["economic_index"]
        weights = [appeal(home, s["district"], s, impact[s["id"]]) for s in next_state["stores"]]
        denom = sum(weights)
        for s, weight in zip(next_state["stores"], weights):
            alloc = demand_budget * weight / denom
            sales_by_store[s["id"]] += alloc
            event["district_flows"].append({"origin": home, "destination_store": s["id"], "revenue": round(alloc, 2)})
    for s in next_state["stores"]:
        rev = round(sales_by_store[s["id"]], 2)
        # Cash accounting: variable costs + wages + rent; do not double count upfront investments.
        variable_cost = round(rev * .38, 2)
        wage = 1250 * s["staff"]
        rent = 2200
        operating_profit = round(rev - variable_cost - wage - rent, 2)
        s["cash"] = round(s["cash"] + operating_profit, 2)
        upfront = next(j for j in event["judgments"] if j["store_id"] == s["id"])
        investment = float(upfront["value"]) if upfront["approved"] and upfront["action"] in ("marketing", "renovate") else 0
        net_profit = round(operating_profit - investment, 2)
        s["last_revenue"] = rev
        s["last_profit"] = net_profit
        s["cumulative_profit"] = round(s["cumulative_profit"] + net_profit, 2)
        s["marketing"] = 0.0
        event["ledger"].append({"store_id": s["id"], "revenue": rev, "variable_cost": variable_cost,
                                "wages": wage, "rent": rent, "investment": investment,
                                "net_profit": net_profit, "ending_cash": s["cash"]})
    event["total_population"] = sum(d["population"] for d in next_state["districts"].values())
    event["total_revenue"] = round(sum(x["revenue"] for x in event["ledger"]), 2)
    next_state["public_news"].append({"month": next_state["month"], "economic_index": next_state["economic_index"],
                                      "news": event["news"], "population": event["total_population"]})
    next_state["history"].append({"month": next_state["month"], "total_revenue": event["total_revenue"]})
    return next_state, event


def broadcast(event: dict):
    """Same unredacted public message goes to every restaurant after settlement."""
    return {"month": event["month"], "news": event["news"], "population": event["total_population"],
            "judgments": event["judgments"], "market_total_revenue": event["total_revenue"],
            "store_results": event["ledger"]}


def simulate(months=6, mode="mock", seed=42, output_dir="outputs", role_model=None, env_model=None, base_url=None):
    if not (1 <= months <= 36):
        raise ValueError("Months must be 1..36")
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    if mode == "mock":
        role_llm, env_llm = MockRestaurantLLM(seed), MockEnvironmentLLM()
    else:
        endpoint = base_url or os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        key = os.environ.get("OPENAI_API_KEY", "")
        role_llm = OpenAICompatible(role_model or os.environ.get("ROLE_MODEL", ""), endpoint, key)
        env_llm = OpenAICompatible(env_model or os.environ.get("ENV_MODEL", ""), endpoint, key)
    agents = [RestaurantAgent(role_llm, f"MCD-{i+1}") for i in range(5)]
    environment = EnvironmentAgent(env_llm)
    world = new_world()
    memories = {a.store_id: [] for a in agents}
    write_json(output / "initial_world.json", world)
    for _ in range(months):
        snapshot = copy.deepcopy(world)
        proposals = [a.propose(snapshot, memories[a.store_id]) for a in agents]
        judgment = environment.adjudicate(snapshot, proposals)
        world, event = apply_month(world, proposals, judgment)
        message = broadcast(event)
        for a in agents:
            append_jsonl(output / "messages" / f"{a.store_id}.jsonl", message)
            store = next(s for s in world["stores"] if s["id"] == a.store_id)
            memories[a.store_id].append({"month": world["month"], "action": next(p for p in proposals if p["store_id"] == a.store_id),
                                          "revenue": store["last_revenue"], "profit": store["last_profit"], "cash": store["cash"]})
        append_jsonl(output / "events.jsonl", event)
        append_jsonl(output / "snapshots.jsonl", world)
        print(f"Month {world['month']:02d} | pop {message['population']} | market revenue ${message['market_total_revenue']:,.0f} | "
              + " ".join(f"{s['id']} ${s['last_profit']:+,.0f}" for s in world["stores"]))
    write_json(output / "final_world.json", world)
    write_json(output / "summary.json", {"mode": mode, "months": months, "population": sum(x["population"] for x in world["districts"].values()),
                                         "total_market_revenue_last_month": world["history"][-1]["total_revenue"],
                                         "stores": [{"id": s["id"], "cash": s["cash"], "price": s["price"],
                                                     "cumulative_profit": s["cumulative_profit"]} for s in world["stores"]]})
    return world


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--months", type=int, default=6)
    ap.add_argument("--mode", choices=["mock", "llm"], default="mock")
    ap.add_argument("--role-model")
    ap.add_argument("--env-model")
    ap.add_argument("--base-url")
    ap.add_argument("--output-dir", default="outputs")
    a = ap.parse_args()
    simulate(a.months, a.mode, output_dir=a.output_dir, role_model=a.role_model,
             env_model=a.env_model, base_url=a.base_url)
