"""Mini Merchant Town: an Agentopia-inspired prototype (standard library only, Python 3.10+).

Five independent RestaurantAgents (one fast-food shop per district, scenario label "McDonald's",
no real brand data), one EnvironmentModel (rule_env / hybrid_env / llm_env) and one trusted,
deterministic WorldEngine that is the only component allowed to change world state.

Independent small implementation inspired by Agentopia's separation of Role Agent / Environment
(God) Model / external persistent state / per-agent memory. It is NOT a fork or replica of
Agentopia. All parameters are synthetic; outputs are not predictions of any real business.

v0.3: restaurant actions are OPEN-ENDED free text (no fixed action menu). The environment model
interprets every action into bounded *effects* (price, one-off spend, staff delta, quality delta,
temporary attractiveness) and the engine checks and applies them. The legacy structured action
types (set_price / marketing / hire / layoff / renovate / hold) are still accepted as a subset.
Both the restaurant agents and the environment model see the public history of every store.

v0.7: the five restaurants may differ (a restaurant profile file sets each store's cash, price, staff, hours, food /
packaging / other operating cost rates, occupancy cost, service productivity, quality, reputation and awareness, plus
a fictional brand story that is shown to everyone or hidden), the owners may carry a private persona (an owner profile
file; personas are assigned to stores by a deterministic rotation and never reach the environment model or the other
owners), the environment model can run on its own endpoint and key (ENV_BASE_URL / ENV_API_KEY, Responses API with
a strict JSON schema), the town's macro and district shocks can come from the scenario only ("scripted"), and quality
investment can follow diminishing returns. Every v0.7 rule is gated, so worlds saved earlier replay unchanged.

Monthly pipeline (see README for details):
  1. WorldEngine.begin_month  -> applies exogenous scenario events, freezes ONE public snapshot
  2. five RestaurantAgents    -> independent free-form proposals (snapshot + private memory only)
  3. EnvironmentModel         -> ONE unified adjudication: approval + interpreted effects + explanation
  4. WorldEngine.settle       -> bounds/cash re-check, effect execution, demand allocation,
                                 financial ledger, population accounting, reputation update
  5. public bulletin          -> identical message to all five mailboxes; private memories updated
  6. persistence              -> events.jsonl, snapshots.jsonl, CSV ledgers, messages/*.jsonl
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import math
import os
import platform
import random
import re
import sys
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

VERSION = "0.9.2"
ACTION_TEXT_MAX = 1000     # v0.9.2 (was 400): the plan text kept in the proposal and shown to the judge
EVIDENCE_TEXT_MAX = 600    # v0.9.2 (was 300): evidence sentence of a ledger verdict
LEDGER_TEXT_MAX = 500      # v0.9.2 (was 240): reason / expected text of a ledger entry
HERE = Path(__file__).resolve().parent
SCENARIO_DIR = HERE / "scenarios"
PROFILE_DIR = HERE / "profiles"
BUILTIN_SCENARIOS = ("baseline", "central_population_boost")
PERSONALITY_MODES = ("neutral", "assigned")
FEEDBACK_MODES = ("basic", "enhanced")
QUALITY_MODES = ("step", "diminishing")
SHOCK_SOURCES = ("model", "scripted")
ENV_FALLBACKS = ("rule", "abort")
ROLE_FALLBACKS = ("hold", "abort")   # v0.7.2 "abort": a month in which every restaurant-model call failed stops the run
ENV_APIS = ("chat", "responses", "chat_reasoning")   # chat_reasoning: chat completions for a reasoning model (OpenRouter relay)
ROLE_APIS = ("chat", "chat_reasoning")               # v0.8: the restaurants may also be a remote reasoning model (big-model control)
REASONING_EFFORTS = ("none", "minimal", "low", "medium", "high", "xhigh", "max")
# Published list prices (USD per 1M tokens) used only to ESTIMATE the cost of remote environment calls.
MODEL_PRICES_PER_M = {"gpt-6.1-sol": {"input": 2.0, "cached_input": 0.10, "output": 10.0}}

DISTRICT_NAMES = ["North", "East", "South", "West", "Central"]
INITIAL_POPULATIONS = {"North": 900, "East": 1050, "South": 850, "West": 950, "Central": 1250}
AGENT_IDS = [f"MCD-{i + 1}" for i in range(5)]
VALID_ACTIONS = ("set_price", "marketing", "hire", "layoff", "renovate", "hold")   # legacy structured subset
OPEN_ACTION = "open"                                                                 # free-form action
ENV_KINDS = ("rule_env", "hybrid_env", "llm_env")
ENV_STYLES = ("free", "descriptive")   # free: the model writes the announcement; descriptive: facts only, advice filtered
# Words that turn a status report into advice; in descriptive mode an environment text containing them is withheld.
ADVICE_PATTERN = re.compile(r"\b(advis\w*|encourag\w*|recommend\w*|should|must|ought|suggest\w*|urg(e|ed|es|ing)|"
                            r"need(s|ed)? to|it is (prudent|wise|important|best|advisable) to|ensure|had better|"
                            r"would be wise|be careful|consider \w+ing)\b", re.I)
EFFECT_KEYS = ("price", "one_off_spend", "employees_delta", "hours_delta", "quality_delta", "attractiveness_adjustment",
               "advertising", "solicitation", "contract_bid", "acquisition")
OBJECT_EFFECTS = ("advertising", "solicitation", "contract_bid", "acquisition")
DISCLOSURE_LEVELS = ("hidden", "told")   # whether the restaurants are told about the town's market channels (v0.6)
PLAN_DETAIL_MODES = ("legacy", "specific")  # v0.7.1 "specific": every measure must carry its number, purpose and target
HOURS_MODELS = ("legacy", "dayparts")  # v0.7.2 "dayparts": 24-hour day with meal peaks, hourly staffing, utilities per open hour

# v0.6: every non-zero effect the environment records for a free-form plan must have a basis in the plan's own
# text or parameters (parameter names, or words). Effects without one are dropped by the engine (basis_check).
_WORDS = {
    "price": r"pric\w*|discount\w*|cheaper|dearer|markup|mark-up|per meal|menu at|charge|undercut",
    "staff": r"hir(e|es|ed|ing)|recruit\w*|staff\w*|employee\w*|crew|worker\w*|cook\w*|cashier\w*|headcount|lay ?offs?|laid off|"
             r"let go|dismiss\w*|fir(e|ed|ing) (one|two|three|a|an|\d)",
    "hours": r"hours?|opening times?|open (earlier|later|longer|from|until|till|all day|all night|overnight)|close (earlier|later|at)|"
             r"late[- ]night|breakfast|24/7|round the clock|around the clock|24 hours",
    "quality": r"qualit\w*|renovat\w*|refit\w*|refurbish\w*|remodel\w*|redecorat\w*|upgrad\w*|equipment|kitchen|fryer\w*|"
               r"menu|recipe\w*|ingredient\w*|train\w*|cleanli\w*|interior|seating|decor\w*|fresh\w*|service standard\w*",
    "promo": r"promot\w*|coupon\w*|deals?|specials?|offers?|events?|loyalty|sponsor\w*|sampl\w*|giveaway\w*|free |combo\w*|"
             r"happy hour|launch\w*|bundle\w*|voucher\w*|discount\w*|appeal\w*|attractiveness",
    "ads": r"advert\w*|ads?\b|campaign\w*|flyer\w*|leaflet\w*|poster\w*|billboard\w*|social media|radio|newspaper|publicity|"
           r"awareness|brand\w*|marketing|banner\w*|signage|word of mouth|online|sponsor\w*|logo",
    "solicit": r"solicit\w*|approach\w*|canvass\w*|tout\w*|lure|poach\w*|win over|invite\w*|outreach|street team|"
               r"go to (the )?[A-Za-z]+ (district|and)|send (staff|someone|people|a team)|door[- ]to[- ]door|hand out|"
               r"encourage (them|people|residents|customers)|persuade\w*|divert\w*|attract (residents|people|customers) (of|from|in)",
    "contract": r"contract\w*|partner\w*|supply\w*|supplier\w*|cater\w*|canteen|school|factory|clinic|office park|"
                r"university|institution\w*|bulk order\w*|(lunch|meal)e?s? for|tender\w*|bid\w*|corporate",
    "acquire": r"acqui\w*|buy(ing)? ?(out|the|mcd|another|a restaurant|up)|purchas\w* (the|mcd|another|a restaurant)|take ?over|"
               r"takeover|merg\w*|buyout|offer (for|to buy)|bid for mcd",
    "spend": r"spend\w*|invest\w*|budget\w*|buy\w*|purchas\w*|pay\w*|cost\w*|fund\w*|allocat\w*|\d[\d,]{2,}",
}
_PARAMS = {
    "price": ("price", "new_price", "menu_price", "set_price", "price_change", "target_price"),
    "staff": ("hire", "hires", "hiring", "layoff", "layoffs", "employees", "employees_delta", "staff", "staff_delta", "headcount",
              "new_staff", "add_staff", "cut_staff", "reduce_staff", "fire", "new_employees", "staff_change"),
    "hours": ("hours", "hours_delta", "opening_hours", "opening_hours_delta", "extend_hours", "extra_hours", "hours_change",
              "open_from", "open_to", "open_until", "close_at", "opening_hour", "closing_hour", "opening_window"),
    "quality": ("quality", "quality_delta", "quality_investment", "renovate", "renovation", "equipment", "training", "upgrade",
                "renovation_budget", "quality_spend"),
    "promo": ("promotion", "promo", "promotion_budget", "promo_budget", "discount", "attractiveness", "appeal", "event_budget",
              "campaign_budget", "marketing", "marketing_budget"),
    "ads": ("advertising", "advertising_spend", "advertising_budget", "ad_budget", "ad_spend", "ads", "advert", "flyers",
            "marketing", "marketing_budget", "campaign_budget", "social_media", "publicity"),
    "solicit": ("solicitation", "solicitation_spend", "solicitation_budget", "solicit", "outreach", "outreach_budget",
                "canvassing", "street_team", "solicit_spend"),
    "spend": ("spend", "budget", "amount", "investment", "cost", "spending", "expense", "money", "cash"),
    "contract": ("contract", "contract_bid", "discount", "contract_discount", "bid_discount", "institution", "supply_contract"),
    "acquire": ("acquisition", "acquire", "acquisition_price", "offer", "offer_price", "price_offer", "purchase_price",
                "takeover_price", "bid", "max_price", "target"),
}
_PARAMS["spend"] = tuple(sorted(set(_PARAMS["spend"] + _PARAMS["quality"] + _PARAMS["promo"] + _PARAMS["ads"] + _PARAMS["solicit"])))
_WORDS["spend"] = "|".join(_WORDS[k] for k in ("spend", "quality", "promo", "ads", "solicit"))
EFFECT_BASIS = {
    "price": (_PARAMS["price"], re.compile(r"\b(" + _WORDS["price"] + r")", re.I)),
    "one_off_spend": (_PARAMS["spend"], re.compile(r"\b(" + _WORDS["spend"] + r")", re.I)),
    "employees_delta": (_PARAMS["staff"], re.compile(r"\b(" + _WORDS["staff"] + r")", re.I)),
    "hours_delta": (_PARAMS["hours"], re.compile(r"\b(" + _WORDS["hours"] + r")", re.I)),
    "quality_delta": (_PARAMS["quality"], re.compile(r"\b(" + _WORDS["quality"] + r")", re.I)),
    "attractiveness_adjustment": (_PARAMS["promo"], re.compile(r"\b(" + _WORDS["promo"] + r")", re.I)),
    "advertising": (_PARAMS["ads"], re.compile(r"\b(" + _WORDS["ads"] + r")", re.I)),
    "solicitation": (_PARAMS["solicit"], re.compile(r"\b(" + _WORDS["solicit"] + r")", re.I)),
    "contract_bid": (_PARAMS["contract"], re.compile(r"\b(" + _WORDS["contract"] + r")", re.I)),
    "acquisition": (_PARAMS["acquire"], re.compile(r"\b(" + _WORDS["acquire"] + r")", re.I)),
}
# Plans whose wording means "change nothing": an approved plan with zero effects is then a plain hold, not a failure.
HOLD_PATTERN = re.compile(r"\b(hold|maintain\w*|keep\w*|continu\w*|observ\w*|monitor\w*|watch\w*|wait\w*|no change|"
                          r"status quo|stay the course|as (is|usual|before)|unchanged|same as last month|stick (to|with))\b", re.I)

# Parameter name and type expected for each legacy structured action. "hold" takes no parameters.
ACTION_PARAMETERS = {
    "set_price": ("price", float),
    "marketing": ("budget", float),
    "hire": ("count", int),
    "layoff": ("count", int),
    "renovate": ("amount", float),
    "hold": (None, None),
}

# Synthetic economic rules. They are copied into the world state so a run is self-describing
# and a scenario file may override individual values ("overrides.rules").
DEFAULT_RULES = {
    "budget_per_person": 27.0,          # monthly fast-food spending per resident (synthetic)
    "distance_decay": 0.95,             # exp(-decay * ring_distance)
    "price_elasticity": 1.35,           # (reference_price / price) ** elasticity
    "reference_price": 13.0,
    "price_min": 7.0, "price_max": 25.0,
    "spend_max": 10000.0,               # one-off cash spend per month (any purpose)
    "marketing_min": 0.0, "marketing_max": 4000.0,     # legacy structured 'marketing' bound
    "hire_min": 1, "hire_max": 3, "hire_cash_floor": 10000.0,
    "layoff_min": 1, "layoff_max": 3,
    "employees_delta_max": 3,
    "employees_min": 3, "employees_max": 20,
    "renovate_min": 1000.0, "renovate_max": 10000.0,   # legacy structured 'renovate' bound
    "quality_step": 0.03, "quality_max": 1.4, "quality_spend_floor": 1000.0,
    "variable_cost_rate": 0.38,         # ingredients and packaging, share of revenue
    # Structured units: one decision period is one month of `operating_days_per_month` operating days;
    # wages, rent and service capacity are defined per operating day and the monthly figures below are
    # derived from them (derive_monthly_rules) unless a scenario override sets a monthly figure directly.
    "operating_days_per_month": 25,
    "daily_wage_per_employee": 50.0,    # per employee per operating day        -> 1250 per month
    "daily_rent": 88.0,                 # per operating day                     -> 2200 per month
    "meals_per_employee_per_day": 13.2, # service capacity per employee per day -> 330 per month
    "wage_per_employee": 1250.0,        # derived
    "rent": 2200.0,                     # derived
    "capacity_per_employee": 330.0,     # derived: meals per employee per month before service quality suffers
    # Opening hours (v0.5): wages and service capacity scale with hours/default; appeal rises mildly with hours.
    "opening_hours_default": 12, "opening_hours_min": 8, "opening_hours_max": 18, "hours_delta_max": 4,
    "hours_appeal_elasticity": 0.25,
    # Service capacity cap (v0.6.12): a restaurant serves at most capacity x (1 + capacity_overload_max) meals a
    # month (contracted meals first); custom beyond that is turned away and the money stays with the residents
    # (spent at home or in other food shops); the reputation rule uses the demanded load (queues still hurt).
    "service_capacity_cap_enabled": True,       # False for worlds saved before v0.6.12 (their replays stay unchanged)
    "capacity_overload_max": 0.25,
    # Demographics (v0.5): four age bands per district; only part of the population buys fast food.
    "demographics_enabled": True,
    "age_bands": ["age_0_4", "age_5_14", "age_15_64", "age_65_plus"],
    "age_band_labels": {"age_0_4": "0-4 years", "age_5_14": "5-14 years", "age_15_64": "15-64 years",
                        "age_65_plus": "65 years and older"},
    "age_band_shares": {"age_0_4": 0.05, "age_5_14": 0.10, "age_15_64": 0.70, "age_65_plus": 0.15},
    "age_band_budget_weight": {"age_0_4": 0.0, "age_5_14": 0.5, "age_15_64": 1.0, "age_65_plus": 0.5},
    "budget_per_customer_equivalent": None,  # derived in new_world: initial market = budget_per_person x population
    "birth_rate_per_month": 0.001,           # births per resident per month, all into age_0_4
    "death_rate_per_month": {"age_0_4": 0.0001, "age_5_14": 0.0001, "age_15_64": 0.0002, "age_65_plus": 0.004},
    "aging_months": {"age_0_4": 60, "age_5_14": 120, "age_15_64": 600},   # expected months spent in a band
    "environment_birth_death_shock_max_multiple": 2.0,                     # extra births/deaths the environment may add
    "reputation_min": 0.7, "reputation_max": 1.3, "reputation_speed": 0.25, "overload_penalty": 0.3,
    "attractiveness_adj_min": -0.2, "attractiveness_adj_max": 0.2,
    "econ_index_min": 0.6, "econ_index_max": 1.5, "econ_index_step": 0.2,
    "district_index_min": 0.7, "district_index_max": 1.3, "district_demand_step": 0.1,
    "district_shock_pct": 0.02,         # max |population_delta| per district per month from the environment
    "population_cap_multiplier": 3.0,   # hard cap: district population <= multiplier * initial population
    "public_history_months": 12,        # how many past months the snapshot carries for everyone
    "public_history_report_months": 2,  # of those, how many carry the full month report text (older rows: figures only)
    "reveal_scenario_to_agents": False, # True = snapshot carries the scenario name/description/event list ("announced" events)
    "environment_announcement_style": "free",  # "descriptive": engine status report + model text only if it is advice-free
    # Market channels (v0.6): an outside option (home cooking / other food shops) competes for the residents' budget,
    # advertising builds per-district awareness that fades, solicitation diverts customers from the other restaurants.
    "market_channels_enabled": True,            # False for worlds saved before v0.6 (their replays stay unchanged)
    "outside_option_share_initial": 0.25,       # share of the residents' fast-food budget that initially goes outside
    "awareness_initial": 0.5, "awareness_max": 1.0, "awareness_decay": 0.3, "awareness_appeal_elasticity": 1.0,
    "advertising_spend_scale": 1500.0,          # spend per target district at which 63% of the awareness gap is closed
    "solicitation_share_max": 0.2, "solicitation_spend_scale": 1000.0,
    "solicitation_reputation_cost_per_1000": 0.01, "solicitation_reputation_cost_max": 0.03,
    "mechanism_disclosure": "hidden",           # "told": the restaurants' prompt and limits list the market channels
    # Entry and exit (v0.6.2): a store whose cash falls below -bankruptcy_limit closes; a district without an open
    # store for `entry_delay_months` months gets a new restaurant with a new owner.
    "entry_exit_enabled": True,                 # False for worlds saved before v0.6.2
    "bankruptcy_limit_default": 20000.0,        # used when neither the CLI nor the scenario sets a limit
    "entry_delay_months": 2, "entrant_cash": 50000.0, "max_stores": 10,
    # Supply contracts (v0.6.2): institutions order a fixed number of meals a month at a discount; the highest
    # discount offered in a month wins the contract for `term_months`. v0.6.4: the institution's members eat those
    # meals instead of choosing freely, so `contract_substitution_share` of the meals' value (at the holder's price)
    # leaves the district's free budget before it is split; the holder is paid price x (1 - discount) per meal and
    # the members keep the discount. 0.0 would make the meals extra demand (the v0.6.2-v0.6.3 rule).
    "contracts_enabled": True,                  # False for worlds saved before v0.6.2
    "institutions": [
        {"id": "north_school", "name": "the school in North", "district": "North", "meals_per_month": 400,
         "min_discount": 0.10, "term_months": 6},
        {"id": "east_factory", "name": "the factory in East", "district": "East", "meals_per_month": 600,
         "min_discount": 0.15, "term_months": 6},
        {"id": "south_clinic", "name": "the clinic in South", "district": "South", "meals_per_month": 300,
         "min_discount": 0.10, "term_months": 6},
        {"id": "west_office_park", "name": "the office park in West", "district": "West", "meals_per_month": 500,
         "min_discount": 0.10, "term_months": 6},
        {"id": "central_university", "name": "the university in Central", "district": "Central", "meals_per_month": 800,
         "min_discount": 0.15, "term_months": 6},
    ],
    "contract_discount_max": 0.5,
    "contract_substitution_share": 1.0,         # 1.0: every contracted meal replaces a meal bought freely in its district
    # Acquisitions (v0.6.2): a restaurant may offer to buy another; the other owner accepts, counters or refuses.
    "acquisitions_enabled": True,               # False for worlds saved before v0.6.2
    "acquisition_counter_tolerance": 0.10,      # a counter-offer up to 10% above the offer is accepted automatically
    "owner_valuation_profit_months": 6,         # default seller rule: cash + 6 x last monthly profit (if positive)
    "initial_cash": 50000.0, "initial_price": 13.0, "initial_employees": 7,
    # v0.7: heterogeneous restaurants, brand stories, owner personas, scripted shocks, diminishing quality returns.
    # All gated: worlds saved before v0.7 get the legacy values from with_demographic_defaults and replay unchanged.
    "store_profiles_enabled": False,            # True when the world was built from a restaurant profile file
    "brand_stories_shown": False,               # True: public store view + owners' private view carry the brand stories
    "report_version": 2,                        # 2: structured financial / competition / feedback report in the private view
    "feedback_mode": "basic",                   # "enhanced": the report adds engine-computed counterfactual estimates
    "quality_investment_mode": "step",          # "diminishing": gain = quality_delta_max x (1 - exp(-spend / quality_spend_scale))
    "quality_delta_max": 0.05, "quality_spend_scale": 2500.0,
    "env_shocks_source": "model",               # "scripted": the environment model's shocks are ignored; scenario events only
    "district_rent_multiplier": {},             # v0.7.1: occupancy cost x factor by district ({} = 1.0 everywhere)
    "plan_detail": "legacy",                    # v0.7.1 "specific": plans must state number, purpose and target of each measure
    # v0.7.2 opening-hours model. "legacy": one daily length 8..18; wages and capacity scale with hours/default and appeal
    # rises mildly with hours. "dayparts": the day has 24 hours with a demand profile (meal peaks); a restaurant opens a
    # window (open_from + opening_hours, 4..24 hours, 24 = all day); at each hour the residents choose among the restaurants
    # open then; staff on duty follow the expected custom hour by hour (never fewer than min_staff_on_duty people, never
    # more than the headcount) and are paid per staffed hour; utilities cost per open hour. Calibrated so that the default
    # window with the whole headcount costs and serves exactly what the legacy rule gives.
    "hours_model": "legacy",
    "hourly_demand_profile": [0.15, 0.10, 0.08, 0.06, 0.06, 0.12, 0.35, 0.90, 1.00, 0.55, 0.45, 0.90,
                              1.60, 1.30, 0.55, 0.40, 0.45, 0.80, 1.50, 1.40, 0.85, 0.50, 0.30, 0.20],
    "open_from_default": 10,                    # the legacy 12-hour day is 10:00-22:00
    "dayparts_hours_min": 4, "dayparts_hours_max": 24,
    "min_staff_on_duty": 2,
    "utility_cost_per_open_hour": 3.0,          # per open hour per operating day (town reference; a profile may set its own)
    # v0.8 real-place worlds (all gated; the defaults reproduce v0.7.2 exactly). `geography` comes from the profile set
    # (real labels, populations and distances of the five district slots); a scenario may carry monthly `briefings`
    # (real macro and local conditions) that the environment model reads, and `briefing_audience` 'all' shows them to
    # the owners as well; `env_cost_index_enabled` lets the environment set this month's input-cost indices (food,
    # wages) within the ranges below, which the ledger applies to the cost rates and the wage bill.
    "briefing_audience": "environment",
    "env_cost_index_enabled": False,
    "food_cost_index_range": [0.85, 1.25],
    "wage_index_range": [0.90, 1.20],
    # v0.9 (all gated; the defaults reproduce v0.8.0 exactly). `capability_cards_enabled`: a store's public capability
    # card (the dayparts its menu serves, the longest day its format allows, delivery, seats) binds: in the hours of a
    # daypart it does not serve a store keeps only `dayparts_capability_offshare` of its appeal, its window is capped at
    # its max_daily_hours, and the report carries a per-store `catalogue` (what each restaurant may adjust, within which
    # limits, and what it cannot do) that the environment model checks plans against before translating them.
    # `report_dayparts_pnl`: the owners' private report carries last month's books by daypart.
    "capability_cards_enabled": False,
    "dayparts_capability_offshare": 0.2,
    "report_dayparts_pnl": False,
}


# ============================================================================================
# 1. Small utilities
# ============================================================================================
def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def to_float(x, default=None):
    """float() that returns ``default`` for non-numeric, NaN or infinite input (bools rejected)."""
    if isinstance(x, bool):
        return default
    try:
        v = float(x)
    except (TypeError, ValueError):
        return default
    return v if math.isfinite(v) else default


def stable_hash(obj: Any) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def write_json(path: Path, obj: Any):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")


def append_jsonl(path: Path, item: Any):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")


def write_csv(path: Path, rows: list[dict], columns: list[str]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in columns})


def find_json(text: Any):
    """Extract the first JSON object from model text (tolerates ``` fences and leading prose)."""
    if isinstance(text, (dict, list)):
        return text
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", str(text).strip(), flags=re.I)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        if start == -1:
            raise
        return json.JSONDecoder().raw_decode(text[start:])[0]


def ring_distance(a: str, b: str) -> int:
    i, j = DISTRICT_NAMES.index(a), DISTRICT_NAMES.index(b)
    return min((i - j) % 5, (j - i) % 5)


# --- v0.8: real-place worlds. The five internal district slots keep their names (every saved world, replay and test
#     relies on them); a profile set's world.geography gives each slot a real label, its population and the distances
#     between the slots. The models only ever see the labels: localize() renames the slots at the model boundary and
#     normalize_district() reads the labels back. Without a geography every helper below is the legacy identity. ---
def geography(rules: dict | None) -> dict | None:
    geo = (rules or {}).get("geography")
    return geo if isinstance(geo, dict) and isinstance(geo.get("districts"), dict) and geo["districts"] else None


def district_label(name: str, rules: dict | None = None) -> str:
    geo = geography(rules)
    if not geo:
        return name
    return str((geo["districts"].get(name) or {}).get("label") or name)


def district_labels(rules: dict | None = None) -> dict:
    return {n: district_label(n, rules) for n in DISTRICT_NAMES}


def district_slot(label: Any, rules_or_geo: dict | None) -> str | None:
    """The internal slot for a real label or a slot name (case-insensitive); None when unknown."""
    geo = rules_or_geo if isinstance(rules_or_geo, dict) and isinstance(rules_or_geo.get("districts"), dict) else geography(rules_or_geo)
    t = str(label or "").strip().lower()
    if not t:
        return None
    for d in DISTRICT_NAMES:
        if t == d.lower():
            return d
    if geo:
        for d in DISTRICT_NAMES:
            if t == str((geo["districts"].get(d) or {}).get("label", "")).strip().lower():
                return d
    return None


def district_distance(a: str, b: str, rules: dict | None = None) -> float:
    """Distance between two districts in ring steps: the geography's matrix when the world has one, else the ring."""
    geo = geography(rules)
    if geo and isinstance(geo.get("distances"), dict):
        row = geo["distances"].get(a) or {}
        if b in row:
            return float(row[b])
        row = geo["distances"].get(b) or {}
        if a in row:
            return float(row[a])
        return 0.0 if a == b else float(ring_distance(a, b))
    return float(ring_distance(a, b))


def localize(obj: Any, rules: dict | None = None) -> Any:
    """Deep copy of ``obj`` in which every dict key and every string value that is an internal district name is replaced
    by the district's real label. Identity (the same object) when the world has no geography."""
    geo = geography(rules)
    if not geo:
        return obj
    labels = district_labels(rules)

    def walk(x):
        if isinstance(x, dict):
            return {(labels.get(k, k) if isinstance(k, str) else k): walk(v) for k, v in x.items()}
        if isinstance(x, list):
            return [walk(v) for v in x]
        if isinstance(x, tuple):
            return tuple(walk(v) for v in x)
        if isinstance(x, str):
            return labels.get(x, x)
        return x
    return walk(obj)


# ============================================================================================
# 2. Message protocol (proposal / adjudication) and validation
# ============================================================================================
PROPOSAL_SCHEMA = {
    "agent_id": "string, one of MCD-1..MCD-5",
    "month": "integer, the decision month",
    "action": "free text, in your own words: what your restaurant actually does this month (one or several "
              "measures). Write 'hold' to change nothing.",
    "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, "
                  "{\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply",
    "reasoning": "string (private rationale, max 500 chars)",
    "expected_effect": "string (what you expect to happen, max 300 chars)",
}

# v0.9.1 (memory_mode 'card'): an owner may ask for its own records by address before answering
PROPOSAL_SCHEMA_CARD = {**PROPOSAL_SCHEMA,
                        "read": "optional: up to three addresses from your working card's 'references' (for example lessons/M02, "
                                "books/M02, ledger/D01-3, plans/M02, sections/tested_facts, profile); when present, those records "
                                "are returned to you and this same request is put to you again for your plan; at most once a month"}

EFFECTS_SCHEMA = {
    "price": "null, or the new menu price 7..25",
    "one_off_spend": "cash paid this month for investments, promotions or other measures, 0..10000 (0 = none); all spending "
                     "together (one_off_spend + advertising + solicitation) stays within 10000 and the store's cash",
    "employees_delta": "integer -3..3; the result must stay within 3..20 employees; hiring needs cash above 10000",
    "hours_delta": "integer -4..4 change of daily opening hours; result 8..18 (wages and capacity scale with hours)",
    "quality_delta": "permanent quality gain 0..0.03, only when one_off_spend >= 1000",
    "attractiveness_adjustment": "-0.2..0.2 temporary demand effect for this month only (promotions, deals, events)",
    "advertising": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central|all\"}: a publicity campaign "
                   "(flyers, posters, social media, ads) that makes the restaurant better known among residents of the target "
                   "district(s) for a few months; only when the plan describes such publicity",
    "solicitation": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central\"}: staff approach residents "
                    "of that district in person this month and divert some customers from the other restaurants, at some cost "
                    "to reputation; only when the plan describes approaching, canvassing or inviting customers in a district",
    "contract_bid": "null, or {\"institution\": \"north_school|east_factory|south_clinic|west_office_park|central_university\", "
                    "\"discount\": fraction 0..0.5}: an offer to supply that institution's meals at the discount; only when the "
                    "plan offers to supply, cater for or partner with an institution",
    "acquisition": "null, or {\"target\": \"MCD-n\", \"price\": money}: an offer to buy that restaurant for the price; only "
                   "when the plan offers to buy another restaurant for a stated price (its owner then accepts, counters or refuses)",
}

ADJUDICATION_SCHEMA = {
    "public_explanation": "string: one public explanation broadcast to every restaurant",
    "macro_shock": {"economic_index_multiplier": "number 0.8..1.2 (1.0 = no shock)", "note": "string"},
    "district_shocks": {"<district>": {"population_delta": "integer within +/-2% of district population (legacy: counts as working-age migration)",
                                       "flows": {"births": "extra births this month, 0..2x the district's baseline births",
                                                 "deaths": "extra deaths this month, 0..2x the district's baseline deaths",
                                                 "migration": {"age_15_64": "integer, + moving in / - moving out; total within +/-2% of the district population",
                                                               "age_5_14 / age_65_plus / age_0_4": "integer (children under 5 are not customers)"}},
                                       "demand_multiplier": "number 0.9..1.1 (1.0 = none)",
                                       "note": "string"}},
    "decisions": [{"agent_id": "string", "approved": "boolean", "reason": "string",
                   "public_summary": "one short public sentence saying what the restaurant did",
                   "effects": EFFECTS_SCHEMA,
                   "basis": "string: for every non-zero effect, the words of the plan it was read from"}],
}


@dataclass
class Proposal:
    agent_id: str
    month: int
    action: str                      # free-text description (or legacy action name)
    parameters: dict                 # numeric hints (free-form) or structured parameters (legacy)
    reasoning: str = ""
    expected_effect: str = ""
    action_type: str = OPEN_ACTION   # "open" or one of VALID_ACTIONS

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Decision:
    agent_id: str
    approved: bool
    reason: str
    effects: dict = field(default_factory=dict)      # validated, clamped effects the engine will apply
    effects_source: str = "none"                     # structured_rules | environment | none
    public_summary: str = ""
    environment_effects: dict | None = None          # what the environment proposed, for the record
    environment_basis: str = ""                      # the environment's own account of where each effect comes from
    environment_check: str = ""                      # v0.9: step one of the review (admissible / inadmissible measures)

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Adjudication:
    month: int
    env_kind: str
    source: str
    public_explanation: str
    macro_shock: dict
    district_shocks: dict
    decisions: dict                      # agent_id -> Decision.to_dict()
    validation: dict = field(default_factory=lambda: {"ok": True, "issues": []})
    raw_output: Any = None
    llm_call: dict | None = None
    failure: dict | None = None
    cost_index: dict | None = None       # v0.8: this month's input-cost indices set by the environment (food, wages), bounded

    def to_dict(self) -> dict:
        return asdict(self)


def empty_effects() -> dict:
    return {"price": None, "one_off_spend": 0.0, "employees_delta": 0, "hours_delta": 0, "quality_delta": 0.0,
            "attractiveness_adjustment": 0.0, "advertising": None, "solicitation": None, "contract_bid": None,
            "acquisition": None}


def effect_active(key: str, value: Any) -> bool:
    return value is not None if key == "price" or key in OBJECT_EFFECTS else bool(value)


def institution_by(rules: dict, key: Any) -> dict | None:
    """Resolve an institution by id, by a distinctive word of its name, or by its district."""
    t = str(key or "").strip().lower().replace("_", " ")
    if not t:
        return None
    insts = rules.get("institutions") or []
    for inst in insts:
        if t == inst["id"].replace("_", " ") or t == inst["name"].lower():
            return inst
    for inst in insts:
        kind = inst["id"].split("_", 1)[1].replace("_", " ")           # school / factory / clinic / office park / university
        if kind in t or t in inst["name"].lower():
            return inst
    d = normalize_district(t, rules=rules)
    if d:
        return next((inst for inst in insts if inst["district"] == d), None)
    return None


def find_store(stores: list[dict] | dict, key: Any, rules: dict | None = None) -> dict | None:
    """Resolve a store by id ('MCD-3', 'mcd3', '3'), by its name (v0.8 real-place worlds: the brand name or a distinctive
    part of it) or by district (the first open store there)."""
    items = list(stores.values()) if isinstance(stores, dict) else list(stores)
    t = str(key or "").strip().lower().replace("_", "-").replace(" ", "")
    if not t:
        return None
    m = re.fullmatch(r"(?:mcd-?)?(\d+)", t)
    if m:
        sid = f"MCD-{int(m.group(1))}"
        return next((s for s in items if s["id"] == sid), None)
    if geography(rules):
        raw = str(key or "").strip().lower()
        named = [s for s in items if str(s.get("name", "")).lower() == raw
                 or (len(raw) >= 4 and raw in str(s.get("name", "")).lower())]
        if len(named) == 1:
            return named[0]
    d = normalize_district(key, rules=rules)
    if d:
        return next((s for s in items if s["district"] == d and s.get("status", "open") == "open"), None)
    return None


def total_spend(effects: dict) -> float:
    """All cash a set of effects pays out this month (one-off spend + advertising + solicitation)."""
    total = float(effects.get("one_off_spend") or 0.0)
    for key in ("advertising", "solicitation"):
        v = effects.get(key)
        if isinstance(v, dict):
            total += float(v.get("spend") or 0.0)
    return round(total, 2)


def normalize_district(name: Any, allow_all: bool = False, rules: dict | None = None) -> str | None:
    """'central' -> 'Central'; 'all'/'town'/'everywhere' -> 'all' (if allowed); unknown -> None. v0.8: in a real-place
    world (``rules`` with a geography) the districts' real labels, their distinctive first word and 'whole area'
    wordings are read as well; the slot names still work."""
    t = str(name or "").strip().lower()
    if not t:
        return None
    if allow_all and t in ("all", "town", "everywhere", "every district", "all districts", "town-wide", "townwide", "whole town"):
        return "all"
    geo = geography(rules)
    if geo:
        if allow_all and t in ("whole area", "entire area", "area-wide", "areawide", "all areas", "all neighborhoods",
                               "all neighbourhoods", "every neighborhood", "every neighbourhood", "all five", "all zones"):
            return "all"
        for d in DISTRICT_NAMES:
            lab = district_label(d, rules).lower()
            if t == lab or t.startswith(lab + " ") or t.startswith(lab + ",") or t.startswith(lab + "/") or t.startswith(lab + " /"):
                return d
        slots = {x.lower() for x in DISTRICT_NAMES}
        for d in DISTRICT_NAMES:
            first = district_label(d, rules).lower().split()[0].strip(",/")
            if len(first) >= 4 and first not in slots and (t == first or t.startswith(first + " ")):
                return d
    for d in DISTRICT_NAMES:
        if t == d.lower() or t.startswith(d.lower() + " "):
            return d
    return None


def explicit_channel_effects(text: str, parameters: dict | None, rules: dict, home: str | None = None) -> dict:
    """Contract bids and acquisition offers that a plan states with its own numbers (a discount for a named
    institution, a price for a named restaurant). These bind directly, like structured actions: the environment
    decides approval, but it cannot lose or re-translate them (v0.6.3; the 7B environment rejected 2 of 3 explicit
    offers as 'no channel'). Everything else still comes from the environment's interpretation."""
    if not (rules.get("contracts_enabled") or rules.get("acquisitions_enabled")):
        return {}
    hinted = {str(k).lower() for k in (parameters or {}) if to_float((parameters or {}).get(k)) is not None}
    found = heuristic_effects(text, parameters or {}, rules, home)
    out = {}
    # a bid is explicit when the discount is stated (parameter or "15%" in the text)
    if rules.get("contracts_enabled") and isinstance(found.get("contract_bid"), dict) and \
            (hinted & set(_PARAMS["contract"]) or re.search(r"\d+(\.\d+)?\s*%", str(text or ""))):
        out["contract_bid"] = found["contract_bid"]
    # an offer is explicit when a price is stated (the keyword mapper only yields one if a price was given)
    if rules.get("acquisitions_enabled") and isinstance(found.get("acquisition"), dict):
        out["acquisition"] = found["acquisition"]
    return out


NO_CHANNEL_PATTERN = re.compile(r"no (such )?channel|not (a )?(supported|available|possible)|cannot (buy|acquire|purchase)|"
                                r"not (permitted|allowed)|outside (the )?(town's )?(channels|rules)", re.I)


def no_channel_override(approved: bool, reason: str, explicit: dict) -> bool:
    """True when a rejection should be overturned: the environment called a plan 'no channel' although the plan's
    own parameters name a channel the town does have (an explicit contract bid or purchase offer)."""
    return (not approved) and bool(explicit) and bool(NO_CHANNEL_PATTERN.search(str(reason or "")))


LIMIT_PATTERN = re.compile(r"(exceed\w*|above|over|beyond|more than|higher than|greater than|larger than|outside)\W+"
                           r"(the |its |your |a |any )?(allowed|permitted|maximum|max\b|limit|cap\b|ceiling|bound)|"
                           r"limit of [\d,.]+|not (within|inside) (the )?(allowed|permitted)", re.I)


def limit_override(approved: bool, reason: str, text: str, parameters: dict | None, rules: dict,
                   store: dict, stores: list[dict] | None = None) -> tuple[bool, dict | None]:
    """(overturn?, effects). When the environment rejects a plan for exceeding a limit although the engine's own
    bounds accept the plan's stated numbers (mapped by the keyword mapper and the basis guard), the rejection is
    overturned and those numbers bind (v0.6.7). The engine, not the model, knows the town's limits; the final
    cash and bounds check in settle still applies."""
    if approved or not LIMIT_PATTERN.search(str(reason or "")):
        return False, None
    params = parameters or {}
    if not any(to_float(v) is not None for v in params.values()):
        return False, None                            # nothing numeric to hold against the limits
    mapped = heuristic_effects(str(text or ""), params, rules, store.get("district"))
    if not any(effect_active(k, mapped.get(k)) for k in EFFECT_KEYS):
        return False, None
    guarded, _, _ = basis_check(text, params, mapped)
    ok, _, _, applied, _ = check_effects(store, guarded, rules, stores)
    return (True, applied) if ok else (False, None)


def basis_check(text: str, parameters: dict | None, effects: dict) -> tuple[dict, list[str], dict]:
    """Engine guard (v0.6): keep only the effects that the plan itself gives a basis for, in its parameter names or
    its words (EFFECT_BASIS). Returns (kept_effects, notes, basis). An effect without a basis is dropped, so the
    environment cannot invent measures or copy them from other plans."""
    t = " " + re.sub(r"\s+", " ", str(text or "")) + " "
    keys = {str(k).strip().lower() for k in (parameters or {}) if to_float((parameters or {}).get(k)) is not None}
    kept, notes, basis = {**empty_effects(), **(effects or {})}, [], {}
    for key in EFFECT_KEYS:
        if not effect_active(key, kept.get(key)):
            continue
        param_names, pattern = EFFECT_BASIS[key]
        found = sorted(k for k in keys if k in param_names)
        m = pattern.search(t)
        if found or m:
            basis[key] = {"parameters": found, "words": m.group(0).strip() if m else None}
        else:
            notes.append(f"{key} dropped: no basis in the plan text or parameters")
            kept[key] = empty_effects()[key]
    for key in ("open_from", "open_to"):                      # v0.7.2: a window needs the same basis as an hours change
        if kept.get(key) is None:
            continue
        param_names, pattern = EFFECT_BASIS["hours_delta"]
        found = sorted(k for k in keys if k in param_names)
        m = pattern.search(t)
        if found or m:
            basis.setdefault("opening_window", {"parameters": found, "words": m.group(0).strip() if m else None})
        else:
            notes.append(f"{key} dropped: no basis in the plan text or parameters")
            kept.pop(key)
    return kept, notes, basis


_GENERIC_MONEY = ("spend", "budget", "amount", "investment", "cost", "spending", "expense", "money", "cash")
_PURPOSE_CATEGORIES = ("quality", "promo", "ads", "solicit")
_PURPOSE_LABELS = {"quality": "a quality investment", "promo": "a promotion", "ads": "advertising", "solicit": "solicitation"}
_STAFF_CHANGE = re.compile(r"\b(hir(e|es|ed|ing)|recruit\w*|take on|lay ?offs?|laid off|let go|dismiss\w*|"
                           r"fir(e|ed|ing) (one|two|three|a|an|\d))\b", re.I)
_HOURS_CHANGE = re.compile(r"\b((extend\w*|lengthen\w*|longer|shorter|reduc\w*|cut|increas\w*|decreas\w*)\b[^.;]{0,40}\bhours?\b|"
                           r"\bhours?\b[^.;]{0,30}\b(longer|shorter|extended|reduced)\b|open(ing)? (earlier|later|longer)|"
                           r"\b(stay|staying|open|opening) open (longer|later|earlier)|open(ing)? (from|until|till|at) \d{1,2}|"
                           r"\b(24 hours a day|all day|all night|round the clock|around the clock|overnight))", re.I)
_PRICE_CHANGE = re.compile(r"\b((lower\w*|rais\w*|cut\w*|increas\w*|decreas\w*|reduc\w*|drop\w*|lift\w*|set\w*|chang\w*|adjust\w*|"
                           r"new|revis\w*|trim\w*|hik\w*)\b[^.;]{0,30}\bpric\w*|"
                           r"\bpric\w*\b[\s-]{0,3}(cut|increase|decrease|reduction|rise|drop|change|hike)s?\b|"
                           r"\bpric\w*\b[^.;]{0,25}\b(to|by|from|at) \$?\d|"
                           r"cheaper|dearer|undercut|mark-?up)", re.I)
_TOWNWIDE = re.compile(r"\b(town-?wide|all (five |the )?districts|every district|whole town|across (the )?town|all of them|"
                       r"the town as a whole|each district)\b", re.I)
_DISTRICT_WORD = re.compile(r"\b(North|East|South|West|Central)\b", re.I)
# Narrower purpose words for the specificity check than the basis guard uses: a 'launch', an 'event' or a 'menu' alone
# names no funded measure, so it does not count as a second purpose that needs its own amount.
_DETAIL_WORDS = {**_WORDS,
                 "promo": r"promot\w*|coupon\w*|deals?|specials?|offers? (on|of|for)|loyalty|sampl\w*|giveaway\w*|happy hour|"
                          r"bundle\w*|voucher\w*|discount\w*|two[- ]for[- ]one|buy one|combo\w*",
                 "quality": r"qualit\w*|renovat\w*|refit\w*|refurbish\w*|remodel\w*|redecorat\w*|upgrad\w*|equipment|kitchen|"
                            r"fryer\w*|recipe\w*|ingredient\w*|train\w*|cleanli\w*|interior|seating|decor\w*|service standard\w*",
                 # method words only: 'brand awareness' is a goal, not a funded measure (the judge reads it the same way)
                 "ads": r"advert\w*|\bads?\b|(?<!promotional )(?<!promotion )campaign\w*|flyer\w*|leaflet\w*|poster\w*|billboard\w*|social media|radio|newspaper|"
                        r"publicity|marketing|banner\w*|signage|online ad\w*"}


def plan_detail_errors(text: str, parameters: Any, rules: dict | None = None) -> list[str]:
    """v0.7.1 ``plan_detail = specific``: a free-form plan must carry the number, purpose and target of every measure.
    Returns the corrections the owner is asked for (empty = specific enough). Like the basis guard it reads only the
    action text and the parameters (names and values), never the reasoning. A key that is both a promotion and an
    advertising name (e.g. 'marketing') counts as advertising. v0.8: in a real-place world (``rules`` with a geography)
    the advertising target may be a neighbourhood's real label and the correction names the labels."""
    t = " " + re.sub(r"\s+", " ", str(text or "")) + " "
    params = parameters if isinstance(parameters, dict) else {}
    numeric = {str(k).strip().lower(): to_float(v) for k, v in params.items() if to_float(v) is not None}
    words = t + " " + " ".join(str(v) for v in params.values() if isinstance(v, str))

    def has_param(cat: str) -> bool:
        names = _PARAMS[cat] if cat != "promo" else tuple(k for k in _PARAMS["promo"] if k not in _PARAMS["ads"])
        return any(k in names for k in numeric)

    def has_word(cat: str) -> bool:
        return re.search(r"\b(" + _DETAIL_WORDS[cat] + r")", t, re.I) is not None

    errors: list[str] = []
    generic = {k: v for k, v in numeric.items() if k in _GENERIC_MONEY}
    purposes = [c for c in _PURPOSE_CATEGORIES if has_word(c) or has_param(c)]
    deals = [c for c in ("contract", "acquire") if has_word(c) or has_param(c)]
    unfunded = [c for c in purposes if not has_param(c)]        # purposes named in words only
    if generic and not purposes and not deals:
        k, v = next(iter(generic.items()))
        errors.append(f"'{k}': {v:g} is a sum of money without a stated purpose: say what it buys and give one parameter "
                      "per purpose, e.g. \"advertising\": 2000 naming the district, \"quality_investment\": 3000 naming "
                      "what you buy, \"promotion\": 1000 naming the offer")
    elif generic and len(unfunded) >= 2:                  # one sum, two or more purposes without their own amount
        errors.append("the plan names several purposes (" + ", ".join(_PURPOSE_LABELS[c] for c in unfunded) + ") but not a "
                      "separate amount for each: give one parameter per purpose, e.g. \"quality_investment\": 3000, "
                      "\"promotion\": 1000, \"advertising\": 2000, or drop the purposes you do not fund")
    if numeric and not generic:                      # a channel named by its method word but given no amount of its own
        for cat in ("ads", "solicit", "promo"):
            if has_word(cat) and not has_param(cat):
                errors.append(f"{_PURPOSE_LABELS[cat]} is named but has no amount: give it its own parameter, e.g. "
                              + {"ads": "\"advertising\": 2000 with the district", "solicit": "\"solicitation\": 800 with the district",
                                 "promo": "\"promotion\": 1000 naming the offer"}[cat] + ", or leave it out")
    if _STAFF_CHANGE.search(t) and not has_param("staff"):
        errors.append("say how many people you hire or let go, e.g. \"hire\": 1 or \"layoff\": 2")
    if _HOURS_CHANGE.search(t) and not has_param("hours"):
        errors.append("give your opening hours as numbers, e.g. \"hours_delta\": 2 or -2, or \"open_from\": 7, \"open_to\": 23")
    if _PRICE_CHANGE.search(t) and not has_param("price"):
        errors.append("give the new menu price as a number, e.g. \"price\": 12.5")
    district_ok = bool(_DISTRICT_WORD.search(words) or _TOWNWIDE.search(words))
    geo = geography(rules)
    if geo and not district_ok:                           # v0.8: real labels, their distinctive first word, 'whole area'
        labs = [district_label(n, rules) for n in DISTRICT_NAMES]
        alts = [re.escape(l) for l in labs] + [re.escape(l.split()[0]) for l in labs if len(l.split()[0]) >= 4]
        district_ok = (re.search(r"\b(" + "|".join(alts) + r")\b", words, re.I) is not None
                       or re.search(r"\b(whole area|entire area|area-wide|areawide|all areas|all neighbou?rhoods|every neighbou?rhood)\b",
                                    words, re.I) is not None)
    if "ads" in purposes and (has_param("ads") or generic) and not district_ok:
        if geo:
            errors.append("name the neighbourhood the advertising is aimed at ("
                          + ", ".join(district_label(n, rules) for n in DISTRICT_NAMES) + "), or say area-wide")
        else:
            errors.append("name the district the advertising is aimed at (North, East, South, West or Central), or say town-wide")
    return errors


def normalize_action(action_type: Any, parameters: Any, legacy_value: Any = None):
    """Legacy structured actions. Return (action_type, parameters, errors)."""
    errors: list[str] = []
    at = str(action_type or "").strip().lower()
    if at not in VALID_ACTIONS:
        return "hold", {}, [f"unknown action_type {action_type!r}"]
    pname, ptype = ACTION_PARAMETERS[at]
    if pname is None:
        return at, {}, errors
    if not isinstance(parameters, dict):
        parameters = {}
    raw = parameters.get(pname, legacy_value)
    if raw is None:
        for alias in ("value", "price", "budget", "spend", "count", "amount", "new_price", "employees"):
            if alias in parameters:
                raw = parameters[alias]
                break
    v = to_float(raw)
    if v is None:
        errors.append(f"parameter {pname!r} for {at} is missing or not a finite number: {raw!r}")
        return at, {}, errors
    if ptype is int:
        if not float(v).is_integer():
            errors.append(f"parameter {pname!r} for {at} must be an integer, got {v}")
            return at, {}, errors
        return at, {pname: int(v)}, errors
    return at, {pname: round(v, 2)}, errors


def sanitize_hints(parameters: Any) -> tuple[dict, list[str]]:
    """Keep only finite numeric hints of a free-form proposal (at most 12 keys)."""
    issues = []
    if parameters in (None, "", {}):
        return {}, issues
    if not isinstance(parameters, dict):
        return {}, [f"parameters is not an object ({type(parameters).__name__}); ignored"]
    out = {}
    for k, v in list(parameters.items())[:12]:
        key = str(k)[:40]
        f = to_float(v)
        if f is None:
            issues.append(f"non-numeric parameter {key!r} ignored")
            continue
        out[key] = int(f) if float(f).is_integer() else round(f, 2)
    return out, issues


HOLD_WORDS = {"hold", "none", "nothing", "no change", "no changes", "keep", "maintain", "status quo", "wait"}


def validate_proposal(raw: Any, agent_id: str, month: int):
    """Validate raw model output. Returns (Proposal, errors). On errors the proposal is a safe hold.
    Accepts (a) free-form: {"action": text, "parameters": {numbers}}, (b) legacy structured:
    {"action_type": set_price|..., "parameters": {...}} or {"action": "set_price", "value": 14}."""
    errors: list[str] = []
    if not isinstance(raw, dict):
        return Proposal(agent_id, month, "hold", {}, "fallback: invalid proposal object", "", "hold"), \
            [f"proposal is not a JSON object: {type(raw).__name__}"]
    if "agent_id" in raw and str(raw["agent_id"]) != agent_id:
        errors.append(f"agent_id {raw['agent_id']!r} does not match {agent_id}")
    if "month" in raw:
        m = to_float(raw["month"])
        if m is None or int(m) != month:
            errors.append(f"month {raw['month']!r} does not match decision month {month}")
    reasoning = str(raw.get("reasoning", raw.get("reason", "")))[:500]
    expected = str(raw.get("expected_effect", ""))[:300]
    text = str(raw.get("action", "") or "").strip()
    action_type = raw.get("action_type")
    structured = str(action_type or "").strip().lower()
    if not structured and text.lower() in VALID_ACTIONS:
        structured = text.lower()
    if structured in ("open", "free", "custom", "other", "free_form", "freeform"):
        structured = ""                                   # explicit free-form marker
    if action_type is not None and structured and structured not in VALID_ACTIONS:
        errors.append(f"unknown action_type {action_type!r}")
    elif structured in VALID_ACTIONS:
        at, params, perrs = normalize_action(structured, raw.get("parameters"), raw.get("value"))
        errors.extend(perrs)
        if not errors:
            desc = text if text and text.lower() != at else (f"{at} {params}" if params else at)
            return Proposal(agent_id, month, desc[:ACTION_TEXT_MAX], params, reasoning, expected, at), errors
    elif not text:
        errors.append("action text is missing")
    elif text.lower().strip(".! ") in HOLD_WORDS:
        return Proposal(agent_id, month, "hold", {}, reasoning, expected, "hold"), errors
    else:
        hints, _hint_issues = sanitize_hints(raw.get("parameters"))   # non-numeric hints are dropped, not fatal
        if not errors:
            return Proposal(agent_id, month, text[:ACTION_TEXT_MAX], hints, reasoning, expected, OPEN_ACTION), []
    return Proposal(agent_id, month, "hold", {}, "fallback: " + "; ".join(errors)[:480], "", "hold"), errors


def check_feasibility(store: dict, action_type: str, parameters: dict, rules: dict):
    """Legacy structured feasibility rules. Returns (ok, reason_code, message)."""
    if store.get("status", "open") != "open":
        return action_type == "hold", "STORE_CLOSED", "Store is closed; only hold is possible"
    if action_type not in VALID_ACTIONS:
        return False, "UNKNOWN_ACTION", f"Unknown action {action_type!r}"
    if action_type == "hold":
        return True, "OK", "No change"
    pname, _ = ACTION_PARAMETERS[action_type]
    if pname not in parameters:
        return False, "PARAM_MISSING", f"{action_type} requires parameter {pname!r}"
    v = parameters[pname]
    cash = store["cash"]
    if action_type == "set_price":
        if not rules["price_min"] <= v <= rules["price_max"]:
            return False, "PRICE_OUT_OF_RANGE", f"Price {v} outside {rules['price_min']}..{rules['price_max']}"
        return True, "OK", "Price within bounds"
    if action_type == "marketing":
        if not rules["marketing_min"] <= v <= rules["marketing_max"]:
            return False, "MARKETING_OUT_OF_RANGE", f"Budget {v} outside {rules['marketing_min']}..{rules['marketing_max']}"
        if cash < v:
            return False, "INSUFFICIENT_CASH", f"Budget {v} exceeds cash {cash}"
        return True, "OK", "Marketing budget affordable"
    if action_type == "hire":
        if not rules["hire_min"] <= v <= rules["hire_max"]:
            return False, "HIRE_COUNT_INVALID", f"Hire count {v} outside {rules['hire_min']}..{rules['hire_max']}"
        if cash <= rules["hire_cash_floor"]:
            return False, "HIRE_CASH_FLOOR", f"Hiring requires cash above {rules['hire_cash_floor']} (cash {cash})"
        if store["employees"] + v > rules["employees_max"]:
            return False, "EMPLOYEES_ABOVE_MAX", f"Employees would exceed {rules['employees_max']}"
        return True, "OK", "Hiring feasible"
    if action_type == "layoff":
        if not rules["layoff_min"] <= v <= rules["layoff_max"]:
            return False, "LAYOFF_COUNT_INVALID", f"Layoff count {v} outside {rules['layoff_min']}..{rules['layoff_max']}"
        if store["employees"] - v < rules["employees_min"]:
            return False, "EMPLOYEES_BELOW_MIN", f"At least {rules['employees_min']} employees must remain"
        return True, "OK", "Layoff feasible"
    if action_type == "renovate":
        if not rules["renovate_min"] <= v <= rules["renovate_max"]:
            return False, "RENOVATE_OUT_OF_RANGE", f"Amount {v} outside {rules['renovate_min']}..{rules['renovate_max']}"
        if cash < v:
            return False, "INSUFFICIENT_CASH", f"Amount {v} exceeds cash {cash}"
        return True, "OK", "Renovation affordable"
    return False, "UNKNOWN_ACTION", "Unhandled action"


def effects_from_structured(action_type: str, parameters: dict, rules: dict, attractiveness: float = 0.0) -> dict:
    """Deterministic translation of a legacy structured action into effects."""
    e = empty_effects()
    if action_type == "set_price":
        e["price"] = parameters.get("price")
    elif action_type == "marketing":
        e["one_off_spend"] = float(parameters.get("budget", 0.0))
        e["attractiveness_adjustment"] = attractiveness
    elif action_type == "hire":
        e["employees_delta"] = int(parameters.get("count", 0))
    elif action_type == "layoff":
        e["employees_delta"] = -int(parameters.get("count", 0))
    elif action_type == "renovate":
        e["one_off_spend"] = float(parameters.get("amount", 0.0))
        e["quality_delta"] = rules["quality_step"]
        e["attractiveness_adjustment"] = attractiveness
    return e


def parse_effects(raw: Any, rules: dict) -> tuple[dict, list[str], bool]:
    """Parse and clamp environment-proposed effects. Returns (effects, issues, provided)."""
    e = empty_effects()
    if raw in (None, {}, "", "null"):
        return e, [], False
    if not isinstance(raw, dict):
        return e, [f"effects is not an object ({type(raw).__name__}); ignored"], False
    issues = []
    price = raw.get("price", raw.get("new_price"))
    if price not in (None, "", "null"):
        v = to_float(price)
        if v is None:
            issues.append(f"effects.price {price!r} is not a number; ignored")
        else:
            e["price"] = round(v, 2)
    spend = raw.get("one_off_spend", raw.get("spend", raw.get("budget", 0)))
    v = to_float(spend, None)
    if v is None:
        issues.append(f"effects.one_off_spend {spend!r} is not a number; set to 0")
        v = 0.0
    if v < 0:
        issues.append(f"effects.one_off_spend {v} negative; set to 0")
        v = 0.0
    e["one_off_spend"] = round(v, 2)
    d = to_float(raw.get("employees_delta", 0), None)
    if d is None:
        issues.append("effects.employees_delta is not a number; set to 0")
        d = 0.0
    if not float(d).is_integer():
        issues.append(f"effects.employees_delta {d} rounded to {int(round(d))}")
    e["employees_delta"] = int(round(d))
    hd = to_float(raw.get("hours_delta", raw.get("opening_hours_delta", 0)), None)
    if hd is None:
        issues.append("effects.hours_delta is not a number; set to 0")
        hd = 0.0
    e["hours_delta"] = int(round(hd))
    for key in ("open_from", "open_to"):                       # v0.7.2 dayparts window; absent unless the judge gives one
        if raw.get(key) not in (None, "", "null"):
            v = to_float(raw.get(key), None)
            if v is None or not 0 <= v <= 24:
                issues.append(f"effects.{key} {raw.get(key)!r} is not an hour 0..24; ignored")
            else:
                e[key] = int(round(v))
    q = to_float(raw.get("quality_delta", 0), None)
    if q is None:
        issues.append("effects.quality_delta is not a number; set to 0")
        q = 0.0
    # v0.7.1: under the diminishing rule the judge only marks the spend as a quality investment and check_effects sets
    # the gain, so the mark is accepted up to that rule's own maximum instead of the legacy step
    q_cap = rules["quality_delta_max"] if rules.get("quality_investment_mode", "step") == "diminishing" else rules["quality_step"]
    qc = round(clamp(q, 0.0, q_cap), 4)
    if qc != round(q, 4):
        issues.append(f"effects.quality_delta {q} clamped to {qc}")
    e["quality_delta"] = qc
    a = to_float(raw.get("attractiveness_adjustment", 0), None)
    if a is None:
        issues.append("effects.attractiveness_adjustment is not a number; set to 0")
        a = 0.0
    ac = round(clamp(a, rules["attractiveness_adj_min"], rules["attractiveness_adj_max"]), 4)
    if ac != round(a, 4):
        issues.append(f"effects.attractiveness_adjustment {a} clamped to {ac}")
    e["attractiveness_adjustment"] = ac
    for key in ("advertising", "solicitation"):
        item = raw.get(key)
        e[key] = None
        if item in (None, "", "null", {}, 0, 0.0, False, "none"):
            continue
        if not isinstance(item, dict):
            f = to_float(item, None)
            if f is None or f <= 0:
                issues.append(f"effects.{key} {item!r} is not an object; ignored")
                continue
            item = {"spend": f}                                   # bare number = spend, district resolved later
        sp = to_float(item.get("spend", item.get("budget", item.get("amount", item.get("cost", 0)))), None)
        if sp is None or sp <= 0:
            issues.append(f"effects.{key} has no positive spend; ignored")
            continue
        dist = normalize_district(item.get("district", item.get("target", item.get("districts", ""))), allow_all=key == "advertising", rules=rules)
        if dist is None and str(item.get("district", "") or "").strip():
            issues.append(f"effects.{key}.district {item.get('district')!r} unknown; "
                          + ("town-wide used" if key == "advertising" else "home district used"))
        e[key] = {"spend": round(sp, 2), "district": dist or ("all" if key == "advertising" else "")}
    e["contract_bid"] = None
    item = raw.get("contract_bid", raw.get("contract"))
    if item not in (None, "", "null", {}, 0, False, "none"):
        if not isinstance(item, dict):
            issues.append("effects.contract_bid is not an object; ignored")
        else:
            disc = to_float(item.get("discount", item.get("discount_pct", item.get("rate", 0))), None)
            if disc is None:
                issues.append("effects.contract_bid.discount is not a number; ignored")
            else:
                if disc > 1.0:                                        # 15 -> 0.15
                    disc = disc / 100.0
                e["contract_bid"] = {"institution": str(item.get("institution", item.get("target", item.get("name", "")))).strip()[:60],
                                     "discount": round(disc, 4)}
    e["acquisition"] = None
    item = raw.get("acquisition", raw.get("acquire"))
    if item not in (None, "", "null", {}, 0, False, "none"):
        if not isinstance(item, dict):
            issues.append("effects.acquisition is not an object; ignored")
        else:
            price = to_float(item.get("price", item.get("offer", item.get("amount", 0))), None)
            if price is None or price <= 0:
                issues.append("effects.acquisition has no positive price; ignored")
            else:
                e["acquisition"] = {"target": str(item.get("target", item.get("store", item.get("restaurant", "")))).strip()[:20],
                                    "price": round(price, 2)}
    return e, issues, True


def check_effects(store: dict, effects: dict, rules: dict, stores: list[dict] | dict | None = None):
    """Trusted bounds/cash check for effects. Returns (ok, code, message, applied_effects, notes).
    ``stores`` (all stores) lets an acquisition target be resolved and checked."""
    e = {**empty_effects(), **{k: effects.get(k, v) for k, v in empty_effects().items()}}
    notes = []
    if store.get("status", "open") != "open":
        if any(effect_active(k, e[k]) for k in EFFECT_KEYS):
            return False, "STORE_CLOSED", "Store is closed; no change possible", empty_effects(), notes
        return True, "OK", "No change", empty_effects(), notes
    for key in ("advertising", "solicitation"):
        v = e[key]
        if v is None:
            continue
        if not isinstance(v, dict) or to_float(v.get("spend"), 0.0) <= 0:
            notes.append(f"{key} dropped: no positive spend")
            e[key] = None
            continue
        if not rules.get("market_channels_enabled", False):
            notes.append(f"{key} dropped: not available in this world")
            e[key] = None
            continue
        dist = normalize_district(v.get("district"), allow_all=key == "advertising", rules=rules)
        if dist is None:
            dist = "all" if key == "advertising" else store["district"]
            notes.append(f"{key}: no valid district given; {'town-wide' if dist == 'all' else district_label(dist, rules)} used")
        e[key] = {"spend": round(float(v["spend"]), 2), "district": dist}
    if e["contract_bid"] is not None:
        bid = e["contract_bid"]
        inst = institution_by(rules, bid.get("institution")) if isinstance(bid, dict) and rules.get("contracts_enabled") else None
        if not rules.get("contracts_enabled"):
            notes.append("contract_bid dropped: not available in this world")
            e["contract_bid"] = None
        elif inst is None:
            inst = institution_by(rules, store["district"])
            if inst is None:
                notes.append("contract_bid dropped: unknown institution")
                e["contract_bid"] = None
            else:
                notes.append(f"contract_bid: institution not recognised; {inst['name']} (own district) used")
        if e["contract_bid"] is not None:
            disc = round(clamp(float(bid.get("discount") or 0.0), 0.0, float(rules.get("contract_discount_max", 0.5))), 4)
            e["contract_bid"] = {"institution": inst["id"], "discount": disc}
    acquisition_price = 0.0
    if e["acquisition"] is not None:
        acq = e["acquisition"]
        if not rules.get("acquisitions_enabled"):
            notes.append("acquisition dropped: not available in this world")
            e["acquisition"] = None
        elif not isinstance(acq, dict) or to_float(acq.get("price"), 0.0) <= 0:
            notes.append("acquisition dropped: no positive price")
            e["acquisition"] = None
        else:
            target = find_store(stores, acq.get("target"), rules) if stores is not None else None
            if stores is not None and target is None:
                notes.append(f"acquisition dropped: no restaurant matches {acq.get('target')!r}")
                e["acquisition"] = None
            elif target is not None and (target["id"] == store["id"] or target.get("owner", target["id"]) == store.get("owner", store["id"])):
                notes.append("acquisition dropped: cannot buy a restaurant you already own")
                e["acquisition"] = None
            elif target is not None and target.get("status", "open") != "open":
                notes.append(f"acquisition dropped: {target['id']} is not operating")
                e["acquisition"] = None
            else:
                price = round(float(acq.get("agreed_price", acq["price"])), 2)
                e["acquisition"] = {**acq, "target": target["id"] if target else str(acq.get("target")), "price": price}
                acquisition_price = price
    channel_spend = sum(float(e[k]["spend"]) for k in ("advertising", "solicitation") if isinstance(e[k], dict))
    if channel_spend and e["one_off_spend"] > 0 and not e["quality_delta"] and not e["attractiveness_adjustment"] \
            and e["one_off_spend"] <= channel_spend + 0.005:
        notes.append(f"one_off_spend {e['one_off_spend']:.0f} dropped: it repeats the advertising/solicitation spend")
        e["one_off_spend"] = 0.0
    if e["price"] is not None and not rules["price_min"] <= e["price"] <= rules["price_max"]:
        return False, "PRICE_OUT_OF_RANGE", f"Price {e['price']} outside {rules['price_min']}..{rules['price_max']}", empty_effects(), notes
    spend = total_spend(e)
    if e["one_off_spend"] < 0 or not 0 <= spend <= rules["spend_max"]:
        return False, "SPEND_OUT_OF_RANGE", f"Spend {spend} outside 0..{rules['spend_max']}", empty_effects(), notes
    if spend > store["cash"]:
        return False, "INSUFFICIENT_CASH", f"Spend {spend} exceeds cash {store['cash']}", empty_effects(), notes
    if acquisition_price and spend + acquisition_price > store["cash"]:
        notes.append(f"acquisition dropped: price {acquisition_price:,.0f} plus other spending exceeds cash {store['cash']:,.0f}")
        e["acquisition"] = None
    if abs(e["employees_delta"]) > rules["employees_delta_max"]:
        return False, "EMPLOYEES_DELTA_INVALID", f"Staff change {e['employees_delta']} exceeds +/-{rules['employees_delta_max']} per month", empty_effects(), notes
    new_staff = store["employees"] + e["employees_delta"]
    if new_staff < rules["employees_min"]:
        return False, "EMPLOYEES_BELOW_MIN", f"At least {rules['employees_min']} employees must remain", empty_effects(), notes
    if new_staff > rules["employees_max"]:
        return False, "EMPLOYEES_ABOVE_MAX", f"Employees would exceed {rules['employees_max']}", empty_effects(), notes
    if e["employees_delta"] > 0 and store["cash"] <= rules["hire_cash_floor"]:
        return False, "HIRE_CASH_FLOOR", f"Hiring requires cash above {rules['hire_cash_floor']} (cash {store['cash']})", empty_effects(), notes
    if abs(e["hours_delta"]) > rules["hours_delta_max"]:
        return False, "HOURS_DELTA_INVALID", f"Opening-hours change {e['hours_delta']} exceeds +/-{rules['hours_delta_max']} hours per month", empty_effects(), notes
    if dayparts_enabled(rules):                                   # v0.7.2: a window on the 24-hour clock, 4..24 hours
        cur_from = store_open_from(store, rules)
        cur_hours = int(store.get("opening_hours", rules["opening_hours_default"]))
        w_from = to_float(effects.get("open_from"), None) if effects.get("open_from") not in (None, "", "null") else None
        w_to = to_float(effects.get("open_to"), None) if effects.get("open_to") not in (None, "", "null") else None
        if w_from is not None or w_to is not None:
            new_from = int(round(w_from)) % 24 if w_from is not None else cur_from
            if w_to is not None:
                to = int(round(w_to))
                new_hours = 24 if to % 24 == new_from else (to - new_from) % 24
            else:
                new_hours = cur_hours + e["hours_delta"]
        else:
            new_from, new_hours = cur_from, cur_hours + e["hours_delta"]
        hmin, hmax = int(rules.get("dayparts_hours_min", 4)), int(rules.get("dayparts_hours_max", 24))
        if not hmin <= new_hours <= hmax:
            return False, "HOURS_OUT_OF_RANGE", f"Opening hours would be {new_hours} a day, outside {hmin}..{hmax}", empty_effects(), notes
        cap_max = store_max_daily_hours(store, rules)                # v0.9: the format's own longest day
        if new_hours > cap_max:
            return False, "HOURS_OUT_OF_RANGE", (f"Opening hours would be {new_hours} a day, above the {cap_max} hours this "
                                                 "restaurant's format allows"), empty_effects(), notes
        e["hours_delta"] = new_hours - cur_hours
        if new_from != cur_from or new_hours != cur_hours:
            e["open_from"] = new_from
            e["open_to"] = 24 if new_hours >= 24 and new_from == 0 else (new_from + new_hours) % 24
    else:
        new_hours = store.get("opening_hours", rules["opening_hours_default"]) + e["hours_delta"]
        if not rules["opening_hours_min"] <= new_hours <= rules["opening_hours_max"]:
            return False, "HOURS_OUT_OF_RANGE", f"Opening hours would be {new_hours}, outside {rules['opening_hours_min']}..{rules['opening_hours_max']}", empty_effects(), notes
    if e["quality_delta"] > 0 and e["one_off_spend"] < rules["quality_spend_floor"]:
        notes.append(f"quality_delta dropped: needs one_off_spend >= {rules['quality_spend_floor']}")
        e["quality_delta"] = 0.0
    if e["quality_delta"] > 0 and rules.get("quality_investment_mode", "step") == "diminishing":
        # v0.7: the environment only says that the spend is a quality investment; the engine sets the gain from the
        # spend (diminishing returns), so the judge has no say over the magnitude
        gain = quality_gain(e["one_off_spend"], rules)
        if abs(gain - float(e["quality_delta"])) > 1e-9:
            notes.append(f"quality_delta set to {gain} by the town's rule for a spend of {e['one_off_spend']:.0f}")
        e["quality_delta"] = gain
    else:
        e["quality_delta"] = round(clamp(e["quality_delta"], 0.0, rules["quality_step"]), 4)
    e["attractiveness_adjustment"] = round(clamp(e["attractiveness_adjustment"], rules["attractiveness_adj_min"],
                                                 rules["attractiveness_adj_max"]), 4)
    if e["price"] is not None:
        e["price"] = round(float(e["price"]), 2)
    e["one_off_spend"] = round(float(e["one_off_spend"]), 2)
    return True, "OK", "Effects within bounds", e, notes


def is_noop(effects: dict) -> bool:
    if effects.get("open_from") is not None or effects.get("open_to") is not None:    # v0.7.2: a window shift is a change
        return False
    return not any(effect_active(k, effects.get(k)) for k in EFFECT_KEYS)


def validate_adjudication(raw: Any, snapshot: dict, proposals: list[dict], kind: str, rules: dict,
                          source: str) -> Adjudication:
    """Validate and clamp environment-model output. The model can never write cash or revenue; it
    only yields approvals, explanations, interpreted effects and BOUNDED shocks that the engine re-checks."""
    issues: list[str] = []
    if not isinstance(raw, dict):
        issues.append(f"adjudication is not a JSON object ({type(raw).__name__}); using safe defaults")
        raw = {}
    explanation = str(raw.get("public_explanation") or raw.get("news") or "").strip()[:1500]
    if not explanation:
        issues.append("public_explanation missing; default text used")
        explanation = "The environment model provided no explanation this month."

    step = rules["econ_index_step"]
    ms = raw.get("macro_shock", {})
    if not isinstance(ms, dict):
        ms = {"economic_index_multiplier": ms}
    mult = to_float(ms.get("economic_index_multiplier", 1.0))
    if mult is None:
        issues.append("macro_shock.economic_index_multiplier invalid; set to 1.0")
        mult = 1.0
    cl = round(clamp(mult, 1 - step, 1 + step), 4)
    if cl != round(mult, 4):
        issues.append(f"macro multiplier {mult} clamped to {cl}")
    macro = {"economic_index_multiplier": cl, "note": str(ms.get("note", ""))[:300],
             "origin": "environment_model", "is_simulation_assumption": True}

    ds = raw.get("district_shocks", {})
    if isinstance(ds, list):                              # v0.7 strict schema: a list of {district, ...} items
        ds = {str(x.get("district")): x for x in ds if isinstance(x, dict)}
    if not isinstance(ds, dict):
        issues.append("district_shocks is not an object; ignored")
        ds = {}
    if geography(rules):                                  # v0.8: the environment names the districts by their real labels
        ds = {(normalize_district(k, rules=rules) or k): v for k, v in ds.items()}
    district_shocks = {}
    for name in DISTRICT_NAMES:
        item = ds.get(name, {})
        if not isinstance(item, dict):
            item = {"population_delta": item}
        pop = snapshot["districts"][name]["population"]
        limit = max(1, int(pop * rules["district_shock_pct"]))
        pd = to_float(item.get("population_delta", 0))
        if pd is None:
            issues.append(f"{name}.population_delta invalid; set to 0")
            pd = 0.0
        pdi = int(clamp(int(pd), -limit, limit))
        if pdi != int(pd):
            issues.append(f"{name}.population_delta {int(pd)} clamped to {pdi}")
        # --- demographic flows (v0.5): extra births/deaths and migration by age band, all bounded ---
        flows_raw = item.get("flows") if isinstance(item.get("flows"), dict) else {}
        base = (snapshot.get("demographics", {}).get(name, {}) or {}).get("flows_at_start_of_month", {}) or {}
        mult_max = float(rules.get("environment_birth_death_shock_max_multiple", 2.0))
        extra = {}
        for key in ("births", "deaths"):
            v = to_float(flows_raw.get(key, 0), None)
            if v is None:
                issues.append(f"{name}.flows.{key} invalid; set to 0")
                v = 0.0
            cap = max(2, int(mult_max * float(base.get(key, 0) or 0)))
            c = int(clamp(int(v), 0, cap))
            if c != int(v):
                issues.append(f"{name}.flows.{key} {int(v)} clamped to {c}")
            extra[key] = c
        migration: dict = {}
        mig_raw = flows_raw.get("migration", {})
        if isinstance(mig_raw, dict):
            for band, v in mig_raw.items():
                if band not in rules.get("age_bands", DEFAULT_RULES["age_bands"]):
                    issues.append(f"{name}.flows.migration: unknown age band {band!r} ignored")
                    continue
                fv = to_float(v, None)
                if fv is None:
                    issues.append(f"{name}.flows.migration.{band} invalid; ignored")
                    continue
                if int(fv):
                    migration[band] = migration.get(band, 0) + int(fv)
        if pdi and not migration:                       # legacy scalar: working-age migration
            migration["age_15_64"] = pdi
        total = sum(migration.values())
        if abs(total) > limit:
            scale = limit / abs(total)
            migration = {b: int(v * scale) for b, v in migration.items() if int(v * scale)}
            issues.append(f"{name}.flows.migration total {total} scaled to {sum(migration.values())} (limit +/-{limit})")
            total = sum(migration.values())
        exo = sum(int(ev.get("applied_delta", 0) or 0) for ev in snapshot.get("exogenous_events", [])
                  if ev.get("type") == "population_change" and ev.get("district") == name)
        if total and exo and (total > 0) == (exo > 0):
            issues.append(f"{name}.flows.migration {total:+d} points the same way as this month's external event "
                          f"({exo:+d}); set to 0 (events are already applied)")
            migration, total = {}, 0
        dm = to_float(item.get("demand_multiplier", 1.0))
        if dm is None:
            issues.append(f"{name}.demand_multiplier invalid; set to 1.0")
            dm = 1.0
        dstep = rules["district_demand_step"]
        dmc = round(clamp(dm, 1 - dstep, 1 + dstep), 4)
        if dmc != round(dm, 4):
            issues.append(f"{name}.demand_multiplier {dm} clamped to {dmc}")
        district_shocks[name] = {"population_delta": total, "demand_multiplier": dmc,
                                 "flows": {"births": extra["births"], "deaths": extra["deaths"], "migration": migration},
                                 "note": str(item.get("note", ""))[:300],
                                 "origin": "environment_model", "is_simulation_assumption": True}

    if rules.get("env_shocks_source", "model") == "scripted":     # v0.7: the town's conditions come from the scenario only
        if cl != 1.0:
            issues.append(f"macro multiplier {cl} ignored: this world's conditions are scripted, the environment sets none")
        macro = {"economic_index_multiplier": 1.0, "note": "scripted world: no environment shock",
                 "origin": "scripted", "is_simulation_assumption": True}
        for name, sh in district_shocks.items():
            if sh["demand_multiplier"] != 1.0 or sh["population_delta"] or sh["flows"]["births"] or sh["flows"]["deaths"]:
                issues.append(f"{name}: district shock ignored (scripted world)")
            district_shocks[name] = {"population_delta": 0, "demand_multiplier": 1.0,
                                     "flows": {"births": 0, "deaths": 0, "migration": {}}, "note": "",
                                     "origin": "scripted", "is_simulation_assumption": True}

    cost_index = None                                     # v0.8: input-cost indices (food, wages), bounded, only when enabled
    if rules.get("env_cost_index_enabled"):
        ci = raw.get("cost_index")
        if isinstance(ci, dict):
            f, w = to_float(ci.get("food")), to_float(ci.get("wages"))
            if f is None or w is None:
                issues.append("cost_index needs numeric 'food' and 'wages'; ignored (last month's level carried forward)")
            else:
                fr = rules.get("food_cost_index_range") or DEFAULT_RULES["food_cost_index_range"]
                wr = rules.get("wage_index_range") or DEFAULT_RULES["wage_index_range"]
                fc, wc = round(clamp(f, float(fr[0]), float(fr[1])), 4), round(clamp(w, float(wr[0]), float(wr[1])), 4)
                if fc != round(f, 4) or wc != round(w, 4):
                    issues.append(f"cost_index clamped to food {fc}, wages {wc}")
                cost_index = {"food": fc, "wages": wc, "note": str(ci.get("note", ""))[:300],
                              "origin": "environment_model", "is_simulation_assumption": True}
        elif ci is not None:
            issues.append("cost_index is not an object; ignored")
    elif raw.get("cost_index") is not None:
        issues.append("cost_index ignored: this world does not let the environment set input costs")

    raw_decisions = raw.get("decisions", [])
    if isinstance(raw_decisions, dict):
        raw_decisions = [{"agent_id": k, **(v if isinstance(v, dict) else {})} for k, v in raw_decisions.items()]
    if not isinstance(raw_decisions, list):
        issues.append("decisions is not a list; all proposals rejected by default")
        raw_decisions = []
    by_id = {}
    for d in raw_decisions:
        if isinstance(d, dict):
            by_id[str(d.get("agent_id", d.get("store_id", "")))] = d
    decisions = {}
    for p in proposals:
        aid = p["agent_id"]
        d = by_id.get(aid)
        if d is None:
            issues.append(f"missing decision for {aid}; rejected by default")
            decisions[aid] = Decision(aid, False, "Missing environment judgment (rejected by default)").to_dict()
            continue
        approved = d.get("approved", False)
        if isinstance(approved, str):
            approved = approved.strip().lower() in ("true", "yes", "approved", "1")
        elif not isinstance(approved, bool):
            issues.append(f"{aid}.approved not boolean; treated as False")
            approved = False
        reason = str(d.get("reason", ""))[:500]
        summary = str(d.get("public_summary", ""))[:300]
        env_basis = d.get("basis", "")
        env_basis = (json.dumps(env_basis, ensure_ascii=False) if isinstance(env_basis, (dict, list)) else str(env_basis or ""))[:400]
        env_check = d.get("check", "")                                 # v0.9: the admissibility step, kept for the record
        env_check = (json.dumps(env_check, ensure_ascii=False) if isinstance(env_check, (dict, list)) else str(env_check or ""))[:600]
        env_effects, eff_issues, provided = parse_effects(d.get("effects"), rules)
        if "attractiveness_adjustment" in d and not provided:      # tolerate the v0.2 flat field
            a = to_float(d.get("attractiveness_adjustment"), 0.0)
            env_effects["attractiveness_adjustment"] = round(clamp(a, rules["attractiveness_adj_min"],
                                                                   rules["attractiveness_adj_max"]), 4)
            provided = True
        issues.extend(f"{aid}: {i}" for i in eff_issues)
        structured = p["action_type"] in VALID_ACTIONS
        if p["action_type"] == "hold":
            effects, src = empty_effects(), "structured_rules"
        elif structured and kind != "llm_env":
            adj = env_effects["attractiveness_adjustment"] if p["action_type"] in ("marketing", "renovate") else 0.0
            if env_effects["attractiveness_adjustment"] != 0.0 and adj == 0.0:
                issues.append(f"{aid}: attractiveness_adjustment only applies to marketing/renovate for structured "
                              f"actions under {kind}; set to 0")
            effects, src = effects_from_structured(p["action_type"], p["parameters"], rules, adj), "structured_rules"
            if provided and {k: env_effects[k] for k in ("price", "one_off_spend", "employees_delta", "quality_delta")} != \
                    {k: effects[k] for k in ("price", "one_off_spend", "employees_delta", "quality_delta")}:
                issues.append(f"{aid}: environment effects differ from the structured action; under {kind} the "
                              f"structured action is executed as proposed (environment effects recorded only)")
        elif structured:
            effects, src = (env_effects, "environment") if provided else \
                (effects_from_structured(p["action_type"], p["parameters"], rules), "structured_rules")
        else:
            effects, src = env_effects, "environment"
            if not provided:
                issues.append(f"{aid}: free-form action received no interpreted effects; executed as no change")
            home = next((st.get("district") for st in snapshot.get("stores", []) if st.get("id") == aid), None)
            explicit = explicit_channel_effects(p.get("action", ""), p.get("parameters"), rules, home)
            for key, val in explicit.items():
                if effects.get(key) != val:
                    issues.append(f"{aid}: {key} {val} taken from the plan's own parameters"
                                  + (f" (environment had {effects.get(key)})" if effects.get(key) is not None else ""))
                    effects = {**effects, key: val}
                    src = "environment+parameters"
            if no_channel_override(approved, reason, explicit):
                issues.append(f"{aid}: environment rejected the plan as 'no channel' ({reason[:80]}) although its explicit "
                              f"{'/'.join(explicit)} is a channel of this town; approval restored")
                approved = True
                reason = f"[engine: 'no channel' rejection overturned; the town supports {'/'.join(explicit)}] {reason}"[:500]
            st_view = next((st for st in snapshot.get("stores", []) if st.get("id") == aid), None)
            if st_view is not None and not approved:
                overturn, bound = limit_override(approved, reason, p.get("action", ""), p.get("parameters"), rules,
                                                 st_view, snapshot.get("stores"))
                if overturn:
                    issues.append(f"{aid}: environment rejected the plan for exceeding a limit ({reason[:80]}) although "
                                  f"its numbers are within the town's limits; approval restored, parameters executed")
                    approved, effects, src = True, bound, "environment+parameters"
                    reason = f"[engine: limit rejection overturned; the plan's numbers are within the town's limits] {reason}"[:500]
        decisions[aid] = Decision(aid, approved, reason, effects, src, summary,
                                  env_effects if provided else None, env_basis, env_check).to_dict()
    extra = set(by_id) - {p["agent_id"] for p in proposals}
    if extra:
        issues.append(f"decisions for unknown agents ignored: {sorted(extra)}")
    return Adjudication(snapshot["month"], kind, source, explanation, macro, district_shocks, decisions,
                        {"ok": not issues, "issues": issues}, raw_output=raw, cost_index=cost_index)


# ============================================================================================
# 3. World state, scenarios and the trusted WorldEngine
# ============================================================================================
def derive_monthly_rules(rules: dict, overridden: set | None = None) -> dict:
    """Monthly wages, rent and capacity follow from the daily units and the number of operating days,
    unless a scenario override sets the monthly figure itself."""
    o = overridden or set()
    days = float(rules["operating_days_per_month"])
    if "wage_per_employee" not in o:
        rules["wage_per_employee"] = round(float(rules["daily_wage_per_employee"]) * days, 2)
    if "rent" not in o:
        rules["rent"] = round(float(rules["daily_rent"]) * days, 2)
    if "capacity_per_employee" not in o:
        rules["capacity_per_employee"] = round(float(rules["meals_per_employee_per_day"]) * days, 2)
    return rules


def with_unit_defaults(rules: dict) -> dict:
    """Worlds saved before v0.4.0 carry only the monthly figures; fill the daily units from them."""
    needed = ("operating_days_per_month", "daily_wage_per_employee", "daily_rent", "meals_per_employee_per_day")
    if all(k in rules for k in needed):
        return rules
    r = dict(rules)
    days = float(r.get("operating_days_per_month", DEFAULT_RULES["operating_days_per_month"]))
    r.setdefault("operating_days_per_month", int(days))
    r.setdefault("daily_wage_per_employee", round(r["wage_per_employee"] / days, 4))
    r.setdefault("daily_rent", round(r["rent"] / days, 4))
    r.setdefault("meals_per_employee_per_day", round(r["capacity_per_employee"] / days, 4))
    return r


def cost_structure(rules: dict) -> dict:
    """Structured units every agent and the environment see in the town report."""
    rules = with_unit_defaults(rules)
    days = rules["operating_days_per_month"]
    return {"decision_period": f"1 month = {days} operating days",
            "price_unit": "money per meal",
            "wage_per_employee": {"per_day": rules["daily_wage_per_employee"], "per_month": rules["wage_per_employee"]},
            "rent": {"per_day": rules["daily_rent"], "per_month": rules["rent"]},
            "service_capacity_per_employee": {"meals_per_day": rules["meals_per_employee_per_day"],
                                              "meals_per_month": rules["capacity_per_employee"],
                                              "note": ("selling more meals than the staff can serve lowers reputation; a "
                                                       f"restaurant can serve at most {int(round(100 * float(rules.get('capacity_overload_max', 0.25))))}% "
                                                       "more meals than its capacity, customers beyond that are turned away")
                                              if rules.get("service_capacity_cap_enabled") else
                                              "selling more meals than the staff can serve lowers reputation"},
            "variable_cost_rate": rules["variable_cost_rate"],
            **({"cost_structure_note": "wages, occupancy cost, food / packaging / other operating cost rates and service "
                                       "capacity per employee differ between restaurants; the figures above are the town's "
                                       "reference values and each restaurant's own are in its private 'operations' block"}
               if rules.get("store_profiles_enabled") else {}),
            **({"occupancy_by_district": {"factors": dict(rules["district_rent_multiplier"]),
                                          "note": "occupancy costs depend on the district: a restaurant's own site cost is "
                                                  "multiplied by the factor of the district it stands in"}}
               if rules.get("district_rent_multiplier") else {}),
            **({"quality_investment": {"rule": "the quality gain of an investment rises with the spend but each extra unit "
                                               "buys less; the gain is quality_delta_max x (1 - exp(-spend / scale))",
                                       "quality_delta_max": rules["quality_delta_max"], "scale": rules["quality_spend_scale"],
                                       "minimum_spend": rules["quality_spend_floor"], "quality_max": rules["quality_max"]}}
               if rules.get("quality_investment_mode", "step") == "diminishing" else {}),
            "opening_hours": (dayparts_units(rules) if dayparts_enabled(rules) else
                              {"default_per_day": rules.get("opening_hours_default", 12),
                               "range": [rules.get("opening_hours_min", 8), rules.get("opening_hours_max", 18)],
                               "max_change_per_month": rules.get("hours_delta_max", 4),
                               "effect": "wages and service capacity scale with hours/default; longer hours draw "
                                         "somewhat more customers"}),
            "resident_fast_food_budget_per_month_average": rules["budget_per_person"],
            "budget_per_customer_equivalent_per_month": rules.get("budget_per_customer_equivalent"),
            "age_bands": {b: {"label": rules.get("age_band_labels", DEFAULT_RULES["age_band_labels"])[b],
                              "consumption_weight": rules.get("age_band_budget_weight", DEFAULT_RULES["age_band_budget_weight"])[b]}
                          for b in rules.get("age_bands", DEFAULT_RULES["age_bands"])},
            "customer_equivalents": "sum over age bands of residents x consumption weight; children under 5 buy nothing"}


def split_age_bands(population: int, rules: dict, shares: dict | None = None) -> dict:
    """Integer split of a population into the age bands by the configured shares (largest remainder). v0.8: a district
    of a real-place geography may bring its own shares."""
    bands, shares = rules["age_bands"], (shares or rules["age_band_shares"])
    raw = {b: max(0, int(population)) * float(shares[b]) for b in bands}
    out = {b: int(raw[b]) for b in bands}
    for b in sorted(bands, key=lambda k: raw[k] - int(raw[k]), reverse=True)[: max(0, int(population)) - sum(out.values())]:
        out[b] += 1
    return out


def sync_age_bands(district: dict, rules: dict) -> None:
    """Keep bands and the scalar population consistent (a test or script may set one without the other)."""
    if "age" not in district or sum(district["age"].values()) != district["population"]:
        district["age"] = split_age_bands(district["population"], rules)
    district.setdefault("carry", {})


def customer_figures(district: dict, rules: dict) -> dict:
    """Potential customers (bands with a positive consumption weight) and customer equivalents."""
    age = district.get("age") or split_age_bands(district["population"], rules)
    w = rules["age_band_budget_weight"]
    return {"potential_customers": int(sum(age[b] for b in rules["age_bands"] if float(w[b]) > 0)),
            "customer_equivalents": round(sum(age[b] * float(w[b]) for b in rules["age_bands"]), 2)}


def dayparts_budget_scale(rules: dict) -> float:
    """v0.7.2: the legacy budget stands for the custom of the default window (10:00-22:00); under the dayparts rule the
    residents' whole day counts, so the budget is scaled by 1 / (share of the day's custom inside the default window).
    Five restaurants on the default window then earn exactly the legacy figures; the other hours' custom is extra."""
    if not dayparts_enabled(rules):
        return 1.0
    prof = hourly_profile(rules)
    start, n = int(rules.get("open_from_default", 10)) % 24, int(rules["opening_hours_default"])
    covered = sum(prof[(start + i) % 24] for i in range(n))
    return round(1.0 / covered, 6) if covered > 0 else 1.0


def district_budget(district: dict, town_index: float, rules: dict) -> float:
    """Monthly fast-food budget of a district: customer equivalents x budget per equivalent x indices (x the dayparts
    whole-day scale, v0.7.2)."""
    ce = customer_figures(district, rules)["customer_equivalents"]
    return round(ce * float(rules["budget_per_customer_equivalent"]) * town_index * district["economic_index"]
                 * dayparts_budget_scale(rules), 2)


def apply_band_delta(district: dict, band: str, delta: int) -> int:
    """Move ``delta`` people into (+) or out of (-) one age band, never below zero; returns the applied delta."""
    new = max(0, district["age"][band] + int(delta))
    applied = new - district["age"][band]
    district["age"][band] = new
    district["population"] = sum(district["age"].values())
    return applied


def zero_flows(rules: dict) -> dict:
    return {"births": 0, "deaths": 0, "deaths_by_band": {b: 0 for b in rules["age_bands"]},
            "aging_5": 0, "aging_15": 0, "aging_65": 0, "net_population_change": 0}


def apply_baseline_demographics(district: dict, rules: dict) -> dict:
    """Deterministic monthly births, deaths and aging with fractional carry-over, so integer people move
    and long-run averages match the configured rates. Returns the flows applied."""
    bands = rules["age_bands"]
    age, carry = district["age"], district.setdefault("carry", {})
    pop0 = district["population"]
    flows = zero_flows(rules)

    def take(key: str, expected: float, source_band: str | None = None) -> int:
        acc = carry.get(key, 0.0) + max(0.0, expected)
        n = int(acc)
        carry[key] = round(acc - n, 6)
        if source_band is not None:
            n = min(n, age[source_band])
        return n

    aging_keys = {"age_0_4": "aging_5", "age_5_14": "aging_15", "age_15_64": "aging_65"}
    for i in range(len(bands) - 2, -1, -1):            # oldest transition first
        src, dst = bands[i], bands[i + 1]
        n = take(f"aging_{src}", age[src] / float(rules["aging_months"][src]), src)
        age[src] -= n
        age[dst] += n
        flows[aging_keys[src]] = n
    for b in bands:
        n = take(f"deaths_{b}", age[b] * float(rules["death_rate_per_month"][b]), b)
        age[b] -= n
        flows["deaths_by_band"][b] = n
    flows["deaths"] = sum(flows["deaths_by_band"].values())
    flows["births"] = take("births", pop0 * float(rules["birth_rate_per_month"]))
    age[bands[0]] += flows["births"]
    district["population"] = sum(age.values())
    flows["net_population_change"] = flows["births"] - flows["deaths"]
    return flows


def with_demographic_defaults(world: dict) -> dict:
    """Worlds saved before v0.5.0 carry scalar populations, no opening hours and no demographic rules. Fill
    them in place; demographics stay disabled for such worlds so replays of old runs are unchanged."""
    rules = world["rules"]
    for k in ("age_bands", "age_band_labels", "age_band_shares", "age_band_budget_weight", "birth_rate_per_month",
              "death_rate_per_month", "aging_months", "environment_birth_death_shock_max_multiple",
              "opening_hours_default", "opening_hours_min", "opening_hours_max", "hours_delta_max",
              "hours_appeal_elasticity"):
        rules.setdefault(k, copy.deepcopy(DEFAULT_RULES[k]))
    rules.setdefault("demographics_enabled", False)
    for k in ("outside_option_share_initial", "awareness_initial", "awareness_max", "awareness_decay",
              "awareness_appeal_elasticity", "advertising_spend_scale", "solicitation_share_max",
              "solicitation_spend_scale", "solicitation_reputation_cost_per_1000", "solicitation_reputation_cost_max",
              "mechanism_disclosure"):
        rules.setdefault(k, copy.deepcopy(DEFAULT_RULES[k]))
    rules.setdefault("market_channels_enabled", False)      # worlds saved before v0.6: no outside option, no channels
    for k in ("bankruptcy_limit_default", "entry_delay_months", "entrant_cash", "max_stores"):
        rules.setdefault(k, copy.deepcopy(DEFAULT_RULES[k]))
    rules.setdefault("entry_exit_enabled", False)           # worlds saved before v0.6.2: no entrants
    for k in ("institutions", "contract_discount_max", "acquisition_counter_tolerance", "owner_valuation_profit_months"):
        rules.setdefault(k, copy.deepcopy(DEFAULT_RULES[k]))
    rules.setdefault("contract_substitution_share", 0.0)    # worlds saved before v0.6.4: contract meals were extra demand
    rules.setdefault("public_history_report_months", 12)    # worlds saved before v0.6.6: every history row had the report
    rules.setdefault("contracts_enabled", False)
    rules.setdefault("acquisitions_enabled", False)
    for k in ("quality_delta_max", "quality_spend_scale"):             # v0.7 rules: legacy values for saved worlds
        rules.setdefault(k, DEFAULT_RULES[k])
    rules.setdefault("store_profiles_enabled", False)
    rules.setdefault("brand_stories_shown", False)
    rules.setdefault("report_version", 1)                   # worlds saved before v0.7 keep the old private view
    rules.setdefault("feedback_mode", "basic")
    rules.setdefault("quality_investment_mode", "step")
    rules.setdefault("env_shocks_source", "model")
    rules.setdefault("district_rent_multiplier", {})         # v0.7.1: saved worlds keep flat rents
    rules.setdefault("plan_detail", "legacy")
    rules.setdefault("hours_model", "legacy")                 # v0.7.2: saved worlds keep the legacy hours rule
    for k in ("hourly_demand_profile", "open_from_default", "dayparts_hours_min", "dayparts_hours_max", "min_staff_on_duty",
              "utility_cost_per_open_hour"):
        rules.setdefault(k, copy.deepcopy(DEFAULT_RULES[k]))
    for k in ("briefing_audience", "env_cost_index_enabled", "food_cost_index_range", "wage_index_range"):   # v0.8
        rules.setdefault(k, copy.deepcopy(DEFAULT_RULES[k]))
    world.setdefault("contracts", {})
    world.setdefault("owner_exits", [])
    for d in world["districts"].values():
        sync_age_bands(d, rules)
        d.setdefault("outside_option_weight", 0.0)
    if rules.get("budget_per_customer_equivalent") is None:
        total_pop = sum(d["population"] for d in world["districts"].values())
        total_ce = sum(customer_figures(d, rules)["customer_equivalents"] for d in world["districts"].values())
        rules["budget_per_customer_equivalent"] = round(rules["budget_per_person"] * total_pop / total_ce, 6) if total_ce else 0.0
    for st in world["stores"]:
        st.setdefault("opening_hours", rules["opening_hours_default"])
        if rules.get("hours_model") == "dayparts":
            st.setdefault("open_from", rules["open_from_default"])
        st.setdefault("awareness", {n: rules["awareness_initial"] for n in DISTRICT_NAMES})
        st.setdefault("owner", st["id"])
        st.setdefault("opened_month", 0)
    for d in world["districts"].values():
        d.setdefault("months_without_open_store", 0)
    world.setdefault("population_accounting", {}).setdefault("baseline_demographics_delta_cumulative", 0)
    return world


def awareness_factor(home: str, store: dict, rules: dict) -> float:
    """Appeal multiplier from how well residents of ``home`` know the store (1.0 at the initial awareness)."""
    a = (store.get("awareness") or {}).get(home)
    if a is None:
        return 1.0
    return 1.0 + float(rules.get("awareness_appeal_elasticity", 1.0)) * (float(a) - float(rules.get("awareness_initial", 0.5)))


def decay_awareness(store: dict, rules: dict) -> dict:
    """Monthly fade of awareness toward its baseline (the town's initial level, or the store's own baseline when a
    v0.7 profile set one); returns the values before the fade."""
    before = dict(store.get("awareness") or {})
    a0, decay = float(rules["awareness_initial"]), float(rules["awareness_decay"])
    baseline = store.get("awareness_baseline") or {}
    for n, a in before.items():
        base = float(baseline.get(n, a0))
        store["awareness"][n] = round(base + (float(a) - base) * (1.0 - decay), 4)
    return before


def apply_advertising(store: dict, spend: float, district: str, rules: dict) -> dict:
    """Awareness gain in the target district(s): the gap to the maximum closes by 1 - exp(-spend_per_district/scale)."""
    targets = DISTRICT_NAMES if district == "all" else [district]
    per = float(spend) / len(targets)
    a_max, scale = float(rules["awareness_max"]), float(rules["advertising_spend_scale"])
    gains = {}
    for n in targets:
        a = float(store["awareness"].get(n, rules["awareness_initial"]))
        new = round(min(a_max, a + (a_max - a) * (1.0 - math.exp(-per / scale))), 4)
        gains[n] = round(new - a, 4)
        store["awareness"][n] = new
    return gains


def solicitation_share(spend: float, rules: dict) -> float:
    return round(float(rules["solicitation_share_max"]) * (1.0 - math.exp(-float(spend) / float(rules["solicitation_spend_scale"]))), 6)


def solicitation_reputation_cost(spend: float, rules: dict) -> float:
    return round(min(float(rules["solicitation_reputation_cost_max"]),
                     float(rules["solicitation_reputation_cost_per_1000"]) * float(spend) / 1000.0), 4)


def hours_factor(store: dict, rules: dict) -> float:
    return float(store.get("opening_hours", rules["opening_hours_default"])) / float(rules["opening_hours_default"])


# --- v0.7.2 opening-hours model "dayparts" --------------------------------------------------------------------------
def dayparts_enabled(rules: dict) -> bool:
    return rules.get("hours_model", "legacy") == "dayparts"


def hourly_profile(rules: dict) -> list[float]:
    """The 24 hourly demand weights normalised to sum 1: the share of a day's custom that falls in each hour."""
    raw = [max(0.0, float(x)) for x in (rules.get("hourly_demand_profile") or DEFAULT_RULES["hourly_demand_profile"])]
    if len(raw) != 24 or sum(raw) <= 0:
        raise ValueError("hourly_demand_profile must hold 24 non-negative weights")
    total = sum(raw)
    return [x / total for x in raw]


def store_open_from(store: dict, rules: dict) -> int:
    return int(store.get("open_from", rules.get("open_from_default", 10))) % 24


def open_hours_list(store: dict, rules: dict) -> list[int]:
    """Hours of the day (0..23) the store is open: open_from, open_from + 1, ... wrapping past midnight."""
    n = int(store.get("opening_hours", rules["opening_hours_default"]))
    start = store_open_from(store, rules)
    return [(start + i) % 24 for i in range(max(0, min(24, n)))]


def opening_window_text(store: dict, rules: dict) -> str:
    n = int(store.get("opening_hours", rules["opening_hours_default"]))
    start = store_open_from(store, rules)
    if n >= 24:
        return "00:00-24:00 (all day)"
    end = (start + n) % 24
    return f"{start:02d}:00-{end:02d}:00" + (" (past midnight)" if end <= start else "")


def _reference_weight(rules: dict) -> float:
    """Mean hourly weight over the default window: the custom per open hour the full headcount is sized for."""
    prof = hourly_profile(rules)
    start, n = int(rules.get("open_from_default", 10)) % 24, int(rules["opening_hours_default"])
    return sum(prof[(start + i) % 24] for i in range(n)) / n


def staffing_share(hour: int, employees: int, rules: dict) -> float:
    """Share of the headcount on duty in ``hour``: proportional to that hour's custom relative to the reference hour,
    never above 1 (the whole headcount) and never below min_staff_on_duty people (fractions are part-time shifts)."""
    prof = hourly_profile(rules)
    ref = _reference_weight(rules)
    floor = min(1.0, float(rules.get("min_staff_on_duty", 2)) / max(1, int(employees)))
    return clamp(prof[int(hour) % 24] / ref if ref > 0 else 1.0, floor, 1.0)


def _reference_staffed_hours(rules: dict) -> float:
    """Staffed hours a day per employee over the default window without the minimum-crew floor: the divisor that makes
    the default window cost exactly the monthly wage and serve exactly the legacy capacity."""
    prof = hourly_profile(rules)
    ref = _reference_weight(rules)
    start, n = int(rules.get("open_from_default", 10)) % 24, int(rules["opening_hours_default"])
    return sum(min(1.0, prof[(start + i) % 24] / ref) for i in range(n)) if ref > 0 else float(n)


def staffed_hours_per_day(store: dict, rules: dict) -> float:
    """Labour hours a day: the staff on duty summed over the open hours."""
    emp = int(store["employees"])
    return sum(staffing_share(h, emp, rules) * emp for h in open_hours_list(store, rules))


def store_wages(store: dict, rules: dict) -> float:
    """Monthly wage bill. Legacy: wage x employees x hours/default. Dayparts: pay per staffed hour, the hourly rate being
    the monthly wage spread over the default window's staffed hours."""
    if not dayparts_enabled(rules):
        return round(store_wage_per_employee(store, rules) * store["employees"] * hours_factor(store, rules), 2)
    per_staffed_hour = store_wage_per_employee(store, rules) / _reference_staffed_hours(rules)
    return round(per_staffed_hour * staffed_hours_per_day(store, rules), 2)


def store_utility_rate(store: dict, rules: dict) -> float:
    return float((store.get("economics") or {}).get("utility_cost_per_open_hour", rules.get("utility_cost_per_open_hour", 0.0)))


def store_utilities(store: dict, rules: dict) -> float:
    """Monthly utilities (dayparts only): cost per open hour x open hours a day x operating days."""
    if not dayparts_enabled(rules):
        return 0.0
    return round(store_utility_rate(store, rules) * len(open_hours_list(store, rules)) * float(rules["operating_days_per_month"]), 2)


def hourly_capacity(store: dict, rules: dict) -> dict[int, float]:
    """Dayparts: meals a month the store can serve in each open hour (staff on duty x meals per staffed hour)."""
    emp = int(store["employees"])
    per_staffed_hour = store_capacity_per_employee(store, rules) / _reference_staffed_hours(rules)
    return {h: staffing_share(h, emp, rules) * emp * per_staffed_hour for h in open_hours_list(store, rules)}


def dayparts_units(rules: dict) -> dict:
    """The 'opening_hours' entry of the town report's units block under the dayparts rule."""
    prof = hourly_profile(rules)
    bands = (("night 0-5", range(0, 6)), ("breakfast 6-9", range(6, 10)), ("late morning 10-11", range(10, 12)),
             ("lunch 12-14", range(12, 15)), ("afternoon 15-17", range(15, 18)), ("dinner 18-21", range(18, 22)),
             ("late evening 22-23", range(22, 24)))
    start, n = int(rules.get("open_from_default", 10)) % 24, int(rules["opening_hours_default"])
    return {"model": "hourly",
            "default_window": f"{start:02d}:00-{(start + n) % 24:02d}:00 ({n} hours)",
            "range": [int(rules.get("dayparts_hours_min", 4)), int(rules.get("dayparts_hours_max", 24))],
            "unit": "hours per day; 24 = open all day",
            "how_to_state": "open_from and open_to on the 24-hour clock (for example open_from 7, open_to 23; open_to 24 = "
                            "midnight; open_from 0 with open_to 24 = all day), or hours_delta to extend or shorten the day at "
                            "closing time",
            "max_change_per_month": {"hours_delta": rules.get("hours_delta_max", 4), "open_from_and_open_to": "any window"},
            "customers_by_time_of_day_percent": {label: round(100 * sum(prof[h] for h in hrs), 1) for label, hrs in bands},
            "customers_by_hour_percent": [round(100 * x, 2) for x in prof],
            "staffing": f"staff on duty follow the expected custom hour by hour, never fewer than {int(rules.get('min_staff_on_duty', 2))} "
                        "people and never more than the headcount; wages are paid per staffed hour (the default window with the "
                        "whole headcount costs the monthly wage per employee above)",
            "utilities_per_open_hour_per_day": float(rules.get("utility_cost_per_open_hour", 0.0)),
            "effect": "at each hour the residents choose among the restaurants open then (and eating elsewhere); a closed "
                      "restaurant gets none of that hour's custom; the service capacity of an hour is the staff on duty then",
            "budget_note": f"the residents' fast-food budget covers the whole day; the default window holds about "
                           f"{100 / dayparts_budget_scale(rules):.0f}% of it, the rest is spent at breakfast, late evening and night"}


# --- v0.9: capability cards. A real-place store may carry a public `capabilities` card (the dayparts its menu serves,
#     the longest day its format allows, delivery, seats, notes). With rules.capability_cards_enabled the hourly demand
#     split gives a store only `dayparts_capability_offshare` of its appeal in the hours of dayparts it does not serve,
#     its window is capped at its max_daily_hours, and the report carries a per-store catalogue (see store_catalogue). ---
DAYPART_BANDS = (("night", range(0, 6)), ("breakfast", range(6, 10)), ("late_morning", range(10, 12)), ("lunch", range(12, 15)),
                 ("afternoon", range(15, 18)), ("dinner", range(18, 22)), ("late_evening", range(22, 24)))
DAYPART_NAMES = tuple(n for n, _ in DAYPART_BANDS)
DAYPART_HOURS_TEXT = {n: f"{min(r):02d}-{max(r):02d}" for n, r in DAYPART_BANDS}
CAPABILITY_FIELDS = ("dayparts_served", "max_daily_hours", "delivery", "seats", "notes")


def daypart_of_hour(h: int) -> str:
    for name, hours in DAYPART_BANDS:
        if int(h) % 24 in hours:
            return name
    raise ValueError(f"hour {h!r} is not on the 24-hour clock")


def validate_capabilities(caps: Any, who: str) -> dict:
    """A profile's capability card: dayparts_served (list from DAYPART_NAMES), max_daily_hours (1..24), delivery (bool),
    seats (int), notes (text). Returns the normalised card."""
    if not isinstance(caps, dict):
        raise ValueError(f"restaurant profile {who}: capabilities must be an object")
    unknown = sorted(set(caps) - set(CAPABILITY_FIELDS))
    if unknown:
        raise ValueError(f"restaurant profile {who}: unknown capability fields {unknown}")
    out = dict(caps)
    if "dayparts_served" in caps:
        dp = caps["dayparts_served"]
        if not isinstance(dp, list) or not dp or any(d not in DAYPART_NAMES for d in dp):
            raise ValueError(f"restaurant profile {who}: dayparts_served must be a non-empty list from {DAYPART_NAMES}")
        out["dayparts_served"] = [d for d in DAYPART_NAMES if d in dp]
    if "max_daily_hours" in caps and (not isinstance(caps["max_daily_hours"], int) or not 1 <= caps["max_daily_hours"] <= 24):
        raise ValueError(f"restaurant profile {who}: max_daily_hours must be an integer 1..24")
    if "delivery" in caps and not isinstance(caps["delivery"], bool):
        raise ValueError(f"restaurant profile {who}: delivery must be true or false")
    if "seats" in caps and (not isinstance(caps["seats"], int) or caps["seats"] < 0):
        raise ValueError(f"restaurant profile {who}: seats must be a non-negative integer")
    if "notes" in caps and not isinstance(caps["notes"], str):
        raise ValueError(f"restaurant profile {who}: notes must be text")
    return out


def capability_cards_enabled(rules: dict) -> bool:
    return bool(rules.get("capability_cards_enabled"))


def capability_hour_factors(store: dict, rules: dict) -> list[float]:
    """Share of its appeal a store keeps in each hour of the day: 1.0 in the dayparts its menu serves and
    `dayparts_capability_offshare` elsewhere; all 1.0 without capability cards or without a dayparts_served list."""
    served = (store.get("capabilities") or {}).get("dayparts_served")
    if not capability_cards_enabled(rules) or not served:
        return [1.0] * 24
    off = float(rules.get("dayparts_capability_offshare", DEFAULT_RULES["dayparts_capability_offshare"]))
    return [1.0 if daypart_of_hour(h) in served else off for h in range(24)]


def store_max_daily_hours(store: dict, rules: dict) -> int:
    """The longest day a store may open: the area's dayparts_hours_max, capped by the store's own max_daily_hours when
    capability cards bind."""
    hmax = int(rules.get("dayparts_hours_max", 24))
    cap = (store.get("capabilities") or {}).get("max_daily_hours")
    if capability_cards_enabled(rules) and isinstance(cap, int):
        return min(hmax, cap)
    return hmax


def daypart_pnl(store: dict, rules: dict, hourly_units: list[float] | None = None, row: dict | None = None) -> dict | None:
    """Books by daypart from the hourly meals served (v0.9): meals, revenue, wages of the staff on duty in those hours,
    utilities of those hours, food/packaging/other operating cost and contribution of each band, with the staffing rule,
    the store's cost rates and the month's cost indices as the ledger applied them. ``row`` is the ledger row of that
    month (price, employees, window, indices); defaults to the store's last ledger row and last_hourly_units. None
    without the dayparts rule or without hourly figures."""
    if not dayparts_enabled(rules):
        return None
    row = row if row is not None else store.get("last_ledger")
    units = hourly_units if hourly_units is not None else store.get("last_hourly_units")
    if not row or not units or len(units) != 24:
        return None
    st = {"employees": int(row["employees"]), "opening_hours": int(row["opening_hours"]), "economics": store.get("economics"),
          "open_from": int(row.get("open_from", store_open_from(store, rules)))}
    price = float(row["price"])
    rates = store_cost_rates(store, rules)
    food_idx = float(row.get("food_cost_index", 1.0) or 1.0)
    wage_idx = float(row.get("wage_index", 1.0) or 1.0)
    days = float(rules["operating_days_per_month"])
    emp = int(row["employees"])
    per_staffed_hour = store_wage_per_employee(st, rules) / _reference_staffed_hours(rules)   # a month of one staffed hour a day
    util_rate = store_utility_rate(store, rules)
    open_h = set(open_hours_list(st, rules))
    bands: dict[str, dict] = {}
    for name, hours in DAYPART_BANDS:
        label = f"{name} {DAYPART_HOURS_TEXT[name]}"
        hs = [h for h in hours if h in open_h]
        if not hs:
            bands[label] = {"hours_open": 0, "closed": True}
            continue
        meals = sum(float(units[h]) for h in hs)
        rev = meals * price
        wages = sum(staffing_share(h, emp, rules) * emp for h in hs) * per_staffed_hour * wage_idx
        utilities = util_rate * len(hs) * days
        variable = rev * ((rates["food_cost_rate"] + rates["packaging_cost_rate"]) * food_idx + rates["other_operating_cost_rate"])
        bands[label] = {"hours_open": len(hs), "meals": round(meals, 1), "revenue": round(rev, 2), "wages": round(wages, 2),
                        "utilities": round(utilities, 2), "food_packaging_other": round(variable, 2),
                        "contribution": round(rev - variable - wages - utilities, 2)}
    total = {k: round(sum(float(b.get(k, 0.0)) for b in bands.values() if not b.get("closed")), 2)
             for k in ("meals", "revenue", "wages", "utilities", "food_packaging_other", "contribution")}
    return {"month": row.get("month"), "bands": bands, "total": total,
            "note": ("contribution = revenue - food, packaging and other operating cost - wages of the staff on duty in those "
                     "hours - utilities of those hours; occupancy cost and one-off spending are not allocated to hours; a "
                     "closed band shows no custom because the restaurant was shut then, not because there was none")}


# --- v0.7: per-store economics. A store without an "economics" record (every store of a world saved before v0.7 and
#     every store of a world built without a profile file) uses the town-wide rules, so the figures are unchanged. ---
def store_cost_rates(store: dict, rules: dict) -> dict:
    """Food, packaging and other operating cost rates (shares of revenue) of one store; their sum replaces the
    single variable_cost_rate. Legacy stores: food = variable_cost_rate, packaging = other = 0."""
    econ = store.get("economics") or {}
    food = float(econ.get("food_cost_rate", rules["variable_cost_rate"]))
    pack = float(econ.get("packaging_cost_rate", 0.0))
    other = float(econ.get("other_operating_cost_rate", 0.0))
    return {"food_cost_rate": food, "packaging_cost_rate": pack, "other_operating_cost_rate": other,
            "variable_cost_rate": round(food + pack + other, 6)}


def store_wage_per_employee(store: dict, rules: dict) -> float:
    """Monthly wage of one employee at the default opening hours."""
    return float((store.get("economics") or {}).get("wage_per_employee", rules["wage_per_employee"]))


def store_occupancy_cost(store: dict, rules: dict) -> float:
    """Monthly occupancy cost (rent and the like) of one store: its own site cost (or the town rent) times the district's
    rent factor (v0.7.1 ``district_rent_multiplier``: central districts cost more; 1.0 where the rule names no factor)."""
    base = float((store.get("economics") or {}).get("occupancy_cost_per_month", rules["rent"]))
    factor = float((rules.get("district_rent_multiplier") or {}).get(store.get("district"), 1.0))
    return round(base * factor, 2)


def store_capacity_per_employee(store: dict, rules: dict) -> float:
    """Meals one employee can serve a month at the default hours (service productivity differs by store)."""
    econ = store.get("economics") or {}
    if econ.get("meals_per_employee_per_day") is not None:
        return round(float(econ["meals_per_employee_per_day"]) * float(rules["operating_days_per_month"]), 2)
    return float(rules["capacity_per_employee"])


def store_capacity(store: dict, rules: dict) -> float:
    """Service capacity in meals a month: employees x meals per employee x hours / default hours (legacy), or the sum
    of the hourly capacities of the open hours (v0.7.2 dayparts)."""
    if dayparts_enabled(rules):
        return sum(hourly_capacity(store, rules).values())
    return store["employees"] * store_capacity_per_employee(store, rules) * hours_factor(store, rules)


def quality_gain(spend: float, rules: dict) -> float:
    """Quality gain of a quality investment under the v0.7 'diminishing' rule: the gain rises with the spend but
    each extra unit buys less, up to quality_delta_max. The 'step' rule (legacy) gives quality_step for any spend
    at or above the floor."""
    if rules.get("quality_investment_mode", "step") != "diminishing":
        return float(rules["quality_step"])
    return round(float(rules["quality_delta_max"]) * (1.0 - math.exp(-float(spend) / float(rules["quality_spend_scale"]))), 4)


def load_scenario(spec: Any) -> dict:
    """``spec`` is a built-in name, a path to a JSON file, or an already-loaded dict."""
    if isinstance(spec, dict):
        cfg = copy.deepcopy(spec)
    else:
        p = Path(str(spec))
        if not p.exists():
            p = SCENARIO_DIR / f"{spec}.json"
        if not p.exists():
            raise FileNotFoundError(f"Scenario {spec!r} not found (built-ins: {', '.join(BUILTIN_SCENARIOS)})")
        cfg = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(cfg, dict) or not cfg.get("name"):
        raise ValueError("Scenario must be a JSON object with a 'name'")
    cfg.setdefault("description", "")
    cfg.setdefault("events", [])
    cfg.setdefault("overrides", {})
    # v0.8: monthly briefings (real macro and local conditions) read by the environment model; one per month at most
    cfg.setdefault("briefings", [])
    if not isinstance(cfg["briefings"], list):
        raise ValueError("Scenario briefings must be a list of {month, text, ...}")
    seen_months: set[int] = set()
    for b in cfg["briefings"]:
        if not isinstance(b, dict) or not isinstance(b.get("month"), int) or b["month"] < 1:
            raise ValueError(f"Scenario briefing needs an integer month >= 1: {b}")
        if not isinstance(b.get("text"), str) or not b["text"].strip():
            raise ValueError(f"Scenario briefing for month {b['month']} needs a non-empty 'text'")
        if b.get("data") is not None and not isinstance(b["data"], dict):
            raise ValueError(f"Scenario briefing for month {b['month']}: 'data' must be an object")
        if b["month"] in seen_months:
            raise ValueError(f"Scenario has two briefings for month {b['month']}")
        seen_months.add(b["month"])
    # v0.7: a scenario may script the moves of named stores ("scripted_actions": [{month, agent_id, action,
    # parameters}]); they replace the model's proposal for those store-months (competition stimuli, frozen rivals)
    if cfg.get("scripted_actions") is not None:
        load_actions(cfg["scripted_actions"])          # validates; simulate() merges them into the manual plans
    for ev in cfg["events"]:
        if not isinstance(ev, dict) or not isinstance(ev.get("month"), int) or ev["month"] < 1:
            raise ValueError(f"Scenario event needs an integer month >= 1: {ev}")
        if ev.get("type") not in ("population_change", "economic_index_change", "district_demand_change"):
            raise ValueError(f"Unsupported scenario event type: {ev.get('type')}")
        if ev["type"] == "district_demand_change":
            if ev.get("district") not in DISTRICT_NAMES:
                raise ValueError(f"Unknown district in scenario event: {ev.get('district')}")
            if to_float(ev.get("multiplier")) is None or float(ev["multiplier"]) <= 0:
                raise ValueError("district_demand_change needs a positive numeric multiplier")
        if ev["type"] == "population_change":
            if ev.get("district") not in DISTRICT_NAMES:
                raise ValueError(f"Unknown district in scenario event: {ev.get('district')}")
            if to_float(ev.get("relative_change")) is None and to_float(ev.get("absolute_change")) is None:
                raise ValueError("population_change needs relative_change or absolute_change")
            if ev.get("age_band") is not None and ev["age_band"] not in DEFAULT_RULES["age_bands"]:
                raise ValueError(f"Unknown age_band in scenario event: {ev.get('age_band')}")
        if ev["type"] == "economic_index_change" and to_float(ev.get("multiplier")) is None:
            raise ValueError("economic_index_change needs a numeric multiplier")
    return cfg


def briefing_for(scenario: dict | None, month: int) -> dict | None:
    """v0.8: the scenario's briefing for ``month`` (None when there is none)."""
    for b in (scenario or {}).get("briefings") or []:
        if isinstance(b, dict) and b.get("month") == month:
            return copy.deepcopy(b)
    return None


def resolve_cost_index(world: dict, adjudication: dict, rules: dict) -> dict:
    """v0.8: this month's input-cost indices (food and packaging, wages) relative to the start of the run. Disabled:
    1.0 / 1.0. Enabled: the environment's validated cost_index for the month, else last month's level carried forward
    (an index is a level, not a change, so a month without a new value keeps the old one)."""
    if not rules.get("env_cost_index_enabled"):
        return {"food": 1.0, "wages": 1.0, "source": "disabled"}
    last = world.get("cost_index") or {"food": 1.0, "wages": 1.0}
    ci = adjudication.get("cost_index") if isinstance(adjudication, dict) else None
    if isinstance(ci, dict) and to_float(ci.get("food")) is not None and to_float(ci.get("wages")) is not None:
        fr = rules.get("food_cost_index_range") or DEFAULT_RULES["food_cost_index_range"]
        wr = rules.get("wage_index_range") or DEFAULT_RULES["wage_index_range"]
        return {"food": round(clamp(float(ci["food"]), float(fr[0]), float(fr[1])), 4),
                "wages": round(clamp(float(ci["wages"]), float(wr[0]), float(wr[1])), 4),
                "note": str(ci.get("note", ""))[:300], "source": "environment_model"}
    return {"food": round(float(last.get("food", 1.0)), 4), "wages": round(float(last.get("wages", 1.0)), 4),
            "note": "no new value this month; last month's level carried forward", "source": "carried_forward"}


# --- v0.7: restaurant profiles (heterogeneous stores with brand stories) and owner profiles (personas) ---
RESTAURANT_ECON_FIELDS = ("initial_cash", "initial_price", "initial_employees", "initial_opening_hours", "food_cost_rate",
                          "packaging_cost_rate", "other_operating_cost_rate", "occupancy_cost_per_month",
                          "meals_per_employee_per_day", "wage_per_employee", "quality", "reputation",
                          "baseline_awareness_by_district", "utility_cost_per_open_hour", "initial_open_from",
                          "reference_price", "brand_appeal")                # v0.8: per-store price reference and brand pull
STORE_ECON_KEYS = ("food_cost_rate", "packaging_cost_rate", "other_operating_cost_rate", "occupancy_cost_per_month",
                   "meals_per_employee_per_day", "wage_per_employee", "utility_cost_per_open_hour",
                   "reference_price", "brand_appeal")
BRAND_PUBLIC_FIELDS = ("name", "archetype", "positioning", "public_description")
PERSONA_FIELDS = ("persona_id", "name", "risk_tolerance", "planning_horizon", "decision_style", "competition_orientation",
                  "personality_description")


def _load_spec(spec: Any, directory: Path, what: str) -> dict:
    if isinstance(spec, dict):
        return copy.deepcopy(spec)
    p = Path(str(spec))
    if not p.exists():
        p = directory / f"{spec}.json"
    if not p.exists():
        raise FileNotFoundError(f"{what} file not found: {spec}")
    return json.loads(p.read_text(encoding="utf-8"))


def validate_geography(geo: Any) -> dict:
    """v0.8: the real-place block of a profile set, {"name", "description", "districts": {slot: {"label", "population",
    "age_band_shares"?, "note"?}}, "distances"?: {slot: {slot: ring-step equivalents}}}. The five internal slots keep
    their names; every slot needs a distinct real label and a positive population. Returns the cleaned block."""
    if not isinstance(geo, dict) or not str(geo.get("name") or "").strip():
        raise ValueError("world.geography must be an object with a 'name'")
    ds = geo.get("districts")
    if not isinstance(ds, dict) or set(ds) != set(DISTRICT_NAMES):
        raise ValueError(f"world.geography.districts must name exactly the slots {DISTRICT_NAMES}")
    seen: set[str] = set()
    for slot, d in ds.items():
        if not isinstance(d, dict) or not str(d.get("label") or "").strip():
            raise ValueError(f"world.geography.districts.{slot}: needs a 'label'")
        lab = str(d["label"]).strip()
        if lab.lower() in seen or lab.lower() in {x.lower() for x in DISTRICT_NAMES if x != slot}:
            raise ValueError(f"world.geography.districts.{slot}: label {lab!r} is not distinct")
        seen.add(lab.lower())
        d["label"] = lab
        if not isinstance(d.get("population"), int) or d["population"] <= 0:
            raise ValueError(f"world.geography.districts.{slot}: population must be a positive integer")
        sh = d.get("age_band_shares")
        if sh is not None and (not isinstance(sh, dict) or set(sh) != set(DEFAULT_RULES["age_bands"])
                               or any(to_float(v) is None or float(v) < 0 for v in sh.values())
                               or abs(sum(float(v) for v in sh.values()) - 1.0) > 1e-6):
            raise ValueError(f"world.geography.districts.{slot}: age_band_shares must cover the four age bands and sum to 1")
    dist = geo.get("distances")
    if dist is not None:
        if not isinstance(dist, dict):
            raise ValueError("world.geography.distances must be an object {slot: {slot: steps}}")
        for a, row in dist.items():
            if a not in DISTRICT_NAMES or not isinstance(row, dict):
                raise ValueError(f"world.geography.distances.{a}: unknown slot or not an object")
            for b, v in row.items():
                if b not in DISTRICT_NAMES or to_float(v) is None or float(v) < 0:
                    raise ValueError(f"world.geography.distances.{a}.{b}: needs a non-negative number")
    geo.setdefault("description", "")
    return geo


def load_restaurant_profiles(spec: Any) -> dict:
    """A restaurant profile set: {"profile_set": name, "world": {"rules": {...}, "geography"?: {...}}, "restaurants":
    [{"profile_id", "restaurant_id" (default home slot), "home_district"? (v0.8, a geography label), "facts"? (v0.8,
    public facts), "brand": {...}, "economics": {...}}, ...]}. Brand text and economics are separate blocks: the story
    never changes a number. Validated; returns the parsed dict."""
    cfg = _load_spec(spec, PROFILE_DIR, "Restaurant profile")
    rests = cfg.get("restaurants")
    if not isinstance(rests, list) or not rests:
        raise ValueError("restaurant profiles: 'restaurants' must be a non-empty list")
    cfg.setdefault("world", {}).setdefault("rules", {})
    if not isinstance(cfg["world"]["rules"], dict):
        raise ValueError("restaurant profiles: world.rules must be an object")
    geo = validate_geography(cfg["world"]["geography"]) if cfg["world"].get("geography") is not None else None
    if geo is not None:
        cfg["world"]["geography"] = geo
    homes = [r.get("home_district") for r in rests if isinstance(r, dict)]
    if any(homes) and not all(homes):
        raise ValueError("restaurant profiles: either every restaurant names its home_district or none does")
    for i, r in enumerate(rests):
        if not isinstance(r, dict) or not isinstance(r.get("economics"), dict) or not isinstance(r.get("brand"), dict):
            raise ValueError(f"restaurant profile #{i}: needs 'brand' and 'economics' objects")
        r.setdefault("profile_id", r.get("restaurant_id") or f"profile_{i + 1}")
        econ = r["economics"]
        unknown = sorted(set(econ) - set(RESTAURANT_ECON_FIELDS))
        if unknown:
            raise ValueError(f"restaurant profile {r['profile_id']}: unknown economics fields {unknown}")
        rates = sum(float(econ.get(k, 0.0)) for k in ("food_cost_rate", "packaging_cost_rate", "other_operating_cost_rate"))
        if any(not 0.0 <= float(econ.get(k, 0.0)) < 1.0 for k in ("food_cost_rate", "packaging_cost_rate", "other_operating_cost_rate")) or rates >= 0.9:
            raise ValueError(f"restaurant profile {r['profile_id']}: cost rates must be within 0..1 and sum below 0.9")
        for k in ("initial_cash", "initial_price", "occupancy_cost_per_month", "meals_per_employee_per_day", "wage_per_employee",
                  "quality", "reputation", "utility_cost_per_open_hour"):
            if k in econ and to_float(econ[k]) is None:
                raise ValueError(f"restaurant profile {r['profile_id']}: {k} must be a number")
        for k in ("initial_employees", "initial_opening_hours", "initial_open_from"):
            if k in econ and not isinstance(econ[k], int):
                raise ValueError(f"restaurant profile {r['profile_id']}: {k} must be an integer")
        aw = econ.get("baseline_awareness_by_district", {})
        if isinstance(aw, dict) and geo is not None:                       # v0.8: the real labels may be used as keys
            aw = {(district_slot(k, geo) or k): v for k, v in aw.items()}
            econ["baseline_awareness_by_district"] = aw
        if not isinstance(aw, dict) or any(n not in DISTRICT_NAMES for n in aw) or any(not 0.0 <= float(v) <= 1.0 for v in aw.values()):
            raise ValueError(f"restaurant profile {r['profile_id']}: baseline_awareness_by_district must map districts to 0..1")
        for k in ("reference_price", "brand_appeal"):                      # v0.8
            if k in econ and (to_float(econ[k]) is None or float(econ[k]) <= 0):
                raise ValueError(f"restaurant profile {r['profile_id']}: {k} must be a positive number")
        if r.get("home_district") is not None:                             # v0.8: a real-place store names its sub-area
            if geo is None:
                raise ValueError(f"restaurant profile {r['profile_id']}: home_district needs world.geography")
            slot = district_slot(r["home_district"], geo)
            if slot is None:
                raise ValueError(f"restaurant profile {r['profile_id']}: unknown home_district {r['home_district']!r}")
            r["home_district"] = slot
        if r.get("facts") is not None and not isinstance(r["facts"], dict):
            raise ValueError(f"restaurant profile {r['profile_id']}: facts must be an object")
        if r.get("capabilities") is not None:                              # v0.9: the format's public capability card
            r["capabilities"] = validate_capabilities(r["capabilities"], r["profile_id"])
    return cfg


def load_owner_profiles(spec: Any) -> list[dict]:
    """Owner personas: {"personas": [{persona_id, name, risk_tolerance, planning_horizon, decision_style,
    competition_orientation, personality_description}, ...]}. The description is the only text an owner model sees."""
    cfg = _load_spec(spec, PROFILE_DIR, "Owner profile")
    personas = cfg.get("personas")
    if not isinstance(personas, list) or not personas:
        raise ValueError("owner profiles: 'personas' must be a non-empty list")
    ids = set()
    for p in personas:
        missing = [k for k in PERSONA_FIELDS if not p.get(k)]
        if not isinstance(p, dict) or missing:
            raise ValueError(f"owner persona {p.get('persona_id') if isinstance(p, dict) else p!r}: missing {missing}")
        if p["persona_id"] in ids:
            raise ValueError(f"owner personas: duplicate persona_id {p['persona_id']!r}")
        ids.add(p["persona_id"])
    return [dict(p) for p in personas]


def assign_personas(personas: list[dict], store_ids: list[str], mode: str = "assigned", rotation: int = 0,
                    fixed: dict | None = None) -> dict:
    """Deterministic persona assignment: store i gets persona (i + rotation) mod n, so over n rotations every persona
    runs every store once; `fixed` {store_id: persona_id} overrides. 'neutral' assigns nobody."""
    if mode not in PERSONALITY_MODES:
        raise ValueError(f"personality mode must be one of {PERSONALITY_MODES}")
    if mode == "neutral" or not personas:
        return {}
    by_id = {p["persona_id"]: p for p in personas}
    out = {}
    for i, sid in enumerate(store_ids):
        pid = (fixed or {}).get(sid) or personas[(i + int(rotation)) % len(personas)]["persona_id"]
        if pid not in by_id:
            raise ValueError(f"persona {pid!r} for {sid} is not in the owner profiles")
        out[sid] = pid
    return out


def new_world(scenario: Any = "baseline", bankruptcy_limit: float | None = None, seed: int = 42, profiles: Any = None,
              profile_rotation: int = 0, rule_overrides: dict | None = None) -> dict:
    """``profiles`` (v0.7): a restaurant profile set; store i (MCD-(i+1), always in district i) receives profile
    (i + profile_rotation) mod n, so the brands can rotate through the districts while the store ids stay with the
    districts. ``rule_overrides`` (CLI) are applied last: defaults < scenario < profile world rules < overrides."""
    cfg = load_scenario(scenario)
    rules = copy.deepcopy(DEFAULT_RULES)
    rule_overrides_scn = cfg["overrides"].get("rules", {}) or {}
    rules.update(rule_overrides_scn)
    overridden = set(rule_overrides_scn)
    profile_set = load_restaurant_profiles(profiles) if profiles is not None else None
    if profile_set is not None:
        rules.update(profile_set["world"]["rules"])
        overridden |= set(profile_set["world"]["rules"])
        rules["store_profiles_enabled"] = True
    if rule_overrides:
        rules.update(rule_overrides)
        overridden |= set(rule_overrides)
    derive_monthly_rules(rules, overridden)
    if bankruptcy_limit is None:
        bankruptcy_limit = cfg["overrides"].get("bankruptcy_limit")
    if bankruptcy_limit is None and rules.get("entry_exit_enabled"):
        bankruptcy_limit = rules["bankruptcy_limit_default"]
    geo = profile_set["world"].get("geography") if profile_set is not None else None      # v0.8: real-place world
    if geo is not None:
        rules["geography"] = copy.deepcopy(geo)
    districts = {}
    for name in DISTRICT_NAMES:
        gd = ((geo or {}).get("districts") or {}).get(name) or {}
        pop = int(gd.get("population", INITIAL_POPULATIONS[name]))
        districts[name] = {"name": name, "population": pop, "initial_population": pop,
                           "max_population": int(pop * rules["population_cap_multiplier"]),
                           "economic_index": 1.0, "age": split_age_bands(pop, rules, gd.get("age_band_shares")), "carry": {},
                           "months_without_open_store": 0}
    outside_share = float(rules.get("outside_option_share_initial", 0.0)) if rules.get("market_channels_enabled", True) else 0.0
    if not 0.0 <= outside_share < 1.0:
        raise ValueError("outside_option_share_initial must be within 0 <= share < 1")
    if rules.get("budget_per_customer_equivalent") is None:
        # calibrate: the restaurants' initial sales = budget_per_person x population; the residents' whole budget is
        # larger by the outside option's share (home cooking / other food shops)
        total_pop = sum(d["population"] for d in districts.values())
        total_ce = sum(customer_figures(d, rules)["customer_equivalents"] for d in districts.values())
        rules["budget_per_customer_equivalent"] = (round(rules["budget_per_person"] * total_pop / total_ce / (1.0 - outside_share), 6)
                                                   if total_ce else 0.0)
    stores = []
    homes_named = profile_set is not None and all(r.get("home_district") for r in profile_set["restaurants"])
    if homes_named and int(profile_rotation):
        raise ValueError("profile_rotation must be 0 when the profiles name their home districts (real-place world)")
    for i, name in enumerate(DISTRICT_NAMES):
        prof = None
        if profile_set is not None:
            rests = profile_set["restaurants"]
            prof = rests[(i + int(profile_rotation)) % len(rests)]
        home = prof["home_district"] if (prof is not None and homes_named) else name   # v0.8: real sub-area, else slot i
        stores.append(new_store(AGENT_IDS[i], home, rules, opened_month=0, cash=rules["initial_cash"], profile=prof))
    for sid, fields in (cfg["overrides"].get("stores") or {}).items():      # experiment overrides of initial stores
        st = next((x for x in stores if x["id"] == sid), None)
        if st is None or not isinstance(fields, dict):
            raise ValueError(f"overrides.stores: unknown store {sid!r} or fields not an object")
        for k, v in fields.items():
            if k not in ("cash", "price", "employees", "quality", "reputation", "opening_hours"):
                raise ValueError(f"overrides.stores.{sid}: field {k!r} cannot be overridden")
            st[k] = v
    # the outside option's weight per district: fixed, calibrated so that it takes `outside_share` of the
    # district budget against the initial restaurants; it then gains or loses only through the restaurants' appeal
    ratio = outside_share / (1.0 - outside_share)
    for name, d in districts.items():
        d["outside_option_weight"] = round(ratio * sum(appeal(name, st, 0.0, rules) for st in stores), 6)
    return {"version": VERSION, "month": 0, "seed": seed,
            "scenario": {"name": cfg["name"], "description": cfg["description"], "events": cfg["events"],
                         **({"scripted_actions": cfg["scripted_actions"]} if cfg.get("scripted_actions") else {})},
            **({"profile_set": {"name": profile_set.get("profile_set", "unnamed"), "rotation": int(profile_rotation),
                                "assignment": {s["id"]: s.get("profile_id") for s in stores}}} if profile_set is not None else {}),
            "rules": rules, "bankruptcy_limit": bankruptcy_limit, "economic_index": 1.0,
            "districts": districts, "stores": stores, "contracts": {}, "owner_exits": [],
            "announcements": [], "history": [],
            "ledger_totals": {"revenue": 0.0, "variable_cost": 0.0, "wages": 0.0, "rent": 0.0,
                              "investment": 0.0, "net_profit": 0.0},
            "population_accounting": {"initial_total": sum(d["population"] for d in districts.values()),
                                      "exogenous_delta_cumulative": 0, "environment_delta_cumulative": 0,
                                      "baseline_demographics_delta_cumulative": 0,
                                      "current_total": sum(d["population"] for d in districts.values())}}


def new_store(sid: str, district: str, rules: dict, opened_month: int, cash: float, owner: str | None = None,
              profile: dict | None = None) -> dict:
    """A fresh restaurant record (initial stores and later entrants use the same template). With a v0.7 ``profile``
    the store takes that profile's economics (cash, price, staff, hours, cost rates, occupancy, productivity, quality,
    reputation, awareness) and, when the world shows brand stories, its brand name and story."""
    st = {"id": sid, "name": f"McDonald's {district}" if opened_month == 0 else f"McDonald's {district} ({sid})",
          "district": district, "owner": owner or sid, "opened_month": opened_month,
          "status": "open", "price": rules["initial_price"], "employees": rules["initial_employees"],
          "opening_hours": rules["opening_hours_default"],
          "cash": float(cash), "quality": 1.0, "reputation": 1.0,
          "awareness": {n: rules["awareness_initial"] for n in DISTRICT_NAMES},
          "marketing_this_month": 0.0, "in_overdraft": False,
          "last_revenue": 0.0, "last_units": 0.0, "last_profit": 0.0, "cumulative_profit": 0.0,
          "history": []}
    if rules.get("hours_model", "legacy") == "dayparts":          # v0.7.2: the window starts at the town default
        st["open_from"] = int(rules.get("open_from_default", 10)) % 24
    if profile is None:
        if rules.get("store_profiles_enabled"):                     # entrant in a profile world: plain name, town defaults
            st["name"] = f"Restaurant {district} ({sid})"
        return st
    econ, brand = profile.get("economics") or {}, profile.get("brand") or {}
    st["price"] = float(econ.get("initial_price", rules["initial_price"]))
    st["employees"] = int(econ.get("initial_employees", rules["initial_employees"]))
    st["opening_hours"] = int(econ.get("initial_opening_hours", rules["opening_hours_default"]))
    if "open_from" in st:
        st["open_from"] = int(econ.get("initial_open_from", st["open_from"])) % 24
    st["cash"] = float(econ.get("initial_cash", cash))
    st["quality"] = float(econ.get("quality", 1.0))
    st["reputation"] = float(econ.get("reputation", 1.0))
    aw = econ.get("baseline_awareness_by_district") or {}
    st["awareness"] = {n: float(aw.get(n, rules["awareness_initial"])) for n in DISTRICT_NAMES}
    st["awareness_baseline"] = dict(st["awareness"])               # advertising gains fade back to this, not to 0.5
    st["economics"] = {k: econ[k] for k in STORE_ECON_KEYS if k in econ}
    st["profile_id"] = profile.get("profile_id") or profile.get("restaurant_id") or sid
    if isinstance(profile.get("facts"), dict):                     # v0.8: public facts of a real store (address, opened, hours)
        st["facts"] = copy.deepcopy(profile["facts"])
    if isinstance(profile.get("capabilities"), dict):              # v0.9: the format's capability card (public)
        st["capabilities"] = copy.deepcopy(profile["capabilities"])
    if rules.get("brand_stories_shown"):
        st["name"] = str(brand.get("name") or st["name"])
        st["brand_public"] = {k: brand[k] for k in BRAND_PUBLIC_FIELDS if k in brand}
        st["brand"] = {k: copy.deepcopy(v) for k, v in brand.items() if not k.startswith("_") and k != "name_zh"}
    else:
        st["name"] = f"Restaurant {district}" if opened_month == 0 else f"Restaurant {district} ({sid})"
    return st


def public_store_view(store: dict) -> dict:
    """What every agent may see about every store. Cash and results are public because the
    monthly bulletin already discloses each store's ledger row. v0.7: the public brand profile when the world shows
    brand stories; never the store's cost rates, productivity or awareness."""
    keys = ("id", "name", "district", "owner", "opened_month", "status", "price", "employees", "opening_hours", "open_from", "cash",
            "quality", "reputation", "last_revenue", "last_units", "last_profit", "cumulative_profit")
    view = {k: store[k] for k in keys if k in store}
    if store.get("brand_public"):
        view["brand"] = dict(store["brand_public"])
    if store.get("facts"):                                  # v0.8 real-place worlds: address, opening year and the like
        view["facts"] = copy.deepcopy(store["facts"])
    if store.get("capabilities"):                           # v0.9: the format's capability card is public
        view["capabilities"] = copy.deepcopy(store["capabilities"])
    return view


def store_catalogue(stores: list[dict], rules: dict) -> dict:
    """v0.9: the catalogue the environment model and the owners read: what every restaurant may adjust and within which
    limits, what the area has no channel for, and one entry per restaurant with its format (capability card), its
    current settings and the window its format allows. Built from the public store views; district slots are localized
    at the model boundary like the rest of the report."""
    pmin, pmax = rules["price_min"], rules["price_max"]
    d, emin, emax = int(rules["employees_delta_max"]), int(rules["employees_min"]), int(rules["employees_max"])
    dayparts = dayparts_enabled(rules)
    hmin = int(rules.get("dayparts_hours_min", 4)) if dayparts else int(rules.get("opening_hours_min", 8))
    quality = (f"equipment, renovation or training as a one-off spend of at least {_money(rules['quality_spend_floor'])}; the "
               f"area's rule sets the lasting gain (diminishing returns, ceiling {rules.get('quality_max', 1.4)})"
               if rules.get("quality_investment_mode", "step") == "diminishing" else
               f"equipment, renovation or training as a one-off spend of at least {_money(rules['quality_spend_floor'])}; "
               f"quality gain up to {rules['quality_step']} a month")
    may = {"average_check": f"{pmin:g} to {pmax:g} dollars per customer",
           "staffing": f"at most {d} full-time-equivalent people hired or let go a month, {emin} to {emax} in total; hiring "
                       f"needs cash above {_money(rules['hire_cash_floor'])}",
           "opening_window": (f"a daily window on the 24-hour clock (open_from and open_to), at least {hmin} hours and at most "
                              "the hours the restaurant's format allows (see each entry); in the hours of a daypart its menu "
                              "does not serve a restaurant draws only a small share of the custom"
                              if dayparts else
                              f"daily opening hours {hmin} to {int(rules.get('opening_hours_max', 18))}, at most "
                              f"{int(rules.get('hours_delta_max', 4))} hours of change a month"),
           "quality_investment": quality,
           "promotion": "deals, coupons, loyalty offers or events: a one-off spend and a temporary change of appeal this month only",
           "advertising": "a publicity campaign in one neighbourhood or area-wide: the people there get to know the restaurant "
                          "better for a few months",
           "solicitation": "staff approach the people of one neighbourhood in person this month",
           "spending": f"all spending together at most {_money(rules['spend_max'])} a month and never above its cash"}
    if rules.get("contracts_enabled"):
        may["supply_contract"] = "a bid to supply one of the area's institutions at a discount"
    if rules.get("acquisitions_enabled"):
        may["acquisition"] = "an offer to buy another restaurant at a stated price"
    cannot = ["open a second branch or move", "borrow money or change its rent", "set another restaurant's prices or plans",
              "change its format (menu, seats, delivery) within a month"]
    if not rules.get("contracts_enabled"):
        cannot.append("supply an institution under contract")
    if not rules.get("acquisitions_enabled"):
        cannot.append("buy another restaurant")
    entries = []
    for s in stores:
        caps = dict(s.get("capabilities") or {})
        served = caps.get("dayparts_served")
        hmax = store_max_daily_hours(s, rules) if dayparts else int(rules.get("opening_hours_max", 18))
        window_rule = (f"{hmin} to {hmax} hours a day"
                       + (f"; its menu serves {', '.join(served)}" if served and capability_cards_enabled(rules) else "")
                       if dayparts else f"{hmin} to {hmax} hours a day")
        now = {"average_check": s.get("price"), "employees": s.get("employees"), "quality": s.get("quality"),
               "reputation": s.get("reputation"), "cash": s.get("cash")}
        if dayparts and "open_from" in s:
            now["opening_window"] = opening_window_text(s, rules)
        else:
            now["opening_hours_per_day"] = s.get("opening_hours")
        entries.append({"id": s["id"], "name": s.get("name"), "neighbourhood": s.get("district"), "status": s.get("status"),
                        "format": caps, "now": now, "opening_window": window_rule})
    return {"note": "what every restaurant may adjust, what the area has no channel for, and each restaurant's format and settings",
            "every_restaurant_may_adjust": may, "no_channel_for": cannot, "restaurants": entries}


def public_history(world: dict, months: int, report_months: int | None = None) -> list[dict]:
    """Public time series of past months (town figures + every store's results and executed action). The month
    report text is carried only for the last `report_months` rows (v0.6.6; default: the rule, 2)."""
    rows = []
    announcements = {a["month"]: a for a in world["announcements"]}
    if report_months is None:
        report_months = int(world["rules"].get("public_history_report_months", 2))
    window = world["history"][-months:] if months > 0 else []
    for idx, h in enumerate(window):
        with_report = idx >= len(window) - max(0, report_months)
        m = h["month"]
        stores = {}
        for s in world["stores"]:
            e = next((x for x in s["history"] if x["month"] == m), None)
            if e:
                stores[s["id"]] = {"price": e["price"], "employees": e["employees"], "revenue": e["revenue"],
                                   "units_sold": e["units_sold"], "net_profit": e["net_profit"], "cash": e["cash"],
                                   "quality": e["quality"], "reputation": e["reputation"],
                                   "action": e["action_text"], "status": e["status"]}
                if "opening_hours" in e:
                    stores[s["id"]]["opening_hours"] = e["opening_hours"]
                if "open_from" in e:
                    stores[s["id"]]["open_from"] = e["open_from"]
        rows.append({"month": m, "economic_index": h["economic_index"], "total_population": h["total_population"],
                     **({"customer_equivalents": h["customer_equivalents"]} if "customer_equivalents" in h else {}),
                     "market_revenue": h["total_revenue"],
                     **({"public_explanation": announcements.get(m, {}).get("public_explanation", "")} if with_report else {}),
                     "stores": stores})
    return rows


def make_snapshot(world: dict, month: int, exogenous_events: list[dict], entries: list[dict] | None = None,
                  briefing: dict | None = None) -> dict:
    rules = world["rules"]
    # The scenario identity and its FUTURE events are hidden from agents and environment (v0.3.1): only
    # events the engine has already applied appear, in "exogenous_events". Set rules.reveal_scenario_to_agents
    # (or --reveal-scenario) to study "announced" events instead.
    snap = {"month": month, "phase": "start_of_month",
            "economic_index": world["economic_index"],
            "districts": {n: {"population": d["population"], "economic_index": d["economic_index"],
                              "max_population": d["max_population"]} for n, d in world["districts"].items()},
            "total_population": sum(d["population"] for d in world["districts"].values()),
            "stores": [public_store_view(s) for s in world["stores"]],
            "announcements": world["announcements"][-1:],      # the latest report; older ones are in public_history
            "public_history": public_history(world, rules["public_history_months"]),
            "exogenous_events": exogenous_events,
            "world_limits": {"price": [rules["price_min"], rules["price_max"]],
                             "one_off_spend_max": rules["spend_max"],
                             "employees_delta_max": rules["employees_delta_max"],
                             "employees_range": [rules["employees_min"], rules["employees_max"]],
                             "hire_cash_floor": rules["hire_cash_floor"],
                             "quality_delta_max": (rules["quality_delta_max"] if rules.get("quality_investment_mode", "step") == "diminishing"
                                                   else rules["quality_step"]),
                             "quality_spend_floor": rules["quality_spend_floor"],
                             "attractiveness_adjustment": [rules["attractiveness_adj_min"], rules["attractiveness_adj_max"]],
                             "wage_per_employee": rules["wage_per_employee"], "rent": rules["rent"],
                             "variable_cost_rate": rules["variable_cost_rate"]},
            "units": cost_structure(rules),
            "exogenous_events_note": "changes listed in exogenous_events took effect at the start of this month"}
    if dayparts_enabled(rules):                                     # v0.7.2
        snap["world_limits"]["opening_hours_per_day"] = [int(rules.get("dayparts_hours_min", 4)), int(rules.get("dayparts_hours_max", 24))]
        snap["world_limits"]["opening_window"] = "open_from 0..23 and open_to 1..24 on the 24-hour clock (see units.opening_hours)"
    if rules.get("market_channels_enabled") and rules.get("mechanism_disclosure", "hidden") == "told":
        snap["world_limits"]["advertising"] = {
            "spend": f"any amount within the monthly spending limit; a campaign targets one district or 'all'",
            "effect": f"residents of the target district get to know the restaurant better; about "
                      f"{100 * (1 - math.exp(-1)):.0f}% of the remaining gap closes at a spend of "
                      f"{rules['advertising_spend_scale']:.0f} per district, and the gain fades by "
                      f"{100 * rules['awareness_decay']:.0f}% a month"}
        snap["world_limits"]["solicitation"] = {
            "spend": "any amount within the monthly spending limit; targets one district",
            "effect": f"this month up to {100 * rules['solicitation_share_max']:.0f}% of what that district's residents "
                      f"would have spent at the other restaurants comes to you (about {100 * (1 - math.exp(-1)):.0f}% of "
                      f"that at a spend of {rules['solicitation_spend_scale']:.0f}); costs "
                      f"{rules['solicitation_reputation_cost_per_1000']} reputation per 1000 spent (at most "
                      f"{rules['solicitation_reputation_cost_max']})"}
    if "age" in next(iter(world["districts"].values())):
        this_month = world.get("demographics_this_month", {})
        flows = this_month.get("baseline_flows", {})
        demo = {}
        for n, d in world["districts"].items():
            cf = customer_figures(d, rules)
            demo[n] = {"population": d["population"], "by_age": dict(d["age"]), **cf,
                       "monthly_budget": district_budget(d, world["economic_index"], rules),
                       "flows_at_start_of_month": flows.get(n, {})}
        demo["town"] = {"population": sum(d["population"] for d in world["districts"].values()),
                        "by_age": {b: sum(d["age"][b] for d in world["districts"].values()) for b in rules["age_bands"]},
                        "potential_customers": sum(v["potential_customers"] for k, v in demo.items()),
                        "customer_equivalents": round(sum(v["customer_equivalents"] for k, v in demo.items()), 2),
                        "market_budget": round(sum(v["monthly_budget"] for k, v in demo.items()), 2),
                        "note": "births, deaths and ageing are applied at the start of each month; children under 5 "
                                "are not customers; exogenous_events and environment flows are listed separately"}
        if rules.get("market_channels_enabled"):
            last = world["history"][-1] if world["history"] else None
            demo["town"]["market_note"] = ("monthly_budget is what residents spend on fast food in total; part of it goes "
                                           "to home cooking and other food shops, the rest to the town's restaurants "
                                           "according to their appeal")
            if last and "outside_spending" in last:
                demo["town"]["last_month"] = {"spent_at_restaurants": last["total_revenue"],
                                              "spent_elsewhere": last["outside_spending"]}
        snap["demographics"] = demo
    if entries:
        snap["new_restaurants"] = [{"store_id": e["store_id"], "district": e["district"], "note": e["note"]} for e in entries]
    if rules.get("contracts_enabled"):
        told = rules.get("mechanism_disclosure", "hidden") == "told"
        active = [{"institution": c["institution"], "name": institution_by(rules, c["institution"])["name"], "holder": c["store_id"],
                   "meals_per_month": c["meals_per_month"], "discount": c["discount"], "until_month": c["end_month"]}
                  for c in (world.get("contracts") or {}).values()]
        if told or active:
            block = {"active": active}
            if told:
                block["institutions"] = [{"id": i["id"], "name": i["name"], "district": i["district"], "meals_per_month": i["meals_per_month"],
                                          "minimum_discount": i["min_discount"], "term_months": i["term_months"],
                                          **({"takes_offers_from_month": i["available_from_month"]} if i.get("available_from_month") else {})}
                                         for i in rules["institutions"]]
                block["rule"] = ("an institution without a contract takes the highest discount offered this month (at least its "
                                 "minimum) and the contract runs for term_months; its members eat the contracted meals instead "
                                 "of choosing freely, so the holder is paid price x (1 - discount) for every meal and the "
                                 "district's ordinary custom (every restaurant's and the meals eaten elsewhere) shrinks by "
                                 "the same meals")
            snap["contracts"] = block
    if rules.get("acquisitions_enabled") and rules.get("mechanism_disclosure", "hidden") == "told":
        snap["world_limits"]["acquisition"] = {
            "rule": "offer to buy another restaurant for a price within your cash; its owner may accept, refuse or counter "
                    f"(a counter up to {100 * rules['acquisition_counter_tolerance']:.0f}% above your offer is accepted for you); "
                    "a bought restaurant keeps its books and you plan for it as well"}
    if rules.get("reveal_scenario_to_agents"):
        snap["scenario"] = copy.deepcopy(world["scenario"])
    if briefing:                                   # v0.8: this month's real-world conditions, shown to the owners as well
        snap["briefing"] = copy.deepcopy(briefing)
    if world.get("cost_index"):                    # v0.8: last month's input-cost indices set by the environment
        snap["cost_index_last_month"] = dict(world["cost_index"])
    if capability_cards_enabled(rules):            # v0.9: what every restaurant can do and may adjust (judge and owners)
        snap["catalogue"] = store_catalogue(snap["stores"], rules)
    snap["snapshot_hash"] = stable_hash(snap)
    return snap


def private_view(world: dict, agent_id: str, memory: list[dict], notes: dict | None = None, memory_mode: str = "playbook",
                 month: int | None = None, references: dict | None = None) -> dict:
    """What one restaurant sees besides the public snapshot: its own books, its memory and (v0.6.1) its notes. v0.9:
    under memory_mode 'card' the notes are shown as the working card plus the bookkeeper's read-only system_sync block
    (``month`` = the month being planned); with rules.report_dayparts_pnl the books by daypart are added."""
    store = next(s for s in world["stores"] if s["id"] == agent_id)
    # engine-only bookkeeping keys never shown raw (v0.7): the report below presents them in a structured form
    view = {k: v for k, v in store.items() if k not in ("history", "last_ledger", "last_counterfactual", "brand_public",
                                                        "brand", "economics", "awareness_baseline", "profile_id",
                                                        "last_hourly_units", "last_hourly_turned_away",
                                                        "prior_hourly_units", "prior_ledger")}
    rules = with_unit_defaults(world["rules"])
    capacity = store_capacity(store, rules)
    wages_now = store_wages(store, rules)
    occupancy = store_occupancy_cost(store, rules)
    utilities = store_utilities(store, rules)                   # v0.7.2 dayparts: 0 under the legacy rule
    rates = store_cost_rates(store, rules)
    fixed = round(wages_now + occupancy + utilities, 2)
    margin = store["price"] * (1.0 - rates["variable_cost_rate"])
    view["operations"] = {"employees": store["employees"],
                          "opening_hours_per_day": store.get("opening_hours", rules["opening_hours_default"]),
                          "operating_days_per_month": rules["operating_days_per_month"],
                          "wages_per_month": wages_now,
                          "rent_per_month": occupancy, "fixed_costs_per_month": fixed,
                          "service_capacity_meals_per_month": round(capacity, 2),
                          "last_month_meals_sold": store["last_units"],
                          "last_month_service_load": (round(store.get("last_units_demanded", store["last_units"]) / capacity, 3)
                                                      if capacity else None),
                          "break_even_meals_per_month": round(fixed / margin, 1) if margin > 0 else None}
    if dayparts_enabled(rules):                          # v0.7.2: the window, the hourly staffing and last month's custom by hour
        days = float(rules["operating_days_per_month"])
        emp = int(store["employees"])
        open_h = open_hours_list(store, rules)
        view["operations"].update({
            "opening_window": opening_window_text(store, rules),
            "open_from": store_open_from(store, rules),
            "open_to": 24 if len(open_h) >= 24 and store_open_from(store, rules) == 0 else (store_open_from(store, rules) + len(open_h)) % 24,
            "staffed_hours_per_day": round(staffed_hours_per_day(store, rules), 2),
            "staff_on_duty_by_hour": {f"{h:02d}": round(staffing_share(h, emp, rules) * emp, 1) for h in open_h},
            "service_capacity_meals_per_day_by_hour": {f"{h:02d}": round(c / days, 1) for h, c in hourly_capacity(store, rules).items()},
            "utilities_per_month": utilities})
        if store.get("last_hourly_units"):
            view["operations"]["last_month_meals_per_day_by_hour"] = {f"{h:02d}": round(u / days, 1)
                                                                      for h, u in enumerate(store["last_hourly_units"]) if u}
        if store.get("last_hourly_turned_away") and any(store["last_hourly_turned_away"]):
            view["operations"]["last_month_turned_away_per_day_by_hour"] = {f"{h:02d}": round(u / days, 1)
                                                                            for h, u in enumerate(store["last_hourly_turned_away"]) if u}
        if rules.get("report_dayparts_pnl"):                 # v0.9: last month's books by daypart, or the reference month
            pnl = daypart_pnl(store, rules)
            if pnl:
                view["operations"]["last_month_books_by_daypart"] = pnl
            elif store.get("prior_hourly_units") and store.get("prior_ledger"):
                ref = daypart_pnl(store, rules, store["prior_hourly_units"], store["prior_ledger"])
                if ref:
                    ref["note"] = ("the bookkeeper's estimate of a month at your opening settings (window, staff, average "
                                   "check), before any change and without this month's conditions; " + ref["note"])
                    view["operations"]["reference_month_books_by_daypart"] = ref
    if store.get("economics"):                           # v0.7: the store's own cost structure (private)
        view["operations"]["my_cost_structure"] = {
            "wage_per_employee_per_month_at_default_hours": store_wage_per_employee(store, rules),
            "occupancy_cost_per_month": occupancy,
            "food_cost_rate": rates["food_cost_rate"], "packaging_cost_rate": rates["packaging_cost_rate"],
            "other_operating_cost_rate": rates["other_operating_cost_rate"],
            "total_variable_cost_rate": rates["variable_cost_rate"],
            "meals_per_employee_per_day": round(store_capacity_per_employee(store, rules) / float(rules["operating_days_per_month"]), 2),
            "contribution_per_meal_at_current_price": round(margin, 4),
            **({"utility_cost_per_open_hour_per_day": store_utility_rate(store, rules)} if dayparts_enabled(rules) else {}),
            "note": ("shares of revenue; wages are paid per staffed hour (staff on duty follow the custom hour by hour) and "
                     "utilities per open hour" if dayparts_enabled(rules) else
                     "shares of revenue; wages and service capacity scale with opening hours / default hours")}
    if rules.get("service_capacity_cap_enabled"):
        view["operations"]["max_meals_per_month_before_turning_customers_away"] = round(
            capacity * (1.0 + float(rules.get("capacity_overload_max", 0.25))), 2)
        view["operations"]["last_month_meals_turned_away"] = store.get("last_turned_away", 0.0)
    if rules.get("market_channels_enabled") and rules.get("mechanism_disclosure", "hidden") != "told":
        view.pop("awareness", None)                      # hidden condition: the channel's state is not shown
    if store.get("brand") and rules.get("brand_stories_shown"):
        view["my_brand"] = copy.deepcopy(store["brand"])
    if int(rules.get("report_version", 1)) >= 2:          # v0.7 structured report (financial / operations / competition / feedback)
        view["month_report"] = store_month_report(world, store, rules)
    owner = store.get("owner", store["id"])
    others = [public_store_view(x) for x in world["stores"] if x.get("owner", x["id"]) == owner and x["id"] != store["id"]]
    if others:
        view["your_other_restaurants"] = others
    held = [c for c in (world.get("contracts") or {}).values() if c["store_id"] == store["id"]]
    if held:
        view["contracts_held"] = [{"institution": institution_by(rules, c["institution"])["name"], "meals_per_month": c["meals_per_month"],
                                   "discount": c["discount"], "until_month": c["end_month"]} for c in held]
    last_origin = store.get("last_sales_by_origin")
    if last_origin:
        view["operations"]["last_month_revenue_by_customer_district"] = last_origin
    view["recent_history"] = store["history"][-6:]
    recent = memory[-6:]                                     # v0.6.6: the report is public (public_history); the
    compact = []                                             # itemised settlement is kept for the latest month only
    for i, m in enumerate(recent):
        item = {k: v for k, v in m.items() if k != "public_explanation"}
        if i < len(recent) - 1:
            item.pop("my_settlement", None)
        compact.append(item)
    out = {"store": view, "memory": compact}
    if memory_mode == "card" and is_card_notes(notes):       # v0.9: the working card (private) and the bookkeeper's block
        out["working_card"] = card_view(notes)
        if references:                                       # v0.9.1: addresses of the owner's own records
            out["working_card"]["references"] = references
        out["system_sync"] = system_sync_view(world, store, notes, rules, int(month if month is not None else world["month"] + 1))
    elif notes and (notes.get("playbook") or notes.get("lessons")):
        out["my_notes"] = {"note": "your own notes from earlier months",
                           "playbook": notes.get("playbook", ""),
                           "recent_lessons": list(notes.get("lessons", []))[-4:]}
    return out


def store_month_report(world: dict, store: dict, rules: dict) -> dict:
    """v0.7 structured report for one owner. Every figure is read from the store's last settled ledger row and its
    current state (nothing is generated by a model): financial statement, operations, competition, feedback. With
    feedback_mode 'enhanced' the engine adds its own counterfactual estimate of last month (profit had the store held)."""
    row = store.get("last_ledger")
    enhanced = rules.get("feedback_mode", "basic") == "enhanced"
    rep: dict[str, Any] = {"source": "last month's settled books (ledger) and your current state; no figure is estimated"
                                     + ("; the 'estimates' block is computed by the town's bookkeeper from the town's own rules"
                                        if enhanced else "")}
    if row is None:
        rep["financials"] = None
        rep["note"] = "no month has been settled yet"
    else:
        rev = float(row["revenue"])
        food_pack = round(float(row.get("food_cost", row["variable_cost"])) + float(row.get("packaging_cost", 0.0)), 2)
        other = float(row.get("other_operating_cost", 0.0))
        occupancy = float(row.get("occupancy_cost", row["rent"]))
        row_store = {"employees": row["employees"], "opening_hours": row["opening_hours"], "economics": store.get("economics"),
                     **({"open_from": row["open_from"]} if "open_from" in row else {})}
        cap_last = store_capacity(row_store, rules)
        demanded = float(row.get("units_demanded", row["units_sold"]))
        rep["financials"] = {"month": row["month"], "revenue": rev,
                             "food_and_packaging_costs": food_pack, "wages": row["wages"], "occupancy_costs": occupancy,
                             "other_operating_costs": other, "marketing_and_investment": row["investment"],
                             **({"utilities": row["utilities"]} if "utilities" in row else {}),
                             "operating_profit_before_investment": row["operating_profit"],
                             "net_operating_profit": row["net_profit"],
                             "profit_margin": round(row["net_profit"] / rev, 4) if rev else None,
                             "cash_balance_end_of_month": row["ending_cash"],
                             "of_which_contract_revenue": row.get("contract_revenue", 0.0)}
        rep["operations"] = {"meals_sold": row["units_sold"], "meals_demanded": demanded,
                             "customers_turned_away_meals": row.get("units_turned_away", 0.0),
                             "effective_capacity_meals": round(cap_last, 2),
                             "capacity_utilization": round(demanded / cap_last, 3) if cap_last else None,
                             "price": row["price"], "employees": row["employees"], "opening_hours": row["opening_hours"],
                             "advertising_spend": row.get("advertising_spend", 0.0),
                             "solicitation_spend": row.get("solicitation_spend", 0.0)}
    total_rev = sum(float(x.get("last_revenue", 0.0)) for x in world["stores"])
    others = [x for x in world["stores"] if x["id"] != store["id"]]
    rep["competition"] = {
        "my_share_of_restaurant_sales_last_month": round(float(store.get("last_revenue", 0.0)) / total_rev, 4) if total_rev else None,
        "my_sales_by_customer_district": dict(store.get("last_sales_by_origin") or {}),
        "competitors": [{"id": x["id"], "name": x.get("name"), "district": x["district"], "status": x["status"],
                         "price": x["price"], "employees": x["employees"],
                         "opening_hours": x.get("opening_hours", rules["opening_hours_default"]),
                         "last_revenue": x.get("last_revenue", 0.0),
                         "last_action": (x["history"][-1]["action_text"] if x.get("history") else None)}
                        for x in others]}
    hist = store.get("history") or []
    fb: dict[str, Any] = {}
    if hist:
        last = hist[-1]
        fb["last_month_plan"] = {"proposed": (last.get("proposed") or {}).get("action"), "status": last.get("status"),
                                 "executed": last.get("action_text")}
        if len(hist) >= 2:
            prev = hist[-2]
            fb["month_over_month"] = {k: {"before": prev.get(k), "after": last.get(k),
                                          "change": round(float(last.get(k) or 0) - float(prev.get(k) or 0), 2)}
                                      for k in ("revenue", "units_sold", "net_profit", "cash", "reputation", "quality", "price")}
        recent = hist[-6:]
        fb["plans_not_carried_out_last_6_months"] = [{"month": h["month"], "status": h.get("status"),
                                                      "plan": (h.get("proposed") or {}).get("action")}
                                                     for h in recent if h.get("status") not in ("executed", None)]
    rep["feedback"] = fb
    if enhanced and store.get("last_counterfactual"):
        rep["estimates"] = dict(store["last_counterfactual"])
    return rep


def appeal(home: str, store: dict, adjustment: float, rules: dict) -> float:
    """Spatial-gravity attractiveness of ``store`` for residents of ``home`` (no household agents)."""
    if store.get("status", "open") != "open":
        return 0.0
    econ = store.get("economics") or {}                     # v0.8: a store's own reference price and brand pull (default: town / 1.0)
    return (math.exp(-rules["distance_decay"] * district_distance(home, store["district"], rules))
            * (float(econ.get("reference_price", rules["reference_price"])) / store["price"]) ** rules["price_elasticity"]
            * store["quality"] * store["reputation"] * (1.0 + adjustment) * float(econ.get("brand_appeal", 1.0))
            * (1.0 if dayparts_enabled(rules) else hours_factor(store, rules) ** float(rules.get("hours_appeal_elasticity", 0.0)))
            * awareness_factor(home, store, rules))


def describe_effects(e: dict, rules: dict | None = None) -> str:
    """One-line summary of a set of effects; v0.8: with ``rules`` of a real-place world the districts carry their labels."""
    lab = (lambda d: d if d == "all" else district_label(d, rules)) if geography(rules) else (lambda d: d)
    parts = []
    if e.get("price") is not None:
        parts.append(f"price -> {e['price']}")
    if e.get("one_off_spend"):
        parts.append(f"spend {e['one_off_spend']:.0f}")
    if e.get("employees_delta"):
        parts.append(f"staff {e['employees_delta']:+d}")
    if e.get("hours_delta"):
        parts.append(f"hours {e['hours_delta']:+d}")
    if e.get("open_from") is not None and e.get("open_to") is not None:
        parts.append(f"open {int(e['open_from']):02d}-{int(e['open_to']):02d}")
    if e.get("quality_delta"):
        parts.append(f"quality +{e['quality_delta']}")
    if e.get("attractiveness_adjustment"):
        parts.append(f"attractiveness {e['attractiveness_adjustment']:+.2f}")
    if isinstance(e.get("advertising"), dict):
        parts.append(f"advertising {lab(e['advertising']['district'])} {e['advertising']['spend']:.0f}")
    if isinstance(e.get("solicitation"), dict):
        parts.append(f"solicitation {lab(e['solicitation']['district'])} {e['solicitation']['spend']:.0f}")
    if isinstance(e.get("contract_bid"), dict):
        parts.append(f"contract bid {e['contract_bid']['institution']} {100 * e['contract_bid']['discount']:.0f}% off")
    if isinstance(e.get("acquisition"), dict):
        parts.append(f"acquisition of {e['acquisition']['target']} for {e['acquisition']['price']:,.0f}")
    return ", ".join(parts) or "no change"


class WorldEngine:
    """The only component that mutates world state. Deterministic given state, actions and scenario."""

    def begin_month(self, world: dict, scenario: dict | None = None):
        """Apply exogenous scenario events for the coming month and freeze ONE public snapshot."""
        month = world["month"] + 1
        nxt = copy.deepcopy(world)
        with_demographic_defaults(nxt)
        rules = nxt["rules"]
        # --- 0. baseline demographics (births, deaths, ageing) at the start of the month, before events ---
        start = {n: {"population": d["population"], "age": dict(d["age"]), "economic_index": d["economic_index"]}
                 for n, d in nxt["districts"].items()}
        baseline_flows = {}
        for name in DISTRICT_NAMES:
            d = nxt["districts"][name]
            baseline_flows[name] = (apply_baseline_demographics(d, rules) if rules.get("demographics_enabled")
                                    else zero_flows(rules))
        nxt["population_accounting"]["baseline_demographics_delta_cumulative"] += sum(
            f["net_population_change"] for f in baseline_flows.values())
        nxt["demographics_this_month"] = {"start": start, "baseline_flows": baseline_flows}
        if rules.get("market_channels_enabled"):
            nxt["awareness_this_month"] = {st["id"]: decay_awareness(st, rules) for st in nxt["stores"]}
        # --- 0b. entry (v0.6.2): a district without an open restaurant for entry_delay_months gets a new one ---
        entries = []
        if rules.get("entry_exit_enabled"):
            for name in DISTRICT_NAMES:
                d = nxt["districts"][name]
                if any(st["district"] == name and st["status"] == "open" for st in nxt["stores"]):
                    d["months_without_open_store"] = 0
                    continue
                d["months_without_open_store"] = int(d.get("months_without_open_store", 0)) + 1
                if d["months_without_open_store"] >= int(rules["entry_delay_months"]) and len(nxt["stores"]) < int(rules["max_stores"]):
                    sid = f"MCD-{len(nxt['stores']) + 1}"
                    nxt["stores"].append(new_store(sid, name, rules, opened_month=month, cash=rules["entrant_cash"]))
                    d["months_without_open_store"] = 0
                    entries.append({"store_id": sid, "district": name, "month": month, "owner": sid,
                                    "cash": rules["entrant_cash"], "note": f"A new restaurant, {sid}, opened in {name} this month"})
        nxt["entries_this_month"] = entries
        applied = []
        for ev in (scenario or nxt["scenario"]).get("events", []):
            if ev.get("month") != month:
                continue
            rec = {**ev, "origin": "external", "applied_month": month, "status": "already_applied"}
            if ev["type"] == "population_change":
                d = nxt["districts"][ev["district"]]
                before = d["population"]
                if to_float(ev.get("relative_change")) is not None:
                    target = int(round(before * (1 + float(ev["relative_change"]))))
                else:
                    target = before + int(float(ev["absolute_change"]))
                capped = int(clamp(target, 0, d["max_population"]))
                band = ev.get("age_band") or "age_15_64"
                apply_band_delta(d, band, capped - before)
                after = d["population"]
                rec.update({"population_before": before, "population_after": after, "applied_delta": after - before,
                            "clamped": after != target, "age_band": band})
                nxt["population_accounting"]["exogenous_delta_cumulative"] += after - before
            elif ev["type"] == "economic_index_change":
                before = nxt["economic_index"]
                after = round(clamp(before * float(ev["multiplier"]), nxt["rules"]["econ_index_min"],
                                    nxt["rules"]["econ_index_max"]), 4)
                nxt["economic_index"] = after
                rec.update({"economic_index_before": before, "economic_index_after": after})
            elif ev["type"] == "district_demand_change":           # v0.7: scripted district demand (replaces judge shocks)
                d = nxt["districts"][ev["district"]]
                before = d["economic_index"]
                after = round(clamp(before * float(ev["multiplier"]), rules["district_index_min"], rules["district_index_max"]), 4)
                d["economic_index"] = after
                rec.update({"district_index_before": before, "district_index_after": after})
            else:
                raise ValueError(f"scenario event type {ev['type']!r} is not supported")
            applied.append(rec)
        nxt["population_accounting"]["current_total"] = sum(d["population"] for d in nxt["districts"].values())
        briefing = (briefing_for(scenario, month)                 # v0.8: owners see the briefing only when the world says so
                    if scenario and rules.get("briefing_audience", "environment") == "all" else None)
        snap = make_snapshot(nxt, month, applied, entries, briefing=briefing)
        return nxt, snap

    def settle(self, world: dict, snapshot: dict, proposals: list[dict], adjudication: dict,
               proposal_records: list[dict] | None = None):
        rules = world["rules"]
        month = world["month"] + 1
        if snapshot["month"] != month:
            raise ValueError(f"Snapshot month {snapshot['month']} does not match engine month {month}")
        nxt = copy.deepcopy(world)
        with_demographic_defaults(nxt)
        nxt["month"] = month
        before_stores = {s["id"]: copy.deepcopy(s) for s in nxt["stores"]}
        start_districts = (nxt.get("demographics_this_month") or {}).get("start") or {
            n: {"population": d["population"], "age": dict(d["age"]), "economic_index": d["economic_index"]}
            for n, d in nxt["districts"].items()}
        bands = rules["age_bands"]
        event: dict[str, Any] = {"month": month, "snapshot_hash": snapshot["snapshot_hash"],
                                 "exogenous_events": snapshot["exogenous_events"],
                                 "entries": list(nxt.pop("entries_this_month", []) or []), "closures": [],
                                 "acquisitions": [], "contract_awards": [], "contracts_ended": [],
                                 "proposals": proposal_records if proposal_records is not None else proposals,
                                 "adjudication": adjudication, "shocks_applied": {},
                                 "executed_actions": [], "failures": [], "ledger": [], "district_flows": []}
        if adjudication.get("failure"):
            event["failures"].append({"type": "environment_model_failure", **adjudication["failure"]})
        for rec in event["proposals"]:
            if isinstance(rec, dict) and rec.get("fallback_applied"):
                event["failures"].append({"type": "proposal_fallback", "agent_id": rec["agent_id"],
                                          "errors": rec.get("validation", {}).get("errors", []),
                                          "source": rec.get("source")})

        # --- 1. macro shock (bounded; environment model output is a simulation assumption) ---
        prev_idx = world["economic_index"]
        step = rules["econ_index_step"]
        mult = to_float(adjudication["macro_shock"].get("economic_index_multiplier", 1.0), 1.0)
        new_idx = round(clamp(prev_idx * mult, max(rules["econ_index_min"], prev_idx * (1 - step)),
                              min(rules["econ_index_max"], prev_idx * (1 + step))), 4)
        nxt["economic_index"] = new_idx
        event["shocks_applied"]["macro"] = {"economic_index_before": prev_idx, "multiplier_requested": mult,
                                            "economic_index_after": new_idx, "origin": "environment_model"}

        # --- 2. district shocks: bounded, non-negative, capped, fully accounted ---
        pop_before_env = sum(d["population"] for d in nxt["districts"].values())
        event["shocks_applied"]["districts"] = {}
        for name in DISTRICT_NAMES:
            d = nxt["districts"][name]
            shock = adjudication["district_shocks"].get(name, {})
            before = d["population"]
            sync_age_bands(d, rules)
            limit = max(1, int(before * rules["district_shock_pct"]))
            flows = shock.get("flows") if isinstance(shock.get("flows"), dict) else {}
            migration = {b: int(v) for b, v in (flows.get("migration") or {}).items() if b in bands and int(to_float(v, 0) or 0)}
            if not migration and int(to_float(shock.get("population_delta", 0), 0.0)):
                migration = {"age_15_64": int(to_float(shock.get("population_delta", 0), 0.0))}
            requested = sum(migration.values())
            if abs(requested) > limit:                                   # engine re-check of the environment's bound
                scale = limit / abs(requested)
                migration = {b: int(v * scale) for b, v in migration.items() if int(v * scale)}
            migration_applied = {b: apply_band_delta(d, b, v) for b, v in migration.items() if v}
            deaths_added = 0
            for b in reversed(bands):                                    # extra deaths: oldest band first
                want = max(0, int(to_float(flows.get("deaths", 0), 0) or 0)) - deaths_added
                if want <= 0:
                    break
                deaths_added += -apply_band_delta(d, b, -want)
            births_added = max(0, int(to_float(flows.get("births", 0), 0) or 0))
            if births_added:
                apply_band_delta(d, bands[0], births_added)
            if d["population"] > d["max_population"]:                   # hard cap on the total
                apply_band_delta(d, "age_15_64", d["max_population"] - d["population"])
            after = d["population"]
            dm = to_float(shock.get("demand_multiplier", 1.0), 1.0)
            dm = clamp(dm, 1 - rules["district_demand_step"], 1 + rules["district_demand_step"])
            idx_before = d["economic_index"]
            d["economic_index"] = round(clamp(idx_before * dm, rules["district_index_min"], rules["district_index_max"]), 4)
            event["shocks_applied"]["districts"][name] = {
                "population_before": before, "population_delta_requested": requested,
                "population_delta_applied": after - before, "population_after": after,
                "migration_applied": migration_applied, "births_added": births_added, "deaths_added": deaths_added,
                "demand_multiplier_applied": round(dm, 4), "district_index_after": d["economic_index"]}
        pop_after_env = sum(d["population"] for d in nxt["districts"].values())
        nxt["population_accounting"]["environment_delta_cumulative"] += pop_after_env - pop_before_env
        nxt["population_accounting"]["current_total"] = pop_after_env
        exo_delta = sum(e.get("applied_delta", 0) for e in snapshot["exogenous_events"])
        baseline_flows = (nxt.get("demographics_this_month") or {}).get("baseline_flows") or {}
        baseline_delta = sum(f.get("net_population_change", 0) for f in baseline_flows.values())
        event["population_accounting"] = {
            "start_of_month": pop_before_env - exo_delta - baseline_delta,
            "baseline_demographics_delta": baseline_delta,
            "start_of_month_before_exogenous": pop_before_env - exo_delta,
            "exogenous_delta": exo_delta, "environment_delta": pop_after_env - pop_before_env,
            "end_of_month_total": pop_after_env,
            "by_district": {n: nxt["districts"][n]["population"] for n in DISTRICT_NAMES},
            "by_age": {b: sum(nxt["districts"][n]["age"][b] for n in DISTRICT_NAMES) for b in bands}}

        # --- 3. execute approved actions after an independent bounds / cash re-check ---
        store_by_id = {s["id"]: s for s in nxt["stores"]}
        opening_cash = {s["id"]: s["cash"] for s in nxt["stores"]}
        adjustments = {s["id"]: 0.0 for s in nxt["stores"]}
        cash_spent = {s["id"]: 0.0 for s in nxt["stores"]}
        ad_spend = {s["id"]: 0.0 for s in nxt["stores"]}
        sol_spend = {s["id"]: 0.0 for s in nxt["stores"]}
        sol_gain = {s["id"]: 0.0 for s in nxt["stores"]}
        sol_loss = {s["id"]: 0.0 for s in nxt["stores"]}
        rep_cost = {s["id"]: 0.0 for s in nxt["stores"]}
        acquisition_paid = {s["id"]: 0.0 for s in nxt["stores"]}
        sale_proceeds = {s["id"]: 0.0 for s in nxt["stores"]}
        awareness_gains: dict[str, dict] = {}
        solicitations: dict[str, dict] = {}
        bids: dict[str, list] = {}
        executed_by_id = {}
        hold_action = {"action_type": "hold", "description": "no change", "effects": empty_effects()}
        for p in sorted(proposals, key=lambda x: x["agent_id"]):
            aid = p["agent_id"]
            store = store_by_id[aid]
            decision = adjudication["decisions"].get(aid) or Decision(aid, False, "No decision recorded").to_dict()
            proposed = {"action_type": p["action_type"], "action": p.get("action", p["action_type"]),
                        "parameters": p["parameters"]}
            rec = {"agent_id": aid, "proposed": proposed, "approved": bool(decision["approved"]),
                   "environment_reason": decision.get("reason", ""),
                   "interpreted_effects": decision.get("effects", empty_effects()),
                   "effects_source": decision.get("effects_source", "none"),
                   "modified_by_environment": False, "executed": False,
                   "executed_action": copy.deepcopy(hold_action),
                   "status": "", "reason_code": "", "reason": "", "attractiveness_adjustment": 0.0,
                   "cash_spent": 0.0, "notes": [], "basis": {}}
            if not decision["approved"]:
                rec.update(status="rejected_by_environment", reason_code="ENV_REJECTED",
                           reason=decision.get("reason", "Rejected by environment model"))
            else:
                ok, code, msg = True, "OK", ""
                structured = p["action_type"] in VALID_ACTIONS
                effects_in = decision.get("effects", {})
                if structured and decision.get("effects_source") == "structured_rules":
                    ok, code, msg = check_feasibility(store, p["action_type"], p["parameters"], rules)
                elif p["action_type"] == OPEN_ACTION and decision.get("effects_source") in ("environment", "environment+parameters"):
                    # v0.6 guard: the environment may only translate what the plan itself says
                    effects_in, bnotes, basis = basis_check(p.get("action", ""), p.get("parameters"), effects_in)
                    rec["notes"].extend(bnotes)
                    rec["basis"] = basis
                if decision.get("negotiation_note"):
                    rec["notes"].append(str(decision["negotiation_note"]))
                if ok:
                    ok, code, msg, applied, notes = check_effects(store, effects_in, rules, store_by_id)
                    rec["notes"].extend(notes)
                if not ok:
                    rec.update(status="rejected_by_engine", reason_code=code,
                               reason=f"Rejected by WorldEngine: {msg}")
                elif (is_noop(applied) and p["action_type"] == OPEN_ACTION
                      and not HOLD_PATTERN.search(str(p.get("action", "")))):
                    detail = f" ({'; '.join(rec['notes'])})" if rec["notes"] else ""
                    rec.update(status="no_effect", reason_code="NO_EFFECT",
                               reason="Approved, but nothing in the plan could be carried out: none of its measures "
                                      "maps onto a channel the town supports" + detail)
                else:
                    if applied["price"] is not None:
                        store["price"] = applied["price"]
                    spent = total_spend(applied)
                    if spent:
                        store["cash"] = round(store["cash"] - spent, 2)
                        store["marketing_this_month"] = spent
                        cash_spent[aid] = spent
                    if isinstance(applied.get("advertising"), dict):
                        ad = applied["advertising"]
                        ad_spend[aid] = ad["spend"]
                        awareness_gains[aid] = apply_advertising(store, ad["spend"], ad["district"], rules)
                    if isinstance(applied.get("solicitation"), dict):
                        sol_spend[aid] = applied["solicitation"]["spend"]
                        solicitations[aid] = applied["solicitation"]
                    if isinstance(applied.get("contract_bid"), dict):
                        bids.setdefault(applied["contract_bid"]["institution"], []).append(
                            (applied["contract_bid"]["discount"], aid))
                    if isinstance(applied.get("acquisition"), dict):
                        acq = applied["acquisition"]
                        target = store_by_id[acq["target"]]
                        price = float(acq["price"])
                        seller = target.get("owner", target["id"])
                        store["cash"] = round(store["cash"] - price, 2)
                        acquisition_paid[aid] = round(acquisition_paid[aid] + price, 2)
                        target["previous_owner"], target["owner"], target["acquired_month"] = seller, store.get("owner", aid), month
                        remaining = [x for x in nxt["stores"] if x.get("owner", x["id"]) == seller and x["status"] == "open"
                                     and x["id"] != target["id"]]
                        if remaining:                                 # the seller banks the proceeds in another restaurant
                            remaining[0]["cash"] = round(remaining[0]["cash"] + price, 2)
                            sale_proceeds[remaining[0]["id"]] = round(sale_proceeds[remaining[0]["id"]] + price, 2)
                        else:                                         # the seller leaves the business with the money
                            nxt.setdefault("owner_exits", []).append({"owner": seller, "month": month, "payout": price,
                                                                      "sold": target["id"], "to": store.get("owner", aid)})
                        event["acquisitions"].append({"buyer": aid, "buyer_owner": store.get("owner", aid), "target": target["id"],
                                                      "district": target["district"], "seller_owner": seller, "price": price,
                                                      "seller_remaining_store": remaining[0]["id"] if remaining else None,
                                                      "note": f"{store.get('owner', aid)} bought {target['id']} ({target['district']}) "
                                                              f"from {seller} for {price:,.0f}"})
                    if applied["employees_delta"]:
                        store["employees"] += applied["employees_delta"]
                    if applied["hours_delta"]:
                        store["opening_hours"] = store.get("opening_hours", rules["opening_hours_default"]) + applied["hours_delta"]
                    if applied.get("open_from") is not None:                 # v0.7.2 window shift
                        store["open_from"] = int(applied["open_from"]) % 24
                    if applied["quality_delta"]:
                        store["quality"] = round(min(rules["quality_max"], store["quality"] + applied["quality_delta"]), 4)
                    adjustments[aid] = applied["attractiveness_adjustment"]
                    exec_type = p["action_type"] if structured else (OPEN_ACTION if not is_noop(applied) else "hold")
                    desc = decision.get("public_summary") or (p.get("action") if not is_noop(applied) else "no change")
                    if rules.get("environment_announcement_style", "free") == "descriptive" and ADVICE_PATTERN.search(str(desc)):
                        desc = p.get("action") if not is_noop(applied) else "no change"
                    rec.update(executed=True, status="executed", reason_code="OK", reason=msg,
                               executed_action={"action_type": exec_type, "description": str(desc)[:300],
                                                "effects": applied},
                               attractiveness_adjustment=adjustments[aid], cash_spent=cash_spent[aid],
                               modified_by_environment=(structured and decision.get("effects_source") == "environment"))
            event["executed_actions"].append(rec)
            executed_by_id[aid] = rec
            if rec["status"] != "executed":
                event["failures"].append({"type": rec["status"], "agent_id": aid, "reason_code": rec["reason_code"],
                                          "reason": rec["reason"], "proposed": proposed})

        # --- 3c. supply contracts (v0.6.2): end expired ones, award this month's bids ---
        contracts = nxt.setdefault("contracts", {})
        for iid, c in list(contracts.items()):
            holder = store_by_id.get(c["store_id"])
            if c["end_month"] < month or holder is None or holder["status"] != "open":
                inst = institution_by(rules, iid) or {"name": iid}
                event["contracts_ended"].append({**c, "ended_month": month,
                                                 "note": f"{c['store_id']}'s contract with {inst['name']} ended"})
                del contracts[iid]
        for iid in sorted(bids):
            inst = institution_by(rules, iid)
            entries_ = sorted(bids[iid], key=lambda x: (-x[0], store_by_id[x[1]]["price"], x[1]))
            if iid in contracts:
                for _, sid in entries_:
                    executed_by_id[sid]["contract_result"] = f"lost: {inst['name']} is under contract until month {contracts[iid]['end_month']}"
                continue
            if int(inst.get("available_from_month", 1) or 1) > month:      # v0.7 scenario: an institution that opens later
                for _, sid in entries_:
                    executed_by_id[sid]["contract_result"] = (f"rejected: {inst['name']} does not take offers before month "
                                                              f"{int(inst['available_from_month'])}")
                continue
            valid = [x for x in entries_ if x[0] + 1e-9 >= float(inst["min_discount"])]
            for disc, sid in entries_:
                if (disc, sid) not in valid:
                    executed_by_id[sid]["contract_result"] = f"rejected: discount {100 * disc:.0f}% below {inst['name']}'s minimum {100 * inst['min_discount']:.0f}%"
            if not valid:
                continue
            disc, sid = valid[0]
            contracts[iid] = {"institution": iid, "store_id": sid, "discount": disc, "start_month": month,
                              "end_month": month + int(inst["term_months"]) - 1, "meals_per_month": int(inst["meals_per_month"])}
            executed_by_id[sid]["contract_result"] = f"won: {inst['name']}, {inst['meals_per_month']} meals a month at {100 * disc:.0f}% off until month {contracts[iid]['end_month']}"
            for d2, s2 in valid[1:]:
                executed_by_id[s2]["contract_result"] = f"lost: {sid} offered {100 * disc:.0f}% for {inst['name']}"
            event["contract_awards"].append({**contracts[iid], "bids": [{"store_id": s3, "discount": d3} for d3, s3 in entries_],
                                             "note": f"{sid} won the contract to supply {inst['name']}: {inst['meals_per_month']} meals a "
                                                     f"month at a {100 * disc:.0f}% discount until month {contracts[iid]['end_month']}"})
        contract_of = {c["store_id"]: c for c in contracts.values()}
        # --- 4. demand allocation: each district budget is split exactly among OPEN stores and (v0.6) the outside
        #        option (home cooking / other food shops); solicitation then diverts part of what the district's
        #        residents would have spent at the other restaurants ---
        # contract substitution (v0.6.4): the institutions' members eat their contracted meals instead of choosing
        # freely, so `contract_substitution_share` of those meals' value (at the holder's price) leaves the district's
        # free budget before the split; the holder is paid price x (1 - discount) and the members keep the discount
        sub_share = float(rules.get("contract_substitution_share", 0.0)) if rules.get("contracts_enabled") else 0.0
        sub_share = clamp(sub_share, 0.0, 1.0)
        store_by_id = {s["id"]: s for s in nxt["stores"]}
        contract_rows, draw_by_district = [], {name: 0.0 for name in DISTRICT_NAMES}
        for sid, c in sorted(contract_of.items()):
            s = store_by_id.get(sid)
            inst = institution_by(rules, c["institution"])
            if s is None or s["status"] != "open" or inst is None:
                continue
            value = round(int(c["meals_per_month"]) * s["price"], 2)
            draw = round(value * sub_share, 2)
            draw_by_district[inst["district"]] = round(draw_by_district.get(inst["district"], 0.0) + draw, 2)
            contract_rows.append({"store_id": sid, "district": inst["district"], "institution": inst["id"],
                                  "meals": int(c["meals_per_month"]), "price": s["price"], "discount": float(c["discount"]),
                                  "value": value, "draw": draw, "new_demand": round(value - draw, 2),
                                  "revenue": round(value * (1.0 - float(c["discount"])), 2),
                                  "saving": round(value * float(c["discount"]), 2)})
        channels = bool(rules.get("market_channels_enabled"))
        sales = {s["id"]: 0.0 for s in nxt["stores"]}
        sales_by_origin = {s["id"]: {} for s in nxt["stores"]}
        unallocated_total, outside_total, district_budgets = 0.0, 0.0, {}
        pending: list[dict] = []                 # per-district allocations, written out after the capacity cap
        dayparts = dayparts_enabled(rules)                     # v0.7.2
        hourly_units = {s["id"]: [0.0] * 24 for s in nxt["stores"]}      # meals served by hour of day (month totals)
        hourly_lost = {s["id"]: [0.0] * 24 for s in nxt["stores"]}
        demanded_units = {s["id"]: 0.0 for s in nxt["stores"]}
        turned_away = {s["id"]: {"units": 0.0, "revenue": 0.0} for s in nxt["stores"]}
        if dayparts:
            # Each district's free budget is spread over the 24 hours by the demand profile; at each hour the residents
            # choose among the restaurants open then (and the outside option), solicitation diverts within the hour, and
            # every restaurant serves at most its hourly capacity x (1 + overload) in that hour (contracted meals use
            # capacity in proportion to the hourly capacity); custom it cannot serve stays with the residents.
            prof = hourly_profile(rules)
            over_max_h = float(rules.get("capacity_overload_max", 0.25))
            open_at = {s["id"]: (set(open_hours_list(s, rules)) if s["status"] == "open" else set()) for s in nxt["stores"]}
            cap_h = {s["id"]: (hourly_capacity(s, rules) if s["status"] == "open" else {}) for s in nxt["stores"]}
            hour_factor = {s["id"]: capability_hour_factors(s, rules) for s in nxt["stores"]}   # v0.9: all 1.0 without cards
            free_cap_h = {}
            for sid, caps in cap_h.items():
                total_cap = sum(caps.values())
                c_meals = int(contract_of[sid]["meals_per_month"]) if sid in contract_of and store_by_id[sid]["status"] == "open" else 0
                free_cap_h[sid] = {h: max(0.0, c * (1.0 + over_max_h) - (c_meals * c / total_cap if total_cap > 0 else 0.0))
                                   for h, c in caps.items()}
            per_d = {}
            for name in DISTRICT_NAMES:
                d = nxt["districts"][name]
                budget = district_budget(d, nxt["economic_index"], rules)
                district_budgets[name] = budget
                draw = min(budget, draw_by_district.get(name, 0.0))
                per_d[name] = {"d": d, "budget": budget, "free": round(budget - draw, 2), "spent": 0.0,
                               "ce": customer_figures(d, rules)["customer_equivalents"],
                               "weights": {s["id"]: appeal(name, s, adjustments[s["id"]], rules) for s in nxt["stores"]},
                               "w_out": float(d.get("outside_option_weight", 0.0)) if channels else 0.0,
                               "allocs": {s["id"]: 0.0 for s in nxt["stores"]}, "transfers": {s["id"]: 0.0 for s in nxt["stores"]},
                               "outside": 0.0, "unallocated": 0.0, "lost": {}}
            for h in range(24):
                hour_alloc: dict[tuple, float] = {}
                for name in DISTRICT_NAMES:
                    P = per_d[name]
                    b_h = round(P["free"] * prof[h], 2) if h < 23 else round(P["free"] - P["spent"], 2)
                    P["spent"] = round(P["spent"] + b_h, 2)
                    w = {sid: (P["weights"][sid] * hour_factor[sid][h] if h in open_at[sid] else 0.0) for sid in P["weights"]}
                    denom = sum(w.values()) + P["w_out"]
                    if denom <= 0:
                        P["unallocated"] = round(P["unallocated"] + b_h, 2)
                        continue
                    a_h = {sid: round(b_h * v / denom, 2) for sid, v in w.items()}
                    o_h = round(b_h * P["w_out"] / denom, 2)
                    residual = round(b_h - sum(a_h.values()) - o_h, 2)
                    if any(w.values()):
                        top = max(w, key=lambda k: (w[k], k))
                        a_h[top] = round(a_h[top] + residual, 2)
                    else:
                        o_h = round(o_h + residual, 2)
                    for aid in sorted(solicitations):
                        sol = solicitations[aid]
                        if sol["district"] != name or h not in open_at.get(aid, ()):
                            continue
                        phi = solicitation_share(sol["spend"], rules)
                        gained = 0.0
                        for sid in sorted(a_h):
                            if sid == aid or a_h[sid] <= 0:
                                continue
                            take = round(a_h[sid] * phi, 2)
                            a_h[sid] = round(a_h[sid] - take, 2)
                            P["transfers"][sid] = round(P["transfers"][sid] - take, 2)
                            gained = round(gained + take, 2)
                        a_h[aid] = round(a_h[aid] + gained, 2)
                        P["transfers"][aid] = round(P["transfers"][aid] + gained, 2)
                        sol_gain[aid] = round(sol_gain[aid] + gained, 2)
                    P["outside"] = round(P["outside"] + o_h, 2)
                    for sid, amt in a_h.items():
                        if amt > 0:
                            hour_alloc[(name, sid)] = amt
                for sid in sorted(open_at):                      # hourly capacity cap, proportional across districts
                    s = store_by_id[sid]
                    amts = {name: hour_alloc.get((name, sid), 0.0) for name in DISTRICT_NAMES}
                    total_amt = round(sum(amts.values()), 2)
                    if total_amt <= 0:
                        continue
                    units = total_amt / s["price"] if s["price"] > 0 else 0.0
                    room = free_cap_h[sid].get(h, 0.0)
                    keep = 1.0 if units <= room + 1e-9 else (room / units if units > 0 else 0.0)
                    for name, amt in amts.items():
                        if amt <= 0:
                            continue
                        kept_amt = round(amt * keep, 2)
                        lost = round(amt - kept_amt, 2)
                        P = per_d[name]
                        P["allocs"][sid] = round(P["allocs"][sid] + kept_amt, 2)
                        if lost > 0:
                            P["lost"][sid] = round(P["lost"].get(sid, 0.0) + lost, 2)
                            if channels:
                                P["outside"] = round(P["outside"] + lost, 2)
                            else:
                                P["unallocated"] = round(P["unallocated"] + lost, 2)
                    served = round(total_amt * keep, 2)
                    hourly_units[sid][h] += served / s["price"] if s["price"] > 0 else 0.0
                    lost_total = round(total_amt - served, 2)
                    if lost_total > 0:
                        hourly_lost[sid][h] += lost_total / s["price"]
                        turned_away[sid]["revenue"] = round(turned_away[sid]["revenue"] + lost_total, 2)
                        turned_away[sid]["units"] = round(turned_away[sid]["units"] + lost_total / s["price"], 2)
            for name in DISTRICT_NAMES:
                P = per_d[name]
                for sid, t in P["transfers"].items():
                    if t < 0:
                        sol_loss[sid] = round(sol_loss[sid] - t, 2)
                pending.append({"name": name, "d": P["d"], "budget": P["budget"], "ce": P["ce"], "allocs": P["allocs"],
                                "transfers": P["transfers"], "outside_amt": P["outside"], "unallocated": P["unallocated"],
                                "turned_away": P["lost"]})
            for s in nxt["stores"]:
                sid = s["id"]
                c_meals = int(contract_of[sid]["meals_per_month"]) if sid in contract_of and s["status"] == "open" else 0
                free_rev = sum(p["allocs"].get(sid, 0.0) for p in pending)
                demanded_units[sid] = round((free_rev + turned_away[sid]["revenue"]) / s["price"] + c_meals, 2) if s["price"] > 0 else 0.0
            event["hourly"] = {"profile_percent": [round(100 * x, 2) for x in prof],
                               "open_hours": {sid: sorted(hs) for sid, hs in open_at.items()},
                               "staff_on_duty": {sid: [round(staffing_share(h, store_by_id[sid]["employees"], rules) * store_by_id[sid]["employees"], 2)
                                                       if h in open_at[sid] else 0.0 for h in range(24)] for sid in open_at},
                               "units_served": {sid: [round(x, 2) for x in v] for sid, v in hourly_units.items()},
                               "units_turned_away": {sid: [round(x, 2) for x in v] for sid, v in hourly_lost.items()}}
        else:
            for name in DISTRICT_NAMES:
                d = nxt["districts"][name]
                budget = district_budget(d, nxt["economic_index"], rules)
                district_budgets[name] = budget
                draw = min(budget, draw_by_district.get(name, 0.0))
                free_budget = round(budget - draw, 2)                  # what the district's residents still choose freely
                ce = customer_figures(d, rules)["customer_equivalents"]
                weights = {s["id"]: appeal(name, s, adjustments[s["id"]], rules) for s in nxt["stores"]}
                w_out = float(d.get("outside_option_weight", 0.0)) if channels else 0.0
                denom = sum(weights.values()) + w_out
                allocs, outside_amt, unallocated = {}, 0.0, 0.0
                if denom > 0:
                    for sid, w in weights.items():
                        allocs[sid] = round(free_budget * w / denom, 2)
                    outside_amt = round(free_budget * w_out / denom, 2)
                    residual = round(free_budget - sum(allocs.values()) - outside_amt, 2)
                    if any(weights.values()):
                        top = max(weights, key=lambda k: (weights[k], k))
                        allocs[top] = round(allocs[top] + residual, 2)
                    else:
                        outside_amt = round(outside_amt + residual, 2)
                else:
                    unallocated = free_budget
                transfers = {sid: 0.0 for sid in allocs}
                for aid in sorted(solicitations):                        # deterministic order, independent of input order
                    sol = solicitations[aid]
                    if sol["district"] != name or aid not in allocs:
                        continue
                    phi = solicitation_share(sol["spend"], rules)
                    gained = 0.0
                    for sid in sorted(allocs):
                        if sid == aid or allocs[sid] <= 0:
                            continue
                        take = round(allocs[sid] * phi, 2)
                        allocs[sid] = round(allocs[sid] - take, 2)
                        transfers[sid] = round(transfers[sid] - take, 2)
                        gained = round(gained + take, 2)
                    allocs[aid] = round(allocs[aid] + gained, 2)
                    transfers[aid] = round(transfers[aid] + gained, 2)
                    sol_gain[aid] = round(sol_gain[aid] + gained, 2)
                for sid, t in transfers.items():
                    if t < 0:
                        sol_loss[sid] = round(sol_loss[sid] - t, 2)
                pending.append({"name": name, "d": d, "budget": budget, "ce": ce, "allocs": allocs, "transfers": transfers,
                                "outside_amt": outside_amt, "unallocated": unallocated, "turned_away": {}})
        # --- 4b. service capacity cap (v0.6.12): an open store serves at most capacity x (1 + capacity_overload_max)
        #        meals a month, contracted meals first; the free-choice custom it cannot serve is turned away and the
        #        money stays with the residents (spent at home or in other food shops). Off for worlds saved earlier. ---
        cap_enabled = bool(rules.get("service_capacity_cap_enabled", False)) or dayparts
        over_max = float(rules.get("capacity_overload_max", 0.25))
        for s in ([] if dayparts else nxt["stores"]):          # dayparts: the cap was applied hour by hour above
            sid = s["id"]
            c = contract_of.get(sid) if s["status"] == "open" else None
            c_meals = int(c["meals_per_month"]) if c else 0
            free_rev = sum(p["allocs"].get(sid, 0.0) for p in pending)
            free_units = free_rev / s["price"] if s["price"] > 0 else 0.0
            demanded_units[sid] = round(free_units + c_meals, 2)
            if not cap_enabled or s["status"] != "open":
                continue
            max_units = store_capacity(s, rules) * (1.0 + over_max)
            free_cap = max(0.0, max_units - c_meals)
            if free_units > free_cap + 1e-9:
                keep = free_cap / free_units
                lost_total = 0.0
                for p in pending:
                    amt = p["allocs"].get(sid, 0.0)
                    if amt <= 0:
                        continue
                    kept = round(amt * keep, 2)
                    lost = round(amt - kept, 2)
                    p["allocs"][sid] = kept
                    p["turned_away"][sid] = lost
                    lost_total = round(lost_total + lost, 2)
                    if channels:
                        p["outside_amt"] = round(p["outside_amt"] + lost, 2)
                    else:
                        p["unallocated"] = round(p["unallocated"] + lost, 2)
                turned_away[sid] = {"units": round(lost_total / s["price"], 2), "revenue": lost_total}
        for p in pending:
            name, d, budget, ce = p["name"], p["d"], p["budget"], p["ce"]
            allocs, transfers, outside_amt, unallocated = p["allocs"], p["transfers"], p["outside_amt"], p["unallocated"]
            unallocated_total += unallocated
            outside_total += outside_amt
            base_row = {"month": month, "origin": name, "population": d["population"], "customer_equivalents": ce,
                        "economic_index": nxt["economic_index"], "district_index": d["economic_index"],
                        "budget_per_customer_equivalent": rules["budget_per_customer_equivalent"], "district_budget": budget,
                        "channel": "free_choice"}
            for s in nxt["stores"]:
                amt = allocs.get(s["id"], 0.0)
                sales[s["id"]] = round(sales[s["id"]] + amt, 2)
                sales_by_origin[s["id"]][name] = amt
                event["district_flows"].append({**base_row, "destination_store": s["id"],
                                                "share": round(amt / budget, 6) if budget else 0.0, "amount": amt,
                                                "solicitation_transfer": transfers.get(s["id"], 0.0),
                                                "turned_away": p["turned_away"].get(s["id"], 0.0),
                                                "unallocated": unallocated if s["id"] == nxt["stores"][-1]["id"] else 0.0})
            if channels:
                event["district_flows"].append({**base_row, "destination_store": "outside",
                                                "share": round(outside_amt / budget, 6) if budget else 0.0,
                                                "amount": outside_amt, "solicitation_transfer": 0.0, "unallocated": 0.0})
            for cr in contract_rows:                                 # contracted meals, paid by the institution
                if cr["district"] == name:
                    event["district_flows"].append({**base_row, "destination_store": cr["store_id"], "channel": "contract",
                                                    "share": round(cr["revenue"] / budget, 6) if budget else 0.0,
                                                    "amount": cr["revenue"], "solicitation_transfer": 0.0, "unallocated": 0.0})
        event["market_total_budget"] = round(sum(district_budgets.values()), 2)
        event["turned_away"] = {"units": round(sum(t["units"] for t in turned_away.values()), 2),
                                "revenue": round(sum(t["revenue"] for t in turned_away.values()), 2)}
        event["contract_substitution"] = {
            "share": sub_share, "meals": sum(r["meals"] for r in contract_rows),
            "draw": round(sum(r["draw"] for r in contract_rows), 2),
            "new_demand": round(sum(r["new_demand"] for r in contract_rows), 2),
            "saving": round(sum(r["saving"] for r in contract_rows), 2),
            "by_district": {k: v for k, v in draw_by_district.items() if v}, "rows": contract_rows}
        event["outside_spending"] = round(outside_total, 2)
        event["unallocated_budget"] = round(unallocated_total, 2)

        # --- 5. financial ledger (cash accounting; spending was already deducted in step 3) ---
        cost_idx = resolve_cost_index(nxt, adjudication, rules)          # v0.8: {"food", "wages"}; 1.0 / 1.0 unless enabled
        cost_idx_on = bool(rules.get("env_cost_index_enabled"))
        if cost_idx_on:
            nxt["cost_index"] = {"food": cost_idx["food"], "wages": cost_idx["wages"]}
            event["cost_index_applied"] = dict(cost_idx)
        district_revenue_total = 0.0
        for s in nxt["stores"]:
            closed = s["status"] != "open"
            district_rev = round(sales[s["id"]], 2)
            district_revenue_total += district_rev
            c = contract_of.get(s["id"]) if not closed else None
            contract_meals = int(c["meals_per_month"]) if c else 0
            contract_rev = round(contract_meals * s["price"] * (1.0 - float(c["discount"])), 2) if c else 0.0
            rev = round(district_rev + contract_rev, 2)
            units = round(district_rev / s["price"] + contract_meals, 2) if s["price"] > 0 else 0.0
            rates = store_cost_rates(s, rules)                   # v0.7: per-store rates; legacy = variable_cost_rate
            food_cost = round(rev * rates["food_cost_rate"] * cost_idx["food"], 2)
            packaging_cost = round(rev * rates["packaging_cost_rate"] * cost_idx["food"], 2)
            other_cost = round(rev * rates["other_operating_cost_rate"], 2)
            variable_cost = round(food_cost + packaging_cost + other_cost, 2)
            wages = 0.0 if closed else round(store_wages(s, rules) * cost_idx["wages"], 2)
            rent = 0.0 if closed else store_occupancy_cost(s, rules)
            utilities = 0.0 if closed else store_utilities(s, rules)       # v0.7.2 dayparts: per open hour; legacy 0
            operating_profit = round(rev - variable_cost - wages - rent - utilities, 2)
            investment = round(cash_spent[s["id"]], 2)
            net_profit = round(operating_profit - investment, 2)
            s["cash"] = round(s["cash"] + operating_profit, 2)
            if abs(s["cash"] - (opening_cash[s["id"]] + net_profit - acquisition_paid[s["id"]] + sale_proceeds[s["id"]])) > 0.011:
                raise AssertionError(f"Cash identity violated for {s['id']}")
            s["last_revenue"], s["last_units"], s["last_profit"] = rev, units, net_profit
            s["cumulative_profit"] = round(s["cumulative_profit"] + net_profit, 2)
            s["marketing_this_month"] = 0.0
            s["in_overdraft"] = s["cash"] < 0
            s["last_sales_by_origin"] = sales_by_origin[s["id"]]
            if cap_enabled:
                s["last_units_demanded"], s["last_turned_away"] = demanded_units[s["id"]], turned_away[s["id"]]["units"]
            if dayparts:
                s["last_hourly_units"] = [round(x, 2) for x in hourly_units[s["id"]]]
                s["last_hourly_turned_away"] = [round(x, 2) for x in hourly_lost[s["id"]]]
            if not closed:
                if sol_spend[s["id"]]:                               # solicitation annoys residents: reputation cost
                    rep_cost[s["id"]] = solicitation_reputation_cost(sol_spend[s["id"]], rules)
                    s["reputation"] = round(max(rules["reputation_min"], s["reputation"] - rep_cost[s["id"]]), 4)
                capacity = store_capacity(s, rules)
                load = (demanded_units[s["id"]] if cap_enabled else units) / capacity if capacity > 0 else 0.0
                target = 1.0 if load <= 1.0 else max(rules["reputation_min"], 1.0 - rules["overload_penalty"] * (load - 1.0))
                s["reputation"] = round(clamp(s["reputation"] + rules["reputation_speed"] * (target - s["reputation"]),
                                              rules["reputation_min"], rules["reputation_max"]), 4)
            else:
                load = 0.0
            limit = nxt.get("bankruptcy_limit")
            if limit is not None and s["status"] == "open" and s["cash"] < -float(limit):
                s["status"], s["closed_month"] = "closed", month
                event["failures"].append({"type": "bankruptcy", "agent_id": s["id"], "cash": s["cash"],
                                          "bankruptcy_limit": limit,
                                          "reason": "Ending cash below -bankruptcy_limit; store closed from next month"})
                event["closures"].append({"store_id": s["id"], "district": s["district"], "month": month, "cash": s["cash"],
                                          "note": f"{s['id']} ({district_label(s['district'], rules)}) closed: its cash fell below -{float(limit):,.0f}"})
            ex = executed_by_id.get(s["id"], {})
            ex_action = ex.get("executed_action", hold_action)
            action_text = (f"{ex_action['description']} [{describe_effects(ex_action['effects'], rules)}]"
                           if ex.get("status") == "executed" else
                           f"{ex.get('status', 'n/a')}: {ex.get('proposed', {}).get('action', '')}")
            row = {"month": month, "store_id": s["id"], "district": s["district"], "status": s["status"],
                   "price": s["price"], "units_sold": units, "revenue": rev, "variable_cost": variable_cost,
                   "food_cost": food_cost, "packaging_cost": packaging_cost, "other_operating_cost": other_cost,
                   "occupancy_cost": rent,
                   "wages": wages, "rent": rent, "investment": investment, "operating_profit": operating_profit,
                   "net_profit": net_profit, "opening_cash": opening_cash[s["id"]], "ending_cash": s["cash"],
                   "employees": s["employees"], "opening_hours": s.get("opening_hours", rules["opening_hours_default"]),
                   "quality": s["quality"], "reputation": s["reputation"],
                   "service_load": round(load, 4), "in_overdraft": s["in_overdraft"],
                   "units_demanded": demanded_units[s["id"]], "units_turned_away": turned_away[s["id"]]["units"],
                   "revenue_turned_away": turned_away[s["id"]]["revenue"],
                   "advertising_spend": ad_spend[s["id"]], "solicitation_spend": sol_spend[s["id"]],
                   "solicitation_gain": sol_gain[s["id"]], "solicitation_loss": sol_loss[s["id"]],
                   "contract_revenue": contract_rev, "contract_meals": contract_meals,
                   "acquisition_paid": acquisition_paid[s["id"]], "sale_proceeds": sale_proceeds[s["id"]],
                   "owner": s.get("owner", s["id"]),
                   "action_executed": action_text[:200], "action_status": ex.get("status", ""),
                   **({"food_cost_index": cost_idx["food"], "wage_index": cost_idx["wages"]} if cost_idx_on else {}),
                   **({"utilities": utilities, "open_from": store_open_from(s, rules),
                       "open_to": (24 if s.get("opening_hours", 0) >= 24 and store_open_from(s, rules) == 0
                                   else (store_open_from(s, rules) + int(s.get("opening_hours", rules["opening_hours_default"]))) % 24),
                       "staffed_hours_per_day": round(staffed_hours_per_day(s, rules), 2) if not closed else 0.0} if dayparts else {})}
            event["ledger"].append(row)
            if int(rules.get("report_version", 1)) >= 2:          # v0.7: the private report reads last month's books
                s["last_ledger"] = {k: v for k, v in row.items() if k not in ("action_executed",)}
            s["history"].append({"month": month, "proposed": ex.get("proposed"), "status": ex.get("status"),
                                 "executed_action": ex_action, "action_text": action_text[:200],
                                 "price": s["price"], "employees": s["employees"],
                                 "opening_hours": s.get("opening_hours", rules["opening_hours_default"]),
                                 "quality": s["quality"],
                                 "revenue": rev, "units_sold": units, "net_profit": net_profit, "cash": s["cash"],
                                 "reputation": s["reputation"],
                                 **({"awareness": dict(s.get("awareness") or {})} if rules.get("market_channels_enabled") else {}),
                                 **({"open_from": store_open_from(s, rules), "utilities": utilities} if dayparts else {})})
            for k in ("revenue", "variable_cost", "wages", "rent", "investment", "net_profit"):
                nxt["ledger_totals"][k] = round(nxt["ledger_totals"][k] + row[k], 2)
            if dayparts:
                nxt["ledger_totals"]["utilities"] = round(nxt["ledger_totals"].get("utilities", 0.0) + utilities, 2)

        event["total_population"] = pop_after_env
        event["total_revenue"] = round(sum(r["revenue"] for r in event["ledger"]), 2)
        event["district_revenue"] = round(district_revenue_total, 2)
        event["contract_revenue_total"] = round(sum(r["contract_revenue"] for r in event["ledger"]), 2)
        event["conservation_check"] = {
            "sum_district_budgets": round(sum({f["origin"]: f["district_budget"] for f in event["district_flows"]}.values()), 2),
            "sum_flows": round(sum(f["amount"] for f in event["district_flows"]), 2),
            "sum_store_revenue": event["district_revenue"], "contract_revenue": event["contract_revenue_total"],
            "outside_spending": event["outside_spending"], "unallocated": event["unallocated_budget"],
            "contract_draw": event["contract_substitution"]["draw"],
            "contract_new_demand": event["contract_substitution"]["new_demand"],
            "contract_saving": event["contract_substitution"]["saving"]}
        event["store_month_detail"] = {sid: {"advertising_spend": ad_spend[sid], "solicitation_spend": sol_spend[sid],
                                             "solicitation_gain": sol_gain[sid], "solicitation_loss": sol_loss[sid],
                                             "reputation_cost": rep_cost[sid], "awareness_gains": awareness_gains.get(sid, {})}
                                       for sid in sales}
        event["settlement"] = build_settlement(nxt, before_stores, start_districts, snapshot, event, rules)
        model_text = adjudication["public_explanation"]
        if rules.get("environment_announcement_style", "free") == "descriptive":
            report = status_report(event, nxt)
            filtered = bool(ADVICE_PATTERN.search(model_text))
            final_text = report if filtered else f"{report} Environment note: {model_text}"
        else:
            report, filtered, final_text = None, False, model_text
        event["public_explanation_final"] = final_text
        event["environment_text_filtered"] = filtered
        event["status_report"] = report
        nxt["announcements"].append({"month": month, "economic_index": new_idx, "total_population": pop_after_env,
                                     "public_explanation": final_text})
        nxt["history"].append({"month": month, "total_revenue": event["total_revenue"], "economic_index": new_idx,
                               "total_population": pop_after_env,
                               "customer_equivalents": round(sum(customer_figures(nxt["districts"][n], rules)["customer_equivalents"]
                                                                 for n in DISTRICT_NAMES), 2),
                               "market_budget": event["market_total_budget"], "outside_spending": event["outside_spending"]})
        nxt.pop("demographics_this_month", None)
        nxt.pop("awareness_this_month", None)
        event["public_bulletin"] = self.build_bulletin(nxt, snapshot, adjudication, event)
        return nxt, event

    @staticmethod
    def build_bulletin(world: dict, snapshot: dict, adjudication: dict, event: dict) -> dict:
        """ONE public message; the identical object is delivered to every mailbox."""
        return {"month": event["month"], "phase": "end_of_month",
                "public_explanation": event.get("public_explanation_final", adjudication["public_explanation"]),
                "environment_source": adjudication.get("source"),
                "economic_index": world["economic_index"],
                "macro_shock": event["shocks_applied"]["macro"],
                "exogenous_events": snapshot["exogenous_events"],
                "district_shocks": event["shocks_applied"]["districts"],
                "districts": {n: {"population": d["population"], "economic_index": d["economic_index"]}
                              for n, d in world["districts"].items()},
                "total_population": event["total_population"],
                "population_accounting": event["population_accounting"],
                "executed_actions": [{"agent_id": r["agent_id"], "proposed": r["proposed"], "status": r["status"],
                                      "executed_action": r["executed_action"], "reason": r["reason"]}
                                     for r in event["executed_actions"]],
                "store_results": event["ledger"],
                "settlement": event.get("settlement"),
                "market_total_revenue": event["total_revenue"],
                "disclaimer": "Synthetic simulation; environment-model shocks are assumptions, not ground truth."}


def _field(unit: str, before, after, sources=None, nd: int = 4) -> dict:
    delta = round(after - before, nd) if isinstance(before, (int, float)) and isinstance(after, (int, float)) else None
    return {"unit": unit, "before": before, "delta": delta, "after": after, "sources": sources or []}


def build_settlement(world: dict, before_stores: dict, start_districts: dict, snapshot: dict, event: dict,
                     rules: dict) -> dict:
    """Month-end structured settlement: every store field and every town field as before -> delta -> after,
    with its unit and the source of the change (plan approved by the environment, environment shock, external
    event, or engine dynamics). The engine is the only writer; this is its itemised receipt."""
    bands = rules["age_bands"]
    hours_default = rules["opening_hours_default"]
    exec_by = {r["agent_id"]: r for r in event["executed_actions"]}
    ledger = {r["store_id"]: r for r in event["ledger"]}
    detail_all = event.get("store_month_detail") or {}
    aw_before_all = world.get("awareness_this_month") or {}
    channels = bool(rules.get("market_channels_enabled"))
    stores = {}
    for s in world["stores"]:
        b, ex, row = before_stores.get(s["id"], s), exec_by.get(s["id"], {}), ledger[s["id"]]
        detail = detail_all.get(s["id"], {})
        executed = ex.get("status") == "executed"
        eff = (ex.get("executed_action") or {}).get("effects", {}) if executed else {}

        def plan(effect_text: str) -> list:
            return [{"kind": "plan", "text": str(ex.get("proposed", {}).get("action", ""))[:160],
                     "approved_by": "environment", "effect": effect_text}]

        b_hours = b.get("opening_hours", hours_default)
        a_hours = s.get("opening_hours", hours_default)
        cap_b = round(store_capacity(b, rules), 2)
        cap_a = round(store_capacity(s, rules), 2)
        rep_delta = round(s["reputation"] - b["reputation"], 4)
        stores[s["id"]] = {
            "employees": _field("people", b["employees"], s["employees"],
                                plan(f"employees_delta {eff['employees_delta']:+d}") if eff.get("employees_delta") else []),
            "opening_hours": _field("hours/day", b_hours, a_hours,
                                    plan(f"hours_delta {eff['hours_delta']:+d}") if eff.get("hours_delta") else []),
            **({"open_from": _field("hour", b.get("open_from", rules.get("open_from_default", 10)), s.get("open_from", rules.get("open_from_default", 10)),
                                    plan(f"open {int(eff['open_from']):02d}-{int(eff.get('open_to', 0)):02d}") if eff.get("open_from") is not None else [])}
               if dayparts_enabled(rules) else {}),
            "price": _field("money/meal", b["price"], s["price"],
                            plan(f"price -> {eff.get('price')}") if eff.get("price") is not None and eff.get("price") != b["price"] else [], 2),
            "quality": _field("index", b["quality"], s["quality"],
                              plan(f"quality_delta +{eff['quality_delta']} (spend {eff.get('one_off_spend', 0):.0f})")
                              if eff.get("quality_delta") else []),
            "reputation": _field("index", b["reputation"], s["reputation"],
                                 ([{"kind": "engine", "rule": f"service load {row['service_load']:.2f}: above 1.0 the "
                                                               f"reputation falls, below 1.0 it recovers"}] if rep_delta else [])
                                 + ([{"kind": "plan", "effect": f"solicitation reputation cost -{detail['reputation_cost']}"}]
                                    if detail.get("reputation_cost") else [])),
            "service_capacity": _field("meals/month", cap_b, cap_a,
                                       [{"kind": "derived", "from": ("staff on duty by hour x meals per staffed hour" if dayparts_enabled(rules)
                                                                     else "employees x meals per employee x hours/default")}]
                                       if round(cap_a - cap_b, 2) else [], 2),
            "appeal_bonus_this_month": {"unit": "index", "value": ex.get("attractiveness_adjustment", 0.0),
                                        "sources": [{"kind": "environment", "effect": "attractiveness_adjustment (this month only)"}]
                                        if ex.get("attractiveness_adjustment") else []},
            "cash": _field("money", b["cash"], s["cash"],
                           [{"kind": "engine", "item": "operating_profit", "amount": row["operating_profit"]}]
                           + ([{"kind": "plan", "item": "investment", "amount": -round(row["investment"] - row.get("advertising_spend", 0.0)
                                                                                       - row.get("solicitation_spend", 0.0), 2)}]
                              if row["investment"] - row.get("advertising_spend", 0.0) - row.get("solicitation_spend", 0.0) > 0.004 else [])
                           + ([{"kind": "plan", "item": "advertising", "amount": -row["advertising_spend"]}] if row.get("advertising_spend") else [])
                           + ([{"kind": "plan", "item": "solicitation", "amount": -row["solicitation_spend"]}] if row.get("solicitation_spend") else [])
                           + ([{"kind": "plan", "item": "acquisition", "amount": -row["acquisition_paid"]}] if row.get("acquisition_paid") else [])
                           + ([{"kind": "acquisition", "item": "sale proceeds", "amount": row["sale_proceeds"]}] if row.get("sale_proceeds") else []), 2),
            "status": {"unit": "state", "before": b["status"], "after": s["status"]},
            "owner": {"unit": "id", "before": b.get("owner", b["id"]), "after": s.get("owner", s["id"]),
                      "sources": [{"kind": "acquisition", "note": a["note"]} for a in event.get("acquisitions", []) if a["target"] == s["id"]]},
            "contract": next(({"institution": c["institution"], "meals_per_month": c["meals_per_month"], "discount": c["discount"],
                               "until_month": c["end_month"]} for c in (world.get("contracts") or {}).values() if c["store_id"] == s["id"]), None),
            "contract_result": ex.get("contract_result"),
            "plan_outcome": {"status": ex.get("status"), "reason": str(ex.get("reason", ""))[:200]},
            "flows": {k: row.get(k, 0.0) for k in ("units_sold", "units_demanded", "units_turned_away", "revenue",
                                                   "variable_cost", "wages", "rent",
                                                   "operating_profit", "investment", "net_profit", "service_load",
                                                   "advertising_spend", "solicitation_spend", "solicitation_gain",
                                                   "solicitation_loss", "contract_revenue", "contract_meals",
                                                   "acquisition_paid", "sale_proceeds")},
            "revenue_by_customer_district": dict(s.get("last_sales_by_origin") or {}),
        }
        if channels:
            aw_pre = aw_before_all.get(s["id"]) or b.get("awareness") or {}
            gains = detail.get("awareness_gains") or {}
            ad = eff.get("advertising") if isinstance(eff.get("advertising"), dict) else None
            aw = {}
            for n in DISTRICT_NAMES:
                pre = float(aw_pre.get(n, rules["awareness_initial"]))
                post_decay = float((b.get("awareness") or {}).get(n, pre))
                src = []
                if round(post_decay - pre, 4):
                    src.append({"kind": "engine", "rule": "awareness fades toward its initial level", "effect": round(post_decay - pre, 4)})
                if gains.get(n):
                    src.append({"kind": "plan", "text": str(ex.get("proposed", {}).get("action", ""))[:160],
                                "approved_by": "environment",
                                "effect": f"advertising {ad['district'] if ad else n} spend {ad['spend'] if ad else 0:.0f}: +{gains[n]}"})
                aw[n] = _field("index", pre, float(s["awareness"][n]), src)
            stores[s["id"]]["awareness"] = aw
    macro = event["shocks_applied"]["macro"]
    town = {"economic_index": _field("index", macro["economic_index_before"], world["economic_index"],
                                     [{"kind": "environment", "effect": f"macro multiplier {macro['multiplier_requested']}"}]
                                     if macro["economic_index_after"] != macro["economic_index_before"] else []),
            "districts": {}}
    demo = snapshot.get("demographics", {})
    budgets = {f["origin"]: f["district_budget"] for f in event["district_flows"]}
    outside = {f["origin"]: f["amount"] for f in event["district_flows"] if f["destination_store"] == "outside"}
    captured = {}
    for f in event["district_flows"]:
        if f["destination_store"] != "outside" and f.get("channel", "free_choice") != "contract":
            captured[f["origin"]] = round(captured.get(f["origin"], 0.0) + f["amount"], 2)
    drawn = (event.get("contract_substitution") or {}).get("by_district", {})
    ce_total = {"before": 0.0, "after": 0.0}
    conservation_ok = True
    for name in DISTRICT_NAMES:
        d, st = world["districts"][name], start_districts[name]
        sh = event["shocks_applied"]["districts"][name]
        base = (demo.get(name) or {}).get("flows_at_start_of_month", {}) or {}
        exo: dict = {}
        for ev in snapshot["exogenous_events"]:
            if ev.get("type") == "population_change" and ev.get("district") == name:
                exo[ev.get("age_band", "age_15_64")] = exo.get(ev.get("age_band", "age_15_64"), 0) + int(ev.get("applied_delta", 0))
        cf_b, cf_a = customer_figures(st, rules), customer_figures(d, rules)
        ce_total["before"] += cf_b["customer_equivalents"]
        ce_total["after"] += cf_a["customer_equivalents"]
        flows = {"births": int(base.get("births", 0)), "deaths": int(base.get("deaths", 0)),
                 "deaths_by_band": base.get("deaths_by_band", {}),
                 "aging_5": int(base.get("aging_5", 0)), "aging_15": int(base.get("aging_15", 0)),
                 "aging_65": int(base.get("aging_65", 0)),
                 "migration_exogenous": exo, "migration_environment": sh.get("migration_applied", {}),
                 "births_environment": int(sh.get("births_added", 0)), "deaths_environment": int(sh.get("deaths_added", 0))}
        expected = (st["population"] + flows["births"] - flows["deaths"] + sum(exo.values())
                    + sum(flows["migration_environment"].values()) + flows["births_environment"] - flows["deaths_environment"])
        ok = expected == d["population"]
        conservation_ok = conservation_ok and ok
        src_pop = []
        if flows["births"] or flows["deaths"]:
            src_pop.append({"kind": "engine", "rule": "baseline births and deaths"})
        if exo:
            src_pop.append({"kind": "external_event", "migration": exo})
        if flows["migration_environment"] or flows["births_environment"] or flows["deaths_environment"]:
            src_pop.append({"kind": "environment", "flows": {k: flows[k] for k in ("migration_environment", "births_environment", "deaths_environment")}})
        town["districts"][name] = {
            "population": _field("people", st["population"], d["population"], src_pop, 0),
            "by_age": {b: _field("people", st["age"][b], d["age"][b], [], 0) for b in bands},
            "flows": flows,
            "potential_customers": _field("people", cf_b["potential_customers"], cf_a["potential_customers"], [], 0),
            "customer_equivalents": _field("customer-equivalents", cf_b["customer_equivalents"], cf_a["customer_equivalents"], [], 2),
            "district_index": _field("index", st["economic_index"], d["economic_index"],
                                     ([{"kind": "external_event", "effect": f"district demand x {ev['multiplier']}"}
                                       for ev in snapshot["exogenous_events"]
                                       if ev.get("type") == "district_demand_change" and ev.get("district") == name]
                                      + ([{"kind": "environment", "effect": f"demand multiplier {sh['demand_multiplier_applied']}"}]
                                         if sh["demand_multiplier_applied"] != 1.0 else []))
                                     if d["economic_index"] != st["economic_index"] else []),
            "budget": {"unit": "money/month", "value": budgets.get(name, 0.0)},
            "spent_at_restaurants": {"unit": "money/month", "value": captured.get(name, 0.0)},
            "spent_elsewhere": {"unit": "money/month", "value": outside.get(name, 0.0)},
            "eaten_on_contract": {"unit": "money/month", "value": drawn.get(name, 0.0)},
            "conservation_ok": ok,
        }
    town["customer_equivalents"] = _field("customer-equivalents", round(ce_total["before"], 2), round(ce_total["after"], 2), [], 2)
    town["restaurants"] = {"opened": [e["store_id"] for e in event.get("entries", [])],
                           "closed": [c["store_id"] for c in event.get("closures", [])],
                           "operating": sum(1 for s in world["stores"] if s["status"] == "open"), "total": len(world["stores"]),
                           "acquisitions": [{"target": a["target"], "buyer_owner": a["buyer_owner"], "seller_owner": a["seller_owner"],
                                             "price": a["price"]} for a in event.get("acquisitions", [])],
                           "owners": sorted({s.get("owner", s["id"]) for s in world["stores"] if s["status"] == "open"})}
    town["contracts"] = {"awarded": [{"institution": a["institution"], "store_id": a["store_id"], "discount": a["discount"],
                                      "until_month": a["end_month"]} for a in event.get("contract_awards", [])],
                         "ended": [{"institution": c["institution"], "store_id": c["store_id"]} for c in event.get("contracts_ended", [])],
                         "active": len(world.get("contracts") or {}),
                         "revenue": event.get("contract_revenue_total", 0.0),
                         "meals": (event.get("contract_substitution") or {}).get("meals", 0),
                         "drawn_from_free_custom": (event.get("contract_substitution") or {}).get("draw", 0.0),
                         "saving_to_members": (event.get("contract_substitution") or {}).get("saving", 0.0)}
    town["market_budget"] = {"unit": "money/month", "value": event["market_total_budget"]}
    town["spent_at_restaurants"] = {"unit": "money/month", "value": event["total_revenue"]}
    town["spent_elsewhere"] = {"unit": "money/month", "value": event.get("outside_spending", 0.0)}
    town["unallocated_budget"] = {"unit": "money/month", "value": event["unallocated_budget"]}
    town["spent_at_restaurants"]["value"] = event.get("district_revenue", event["total_revenue"])
    town["contract_revenue"] = {"unit": "money/month", "value": event.get("contract_revenue_total", 0.0)}
    town["conservation"] = {"population_ok": conservation_ok,
                            "revenue_ok": abs(event["conservation_check"]["sum_store_revenue"] + event.get("outside_spending", 0.0)
                                              + event["unallocated_budget"]
                                              + event["conservation_check"].get("contract_draw", 0.0)
                                              - event["conservation_check"]["sum_district_budgets"]) < 0.05}
    return {"stores": stores, "town": town}


def settlement_rows(month: int, settlement: dict) -> tuple[list[dict], list[dict]]:
    """Flatten a settlement into long-format CSV rows: (state_deltas rows, population rows)."""
    deltas, population = [], []

    def src_text(sources: list) -> str:
        parts = []
        for x in sources or []:
            parts.append("; ".join(f"{k}={v}" for k, v in x.items()))
        return " | ".join(parts)[:300]

    for sid, fields in settlement["stores"].items():
        for fname, f in fields.items():
            if isinstance(f, dict) and "before" in f and f.get("delta") is not None:
                deltas.append({"month": month, "entity": sid, "field": fname, "unit": f["unit"], "before": f["before"],
                               "delta": f["delta"], "after": f["after"], "sources": src_text(f.get("sources"))})
        for n, f in (fields.get("awareness") or {}).items():
            if f.get("delta"):
                deltas.append({"month": month, "entity": sid, "field": f"awareness_{n}", "unit": f["unit"], "before": f["before"],
                               "delta": f["delta"], "after": f["after"], "sources": src_text(f.get("sources"))})
    town = settlement["town"]
    deltas.append({"month": month, "entity": "town", "field": "economic_index", "unit": "index",
                   "before": town["economic_index"]["before"], "delta": town["economic_index"]["delta"],
                   "after": town["economic_index"]["after"], "sources": src_text(town["economic_index"]["sources"])})
    deltas.append({"month": month, "entity": "town", "field": "customer_equivalents", "unit": "customer-equivalents",
                   "before": town["customer_equivalents"]["before"], "delta": town["customer_equivalents"]["delta"],
                   "after": town["customer_equivalents"]["after"], "sources": ""})
    for name, d in town["districts"].items():
        for fname in ("population", "potential_customers", "customer_equivalents", "district_index"):
            f = d[fname]
            deltas.append({"month": month, "entity": name, "field": fname, "unit": f["unit"], "before": f["before"],
                           "delta": f["delta"], "after": f["after"], "sources": src_text(f.get("sources"))})
        fl = d["flows"]
        for band, f in d["by_age"].items():
            population.append({"month": month, "district": name, "age_band": band, "before": f["before"],
                               "births": fl["births"] if band == "age_0_4" else 0,
                               "deaths": int((fl.get("deaths_by_band") or {}).get(band, 0)),
                               "aging_in": {"age_5_14": fl["aging_5"], "age_15_64": fl["aging_15"], "age_65_plus": fl["aging_65"]}.get(band, 0),
                               "aging_out": {"age_0_4": fl["aging_5"], "age_5_14": fl["aging_15"], "age_15_64": fl["aging_65"]}.get(band, 0),
                               "migration_exogenous": int(fl["migration_exogenous"].get(band, 0)),
                               "migration_environment": int(fl["migration_environment"].get(band, 0)),
                               "births_environment": fl["births_environment"] if band == "age_0_4" else 0,
                               "deaths_environment": fl["deaths_environment"] if band == "age_65_plus" else 0,
                               "after": f["after"]})
        population.append({"month": month, "district": name, "age_band": "total", "before": d["population"]["before"],
                           "births": fl["births"], "deaths": fl["deaths"], "aging_in": 0, "aging_out": 0,
                           "migration_exogenous": sum(fl["migration_exogenous"].values()),
                           "migration_environment": sum(fl["migration_environment"].values()),
                           "births_environment": fl["births_environment"], "deaths_environment": fl["deaths_environment"],
                           "after": d["population"]["after"]})
    return deltas, population


def settlement_summary_lines(settlement: dict) -> list[str]:
    """Compact console view of the month-end settlement."""
    lines = []
    for sid, f in settlement["stores"].items():
        def arrow(name, fmt="{}"):
            x = f[name]
            return fmt.format(x["before"]) if x["delta"] in (0, 0.0, None) else f"{fmt.format(x['before'])}->{fmt.format(x['after'])}"
        extra = ""
        if f["flows"].get("advertising_spend"):
            extra += f" | ads {f['flows']['advertising_spend']:,.0f}"
        if f["flows"].get("solicitation_spend"):
            extra += f" | solicit {f['flows']['solicitation_spend']:,.0f} (+{f['flows']['solicitation_gain']:,.0f})"
        if f["flows"].get("solicitation_loss"):
            extra += f" | lost to solicitation {f['flows']['solicitation_loss']:,.0f}"
        if f["plan_outcome"]["status"] not in ("executed", None):
            extra += f" | plan {f['plan_outcome']['status']}"
        if "open_from" in f:
            extra += f" | open from {arrow('open_from')}h"
        lines.append(f"    {sid}: staff {arrow('employees')} | hours {arrow('opening_hours')} | price {arrow('price')} | "
                     f"quality {arrow('quality', '{:.3f}')} | reputation {arrow('reputation', '{:.3f}')} | "
                     f"cash {f['cash']['before']:,.0f}->{f['cash']['after']:,.0f} | load {f['flows']['service_load']:.2f}{extra}")
    t = settlement["town"]
    pop_b = sum(d["population"]["before"] for d in t["districts"].values())
    pop_a = sum(d["population"]["after"] for d in t["districts"].values())
    births = sum(d["flows"]["births"] + d["flows"]["births_environment"] for d in t["districts"].values())
    deaths = sum(d["flows"]["deaths"] + d["flows"]["deaths_environment"] for d in t["districts"].values())
    exo = sum(sum(d["flows"]["migration_exogenous"].values()) for d in t["districts"].values())
    env = sum(sum(d["flows"]["migration_environment"].values()) for d in t["districts"].values())
    lines.append(f"    town: population {pop_b}->{pop_a} (births {births}, deaths {deaths}, external {exo:+d}, "
                 f"environment {env:+d}) | customer-equivalents {t['customer_equivalents']['before']:,.1f}->"
                 f"{t['customer_equivalents']['after']:,.1f} | market budget {t['market_budget']['value']:,.0f}"
                 + (f" (restaurants {t['spent_at_restaurants']['value']:,.0f}, elsewhere {t['spent_elsewhere']['value']:,.0f})"
                    if t.get("spent_elsewhere", {}).get("value") else "")
                 + f" | index {t['economic_index']['before']}->{t['economic_index']['after']} | "
                 f"conservation {'ok' if t['conservation']['population_ok'] and t['conservation']['revenue_ok'] else 'VIOLATED'}")
    return lines


def apply_month(world: dict, proposals: list[dict], adjudication: dict, scenario: dict | None = None):
    """Compatibility wrapper around WorldEngine (begin_month + settle). Accepts legacy proposals."""
    engine = WorldEngine()
    nxt, snapshot = engine.begin_month(world, scenario)
    normalized = []
    for p in proposals:
        if "action_type" in p and "action" in p:
            normalized.append(p)
        else:
            prop, _ = validate_proposal(p, p.get("agent_id", p.get("store_id")), snapshot["month"])
            normalized.append(prop.to_dict())
    return engine.settle(nxt, snapshot, normalized, adjudication)


def broadcast(event: dict) -> dict:
    return event["public_bulletin"]


# ============================================================================================
# 4. LLM client (OpenAI-compatible, stdlib only) and deterministic mocks
# ============================================================================================
class LLMCallError(RuntimeError):
    def __init__(self, message: str, record: dict | None = None):
        super().__init__(message)
        self.record = record or {}


class OpenAICompatible:
    """POST /chat/completions with timeout, bounded retries, JSON extraction and usage accounting."""

    def __init__(self, model: str, base_url: str, api_key: str, timeout: float = 60.0, max_retries: int = 2,
                 temperature: float = 0.2, max_tokens: int = 900, backoff_seconds: float = 1.0,
                 opener: Callable | None = None, sleep: Callable | None = None, json_mode: bool = False,
                 extra: dict | None = None, reasoning_effort: str | None = None, schema: dict | None = None,
                 schema_name: str = "adjudication", prices: dict | None = None, budget_usd: float | None = None):
        """v0.7: ``reasoning_effort`` switches the client to 'reasoning chat' mode for a reasoning model reached through
        chat completions (e.g. openai/gpt-6.1-sol via OpenRouter): no temperature, ``max_completion_tokens`` instead of
        ``max_tokens``, ``reasoning_effort`` sent, a strict ``response_format`` JSON schema when ``schema`` is set, cached
        and reasoning tokens, a cost estimate and an optional spending budget (as in OpenAIResponses)."""
        if not model:
            raise ValueError("Missing model name (use --role-model/--env-model or ROLE_MODEL/ENV_MODEL)")
        if not api_key:
            raise ValueError("Missing API key: set the OPENAI_API_KEY environment variable")
        if reasoning_effort is not None and reasoning_effort not in REASONING_EFFORTS:
            raise ValueError(f"reasoning effort must be one of {REASONING_EFFORTS}")
        self.model, self.base_url, self.api_key = model, base_url.rstrip("/"), api_key
        self.timeout, self.max_retries = float(timeout), int(max_retries)
        self.temperature = None if reasoning_effort is not None else temperature
        self.max_tokens, self.backoff, self.json_mode = max_tokens, backoff_seconds, json_mode
        self.extra = dict(extra or {})     # extra request fields, e.g. chat_template_kwargs for Qwen3 reasoning
        self.reasoning_effort, self.schema, self.schema_name = reasoning_effort, schema, schema_name
        self.prices = prices if prices is not None else (MODEL_PRICES_PER_M.get(model) or MODEL_PRICES_PER_M.get(str(model).split("/")[-1]))
        self.budget_usd = float(budget_usd) if budget_usd is not None else None
        self.api = "chat_reasoning" if reasoning_effort is not None else "chat"
        self._opener = opener or urlopen
        self._sleep = sleep or time.sleep
        self.prompt_log: Path | None = None   # set by simulate(): exact messages of every attempt -> prompts.jsonl
        self.stats = {"calls": 0, "attempts": 0, "successes": 0, "failures": 0,
                      "prompt_tokens": 0, "completion_tokens": 0, "latency_seconds": 0.0}
        if reasoning_effort is not None:
            self.stats.update({"cached_tokens": 0, "reasoning_tokens": 0, "cost_usd_estimate": 0.0, "cost_usd_reported": 0.0,
                               "budget_usd": self.budget_usd, "budget_exhausted": False, "api": self.api,
                               "reasoning_effort": reasoning_effort})

    @property
    def strict_schema(self) -> bool:
        return self.reasoning_effort is not None

    def payload(self, system: str, user: Any) -> dict:
        messages = [{"role": "system", "content": system}, {"role": "user", "content": json.dumps(user, ensure_ascii=False)}]
        if self.reasoning_effort is not None:
            out = {"model": self.model, "messages": messages, "max_completion_tokens": self.max_tokens,
                   "reasoning_effort": self.reasoning_effort}
            if "openrouter.ai" in self.base_url:          # OpenRouter returns the billed cost when asked
                out["usage"] = {"include": True}
        else:
            out = {"model": self.model, "temperature": self.temperature, "max_tokens": self.max_tokens, "messages": messages}
        out.update(self.extra)
        if self.schema is not None:
            out["response_format"] = {"type": "json_schema", "json_schema": {"name": self.schema_name, "strict": True, "schema": self.schema}}
        elif self.json_mode:
            out["response_format"] = {"type": "json_object"}
        return out

    def json(self, system: str, user: Any, context: dict | None = None):
        """Return (parsed_json_object, call_record). Raises LLMCallError after max_retries+1 attempts.
        ``context`` (who / which month) only labels the prompt log."""
        record = {"model": self.model, "attempts": []}
        messages = None
        self.stats["calls"] += 1
        for attempt in range(1, self.max_retries + 2):
            att: dict[str, Any] = {"attempt": attempt}
            t0 = time.perf_counter()
            if self.budget_usd is not None and self.stats.get("cost_usd_estimate", 0.0) >= self.budget_usd:
                self.stats["budget_exhausted"] = True
                self.stats["failures"] += 1
                record["status"] = "budget_exhausted"
                raise LLMCallError(f"API budget exhausted: estimated spend {self.stats['cost_usd_estimate']:.4f} USD "
                                   f">= budget {self.budget_usd:.2f} USD; no request sent", record)
            self.stats["attempts"] += 1
            try:
                payload_out = self.payload(system, user)
                messages = payload_out["messages"]
                req = Request(self.base_url + "/chat/completions", data=json.dumps(payload_out).encode("utf-8"),
                              headers={"Content-Type": "application/json", "Authorization": "Bearer " + self.api_key},
                              method="POST")
                with self._opener(req, timeout=self.timeout) as resp:
                    payload = json.loads(resp.read().decode("utf-8"))
                att["response_model"] = payload.get("model")
                content = payload["choices"][0]["message"]["content"]
                usage = payload.get("usage") or {}
                att["usage"] = {k: usage.get(k) for k in ("prompt_tokens", "completion_tokens")}
                reasoning = (usage.get("completion_tokens_details") or {}).get("reasoning_tokens")
                if reasoning is not None:        # reasoning tokens are part of completion_tokens (OpenAI semantics)
                    att["usage"]["reasoning_tokens"] = int(reasoning)
                cached = (usage.get("prompt_tokens_details") or {}).get("cached_tokens")
                if cached is not None:
                    att["usage"]["cached_tokens"] = int(cached)
                self.stats["prompt_tokens"] += int(usage.get("prompt_tokens") or 0)
                self.stats["completion_tokens"] += int(usage.get("completion_tokens") or 0)
                if self.reasoning_effort is not None:
                    self.stats["cached_tokens"] += int(cached or 0)
                    self.stats["reasoning_tokens"] += int(reasoning or 0)
                    cost = estimate_cost_usd(self.model, att["usage"], self.prices)
                    att["cost_usd_estimate"] = cost
                    if cost is not None:
                        self.stats["cost_usd_estimate"] = round(self.stats["cost_usd_estimate"] + cost, 6)
                    if to_float(usage.get("cost")) is not None:      # OpenRouter: the billed amount
                        att["cost_usd_reported"] = float(usage["cost"])
                        self.stats["cost_usd_reported"] = round(self.stats["cost_usd_reported"] + float(usage["cost"]), 6)
                att["raw_text"] = str(content)[:6000]
                reasoning_text = payload["choices"][0]["message"].get("reasoning_content")
                if reasoning_text:                   # the model's reasoning block, when the endpoint returns it
                    att["reasoning_text"] = str(reasoning_text)[:12000]
                parsed = find_json(content)
                if not isinstance(parsed, dict):
                    raise ValueError("model output is not a JSON object")
                att["status"] = "ok"
            except HTTPError as e:
                body = ""
                try:
                    body = e.read().decode("utf-8", "replace")[:500]
                except Exception:   # noqa: BLE001 - best effort diagnostic only
                    pass
                att["status"], att["error"] = "http_error", f"HTTP {e.code}: {e.reason} {body}".strip()
            except (URLError, TimeoutError, OSError) as e:
                att["status"], att["error"] = "network_or_timeout", f"{type(e).__name__}: {e}"
            except (json.JSONDecodeError, ValueError) as e:
                att["status"], att["error"] = "invalid_json", f"{type(e).__name__}: {e}"
            except (KeyError, IndexError, TypeError) as e:
                att["status"], att["error"] = "malformed_response", f"{type(e).__name__}: {e}"
            att["latency_s"] = round(time.perf_counter() - t0, 3)
            if self.prompt_log is not None:          # verbatim record of what the model saw and answered
                append_jsonl(self.prompt_log, {**(context or {}), "model": self.model, "attempt": attempt,
                                               "temperature": self.temperature, "max_tokens": self.max_tokens,
                                               **({"extra": self.extra} if self.extra else {}),
                                               **({"api": self.api, "reasoning_effort": self.reasoning_effort,
                                                   "schema": self.schema_name if self.schema is not None else None,
                                                   "cost_usd_estimate": att.get("cost_usd_estimate"),
                                                   "cost_usd_reported": att.get("cost_usd_reported"),
                                                   "response_model": att.get("response_model")} if self.reasoning_effort is not None else {}),
                                               "messages": messages, "status": att["status"],
                                               "usage": att.get("usage"), "latency_s": att["latency_s"],
                                               "raw_text": att.get("raw_text"), "error": att.get("error"),
                                               **({"reasoning_text": att["reasoning_text"]} if att.get("reasoning_text") else {})})
            self.stats["latency_seconds"] = round(self.stats["latency_seconds"] + att["latency_s"], 3)
            record["attempts"].append(att)
            if att["status"] == "ok":
                self.stats["successes"] += 1
                record["status"] = "ok"
                return parsed, record
            if attempt <= self.max_retries:
                self._sleep(self.backoff * attempt)
        self.stats["failures"] += 1
        record["status"] = "failed"
        raise LLMCallError(f"LLM call failed after {len(record['attempts'])} attempts: {record['attempts'][-1]}", record)


def estimate_cost_usd(model: str, usage: dict | None, prices: dict | None = None) -> float | None:
    """Estimated price of one call from its token usage and the published list prices (None if unknown)."""
    table = prices if prices is not None else (MODEL_PRICES_PER_M.get(str(model)) or MODEL_PRICES_PER_M.get(str(model).split("/")[-1]))
    if not table or not usage:
        return None
    prompt = int(usage.get("prompt_tokens") or 0)
    cached = int(usage.get("cached_tokens") or 0)
    completion = int(usage.get("completion_tokens") or 0)
    cost = ((prompt - cached) * float(table["input"]) + cached * float(table.get("cached_input", table["input"]))
            + completion * float(table["output"])) / 1_000_000.0
    return round(cost, 6)


class OpenAIResponses:
    """POST /responses (OpenAI Responses API, v0.7) for reasoning models such as gpt-6.1-sol: a developer message
    and a user message, a reasoning effort, an optional strict JSON schema, no sampling parameters (temperature is
    not sent). Same interface and bookkeeping as OpenAICompatible (json(), stats, prompt_log) plus cached and
    reasoning token counts, a cost estimate from the published list prices and an optional spending budget: once the
    estimated cost reaches ``budget_usd`` no further request is sent (LLMCallError 'budget exhausted')."""

    api = "responses"
    strict_schema = True

    def __init__(self, model: str, base_url: str, api_key: str, timeout: float = 120.0, max_retries: int = 2,
                 reasoning_effort: str = "low", max_output_tokens: int = 4000, schema: dict | None = None,
                 schema_name: str = "adjudication", backoff_seconds: float = 1.0, opener: Callable | None = None,
                 sleep: Callable | None = None, prices: dict | None = None, budget_usd: float | None = None,
                 extra: dict | None = None):
        if not model:
            raise ValueError("Missing model name for the Responses client (use --env-model or ENV_MODEL)")
        if not api_key:
            raise ValueError("Missing API key for the Responses client: set the ENV_API_KEY environment variable")
        if reasoning_effort not in REASONING_EFFORTS:
            raise ValueError(f"reasoning effort must be one of {REASONING_EFFORTS}")
        self.model, self.base_url, self.api_key = model, base_url.rstrip("/"), api_key
        self.timeout, self.max_retries, self.backoff = float(timeout), int(max_retries), backoff_seconds
        self.reasoning_effort, self.max_output_tokens = reasoning_effort, int(max_output_tokens)
        self.schema, self.schema_name = schema, schema_name
        self.prices = prices if prices is not None else MODEL_PRICES_PER_M.get(model)
        self.budget_usd = float(budget_usd) if budget_usd is not None else None
        self.extra = dict(extra or {})
        self._opener = opener or urlopen
        self._sleep = sleep or time.sleep
        self.prompt_log: Path | None = None
        self.temperature, self.max_tokens = None, self.max_output_tokens     # for code that reads the chat client's fields
        self.stats = {"calls": 0, "attempts": 0, "successes": 0, "failures": 0, "prompt_tokens": 0, "completion_tokens": 0,
                      "cached_tokens": 0, "reasoning_tokens": 0, "latency_seconds": 0.0, "cost_usd_estimate": 0.0,
                      "budget_usd": self.budget_usd, "budget_exhausted": False, "api": "responses",
                      "reasoning_effort": reasoning_effort}

    def payload(self, system: str, user: Any) -> dict:
        out = {"model": self.model, "store": False, "max_output_tokens": self.max_output_tokens,
               "reasoning": {"effort": self.reasoning_effort},
               "input": [{"role": "developer", "content": system},
                         {"role": "user", "content": json.dumps(user, ensure_ascii=False)}]}
        if self.schema is not None:
            out["text"] = {"format": {"type": "json_schema", "name": self.schema_name, "schema": self.schema, "strict": True}}
        else:
            out["text"] = {"format": {"type": "json_object"}}
        out.update(self.extra)
        return out

    @staticmethod
    def extract(payload: dict) -> tuple[str, dict, str | None]:
        """(answer text, usage, problem) from a Responses API body."""
        usage_raw = payload.get("usage") or {}
        usage = {"prompt_tokens": usage_raw.get("input_tokens"), "completion_tokens": usage_raw.get("output_tokens"),
                 "cached_tokens": (usage_raw.get("input_tokens_details") or {}).get("cached_tokens"),
                 "reasoning_tokens": (usage_raw.get("output_tokens_details") or {}).get("reasoning_tokens")}
        problem = None
        if payload.get("status") not in (None, "completed"):
            detail = (payload.get("incomplete_details") or {}).get("reason") or (payload.get("error") or {}).get("message")
            problem = f"response status {payload.get('status')}" + (f": {detail}" if detail else "")
        text = ""
        for item in payload.get("output") or []:
            if item.get("type") != "message":
                continue
            for part in item.get("content") or []:
                if part.get("type") == "output_text":
                    text += str(part.get("text", ""))
                elif part.get("type") == "refusal":
                    problem = f"refusal: {str(part.get('refusal', ''))[:200]}"
        return text, usage, problem

    def json(self, system: str, user: Any, context: dict | None = None):
        record: dict[str, Any] = {"model": self.model, "api": "responses", "attempts": []}
        messages = None
        self.stats["calls"] += 1
        for attempt in range(1, self.max_retries + 2):
            att: dict[str, Any] = {"attempt": attempt}
            t0 = time.perf_counter()
            if self.budget_usd is not None and self.stats["cost_usd_estimate"] >= self.budget_usd:
                self.stats["budget_exhausted"] = True
                self.stats["failures"] += 1
                record["status"] = "budget_exhausted"
                raise LLMCallError(f"API budget exhausted: estimated spend {self.stats['cost_usd_estimate']:.4f} USD "
                                   f">= budget {self.budget_usd:.2f} USD; no request sent", record)
            self.stats["attempts"] += 1
            try:
                payload_out = self.payload(system, user)
                messages = payload_out["input"]
                req = Request(self.base_url + "/responses", data=json.dumps(payload_out).encode("utf-8"),
                              headers={"Content-Type": "application/json", "Authorization": "Bearer " + self.api_key},
                              method="POST")
                with self._opener(req, timeout=self.timeout) as resp:
                    payload = json.loads(resp.read().decode("utf-8"))
                content, usage, problem = self.extract(payload)
                att["usage"] = usage
                att["response_model"] = payload.get("model")
                for k_stats, k_usage in (("prompt_tokens", "prompt_tokens"), ("completion_tokens", "completion_tokens"),
                                         ("cached_tokens", "cached_tokens"), ("reasoning_tokens", "reasoning_tokens")):
                    self.stats[k_stats] += int(usage.get(k_usage) or 0)
                cost = estimate_cost_usd(self.model, usage, self.prices)
                att["cost_usd_estimate"] = cost
                if cost is not None:
                    self.stats["cost_usd_estimate"] = round(self.stats["cost_usd_estimate"] + cost, 6)
                att["raw_text"] = str(content)[:6000]
                att["response_status"] = payload.get("status")
                if problem and not content:
                    raise ValueError(problem)
                parsed = find_json(content)
                if not isinstance(parsed, dict):
                    raise ValueError(problem or "model output is not a JSON object")
                att["status"] = "ok"
            except HTTPError as e:
                body = ""
                try:
                    body = e.read().decode("utf-8", "replace")[:500]
                except Exception:   # noqa: BLE001
                    pass
                att["status"], att["error"] = "http_error", f"HTTP {e.code}: {e.reason} {body}".strip()
            except (URLError, TimeoutError, OSError) as e:
                att["status"], att["error"] = "network_or_timeout", f"{type(e).__name__}: {e}"
            except (json.JSONDecodeError, ValueError) as e:
                att["status"], att["error"] = "invalid_json", f"{type(e).__name__}: {e}"
            except (KeyError, IndexError, TypeError) as e:
                att["status"], att["error"] = "malformed_response", f"{type(e).__name__}: {e}"
            att["latency_s"] = round(time.perf_counter() - t0, 3)
            if self.prompt_log is not None:
                append_jsonl(self.prompt_log, {**(context or {}), "model": self.model, "api": "responses", "attempt": attempt,
                                               "reasoning_effort": self.reasoning_effort, "max_output_tokens": self.max_output_tokens,
                                               "schema": self.schema_name if self.schema is not None else None,
                                               "messages": messages, "status": att["status"], "usage": att.get("usage"),
                                               "cost_usd_estimate": att.get("cost_usd_estimate"), "latency_s": att["latency_s"],
                                               "raw_text": att.get("raw_text"), "error": att.get("error")})
            self.stats["latency_seconds"] = round(self.stats["latency_seconds"] + att["latency_s"], 3)
            record["attempts"].append(att)
            if att["status"] == "ok":
                self.stats["successes"] += 1
                record["status"] = "ok"
                return parsed, record
            if attempt <= self.max_retries:
                self._sleep(self.backoff * attempt)
        self.stats["failures"] += 1
        record["status"] = "failed"
        raise LLMCallError(f"LLM call failed after {len(record['attempts'])} attempts: {record['attempts'][-1]}", record)


def mentioned_district(text: str, rules: dict | None = None) -> str | None:
    """First district named in a text, or 'all' for town-wide wording; None if none. v0.8: real labels are read too."""
    t = f" {str(text).lower()} "
    if any(w in t for w in ("town-wide", "townwide", "all districts", "whole town", "every district", "across town", "all five")):
        return "all"
    hits = [(t.find(d.lower()), d) for d in DISTRICT_NAMES if d.lower() in t]
    if geography(rules):
        hits += [(t.find(district_label(d, rules).lower()), d) for d in DISTRICT_NAMES if district_label(d, rules).lower() in t]
    return min(hits)[1] if hits else None


def heuristic_effects(text: str, hints: dict, rules: dict, home: str | None = None) -> dict:
    """Deterministic keyword/number interpretation of a free-form action (used by rule_env and the mock).
    ``home`` is the store's own district (default target of advertising / solicitation)."""
    t = f" {text.lower()} "
    h = {str(k).lower(): v for k, v in (hints or {}).items()}

    def pick(*keys):
        for k in keys:
            if k in h and to_float(h[k]) is not None:
                return float(h[k])
        return None

    e = empty_effects()
    price = pick("price", "new_price", "menu_price", "set_price")
    if price is not None:
        e["price"] = round(price, 2)
    hire = pick("hire", "hires", "new_staff", "add_staff")
    layoff = pick("layoff", "layoffs", "fire", "cut_staff", "reduce_staff")
    if hire:
        e["employees_delta"] = int(hire)
    elif layoff:
        e["employees_delta"] = -int(layoff)
    elif any(w in t for w in (" hire", "recruit", "add staff", "more staff", "extra crew")):
        e["employees_delta"] = 1
    elif any(w in t for w in ("lay off", "layoff", "reduce staff", "cut staff", "fewer staff")):
        e["employees_delta"] = -1
    is_promo = any(w in t for w in ("promot", "coupon", "deal", "special offer", "loyalty", "happy hour", "voucher",
                                    "giveaway", "free sample", "sampling", "combo"))
    is_ad = any(w in t for w in ("advert", " ad ", " ads ", "campaign", "marketing", "flyer", "leaflet", "poster",
                                 "billboard", "social media", "sponsor", "publicity", "newspaper", "radio", "banner"))
    is_sol = any(w in t for w in ("solicit", "approach", "canvass", "invite", "outreach", "street team", "door-to-door",
                                  "door to door", "send staff", "send someone", "send a team", "send people", "persuade",
                                  "win over", "tout", "encourage them", "encourage residents", "encourage people"))
    is_reno = any(w in t for w in ("renovat", "refit", "refurbish", "remodel", "redecorat", "upgrade", "equipment",
                                   "kitchen", "new menu", "new fryer", "training", "quality"))
    is_hours = any(w in t for w in ("hours", "late night", "late-night", "delivery", "weekend"))
    hours = pick("hours_delta", "extend_hours", "opening_hours_delta", "extra_hours", "hours", "hours_change")
    appeal_hint = pick("attractiveness_adjustment", "attractiveness", "appeal")
    if appeal_hint:
        e["attractiveness_adjustment"] = round(clamp(appeal_hint, rules["attractiveness_adj_min"], rules["attractiveness_adj_max"]), 4)
    o_from = pick("open_from", "opening_hour", "opens_at")
    o_to = pick("open_to", "open_until", "close_at", "closing_hour", "closes_at")
    if o_from is not None:
        e["open_from"] = int(o_from)
    if o_to is not None:
        e["open_to"] = int(o_to)
    if hours is not None and hours:
        e["hours_delta"] = int(hours)
    elif o_from is not None or o_to is not None:
        pass                                              # v0.7.2: the window itself is the measure
    elif is_hours and any(w in t for w in ("extend", "longer", "later", "late", "more hours", "open earlier", "breakfast hours")):
        e["hours_delta"] = 2
    elif is_hours and any(w in t for w in ("shorter", "reduce hours", "close earlier", "fewer hours", "cut hours")):
        e["hours_delta"] = -2
    channels = bool(rules.get("market_channels_enabled", False))
    if rules.get("contracts_enabled") and any(w in t for w in ("contract", "supply", "cater", "partner", "canteen", "tender")):
        inst = None
        for cand in (text, home or ""):
            inst = institution_by(rules, cand) if cand else None
            if inst:
                break
        for word in ("school", "factory", "clinic", "office", "university"):
            if inst is None and word in t:
                inst = institution_by(rules, word)
        if inst is not None:
            disc = pick("discount", "contract_discount", "bid_discount")
            if disc is None:
                m = re.search(r"(\d+(?:\.\d+)?)\s*%", text)
                disc = float(m.group(1)) if m else float(inst["min_discount"]) * 100
            e["contract_bid"] = {"institution": inst["id"], "discount": round(disc / 100.0 if disc > 1 else disc, 4)}
    if rules.get("acquisitions_enabled") and any(w in t for w in ("acquir", "buy out", "buy the", "buy mcd", "take over", "takeover",
                                                                   "take it over", "purchase the", "purchase mcd", "buyout",
                                                                   "offer the owner", "offer to buy", "offer for the")):
        m = re.search(r"mcd-?\s?(\d+)", t)
        target = f"MCD-{m.group(1)}" if m else mentioned_district(text, rules)
        offer = pick("offer", "offer_price", "acquisition_price", "purchase_price", "takeover_price", "bid", "price_offer")
        if offer is None:
            m2 = re.search(r"for\s+(\d[\d,]*)", text)
            offer = float(m2.group(1).replace(",", "")) if m2 else None
        if target and target != "all" and offer:
            e["acquisition"] = {"target": target, "price": round(offer, 2)}
    ad_spend = pick("advertising_spend", "ad_budget", "ad_spend", "advertising", "advertising_budget", "ads", "flyers",
                    "publicity", "social_media")
    sol_spend = pick("solicitation_spend", "solicitation", "solicit", "solicit_spend", "outreach", "outreach_budget",
                     "canvassing", "street_team")
    spend = pick("spend", "budget", "amount", "investment", "cost", "marketing", "renovate", "renovation", "marketing_budget",
                 "quality_spend", "quality_investment", "promotion", "promotion_budget", "promo_budget", "campaign_budget")
    target = mentioned_district(text, rules) or home or "all"
    sol_target = target if target != "all" else (home or DISTRICT_NAMES[0])
    consumed = False                                   # a generic 'spend' hint is used by at most one measure
    if channels and (is_ad or ad_spend):
        amount = ad_spend if ad_spend else spend
        e["advertising"] = {"spend": round(amount if amount else 500.0, 2), "district": target}
        consumed = consumed or (ad_spend is None and spend is not None)
    if channels and (is_sol or sol_spend) and e["advertising"] is None:
        amount = sol_spend if sol_spend else spend
        e["solicitation"] = {"spend": round(amount if amount else 500.0, 2), "district": sol_target}
        consumed = consumed or (sol_spend is None and spend is not None)
    elif channels and sol_spend:
        e["solicitation"] = {"spend": round(sol_spend, 2), "district": sol_target}
    if consumed:
        spend = None
    legacy_ad = (is_ad or is_promo) and not channels
    promo_only = is_promo and not (channels and is_ad)
    hold_like = bool(HOLD_PATTERN.search(text)) and not h          # "maintain ... quality" with no numbers: a hold
    if spend is None and not consumed and not hold_like and (legacy_ad or promo_only or is_reno):
        spend = 500.0 if (legacy_ad or promo_only) and not is_reno else 3000.0
    if spend is not None and spend > 0:
        e["one_off_spend"] = round(spend, 2)
        if legacy_ad or promo_only:
            e["attractiveness_adjustment"] = round(0.04 + 0.04 * min(spend, rules["marketing_max"]) / rules["marketing_max"], 4)
        if is_reno:
            e["quality_delta"] = rules["quality_step"]
    return e


class MockRestaurantLLM:
    """Deterministic, seeded stand-in used ONLY to exercise the pipeline. Five scripted styles emit
    FREE-FORM actions (with numeric hints) and deliberately include a malformed output, an over-cap
    spend and an over-ordinance price so that the fallback and rejection paths show up in logs.
    Nothing here is evidence of model capability."""

    STYLES = {"MCD-1": "promoter", "MCD-2": "pricer", "MCD-3": "builder", "MCD-4": "staffer", "MCD-5": "steady"}

    def __init__(self, seed: int = 42):
        self.seed = seed

    def rng(self, agent_id: str, month: int) -> random.Random:
        return random.Random(f"{self.seed}:{agent_id}:{month}")

    def reflect(self, info: dict, stage: str | None = None) -> dict:
        """Deterministic month-end note (pipeline test only); v0.9 card stages 'review' and 'update'. v0.9.1: in the
        review stage the mock first asks to read its earliest lesson when the card lists one."""
        if stage == "update":
            return {"sections": {k: f"mock {k} after month {info['month']}: {str(info.get('lesson', ''))[:120]}"
                                 for k in (info.get("sections_to_rewrite") or {})}}
        refs = ((info.get("working_card") or {}).get("references") or {}).get("lessons") or []
        if stage == "review" and refs and "records_read" not in info:
            return {"read": [refs[0]["ref"]]}
        r = info["my_results"]
        lesson = (f"Month {info['month']}: {str(info['my_plan'].get('action', ''))[:60]} -> {info['outcome']['status']}; "
                  f"net profit {r['net_profit']:.0f}, reputation {r['reputation']:.3f}.")
        if stage == "review":
            due = [e["id"] for e in (info.get("ledger_due") or [])]
            return {"lesson": lesson,
                    "ledger_review": [{"id": i, "verdict": "keep" if k % 2 == 0 else "need_more_data",
                                       "evidence": f"mock: net profit {r['net_profit']:.0f}"} for k, i in enumerate(due)],
                    "affected_sections": ["tested_facts"]}
        return {"lesson": lesson,
                "playbook": f"{self.STYLES.get(info['agent_id'], 'steady')} style; last net profit {r['net_profit']:.0f}; "
                            f"cash {r['ending_cash']:.0f}."}

    def decide(self, info: dict) -> dict:
        aid, month = info["agent_id"], info["snapshot"]["month"]
        store = info["private"]["store"]
        rng = self.rng(aid, month)
        base = {"agent_id": aid, "month": month, "reasoning": "", "expected_effect": ""}
        refs = (info["private"].get("working_card") or {}).get("references") or {}      # v0.9.1: read records once
        if aid == "MCD-1" and month >= 2 and refs.get("books") and "records_read" not in info:
            return {"read": [refs["books"][0]["ref"], "ledger/D01-1", "../other"]}
        if "records_read" in info:
            base["reasoning"] = "read " + ", ".join(sorted(info["records_read"]))
        if store["last_profit"] < -1200 and store["price"] < 15:
            return {**base, "action": f"Raise the meal price to {round(store['price'] * 1.07, 2)} to protect margins",
                    "parameters": {"price": round(store["price"] * 1.07, 2)},
                    "reasoning": "Protect margin after a loss", "expected_effect": "Slightly lower volume, higher margin"}
        style = self.STYLES.get(aid, "steady")
        if style == "promoter" and month % 3 == 1:
            budget = 2500 if month == 4 else rng.choice([500, 800, 1200])
            return {**base, "action": "Run a local promotion campaign with flyers and social media posts",
                    "parameters": {"spend": budget}, "reasoning": "Try a local promotion",
                    "expected_effect": "Short-term demand lift"}
        if style == "pricer" and month % 2 == 0 and store["price"] > 10:
            if month == 6:
                return {**base, "action": "Raise the meal price sharply to 22 to test willingness to pay",
                        "parameters": {"price": 22}, "reasoning": "Deliberate over-pricing to exercise environment rejection",
                        "expected_effect": "Expected to be refused"}
            factor = rng.choice([0.97, 0.98, 1.02, 1.03])
            return {**base, "action": f"Adjust the meal price to {round(store['price'] * factor, 2)}",
                    "parameters": {"price": round(store["price"] * factor, 2)},
                    "reasoning": "Test a modest price change", "expected_effect": "Measure price response"}
        if style == "builder" and month == 2:
            return {**base, "action": "Renovate the dining area and replace worn seating",
                    "parameters": {"spend": rng.choice([3000, 5000, 8000])},
                    "reasoning": "Invest in store quality", "expected_effect": "Permanent quality gain"}
        if style == "builder" and month == 5:
            return {**base, "action": "Full refit of the kitchen and dining room",
                    "parameters": {"spend": 12000},
                    "reasoning": "Large refit (deliberately above the 10000 cap to exercise rejection logging)",
                    "expected_effect": "Should be rejected by the engine"}
        if style == "staffer" and month == 2:
            return {**base, "action": "Hire one more crew member for the peak hours", "parameters": {"hire": 1},
                    "reasoning": "Add service capacity", "expected_effect": "Lower service load"}
        if style == "staffer" and month == 4:
            return {**base, "action": "Reduce the crew by two to cut the wage bill", "parameters": {"layoff": 2},
                    "reasoning": "Cut wages", "expected_effect": "Lower wage bill, higher service load"}
        if style == "steady" and month == 3:
            # malformed on purpose: exercises schema validation + safe hold fallback
            return {**base, "action_type": "expand", "parameters": {"branches": 2},
                    "reasoning": "Unsupported structured action to test validation"}
        if style == "steady" and month == 5:
            return {**base, "action": "Extend opening hours into the late evening on weekends", "parameters": {},
                    "reasoning": "Capture late demand", "expected_effect": "Small demand gain at a small cost"}
        return {**base, "action": "hold", "parameters": {}, "reasoning": "Maintain operations",
                "expected_effect": "Stable results"}


class MockEnvironmentLLM:
    """Deterministic scripted environment used ONLY for pipeline tests (mild downturn in month 3,
    recovery in month 4, small Central inflow in month 2, ad spend capped at 2000, prices above 20 refused)."""

    def __init__(self, seed: int = 42, rules: dict | None = None):
        self.seed = seed
        self.rules = rules or DEFAULT_RULES

    def judge(self, snapshot: dict, proposals: list[dict]) -> dict:
        month = snapshot["month"]
        mult = 0.92 if month == 3 else (1.04 if month == 4 else 1.0)
        explanation = {3: "A modest demand downturn: residents spend less on eating out this month.",
                       4: "Economic conditions recover; spending returns toward normal."}.get(
            month, "Normal trading conditions; no notable town-wide event.")
        shocks = {"Central": {"population_delta": 4, "demand_multiplier": 1.0,
                              "note": "A few new residents moved into Central"}} if month == 2 else {}
        homes = {st["id"]: st.get("district") for st in snapshot["stores"]}
        decisions = []
        for p in proposals:
            at, params, text = p["action_type"], p["parameters"], p.get("action", "")
            if at in VALID_ACTIONS:
                adj = 0.07 if at == "marketing" else (0.02 if at == "renovate" else 0.0)
                eff = effects_from_structured(at, params, self.rules, adj)
            else:
                eff = heuristic_effects(text, params, self.rules, homes.get(p["agent_id"]))
            d = {"agent_id": p["agent_id"], "approved": True, "effects": eff,
                 "reason": "Action is feasible within town operating rules",
                 "public_summary": f"{p['agent_id']}: {text[:90]}", "basis": "mock: keyword interpretation"}
            if eff.get("price") is not None and eff["price"] > 20:
                d["approved"], d["reason"] = False, "Price-gouging ordinance: meal prices above 20 are not approved"
            if eff.get("attractiveness_adjustment", 0) > 0 and eff.get("one_off_spend", 0) > 2000 and at != "renovate":
                d["effects"] = {**eff, "one_off_spend": 2000.0}
                d["reason"] = "Local advertising ordinance caps monthly ad spend at 2000; spend reduced"
            if isinstance(eff.get("advertising"), dict) and eff["advertising"]["spend"] > 2000:
                d["effects"] = {**eff, "advertising": {**eff["advertising"], "spend": 2000.0}}
                d["reason"] = "Local advertising ordinance caps monthly ad spend at 2000; spend reduced"
            decisions.append(d)
        return {"public_explanation": explanation,
                "macro_shock": {"economic_index_multiplier": mult, "note": "scripted mock shock"},
                "district_shocks": shocks, "decisions": decisions}


POLICIES = ("hold", "random", "heuristic", "oracle", "oracle_solo")


class PolicyRestaurant:
    """Scripted, non-LLM restaurant policies used as baselines (v0.6): 'hold' never acts; 'random' draws one
    legal measure a month (including the market channels) with a seeded generator; 'heuristic' follows three
    bookkeeping rules (cut hours when the service load is low, hire when it is high, invest in quality when cash
    is ample). Plans are plain text with canonical parameter names so rule_env maps them exactly.
    v0.6.11: 'oracle' knows the engine: it scores every candidate measure by replaying the next ``horizon``
    months (the other stores holding) and keeps the best; 'oracle_solo' lets only the first store do so (the
    others hold). ``simulate`` hands the policy the current world and scenario before each month's proposals."""

    def __init__(self, policy: str, seed: int = 42, horizon: int = 3):
        if policy not in POLICIES:
            raise ValueError(f"policy must be one of {POLICIES}")
        self.policy, self.seed, self.horizon = policy, seed, int(horizon)
        self.world: dict | None = None             # set by simulate() for the oracle policies
        self.scenario: dict | None = None
        self.last_scores: dict[str, dict] = {}

    @property
    def model(self) -> str:
        return f"policy:{self.policy}"

    def decide(self, info: dict) -> dict:
        aid, snap, store = info["agent_id"], info["snapshot"], info["private"]["store"]
        month = snap["month"]
        base = {"agent_id": aid, "month": month, "reasoning": f"{self.policy} policy", "expected_effect": ""}
        hold = {**base, "action": "hold", "parameters": {}}
        if self.policy == "hold":
            return hold
        if self.policy in ("oracle", "oracle_solo"):
            if self.world is None:
                raise RuntimeError("oracle policy needs the current world (simulate sets it)")
            if self.policy == "oracle_solo" and aid != self.world["stores"][0]["id"]:
                return hold
            plan, scores = oracle_plan(self.world, snap, self.scenario, aid, self.horizon)
            self.last_scores[aid] = scores
            return {**base, "action": plan["action"], "parameters": plan["parameters"],
                    "reasoning": f"oracle lookahead {scores['horizon']}m: hold {scores['hold']:.0f}, best {scores['best']:.0f}"}
        limits = snap.get("world_limits", {})
        pmin, pmax = limits.get("price", [7, 25])
        emin, emax = limits.get("employees_range", [3, 20])
        hmin, hmax = snap.get("units", {}).get("opening_hours", {}).get("range", [8, 18])
        floor = limits.get("hire_cash_floor", 10000)
        ops = info["private"]["store"].get("operations", {})
        load = ops.get("last_month_service_load")
        if self.policy == "heuristic":
            if load is not None and load < 0.7 and store.get("opening_hours", 12) - 2 >= hmin:
                return {**base, "action": "Shorten daily opening hours by 2", "parameters": {"hours_delta": -2}}
            if load is not None and load > 0.95 and store["cash"] > floor and store["employees"] + 1 <= emax:
                return {**base, "action": "Hire 1 employee", "parameters": {"hire": 1}}
            if store["cash"] > 60000 and store["quality"] < 1.3:
                return {**base, "action": "Invest 1000 in kitchen equipment and staff training to raise quality",
                        "parameters": {"spend": 1000, "quality": 0.03}}
            return hold
        rng = random.Random(f"{self.seed}:{aid}:{month}:random-policy")
        choice = rng.choice(["hold", "price", "quality", "hire", "layoff", "hours", "advertising", "solicitation", "promotion",
                             "contract"])
        if choice == "contract":
            inst = next((i for i in DEFAULT_RULES["institutions"] if i["district"] == store["district"]), None)
            if inst is not None:
                disc = rng.choice([0.10, 0.15, 0.20])
                return {**base, "action": f"Offer {inst['name']} a supply contract at a {int(disc * 100)}% discount",
                        "parameters": {"discount": disc}}
            choice = "hold"
        if choice == "price":
            price = round(clamp(store["price"] + rng.choice([-1.5, -1.0, -0.5, 0.5, 1.0, 1.5]), pmin, pmax), 2)
            return {**base, "action": f"Set the menu price to {price}", "parameters": {"price": price}}
        if choice == "quality":
            spend = rng.choice([1000, 2000, 3000])
            return {**base, "action": f"Invest {spend} in kitchen equipment and staff training to raise quality",
                    "parameters": {"spend": spend, "quality": 0.03}}
        if choice == "hire" and store["cash"] > floor and store["employees"] + 1 <= emax:
            return {**base, "action": "Hire 1 employee", "parameters": {"hire": 1}}
        if choice == "layoff" and store["employees"] - 1 >= emin:
            return {**base, "action": "Lay off 1 employee", "parameters": {"layoff": 1}}
        if choice == "hours":
            delta = rng.choice([-2, 2])
            if hmin <= store.get("opening_hours", 12) + delta <= hmax:
                verb = "Extend" if delta > 0 else "Shorten"
                return {**base, "action": f"{verb} daily opening hours by {abs(delta)}", "parameters": {"hours_delta": delta}}
        if choice == "advertising":
            spend, d = rng.choice([500, 1000, 2000]), rng.choice(DISTRICT_NAMES + ["all"])
            where = "across the whole town" if d == "all" else f"in {d}"
            return {**base, "action": f"Run an advertising campaign with flyers and posters {where}",
                    "parameters": {"advertising_spend": spend}}
        if choice == "solicitation":
            spend, d = rng.choice([500, 1000, 2000]), rng.choice(DISTRICT_NAMES)
            return {**base, "action": f"Send staff to {d} to approach residents in person and invite them to our restaurant",
                    "parameters": {"solicitation_spend": spend}}
        if choice == "promotion":
            spend = rng.choice([300, 500, 800])
            return {**base, "action": "Run a one-month promotion with meal deals", "parameters": {"spend": spend}}
        return hold


# ============================================================================================
# 5. Agents and environment models
# ---------------------------------------------------------------------------------------------
# Oracle baseline (v0.6.11): an owner who knows the engine and scores candidate measures by replaying it
# ---------------------------------------------------------------------------------------------
ORACLE_HORIZON_DEFAULT = 3


def _hold_proposal(aid: str, month: int) -> dict:
    return Proposal(aid, month, "hold", {}, "oracle counterfactual", "", "hold").to_dict()


def oracle_candidates(store: dict, snapshot: dict, rules: dict) -> list[tuple[str, dict]]:
    """Candidate plans in the canonical wording rule_env maps exactly (single measures; months chain them)."""
    limits = snapshot.get("world_limits", {})
    pmin, pmax = limits.get("price", [rules["price_min"], rules["price_max"]])
    emin, emax = limits.get("employees_range", [rules["employees_min"], rules["employees_max"]])
    hmin, hmax = snapshot.get("units", {}).get("opening_hours", {}).get("range",
                                                                        [rules["opening_hours_min"], rules["opening_hours_max"]])
    floor = limits.get("hire_cash_floor", rules["hire_cash_floor"])
    home = store["district"]
    hours = store.get("opening_hours", rules["opening_hours_default"])
    out: list[tuple[str, dict]] = []
    for delta in (-1.0, -0.5, 0.5, 1.0):
        price = round(clamp(store["price"] + delta, pmin, pmax), 2)
        if price != store["price"]:
            out.append((f"Set the menu price to {price}", {"price": price}))
    if store["cash"] > floor and store["employees"] + 1 <= emax:
        out.append(("Hire 1 employee", {"hire": 1}))
    if store["employees"] - 1 >= emin:
        out.append(("Lay off 1 employee", {"layoff": 1}))
    if hours + 2 <= hmax:
        out.append(("Extend daily opening hours by 2", {"hours_delta": 2}))
    if hours - 2 >= hmin:
        out.append(("Shorten daily opening hours by 2", {"hours_delta": -2}))
    if dayparts_enabled(rules):                           # v0.7.2: whole windows (breakfast, evening, all day)
        cur = (store_open_from(store, rules), hours)
        for f, t in ((7, 22), (7, 23), (11, 23), (6, 24), (0, 24)):
            n = 24 if t % 24 == f else (t - f) % 24
            if (f, n) != cur:
                out.append((f"Open from {f} to {t}", {"open_from": f, "open_to": t}))
    if store["quality"] < rules["quality_max"]:
        tiers = (1000, 2500, 5000) if rules.get("quality_investment_mode", "step") == "diminishing" else (1000,)
        for spend in tiers:                       # v0.7: under diminishing returns the oracle also weighs larger tiers
            out.append((f"Invest {spend} in kitchen equipment and staff training to raise quality", {"spend": spend, "quality": 0.03}))
    out.append(("Run a one-month promotion with meal deals", {"spend": 500}))
    if rules.get("market_channels_enabled"):
        for d in DISTRICT_NAMES:
            for spend in (500, 1000, 2000):
                out.append((f"Run an advertising campaign with flyers and posters in {d}", {"advertising_spend": spend}))
        for spend in (1000, 2500, 5000):
            out.append(("Run an advertising campaign with flyers and posters across the whole town", {"advertising_spend": spend}))
        for spend in (500, 1000, 2000):
            out.append((f"Send staff to {home} to approach residents in person and invite them to our restaurant",
                        {"solicitation_spend": spend}))
    if rules.get("contracts_enabled"):
        for inst in rules.get("institutions") or []:
            for extra in (0.0, 0.05):
                disc = round(float(inst["min_discount"]) + extra, 2)
                out.append((f"Offer {inst['name']} a supply contract at a {int(round(disc * 100))}% discount", {"discount": disc}))
    return out


def _replay_pair(sid: str, month: int, effects: dict) -> tuple[dict, dict]:
    """A proposal + decision that make the engine execute recorded ``effects`` for ``sid`` (as decision_value does)."""
    prop = Proposal(sid, month, "recorded", {}, "recorded rival move", "", "replay").to_dict()
    dec = Decision(sid, True, "replay", {**empty_effects(), **effects}, "structured_rules", "recorded").to_dict()
    return prop, dec


def oracle_score(world: dict, snapshot: dict, scenario: dict | None, aid: str, plan: dict, horizon: int,
                 shocks: dict | None = None, others: dict | None = None) -> float:
    """Own cumulative net profit over ``horizon`` months when ``plan`` is executed this month and this store holds
    afterwards. The other stores hold throughout unless ``others`` (month -> {store_id: effects}) gives their
    recorded moves, which are then replayed. ``world`` is the state after ``begin_month`` for ``snapshot``.
    ``shocks`` (month -> {macro_shock, district_shocks}) replays recorded environment shocks instead of
    rule_env's none. Both are used by attainable_gain.py."""
    engine = WorldEngine()
    env = RuleEnvironment(world["rules"])
    cur, snap = world, snapshot
    total = 0.0
    for step in range(max(1, int(horizon))):
        month = snap["month"]
        props, replays = [], {}
        for s in cur["stores"]:
            sid = s["id"]
            if step == 0 and sid == aid:
                props.append(plan)
            elif sid != aid and others and sid in (others.get(month) or {}):
                prop, dec = _replay_pair(sid, month, others[month][sid])
                props.append(prop)
                replays[sid] = dec
            else:
                props.append(_hold_proposal(sid, month))
        adj = env.adjudicate(snap, props)
        adj["decisions"].update(replays)
        if shocks and month in shocks:
            adj["macro_shock"] = copy.deepcopy(shocks[month]["macro_shock"])
            adj["district_shocks"] = copy.deepcopy(shocks[month]["district_shocks"])
        cur, event = engine.settle(cur, snap, props, adj)
        total += next((r["net_profit"] for r in event["ledger"] if r["store_id"] == aid), 0.0)
        if step + 1 < horizon:
            cur, snap = engine.begin_month(cur, scenario)
    return round(total, 2)


def oracle_plan(world: dict, snapshot: dict, scenario: dict | None, aid: str, horizon: int = ORACLE_HORIZON_DEFAULT,
                shocks: dict | None = None, others: dict | None = None) -> tuple[dict, dict]:
    """Best candidate for ``aid`` by lookahead score; holds unless a candidate beats holding by at least 1.
    Returns (proposal dict, {"hold": score, "best": score, "scored": n})."""
    month = snapshot["month"]
    store = next(s for s in world["stores"] if s["id"] == aid)
    rules = world["rules"]
    hold = _hold_proposal(aid, month)
    hold_score = oracle_score(world, snapshot, scenario, aid, hold, horizon, shocks, others)
    best, best_score, scored = hold, hold_score, 0
    if store.get("status", "open") == "open":
        for text, params in oracle_candidates(store, snapshot, rules):
            prop, errors = validate_proposal({"agent_id": aid, "month": month, "action": text, "parameters": params,
                                              "reasoning": "oracle lookahead"}, aid, month)
            if errors:
                continue
            p = prop.to_dict()
            score = oracle_score(world, snapshot, scenario, aid, p, horizon, shocks, others)
            scored += 1
            if score > best_score + 1.0:            # strict improvement over holding (and over earlier candidates)
                best, best_score = p, score
    return best, {"hold": hold_score, "best": best_score, "scored": scored, "horizon": int(horizon)}


# ============================================================================================
def role_system_prompt(disclosure: str = "hidden", profile_world: bool = False, persona: dict | None = None,
                       brand_shown: bool = False, plan_detail: str = "legacy", hours_model: str = "legacy") -> str:
    """The restaurants' system prompt. 'hidden': only the basic channels are named and the restaurant is told it may
    propose other measures; 'told': the market channels (advertising, solicitation) are described as well.
    v0.7: ``profile_world`` replaces the town-wide cost sentence by a pointer to the store's own cost structure and
    month report (restaurants differ), ``brand_shown`` names the brand blocks, ``persona`` appends the owner's private
    personality description. With the defaults the text is byte-identical to v0.6.12 (prompts/frozen_prompts_v0612.json)."""
    if disclosure not in DISCLOSURE_LEVELS:
        raise ValueError(f"disclosure must be one of {DISCLOSURE_LEVELS}")
    if plan_detail not in PLAN_DETAIL_MODES:
        raise ValueError(f"plan_detail must be one of {PLAN_DETAIL_MODES}")
    if hours_model not in HOURS_MODELS:
        raise ValueError(f"hours_model must be one of {HOURS_MODELS}")
    dayparts = hours_model == "dayparts"
    told = disclosure == "told"
    specific = (                                     # v0.7.1: every measure with its number, purpose and target
        " State every measure precisely, in the 'action' text and in 'parameters': the new menu price as a number "
        "(\"price\"); how many people you hire or let go (\"hire\" or \"layoff\"); "
        + ("your opening and closing hour on the 24-hour clock (\"open_from\" and \"open_to\")" if dayparts else
           "by how many hours a day you open longer or shorter (\"hours_delta\")")
        + "; and for every sum of money, what it buys and how much goes to each "
        "purpose, as a separate parameter per purpose, for example \"advertising\": 2000 naming the target district "
        "or 'all', \"quality_investment\": 3000 naming the equipment, renovation or training you buy, "
        "\"promotion\": 1000 naming the offer you run"
        + (", \"solicitation\": 800 naming the district, a contract bid naming the institution and the discount, or "
           "an offer to buy a restaurant naming it and the price" if told else "")
        + ". A sum of money without a stated purpose, a purpose without its sum, or a staffing, hours or price change "
        "without its number is returned to you for correction before the review, and the review reads only the "
        "'action' text and 'parameters', never your reasoning."
        if plan_detail == "specific" else "")
    differ = (" The restaurants differ in size, costs, prices, quality and how well the residents know them; your own "
              "figures are in your private books, the others' public figures in the town report." if profile_world else "")
    costs = (
        "Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per "
        "month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) "
        "before service quality and reputation suffer, and a restaurant cannot serve more than about a quarter above "
        "its capacity: customers beyond that are turned away and spend elsewhere (your 'operations' block shows how "
        "many meals you turned away). The exact figures are in the town report's 'units' block, "
        "and your own 'operations' block shows your fixed costs, capacity, last month's service load, break-even "
        "sales and which districts last month's revenue came from. "
        if not profile_world else
        "Costs differ between restaurants: your own wage per employee, occupancy cost, food, packaging and other "
        "operating cost rates and service capacity per employee are in your private 'operations' block "
        "('my_cost_structure'), together with your fixed costs, break-even sales, last month's service load and "
        "which districts last month's revenue came from; the town report's 'units' block has the town's reference "
        "values. Selling more meals than your staff can serve lowers your reputation, and a restaurant cannot serve "
        "more than about a quarter above its capacity: customers beyond that are turned away and spend elsewhere "
        "(your 'operations' block shows how many meals you turned away). Your private 'month_report' block "
        "summarises last month's books (revenue, each cost line, profit, margin, cash), your capacity use, your "
        "share of the town's restaurant sales, the competitors' prices, staff, hours and last moves, and the "
        "changes from the month before. ")
    brand = (" Your private 'my_brand' block describes your restaurant's brand, history and market position; the "
             "town report shows every restaurant's public brand profile." if brand_shown else "")
    who = (" About you, the owner: " + str(persona.get("personality_description", "")).strip()) if persona else ""
    measures = (
        "(the menu price, staffing, daily opening hours, investing in quality through renovation, equipment or "
        "training, promotions, advertising campaigns in one district or town-wide, sending staff to approach the "
        "residents of a district in person, offering a supply contract to one of the town's institutions, offering "
        "to buy another restaurant, any other measure a restaurant owner could take, or simply holding)"
        if told else
        "(the town's basic channels are the menu price, staffing, daily opening hours and investing in quality "
        "through renovation, equipment or training; you may also propose any other measure a restaurant owner "
        "could take, and the review will tell you whether the town supports it; or simply holding)")
    extra_effects = (
        ", an advertising campaign (any spend within the limit, aimed at one district or at all of them: residents "
        "of the target district get to know your restaurant better, which raises your sales there for a few months "
        "before it fades), and customer solicitation in one district (any spend within the limit: this month part of "
        "what that district's residents would have spent at the other restaurants comes to you, at a small cost to "
        "your reputation), a supply contract bid (the school in North, the factory in East, the clinic in South, "
        "the office park in West and the university in Central each order a fixed number of meals a month at a "
        "discount; whoever offers the highest discount above the institution's minimum wins a six-month contract; "
        "the institution's members then eat those meals at your restaurant instead of choosing freely, so that custom "
        "moves to you out of the district's ordinary trade, mostly from your rivals and from meals eaten elsewhere "
        "and a little from your own walk-in customers, and you are paid the discounted price; current contracts and terms are in the "
        "town report's 'contracts' block), and an offer to buy another restaurant at a stated price (its owner may "
        "accept, refuse or counter; if it is agreed you pay the price, the restaurant keeps its books and you plan "
        "for it as well each month); the exact rules are in the town report's 'world_limits')" if told else "")
    return (
        "You manage one fast-food restaurant in a town of five districts (North, East, South, West and Central, "
        "arranged in a ring). At the start each district has one restaurant; the other restaurants are your "
        "competitors." + differ + " Your goals: stay solvent, earn as much cumulative profit as possible, "
        "and become the largest (most customers served), strongest (highest profit and cash) and most popular "
        "(best reputation) restaurant in town. Each month, describe in your own words what your restaurant does "
        "this month: one or several concrete measures " + measures + " and put the numbers behind them in "
        "'parameters'. An independent environment review turns your plan into its concrete effects: menu price "
        "(7 to 25), a one-off cash spend this month (all spending together at most 10000 and not above your cash), "
        "a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above "
        "10000), "
        + ("your daily opening window (open_from and open_to on the 24-hour clock, 4 to 24 hours a day, 24 hours = open "
           "all day; residents eat out mostly at breakfast, lunch and dinner and hardly at all at night, and at each hour "
           "they choose among the restaurants open then; your staff on duty follow the expected custom hour by hour, never "
           "fewer than two people, and are paid per staffed hour; utilities cost per open hour; the town report's 'units' "
           "block gives the figures)" if dayparts else
           "a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service "
           "capacity scale with hours and longer hours draw somewhat more customers)")
        + ", a lasting quality improvement "
        "for real investments (spend of at least 1000), a temporary change in customer appeal for this month"
        + extra_effects + ". Only measures you actually state are carried out." + specific + " Plans that are vague, unaffordable "
        "or outside these limits are scaled down or rejected; a rejected plan means no change this month, and a "
        "plan that contains nothing the town can carry out has no effect that month. Each month you receive the "
        "start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and "
        "the environment's past announcements; 'demographics' lists each district's residents by age group and how "
        "many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to "
        "the town that took effect this month), your own private books (the 'operations' block) and your own "
        "memory, whose latest 'my_settlement' entry itemises every change to your restaurant last month: field, "
        "before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month "
        "has 25 operating days. " + costs + "Residents spend their fast-food budget partly "
        "at the town's restaurants and partly at home or in other food shops; customers choose by price, store "
        "quality, reputation, how well they know a restaurant, and distance." + brand + who
        + " Reply with JSON only, matching: " + json.dumps(PROPOSAL_SCHEMA))


ROLE_SYSTEM_PROMPT = role_system_prompt("hidden")
ROLE_SYSTEM_PROMPT_TOLD = role_system_prompt("told")
assert ROLE_SYSTEM_PROMPT != ROLE_SYSTEM_PROMPT_TOLD


def reflection_system_prompt(persona: dict | None = None, rules: dict | None = None) -> str:
    """The month-end reflection prompt; with a persona the owner's description follows the first sentence. v0.8: in a
    real-place world the first sentence names the area instead of the town."""
    head = "You manage one fast-food restaurant in a town of five districts."
    assert REFLECTION_SYSTEM_PROMPT.startswith(head)
    geo = geography(rules)
    if not persona and not geo:
        return REFLECTION_SYSTEM_PROMPT
    first = f"You manage one fast-food restaurant in {geo['name']}." if geo else head
    who = ((" About you, the manager: " if geo else " About you, the owner: ")
           + str(persona.get("personality_description", "")).strip()) if persona else ""
    return first + who + REFLECTION_SYSTEM_PROMPT[len(head):]

REFLECTION_SYSTEM_PROMPT = (
    "You manage one fast-food restaurant in a town of five districts. The month has just ended and you write two "
    "private notes for yourself. 'lesson' (at most 600 characters): what your restaurant did this month, what "
    "happened to its sales, costs, profit, reputation and customers, and what you conclude from that. 'playbook' "
    "(at most 800 characters): your standing plan for the coming months, revised in the light of this month: keep "
    "what worked, drop what did not, and note what you want to try next. Write only what you have seen or "
    "concluded yourself. Reply with JSON only: {\"lesson\": \"...\", \"playbook\": \"...\"}"
)
LESSON_MAX_CHARS, PLAYBOOK_MAX_CHARS = 600, 800

OFFER_SYSTEM_PROMPT = (
    "You own a fast-food restaurant in a town of five districts. Another restaurant owner offers to buy your "
    "restaurant for the price stated in the message. You see your restaurant's current books and last month's "
    "results. Decide whether to accept the offer, refuse it, or make a counter-offer at the price you would accept. "
    "If you sell, you receive the price and hand the restaurant over; if you own no other restaurant you leave the "
    "business. Reply with JSON only: {\"decision\": \"accept\" | \"reject\" | \"counter\", \"counter_price\": number or "
    "null, \"reason\": \"...\"}"
)


def negotiate_acquisitions(world: dict, proposals: list[dict], adjudication: dict, agent_for: Callable) -> list[dict]:
    """Between adjudication and settlement (v0.6.2): every approved offer to buy a restaurant is put to the target's
    owner, who accepts, counters or refuses. Accepted offers stay in the decision with their agreed price; the rest
    are removed with a note. Returns the negotiation records (also stored in adjudication['negotiations'])."""
    rules = world["rules"]
    store_by_id = {s["id"]: s for s in world["stores"]}
    props = {p["agent_id"]: p for p in proposals}
    records = []
    sold: set[str] = set()
    for aid in sorted(adjudication["decisions"]):
        d = adjudication["decisions"][aid]
        eff = d.get("effects") or {}
        if not d.get("approved") or not isinstance(eff.get("acquisition"), dict):
            continue
        buyer, p = store_by_id.get(aid), props.get(aid, {})
        rec = {"month": world["month"] + 1, "buyer": aid, "offer": dict(eff["acquisition"]), "outcome": "", "final_price": None,
               "response": None, "seller_owner": None, "target": None}

        def drop(note: str, outcome: str):
            eff["acquisition"] = None
            d["negotiation_note"] = note
            rec["outcome"] = outcome
            records.append(rec)

        if buyer is None or buyer["status"] != "open":
            drop("acquisition dropped: buyer not operating", "invalid")
            continue
        if p.get("action_type") == OPEN_ACTION and "acquisition" not in basis_check(p.get("action", ""), p.get("parameters"), eff)[2]:
            drop("acquisition dropped: no basis in the plan text or parameters", "no_basis")
            continue
        target = find_store(store_by_id, eff["acquisition"].get("target"))
        if target is None or target["status"] != "open" or target["id"] == aid or target.get("owner", target["id"]) == buyer.get("owner", aid):
            drop(f"acquisition dropped: no other operating restaurant matches {eff['acquisition'].get('target')!r}", "invalid_target")
            continue
        if target["id"] in sold:
            drop(f"acquisition dropped: {target['id']} was sold to another buyer this month", "already_sold")
            continue
        price = float(eff["acquisition"]["price"])
        if price <= 0 or price + total_spend(eff) > buyer["cash"]:
            drop(f"acquisition dropped: price {price:,.0f} plus other spending exceeds cash {buyer['cash']:,.0f}", "unaffordable")
            continue
        seller_owner = target.get("owner", target["id"])
        rec.update(target=target["id"], seller_owner=seller_owner)
        hints = {str(k).lower(): v for k, v in (p.get("parameters") or {}).items()}
        ceiling = to_float(hints.get("max_price", hints.get("max_offer", hints.get("ceiling"))), None)
        tol = float(rules.get("acquisition_counter_tolerance", 0.1))
        info = {"month": world["month"] + 1, "offer_from": buyer.get("owner", aid), "offered_price": price,
                "your_restaurant": {k: v for k, v in target.items() if k not in ("history", "awareness")},
                "your_restaurant_recent_history": target["history"][-3:],
                "buyer_public_view": public_store_view(buyer),
                "valuation_profit_months": rules.get("owner_valuation_profit_months", 6)}
        resp, call_rec = agent_for(seller_owner).respond_to_offer(info)
        rec["response"], rec["call"] = resp, call_rec
        if resp is None:
            drop(f"acquisition dropped: the owner of {target['id']} gave no usable answer", "no_answer")
            continue
        if resp["decision"] == "accept":
            final = price
        elif resp["decision"] == "counter":
            counter = float(resp["counter_price"])
            limit = ceiling if ceiling is not None else price * (1.0 + tol)
            if counter <= limit + 1e-6 and counter + total_spend(eff) <= buyer["cash"]:
                final = counter
            else:
                drop(f"acquisition dropped: the owner of {target['id']} asked {counter:,.0f} for it; your offer was {price:,.0f}"
                     + (f" (your ceiling {ceiling:,.0f})" if ceiling is not None else "") + "; not agreed", "counter_declined")
                continue
        else:
            drop(f"acquisition dropped: the owner of {target['id']} refused the offer of {price:,.0f}"
                 + (f" ({resp['reason'][:120]})" if resp.get("reason") else ""), "refused")
            continue
        eff["acquisition"] = {"target": target["id"], "price": round(final, 2), "agreed_price": round(final, 2),
                              "offered_price": price, "seller_owner": seller_owner}
        sold.add(target["id"])
        rec.update(outcome="agreed", final_price=round(final, 2))
        if final != price:
            d["negotiation_note"] = f"acquisition of {target['id']} agreed at the owner's counter price {final:,.0f} (offer {price:,.0f})"
        records.append(rec)
    adjudication["negotiations"] = records
    return records


# --- v0.9: the owners' working card and decision ledger (memory_mode "card"), after the summary-card memory of
#     AgenTRPG / Agentopia, adapted to monthly decisions: five bounded sections the owner rewrites in a two-stage month-end
#     review (a read-only lesson with the verdicts on the ledger entries due, then a rewrite of the affected sections
#     only); a decision ledger the engine writes from the records (every executed change with the owner's stated reason
#     and expected effect, due for review after LEDGER_REVIEW_AFTER_MONTHS; plan parts the area did not carry out); and a
#     read-only system_sync block the bookkeeper renders (official state, competitors, the ledger). The card never
#     changes the world: decisions are carried out only through the monthly plan. ---
MEMORY_MODES = ("playbook", "card")
CARD_SECTIONS = ("goals_and_constraints", "market_and_rivals", "tested_facts", "standing_decisions_and_open_questions",
                 "recent_experiences")
CARD_EDITABLE_SECTIONS = CARD_SECTIONS[:4]
CARD_SECTION_MAX_CHARS = 800
CARD_SECTIONS_GUIDE = {
    "goals_and_constraints": "your targets, your cash policy and the area's rules you have learned (limits, floors, what needs what)",
    "market_and_rivals": "what the other four restaurants are doing (windows, prices, staff, promotions) and what you make of it",
    "tested_facts": "what your own books have shown, each with its month and figures (price and volume, hours and custom, staff and load)",
    "standing_decisions_and_open_questions": "what you intend to keep doing, what you want to test next and what is unresolved",
    "recent_experiences": "written by the bookkeeper: your last three month-end lessons",
}
LEDGER_REVIEW_AFTER_MONTHS = 2
LEDGER_VERDICTS = ("keep", "drop", "need_more_data")
LEDGER_UNANSWERED_MAX = 3


def empty_card_notes(initial_text: str = "") -> dict:
    """Notes of one owner under memory_mode 'card'. ``initial_text`` (a --playbook-file entry) seeds the standing
    decisions section."""
    card = {s: "" for s in CARD_SECTIONS}
    if initial_text:
        card["standing_decisions_and_open_questions"] = str(initial_text)[:CARD_SECTION_MAX_CHARS]
    return {"mode": "card", "playbook": "", "lessons": [], "card": card, "card_versions": {s: 0 for s in CARD_SECTIONS},
            "card_history": [], "ledger": []}


def is_card_notes(notes: dict | None) -> bool:
    return bool(notes) and notes.get("mode") == "card" and isinstance(notes.get("card"), dict)


def card_view(notes: dict) -> dict:
    return {"note": ("your private working card: five sections; you rewrite the first four in your month-end review, the "
                     "bookkeeper fills recent_experiences from your own lessons; nobody else reads it"),
            "sections_guide": dict(CARD_SECTIONS_GUIDE),
            "sections": {s: notes["card"].get(s, "") for s in CARD_SECTIONS},
            "versions": {s: int((notes.get("card_versions") or {}).get(s, 0)) for s in CARD_SECTIONS}}


def ledger_entries_from_month(month: int, executed: dict, settled: dict, proposal: dict | None, rules: dict,
                              start_index: int = 0) -> list[dict]:
    """The decision ledger entries of one store-month, written from the records: every change the engine carried out
    (kind, what changed, the owner's stated reason and expected effect; due for review after LEDGER_REVIEW_AFTER_MONTHS)
    and, when the plan was not carried out, one 'not_carried_out' entry with the area's reason."""
    prop = proposal or {}
    reason = str(prop.get("reasoning") or "")[:LEDGER_TEXT_MAX]
    expected = str(prop.get("expected_effect") or "")[:LEDGER_TEXT_MAX]
    eff = (executed.get("executed_action") or {}).get("effects") or {}
    entries: list[dict] = []
    n = start_index

    def add(kind: str, what: str, status: str = "provisional", review_after: int = LEDGER_REVIEW_AFTER_MONTHS,
            area_reason: str | None = None) -> None:
        nonlocal n
        n += 1
        e = {"id": f"D{int(month):02d}-{n}", "month": int(month), "kind": kind, "what": what, "reason": reason,
             "expected": expected, "status": status, "review_month": int(month) + review_after, "verdicts": [],
             "evidence_refs": [f"plans/M{int(month):02d}", f"books/M{int(month):02d}"]}      # v0.9.1: where to look
        if area_reason is not None:
            e["area_reason"] = area_reason
        entries.append(e)

    if executed.get("status") == "executed":
        p, emp, hrs, q = settled["price"], settled["employees"], settled["opening_hours"], settled["quality"]
        if p["delta"]:
            add("average_check", f"average check {p['before']} -> {p['after']}")
        if emp["delta"]:
            add("staffing", f"staff {emp['before']} -> {emp['after']} people")
        of = settled.get("open_from")
        if hrs["delta"] or (of and of["delta"]):
            if of:
                add("opening_window", f"opens from {int(of['after']):02d}:00 for {hrs['after']} hours a day (was from "
                                      f"{int(of['before']):02d}:00 for {hrs['before']} hours)")
            else:
                add("opening_window", f"opening hours {hrs['before']} -> {hrs['after']} a day")
        flows = settled.get("flows") or {}
        inv = float(flows.get("investment", 0.0) or 0.0)
        ad = float(flows.get("advertising_spend", 0.0) or 0.0)
        so = float(flows.get("solicitation_spend", 0.0) or 0.0)
        spend = inv - ad - so
        bonus = float((settled.get("appeal_bonus_this_month") or {}).get("value", 0.0) or 0.0)
        if q["delta"] > 0:
            add("quality_investment", f"spent {spend:,.0f} on quality; quality {q['before']} -> {q['after']}")
        if bonus:
            add("promotion", f"promotion this month (appeal {bonus:+.3f}" + (f", spent {spend:,.0f}" if q["delta"] <= 0 and spend > 0.004 else "") + ")",
                review_after=1)
        elif q["delta"] <= 0 and spend > 0.004:
            add("one_off_spend", f"spent {spend:,.0f} without a lasting quality gain or a promotion")
        if isinstance(eff.get("advertising"), dict) and ad > 0.004:
            where = eff["advertising"].get("district")
            add("advertising", f"advertising {ad:,.0f} " + ("across the whole area" if where == "all" else f"in {district_label(where, rules)}"))
        if isinstance(eff.get("solicitation"), dict) and so > 0.004:
            add("solicitation", f"staff approached the people of {district_label(eff['solicitation'].get('district'), rules)} (spent {so:,.0f})")
    else:
        add("plan_not_carried_out", str((executed.get("proposed") or {}).get("action") or "")[:200], status="not_carried_out",
            review_after=1, area_reason=str(executed.get("reason") or "")[:LEDGER_TEXT_MAX])
    return entries


def _ledger_brief(e: dict) -> dict:
    out = {k: e[k] for k in ("id", "month", "kind", "what", "reason", "expected", "status", "review_month", "area_reason") if k in e}
    if e.get("verdicts"):
        out["verdicts"] = list(e["verdicts"])
    return out


def ledger_summary(notes: dict, month: int) -> dict:
    """The ledger as the owner sees it when planning ``month``: active entries, those due for review, plan parts not
    carried out last month and entries closed last month."""
    ledger = notes.get("ledger") or []
    active = [e for e in ledger if e["status"] == "provisional"]
    due = [e["id"] for e in active if int(e["review_month"]) <= int(month)]
    not_done = [e for e in ledger if e["status"] == "not_carried_out" and int(e["month"]) == int(month) - 1]
    closed = [e for e in ledger if e.get("closed_month") == int(month) - 1]
    return {"note": ("every change the area carried out for you is recorded here with the reason and expected effect you gave; "
                     f"an entry comes up for review {LEDGER_REVIEW_AFTER_MONTHS} months after the change, in your month-end "
                     "review, where you keep it, drop it or ask for more data; dropping an entry changes nothing by itself"),
            "active": [_ledger_brief(e) for e in active], "due_for_review_this_month": due,
            "plan_parts_not_carried_out_last_month": [_ledger_brief(e) for e in not_done],
            "closed_last_month": [_ledger_brief(e) for e in closed]}


def apply_ledger_review(notes: dict, review: list[dict], month: int) -> list[str]:
    """Apply the owner's verdicts to the entries due in ``month`` and age the rest: an entry due and unanswered
    LEDGER_UNANSWERED_MAX times expires; a not_carried_out entry is shown once and then noted. Returns the ids changed."""
    ledger = notes.setdefault("ledger", [])
    by_id = {e["id"]: e for e in ledger}
    changed: list[str] = []
    for r in review or []:
        e = by_id.get(r.get("id"))
        if e is None or e["status"] != "provisional" or int(e["review_month"]) > int(month):
            continue
        v = r["verdict"]
        e.setdefault("verdicts", []).append({"month": int(month), "verdict": v, "evidence": str(r.get("evidence", ""))[:EVIDENCE_TEXT_MAX],
                                             "books": f"books/M{int(month):02d}"})
        e.setdefault("evidence_refs", [])
        if f"books/M{int(month):02d}" not in e["evidence_refs"]:
            e["evidence_refs"].append(f"books/M{int(month):02d}")
        if v == "keep":
            e["status"], e["closed_month"] = "kept", int(month)
        elif v == "drop":
            e["status"], e["closed_month"] = "dropped", int(month)
        else:
            e["review_month"] = int(month) + 1
        changed.append(e["id"])
    for e in ledger:
        if e["status"] == "provisional" and int(e["review_month"]) <= int(month) and e["id"] not in changed:
            e["unanswered"] = int(e.get("unanswered", 0)) + 1
            if e["unanswered"] >= LEDGER_UNANSWERED_MAX:
                e["status"], e["closed_month"] = "expired", int(month)
                changed.append(e["id"])
        elif e["status"] == "not_carried_out" and int(e["month"]) < int(month):
            e["status"], e["closed_month"] = "noted", int(month)
    return changed


def refresh_recent_experiences(notes: dict) -> None:
    lessons = list(notes.get("lessons") or [])[-3:]
    text = " | ".join(f"M{int(x['month'])}: {str(x['lesson'])[:250]}" for x in lessons)
    notes["card"]["recent_experiences"] = text[:CARD_SECTION_MAX_CHARS]


def write_card_sections(notes: dict, sections: dict, month: int) -> dict:
    """Write the rewritten sections (editable ones only, bounded), bump their versions and keep the history."""
    written = {}
    for k, text in (sections or {}).items():
        if k not in CARD_EDITABLE_SECTIONS:
            continue
        text = str(text or "")[:CARD_SECTION_MAX_CHARS]
        if text == notes["card"].get(k, ""):
            continue
        notes["card"][k] = text
        notes["card_versions"][k] = int(notes["card_versions"].get(k, 0)) + 1
        notes["card_history"].append({"month": int(month), "section": k, "version": notes["card_versions"][k], "text": text})
        written[k] = text
    return written


def system_sync_view(world: dict, store: dict, notes: dict, rules: dict, month: int) -> dict:
    """The read-only block the bookkeeper renders for one owner: official state, the competitors as they stand, the
    decision ledger. The owner's own books by daypart are in its 'operations' block."""
    dayparts = dayparts_enabled(rules)

    def window(x: dict):
        return opening_window_text(x, rules) if dayparts else x.get("opening_hours", rules["opening_hours_default"])

    official = {"month_being_planned": int(month), "status": store.get("status", "open"), "average_check": store["price"],
                "employees": store["employees"], "opening_window": window(store), "quality": store["quality"],
                "reputation": store["reputation"], "cash": store["cash"]}
    rivals = [{"id": x["id"], "name": x.get("name"), "neighbourhood": x["district"], "status": x.get("status"),
               "opening_window": window(x), "average_check": x["price"], "employees": x["employees"],
               "last_action": (x["history"][-1]["action_text"] if x.get("history") else None)}
              for x in world["stores"] if x["id"] != store["id"]]
    return {"note": ("written by the area's bookkeeper from the official records; you cannot change it; your own books by "
                     "daypart are in 'operations'"),
            "official_state": official, "competitors_now": rivals, "decision_ledger": ledger_summary(notes, month)}


def card_review_prompt(rules: dict | None = None, persona: dict | None = None) -> str:
    """Stage one of the month-end review under memory_mode 'card': the lesson, the verdicts on the ledger entries due
    and the card sections to rewrite (read-only: nothing is written yet)."""
    geo = geography(rules)
    where = f"in {geo['name']}" if geo else "in a town of five districts"
    who = (((" About you, the manager: " if geo else " About you, the owner: ")
            + str(persona.get("personality_description", "")).strip()) if persona else "")
    return (
        f"You manage one fast-food restaurant {where}.{who} The month has just ended and you write your private month-end "
        "review. You receive this month's plan and its outcome, your books (the results, the itemised settlement and, when the "
        "area keeps them, the books by daypart), the area's announcement and public status report (every restaurant's changes "
        "this month), the other four restaurants as they now stand, your working card and the entries of your decision "
        "ledger that are due for review. Reply with JSON only: {\"lesson\": \"at most 600 characters: what your restaurant did "
        "this month, what happened to its sales, costs, profit, reputation and customers, and what you conclude, with the "
        "figures that support it\", \"ledger_review\": [{\"id\": \"entry id\", \"verdict\": \"keep\" | \"drop\" | "
        "\"need_more_data\", \"evidence\": \"the figures from your books that support the verdict\"}], \"affected_sections\": "
        "[\"the sections of your working card that this month should change, from goals_and_constraints, market_and_rivals, "
        "tested_facts, standing_decisions_and_open_questions; [] when none\"]}. Give a verdict for every entry listed as due: "
        "'keep' means the change stays your standing practice, 'drop' means you no longer stand by it (to reverse it you must "
        "plan the reversal next month; the review itself changes nothing), 'need_more_data' postpones the review by a month. "
        "Write only what you have seen or concluded yourself, and keep what the public report says about others apart from "
        "what your own books show. Your working card's 'references' name your records by address (lessons/M02, books/M02, "
        "plans/M02, ledger/D01-3, sections/<name>, profile); if you need one for a verdict, reply first with {\"read\": [up to "
        "three addresses]} and the records are returned to you with the same request, once.")


def card_update_prompt(rules: dict | None = None, persona: dict | None = None) -> str:
    """Stage two of the month-end review: rewrite the affected sections of the working card, the rest untouched."""
    geo = geography(rules)
    where = f"in {geo['name']}" if geo else "in a town of five districts"
    who = (((" About you, the manager: " if geo else " About you, the owner: ")
            + str(persona.get("personality_description", "")).strip()) if persona else "")
    return (
        f"You manage one fast-food restaurant {where}.{who} You now rewrite the sections of your private working card named "
        "in 'sections_to_rewrite', in the light of this month's lesson, the public status report, the other four restaurants "
        "as they now stand, your official state and the ledger: keep what still "
        "holds, correct what the figures contradict, drop what no longer matters, and give each fact its month and source "
        f"(your books, the public report, the briefing). Each section is at most {CARD_SECTION_MAX_CHARS} characters; the "
        "sections not named stay as they are. Writing in the card changes nothing in the world: decisions are carried out "
        "only through your monthly plan. Reply with JSON only: {\"sections\": {\"<section name>\": \"new text\", ...}} with "
        "exactly the sections named.")


def _card_review_from(raw: Any, due_ids: list[str]) -> tuple[dict | None, list[str]]:
    if not isinstance(raw, dict):
        return None, [f"review is not a JSON object ({type(raw).__name__})"]
    errors: list[str] = []
    lesson = str(raw.get("lesson", "") or "").strip()[:LESSON_MAX_CHARS]
    review, seen = [], set()
    items = raw.get("ledger_review")
    for item in (items if isinstance(items, list) else []):
        if not isinstance(item, dict):
            continue
        eid = str(item.get("id", "")).strip()
        v = str(item.get("verdict", "")).strip().lower().replace(" ", "_").replace("-", "_")
        if eid not in due_ids:
            errors.append(f"ledger_review: {eid!r} is not due this month; ignored")
            continue
        if v not in LEDGER_VERDICTS:
            errors.append(f"ledger_review {eid}: verdict {v!r} not understood; ignored")
            continue
        if eid in seen:
            continue
        seen.add(eid)
        review.append({"id": eid, "verdict": v, "evidence": str(item.get("evidence", "") or "")[:EVIDENCE_TEXT_MAX]})
    missing = [i for i in due_ids if i not in seen]
    if missing:
        errors.append(f"ledger_review: no verdict for {missing}")
    secs = raw.get("affected_sections") or []
    if isinstance(secs, str):
        secs = [secs]
    if not isinstance(secs, list):
        secs = []
    affected = [s for s in CARD_EDITABLE_SECTIONS if s in secs]
    unknown = [s for s in secs if s not in CARD_EDITABLE_SECTIONS]
    if unknown:
        errors.append(f"affected_sections: {unknown} ignored")
    if not lesson and not review:
        return None, ["review has neither a lesson nor ledger verdicts"] + errors
    return {"lesson": lesson, "ledger_review": review, "affected_sections": affected}, errors


def _card_update_from(raw: Any, sections: list[str]) -> tuple[dict | None, list[str]]:
    if not isinstance(raw, dict):
        return None, [f"card update is not a JSON object ({type(raw).__name__})"]
    secs = raw.get("sections")
    if not isinstance(secs, dict):
        secs = {k: v for k, v in raw.items() if k in CARD_EDITABLE_SECTIONS}
    out, errors = {}, []
    for k, v in secs.items():
        if k not in sections:
            errors.append(f"section {k!r} was not requested; ignored")
            continue
        text = str(v or "").strip()
        if len(text) > CARD_SECTION_MAX_CHARS:
            errors.append(f"section {k} truncated to {CARD_SECTION_MAX_CHARS} characters")
            text = text[:CARD_SECTION_MAX_CHARS]
        out[k] = text
    missing = [s for s in sections if s not in out]
    if missing:
        errors.append(f"sections not rewritten: {missing}")
    if not out:
        return None, ["no requested section was rewritten"] + errors
    return {"sections": out}, errors


# --- v0.9.1: per-restaurant record store (memory_mode 'card'), after AgenTRPG's per-persona directories. Every
#     restaurant owns a directory of independent records (profile, working card, persistent sections, decision ledger,
#     lessons, books, plans); the judge keeps its prompt and monthly packs; the area keeps its public records. The
#     working card and the system_sync block refer to records by address (lessons/M02, books/M02, plans/M02,
#     ledger/D01-3, sections/<name>, profile); an owner may put up to READ_MAX addresses in 'read' and receives those
#     records before answering the same request again (one extra round, plan and review stages). The files are
#     canonical: a resumed run reloads the cards and ledgers from them. ---
READ_MAX = 3
REF_PATTERN = re.compile(r"^(?:(lessons|books|plans)/M(\d{2})|ledger/(D\d{2}-\d+)|sections/([a-z_]+)|(profile))$")
RECORD_LAYOUT = {
    "restaurants/<id>/profile.json": "background (brand), facts, capability card, economics, calibration",
    "restaurants/<id>/card.json": "the working card as the owner sees it: sections, references, system_sync",
    "restaurants/<id>/sections/<section>.jsonl": "persistent layer: one full version of a section per line",
    "restaurants/<id>/ledger/decisions.jsonl": "decision ledger: one full entry per line, the last line of an id is current",
    "restaurants/<id>/lessons/Mxx.md": "the month-end lesson",
    "restaurants/<id>/books/Mxx.json": "the month's ledger row, itemised settlement and books by daypart (M00 = reference month)",
    "restaurants/<id>/plans/Mxx.json": "plan, the judge's decision and check, outcome, review verdicts, card update",
    "judge/prompt.txt": "the environment model's system prompt", "judge/Mxx.json": "what the judge received and answered",
    "public/status_reports.jsonl": "every restaurant's changes each month", "public/history.jsonl": "the public history rows",
    "public/catalogue.json": "the latest catalogue"}


def _requested_reads(raw: Any) -> list[str]:
    if not isinstance(raw, dict):
        return []
    reads = raw.get("read")
    if isinstance(reads, str):
        reads = [reads]
    if not isinstance(reads, list):
        return []
    out: list[str] = []
    for r in reads:
        if isinstance(r, str) and r.strip() and r.strip() not in out:
            out.append(r.strip())
    return out[:READ_MAX]


class RunStore:
    """The record store of one run (memory_mode 'card'): writes, lists and reads the records of every restaurant, the
    judge and the area. Addresses are relative to the restaurant's own directory; an owner can never read another
    restaurant's records."""

    def __init__(self, output: Path):
        self.root = Path(output)
        self.rest, self.judge, self.public = self.root / "restaurants", self.root / "judge", self.root / "public"

    def dir(self, sid: str) -> Path:
        return self.rest / sid

    # ---- restaurant records
    def write_profile(self, sid: str, store: dict, profile_entry: dict | None, rules: dict) -> None:
        prof = {"restaurant_id": sid, "name": store.get("name"), "neighbourhood": district_label(store["district"], rules),
                "brand": copy.deepcopy(store.get("brand") or (profile_entry or {}).get("brand") or {}),
                "facts": copy.deepcopy(store.get("facts") or {}), "capabilities": copy.deepcopy(store.get("capabilities") or {}),
                "economics": copy.deepcopy(store.get("economics") or {}),
                "calibration": copy.deepcopy((profile_entry or {}).get("_calibration") or {})}
        write_json(self.dir(sid) / "profile.json", prof)

    def write_books(self, sid: str, month: int, row: dict | None, settled: dict | None, pnl: dict | None, note: str | None = None) -> None:
        obj = {"month": int(month), "ledger_row": row, "settlement": settled, "books_by_daypart": pnl}
        if note:
            obj["note"] = note
        write_json(self.dir(sid) / "books" / f"M{int(month):02d}.json", obj)

    def write_lesson(self, sid: str, month: int, lesson: str) -> None:
        p = self.dir(sid) / "lessons" / f"M{int(month):02d}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(str(lesson), encoding="utf-8")

    def write_plan(self, sid: str, month: int, **fields: Any) -> None:
        p = self.dir(sid) / "plans" / f"M{int(month):02d}.json"
        obj = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"month": int(month)}
        obj.update(fields)
        write_json(p, obj)

    def append_section(self, sid: str, section: str, month: int, version: int, text: str) -> None:
        append_jsonl(self.dir(sid) / "sections" / f"{section}.jsonl", {"month": int(month), "version": int(version), "text": text})

    def append_ledger(self, sid: str, entry: dict) -> None:
        append_jsonl(self.dir(sid) / "ledger" / "decisions.jsonl", entry)

    def write_card(self, sid: str, notes: dict, system_sync: dict, references: dict, month: int) -> None:
        card = {"month_being_planned": int(month),
                "sections": {s: {"text": notes["card"].get(s, ""), "version": int((notes.get("card_versions") or {}).get(s, 0)),
                                 "ref": f"sections/{s}"} for s in CARD_SECTIONS},
                "references": references, "system_sync": system_sync}
        write_json(self.dir(sid) / "card.json", card)

    # ---- the references catalogue (program-generated): addresses and one-line overviews of the owner's own records
    def references(self, sid: str, notes: dict, month: int) -> dict:
        d = self.dir(sid)

        def overview_books(p: Path) -> str:
            try:
                b = json.loads(p.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                return ""
            row = b.get("ledger_row") or {}
            if not row:
                return b.get("note", "")[:120]
            load = row.get("service_load")
            return (f"meals {float(row.get('units_sold', 0)):,.0f}, revenue {float(row.get('revenue', 0)):,.0f}, net profit "
                    f"{float(row.get('net_profit', 0)):,.0f}" + (f", load {float(load):.0%}" if load not in (None, "") else "")
                    + (" (reference month, bookkeeper's estimate)" if b.get("note") else ""))

        def overview_plan(p: Path) -> str:
            try:
                b = json.loads(p.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                return ""
            prop, outcome = b.get("proposal") or {}, b.get("outcome") or {}
            return f"{str(prop.get('action', ''))[:100]} -> {outcome.get('status', '?')}"

        lessons = sorted((d / "lessons").glob("M*.md")) if (d / "lessons").exists() else []
        books = sorted((d / "books").glob("M*.json")) if (d / "books").exists() else []
        plans = sorted((d / "plans").glob("M*.json")) if (d / "plans").exists() else []
        ledger = notes.get("ledger") or []
        shown = [e for e in ledger if e["status"] in ("provisional", "not_carried_out") or e.get("closed_month") == int(month) - 1]
        return {"note": ("addresses of your own records kept by the bookkeeper; a reference is not the record: put up to "
                         f"{READ_MAX} addresses in 'read' to receive those records before you answer"),
                "profile": "profile",
                "sections": [f"sections/{s}" for s in CARD_SECTIONS if notes["card"].get(s)],
                "lessons": [{"ref": f"lessons/{p.stem}", "overview": p.read_text(encoding='utf-8')[:120]} for p in lessons[-10:]],
                "books": [{"ref": f"books/{p.stem}", "overview": overview_books(p)} for p in books[-13:]],
                "plans": [{"ref": f"plans/{p.stem}", "overview": overview_plan(p)} for p in plans[-10:]],
                "ledger": [{"ref": f"ledger/{e['id']}", "overview": f"{e['kind']}: {e['what'][:80]} [{e['status']}]"} for e in shown]}

    def read_ref(self, sid: str, ref: str) -> Any:
        """The record at an address, or None. Only the restaurant's own records, only the known address forms."""
        m = REF_PATTERN.match(str(ref or "").strip())
        if not m:
            return None
        d = self.dir(sid)
        kind, mm, eid, section, profile = m.groups()
        try:
            if profile:
                p = d / "profile.json"
                return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
            if kind == "lessons":
                p = d / "lessons" / f"M{mm}.md"
                return p.read_text(encoding="utf-8") if p.exists() else None
            if kind in ("books", "plans"):
                p = d / kind / f"M{mm}.json"
                return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
            if eid:
                p = d / "ledger" / "decisions.jsonl"
                if not p.exists():
                    return None
                found = None
                for line in p.read_text(encoding="utf-8").splitlines():
                    if line.strip():
                        e = json.loads(line)
                        if e.get("id") == eid:
                            found = e
                return found
            if section:
                p = d / "sections" / f"{section}.jsonl"
                if section not in CARD_SECTIONS or not p.exists():
                    return None
                lines = [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
                return lines[-1] if lines else None
        except (OSError, ValueError):
            return None
        return None

    def load_notes(self, sid: str) -> dict | None:
        """Rebuild an owner's notes from its records (resume): sections from their latest versions, the ledger from the
        last line of every id, the lessons from the files. None when the restaurant has no directory."""
        d = self.dir(sid)
        if not d.exists():
            return None
        notes = empty_card_notes()
        for s in CARD_SECTIONS:
            p = d / "sections" / f"{s}.jsonl"
            if p.exists():
                lines = [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
                for ln in lines:
                    notes["card_history"].append({"month": ln["month"], "section": s, "version": ln["version"], "text": ln["text"]})
                if lines:
                    notes["card"][s] = lines[-1]["text"]
                    notes["card_versions"][s] = int(lines[-1]["version"])
        notes["card_history"].sort(key=lambda h: (h["month"], h["section"], h["version"]))
        p = d / "ledger" / "decisions.jsonl"
        if p.exists():
            latest: dict[str, dict] = {}
            for line in p.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    e = json.loads(line)
                    latest[e["id"]] = e
            notes["ledger"] = list(latest.values())
        if (d / "lessons").exists():
            for f in sorted((d / "lessons").glob("M*.md")):
                notes["lessons"].append({"month": int(f.stem[1:]), "lesson": f.read_text(encoding="utf-8")})
        refresh_recent_experiences(notes)
        return notes

    # ---- judge and public records
    def write_judge_prompt(self, text: str) -> None:
        self.judge.mkdir(parents=True, exist_ok=True)
        (self.judge / "prompt.txt").write_text(str(text), encoding="utf-8")

    def write_judge_month(self, month: int, payload: dict, adjudication: dict) -> None:
        write_json(self.judge / f"M{int(month):02d}.json", {"month": int(month), "received": payload, "answered": adjudication})

    def append_status_report(self, month: int, text: str) -> None:
        append_jsonl(self.public / "status_reports.jsonl", {"month": int(month), "text": text})

    def append_history(self, row: dict) -> None:
        append_jsonl(self.public / "history.jsonl", row)

    def write_catalogue(self, month: int, catalogue: Any) -> None:
        write_json(self.public / "catalogue.json", {"month": int(month), "catalogue": catalogue})


def preview_hold_month(world: dict, scenario_cfg: dict | None = None) -> dict:
    """A deterministic hold month from the current state (rule environment, no shocks), used before the first month as
    the bookkeeper's reference: {store_id: {"hourly_units": [...], "ledger": row}}. The world itself is not changed."""
    w = copy.deepcopy(world)
    engine, env = WorldEngine(), RuleEnvironment(w["rules"])
    nxt, snap = engine.begin_month(w, scenario_cfg)
    props = [_hold_proposal(s["id"], snap["month"]) for s in nxt["stores"]]
    adj = env.adjudicate(snap, props)
    _, ev = engine.settle(nxt, snap, props, adj)
    hourly = (ev.get("hourly") or {}).get("units_served") or {}
    return {r["store_id"]: {"hourly_units": list(hourly.get(r["store_id"]) or []), "ledger": dict(r)} for r in ev["ledger"]}


def load_playbooks(spec: Any) -> dict:
    """Initial playbooks for a run: a JSON file or dict {"MCD-1": text, ..., "*": text for every store}."""
    if spec is None:
        return {}
    if isinstance(spec, (str, Path)):
        pth = Path(spec)
        if not pth.exists():
            raise FileNotFoundError(f"Playbook file not found: {pth}")
        spec = json.loads(pth.read_text(encoding="utf-8"))
    if not isinstance(spec, dict):
        raise ValueError("Playbooks must be a JSON object {agent_id or '*': text}")
    out = {}
    for aid in AGENT_IDS:
        text = spec.get(aid, spec.get("*", ""))
        if text:
            out[aid] = str(text)[:PLAYBOOK_MAX_CHARS]
    return out

ENV_SYSTEM_PROMPT = (
    "You are the environment of a town with five districts (North, East, South, West and Central, arranged in a "
    "ring); at the start each district has one fast-food restaurant. You own none of them and favour none. At the "
    "start of each month you receive the town report (including 'public_history': every restaurant's past actions "
    "and results and your own past announcements) together with every restaurant's plan for the month, and you "
    "return one adjudication. (1) For each restaurant: decide whether its plan is approved, give a short reason, "
    "write a one-sentence public_summary, and translate the plan into its concrete effects: price (null or 7..25), "
    "one_off_spend (cash for investments, promotions or other measures), employees_delta (-3..3; the result must "
    "stay within 3..20; hiring requires cash above 10000), hours_delta (-4..4 daily opening hours; result 8..18; "
    "wages and capacity scale with hours), quality_delta (0..0.03, only with one_off_spend >= 1000), "
    "attractiveness_adjustment (-0.2..0.2, this month only, for promotions, deals, coupons, loyalty programmes and "
    "events: record their cost as one_off_spend and their pull as attractiveness_adjustment), advertising (null, "
    "or {spend, district or 'all'}: only for plans that describe publicity such as flyers, posters, social media, "
    "ads or sponsorship; residents of the target district get to know the restaurant better), solicitation "
    "(null, or {spend, district}: only for plans that describe staff approaching, canvassing, visiting or inviting "
    "the residents of a district in person, including door-to-door visits and street teams), contract_bid (null, "
    "or {institution, discount}: only for plans that offer to supply, cater for or partner with one of the town's "
    "institutions, the school in North, the factory in East, the clinic in South, the office park in West or the "
    "university in Central, giving the discount as a fraction such as 0.15), acquisition (null, or {target, price}: "
    "only for plans that offer to buy another restaurant for a stated price; its owner decides afterwards). "
    "Equipment, training, "
    "renovation and other real investments are one_off_spend with a quality_delta. Money for advertising or "
    "solicitation goes only inside those objects, not into one_off_spend as well. All spending together "
    "(one_off_spend + advertising + solicitation) stays within 10000 and the restaurant's cash. Translate only "
    "what a plan itself states in its text or parameters: "
    "never add a measure the plan does not mention, never copy another restaurant's plan, and give for each "
    "restaurant a 'basis' naming the words of its plan each effect comes from. If a plan asks for something the "
    "town has no channel for (for example opening a second branch, borrowing money, changing the rent, or acting "
    "for another restaurant), set approved to false with the reason 'no channel for ...' and all "
    "effects to zero instead of translating it into something else. Be proportionate and consistent across "
    "months and across restaurants: a small promotion is a small spend and a small adjustment; vague or "
    "impossible plans get zero effects; reject plans that break these limits or common sense. Each employee "
    "serves about 13 meals per operating day (330 per month); a "
    "restaurant selling more than its staff can serve loses reputation; the town report's 'units' block has the "
    "cost structure. (2) Write one public announcement that all five restaurants will "
    "read. (3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, "
    "demand_multiplier 0.9..1.1 per district, and district 'flows' in whole people by age band: extra births "
    "(0..2x the district's baseline births), extra deaths, and migration in or out (total within +/-2% of the "
    "district population). The town report's 'demographics' block shows each district's residents by age band, "
    "the births, deaths and ageing already applied this month, and how many residents are customers (children "
    "under 5 buy nothing). Changes listed in 'exogenous_events' are already in effect this month; do not add "
    "them again and do not add migration in the same direction to that district. Do not state "
    "revenue, profit, cash or sales figures; they follow from the effects you record. Keep the answer compact: in "
    "'effects' write only the keys you set (leave out null or zero ones), leave out 'macro_shock' when there is no "
    "shock, list under 'district_shocks' only the districts you change, keep each 'reason', 'basis' and "
    "'public_summary' under 25 words and the public text under 150 words. Reply with JSON only, "
    "matching: " + json.dumps(ADJUDICATION_SCHEMA)
)


def load_actions(spec: Any) -> dict:
    """Manual monthly plans: a JSON file path or a list of {month, agent_id, action, parameters, reasoning,
    expected_effect}. Returns {(month, agent_id): entry}. Entries replace the model's proposal for that store and
    month; stores/months without an entry are decided by the model (or the mock) as usual."""
    if spec is None:
        return {}
    if isinstance(spec, (str, Path)):
        p = Path(spec)
        if not p.exists():
            raise FileNotFoundError(f"Actions file not found: {p}")
        spec = json.loads(p.read_text(encoding="utf-8"))
    if isinstance(spec, dict) and "actions" in spec:
        spec = spec["actions"]
    if not isinstance(spec, list):
        raise ValueError("Actions must be a JSON list of {month, agent_id, action, parameters}")
    out: dict = {}
    for i, e in enumerate(spec):
        if not isinstance(e, dict):
            raise ValueError(f"Action #{i} is not an object")
        month, aid = e.get("month"), e.get("agent_id")
        if not isinstance(month, int) or month < 1:
            raise ValueError(f"Action #{i}: month must be an integer >= 1")
        if not isinstance(aid, str) or not re.fullmatch(r"MCD-\d+", aid):
            raise ValueError(f"Action #{i}: unknown agent_id {aid!r} (expected MCD-1, MCD-2, ...)")
        if not isinstance(e.get("action"), str) or not e["action"].strip():
            raise ValueError(f"Action #{i}: 'action' must be a non-empty string (write 'hold' for no change)")
        params = e.get("parameters", {}) or {}
        if not isinstance(params, dict):
            raise ValueError(f"Action #{i}: 'parameters' must be an object")
        if (month, aid) in out:
            raise ValueError(f"Action #{i}: duplicate entry for {aid} in month {month}")
        out[(month, aid)] = {"action": e["action"].strip(), "parameters": params,
                             "reasoning": str(e.get("reasoning", "manual plan")),
                             "expected_effect": str(e.get("expected_effect", ""))}
    return out


ENV_SYSTEM_PROMPT_DESCRIPTIVE = ENV_SYSTEM_PROMPT.replace(
    "(2) Write one public announcement that all five restaurants will read.",
    "(2) Write a short public note (two sentences at most) that all five restaurants will read: facts only, such "
    "as a town-wide condition or an event you set this month. The town publishes its own status report with every "
    "restaurant's changes, resulting state and each district's population in any case, so do not repeat those. "
    "Do not advise, recommend, encourage or evaluate anyone's plans, and do not use words such as 'should', "
    "'advised' or 'encouraged'.")
assert ENV_SYSTEM_PROMPT_DESCRIPTIVE != ENV_SYSTEM_PROMPT

# --- v0.7: environment prompt variants (scripted shocks, strict schema, heterogeneous restaurants) built from the
#     frozen text by replacing known sentences; with the defaults the text is the v0.6.12 one. ---
_ENV_SHOCK_SENTENCE = (
    "(3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, "
    "demand_multiplier 0.9..1.1 per district, and district 'flows' in whole people by age band: extra births "
    "(0..2x the district's baseline births), extra deaths, and migration in or out (total within +/-2% of the "
    "district population). The town report's 'demographics' block shows each district's residents by age band, "
    "the births, deaths and ageing already applied this month, and how many residents are customers (children "
    "under 5 buy nothing). Changes listed in 'exogenous_events' are already in effect this month; do not add "
    "them again and do not add migration in the same direction to that district. ")
_ENV_SCRIPTED_SENTENCE = (
    "(3) The town's conditions for the month (economic index, district demand, population) are set by the town "
    "itself, not by you: you set no shocks and no flows. Changes listed in 'exogenous_events' are already in effect. ")
_ENV_COMPACT_SENTENCE = (
    "Keep the answer compact: in 'effects' write only the keys you set (leave out null or zero ones), leave out "
    "'macro_shock' when there is no shock, list under 'district_shocks' only the districts you change, keep each ")
_ENV_STRICT_SENTENCE = (
    "Fill in every field of the answer schema (null for an effect object you do not set, 0 for a number you do not "
    "set, the current price or null for an unchanged price), keep each ")
_ENV_CAPACITY_SENTENCE = (
    "Each employee serves about 13 meals per operating day (330 per month); a restaurant selling more than its staff "
    "can serve loses reputation; the town report's 'units' block has the cost structure. ")
_ENV_PROFILE_CAPACITY_SENTENCE = (
    "The restaurants differ in costs and in how many meals one employee can serve (the town report's 'units' block "
    "has the town's reference values); a restaurant selling more than its staff can serve loses reputation and turns "
    "customers away. Judge every plan by the same standard whatever the restaurant's brand or size. ")
# v0.7.1: under the diminishing quality rule the judge only marks a spend as a quality investment; the engine sets the gain
_ENV_QUALITY_FRAGMENT = "quality_delta (0..0.03, only with one_off_spend >= 1000)"
_ENV_DIMINISHING_QUALITY_FRAGMENT = ("quality_delta (any positive number marks the spend as a quality investment, only with "
                                     "one_off_spend >= 1000; the town itself sets the size of the gain from the spend, with "
                                     "diminishing returns and a quality ceiling of 1.4, so do not state a cap)")
_ENV_QUALITY_SCHEMA_FRAGMENT = "permanent quality gain 0..0.03, only when one_off_spend >= 1000"
_ENV_DIMINISHING_QUALITY_SCHEMA_FRAGMENT = ("permanent quality gain: any positive number marks the spend as a quality "
                                            "investment (one_off_spend >= 1000); the town sets the size of the gain")
# v0.7.2: under the dayparts rule the judge may record a daily window (open_from / open_to) instead of only hours_delta
_ENV_HOURS_FRAGMENT = "hours_delta (-4..4 daily opening hours; result 8..18; wages and capacity scale with hours)"
_ENV_DAYPARTS_HOURS_FRAGMENT = ("hours_delta (-4..4, extends or shortens the day at closing time) or open_from and open_to (the new "
                                "daily window on the 24-hour clock, 0..24, when the plan states opening or closing times; a "
                                "restaurant may open 4 to 24 hours a day; staff on duty, wages and utilities follow the hours "
                                "by the town's own rule)")
_ENV_HOURS_SCHEMA_FRAGMENT = '"hours_delta": "integer -4..4 change of daily opening hours; result 8..18 (wages and capacity scale with hours)"'
_ENV_DAYPARTS_HOURS_SCHEMA_FRAGMENT = ('"hours_delta": "integer -4..4 change of daily opening hours at closing time (0 when open_from / open_to are given)", '
                                       '"open_from": "null, or the new opening hour 0..23 when the plan states one", '
                                       '"open_to": "null, or the new closing hour 1..24 (24 = midnight) when the plan states one"')
for _s in (_ENV_SHOCK_SENTENCE, _ENV_COMPACT_SENTENCE, _ENV_CAPACITY_SENTENCE, _ENV_QUALITY_FRAGMENT, _ENV_QUALITY_SCHEMA_FRAGMENT,
           _ENV_HOURS_FRAGMENT, _ENV_HOURS_SCHEMA_FRAGMENT):
    assert _s in ENV_SYSTEM_PROMPT, _s[:40]


def env_system_prompt(style: str = "free", shocks: bool = True, strict: bool = False, profile_world: bool = False,
                      quality_mode: str = "step", hours_model: str = "legacy") -> str:
    """The environment model's system prompt. ``shocks=False`` (scripted worlds): the model sets no town conditions;
    ``strict=True`` (Responses API with a JSON schema): every schema field is filled; ``profile_world``: the capacity
    sentence points at the per-restaurant figures; ``quality_mode='diminishing'`` (v0.7.1): the quality_delta sentence
    says the town sets the gain instead of naming the legacy 0.03 cap. Defaults reproduce ENV_SYSTEM_PROMPT /
    _DESCRIPTIVE exactly."""
    if style not in ENV_STYLES:
        raise ValueError(f"style must be one of {ENV_STYLES}")
    if quality_mode not in QUALITY_MODES:
        raise ValueError(f"quality_mode must be one of {QUALITY_MODES}")
    if hours_model not in HOURS_MODELS:
        raise ValueError(f"hours_model must be one of {HOURS_MODELS}")
    text = ENV_SYSTEM_PROMPT_DESCRIPTIVE if style == "descriptive" else ENV_SYSTEM_PROMPT
    if quality_mode == "diminishing":
        text = text.replace(_ENV_QUALITY_FRAGMENT, _ENV_DIMINISHING_QUALITY_FRAGMENT)
        text = text.replace(_ENV_QUALITY_SCHEMA_FRAGMENT, _ENV_DIMINISHING_QUALITY_SCHEMA_FRAGMENT)
    if hours_model == "dayparts":                                 # v0.7.2
        text = text.replace(_ENV_HOURS_FRAGMENT, _ENV_DAYPARTS_HOURS_FRAGMENT)
        text = text.replace(_ENV_HOURS_SCHEMA_FRAGMENT, _ENV_DAYPARTS_HOURS_SCHEMA_FRAGMENT)
    if not shocks:
        text = text.replace(_ENV_SHOCK_SENTENCE, _ENV_SCRIPTED_SENTENCE)
    if strict:
        text = text.replace(_ENV_COMPACT_SENTENCE, _ENV_STRICT_SENTENCE)
        text = text.replace("Reply with JSON only, matching: " + json.dumps(ADJUDICATION_SCHEMA),
                            "Reply with JSON only, matching the answer schema: " + json.dumps(adjudication_json_schema(shocks, hours_model)))
    if profile_world:
        text = text.replace(_ENV_CAPACITY_SENTENCE, _ENV_PROFILE_CAPACITY_SENTENCE)
    return text


def adjudication_json_schema(shocks: bool = True, hours_model: str = "legacy", cost_index: bool = False,
                             check: bool = False) -> dict:
    """Strict JSON schema (every property required, no extra properties) for the environment's answer, used with the
    Responses API's structured outputs. Without ``shocks`` the schema has no macro_shock / district_shocks; under the
    v0.7.2 dayparts hours rule the effects carry open_from / open_to (nullable); with ``check`` (v0.9 capability cards)
    every decision carries the admissibility step."""
    def obj(props: dict, nullable: bool = False) -> dict:
        return {"type": ["object", "null"] if nullable else "object", "properties": props, "required": list(props),
                "additionalProperties": False}
    effects = obj({"price": {"type": ["number", "null"]}, "one_off_spend": {"type": "number"},
                   "employees_delta": {"type": "integer"}, "hours_delta": {"type": "integer"},
                   **({"open_from": {"type": ["integer", "null"]}, "open_to": {"type": ["integer", "null"]}} if hours_model == "dayparts" else {}),
                   "quality_delta": {"type": "number"}, "attractiveness_adjustment": {"type": "number"},
                   "advertising": obj({"spend": {"type": "number"}, "district": {"type": "string"}}, nullable=True),
                   "solicitation": obj({"spend": {"type": "number"}, "district": {"type": "string"}}, nullable=True),
                   "contract_bid": obj({"institution": {"type": "string"}, "discount": {"type": "number"}}, nullable=True),
                   "acquisition": obj({"target": {"type": "string"}, "price": {"type": "number"}}, nullable=True)})
    decision = obj({"agent_id": {"type": "string"}, **({"check": {"type": "string"}} if check else {}),
                    "approved": {"type": "boolean"}, "reason": {"type": "string"},
                    "public_summary": {"type": "string"}, "basis": {"type": "string"}, "effects": effects})
    props = {"public_explanation": {"type": "string"}, "decisions": {"type": "array", "items": decision}}
    if shocks:
        props["macro_shock"] = obj({"economic_index_multiplier": {"type": "number"}, "note": {"type": "string"}})
        props["district_shocks"] = {"type": "array", "items": obj({"district": {"type": "string"},
                                                                    "demand_multiplier": {"type": "number"},
                                                                    "population_delta": {"type": "integer"},
                                                                    "note": {"type": "string"}})}
    if cost_index:                                        # v0.8: input-cost indices relative to the start of the run
        props["cost_index"] = obj({"food": {"type": "number"}, "wages": {"type": "number"}, "note": {"type": "string"}})
    return obj(props)


# --- v0.8: real-place worlds. The prompts below are built from the world's geography and rules (real neighbourhood
#     names, dollar limits, the monthly briefing, the input-cost indices). They are separate functions: the legacy
#     prompts above stay byte-identical (prompts/frozen_prompts_v0612/v071/v072.json). ---
def _money(x: Any) -> str:
    return f"{float(x):,.0f}"


def _neighbourhood_list(rules: dict) -> str:
    geo = geography(rules) or {"districts": {}}
    parts = []
    for n in DISTRICT_NAMES:
        d = geo["districts"].get(n) or {}
        lab = str(d.get("label", n))
        note = str(d.get("note") or "").strip()
        parts.append(f"{lab} ({note})" if note else lab)
    return "; ".join(parts)


def real_place_role_prompt(rules: dict, disclosure: str = "hidden", persona: dict | None = None, brand_shown: bool = True,
                           plan_detail: str = "specific", memory_mode: str = "playbook") -> str:
    """The owners' system prompt of a real-place world: the area and its neighbourhoods by their real names, the limits
    in the area's money, the opening-window rule (dayparts) and, when the world has them, the market channels. v0.9:
    with capability cards the catalogue is described; with memory_mode 'card' the working card, the system-synced block
    and the decision ledger are described (what the owner writes itself and what the bookkeeper writes)."""
    if disclosure not in DISCLOSURE_LEVELS:
        raise ValueError(f"disclosure must be one of {DISCLOSURE_LEVELS}")
    if plan_detail not in PLAN_DETAIL_MODES:
        raise ValueError(f"plan_detail must be one of {PLAN_DETAIL_MODES}")
    if memory_mode not in MEMORY_MODES:
        raise ValueError(f"memory_mode must be one of {MEMORY_MODES}")
    geo = geography(rules)
    if not geo:
        raise ValueError("real_place_role_prompt needs a world with a geography")
    told = disclosure == "told"
    dayparts = dayparts_enabled(rules)
    contracts = bool(rules.get("contracts_enabled"))
    acquisitions = bool(rules.get("acquisitions_enabled"))
    labels = [district_label(n, rules) for n in DISTRICT_NAMES]
    pmin, pmax = rules["price_min"], rules["price_max"]
    specific = (
        " State every measure precisely, in the 'action' text and in 'parameters': the new average check as a number "
        "(\"price\"); how many people you hire or let go (\"hire\" or \"layoff\"); "
        + ("your opening and closing hour on the 24-hour clock (\"open_from\" and \"open_to\")" if dayparts else
           "by how many hours a day you open longer or shorter (\"hours_delta\")")
        + "; and for every sum of money, what it buys and how much goes to each purpose, as a separate parameter per "
        "purpose, for example \"advertising\": 20000 naming the target neighbourhood or 'all', \"quality_investment\": "
        "30000 naming the equipment, renovation or training you buy, \"promotion\": 10000 naming the offer you run"
        + (", \"solicitation\": 8000 naming the neighbourhood" if told else "")
        + (", a contract bid naming the institution and the discount" if told and contracts else "")
        + (", or an offer to buy a restaurant naming it and the price" if told and acquisitions else "")
        + ". A sum of money without a stated purpose, a purpose without its sum, or a staffing, hours or price change "
        "without its number is returned to you for correction before the review, and the review reads only the "
        "'action' text and 'parameters', never your reasoning."
        if plan_detail == "specific" else "")
    institutions = ", ".join(f"{i['name']} in {district_label(i['district'], rules)}" for i in (rules.get("institutions") or []))
    measures = (
        "(the average check, staffing, the daily opening window, investing in quality through renovation, equipment or "
        "training, promotions, advertising campaigns in one neighbourhood or across the whole area, sending staff to "
        "approach the people of a neighbourhood in person"
        + (", offering a supply contract to one of the area's institutions" if contracts else "")
        + (", offering to buy another restaurant" if acquisitions else "")
        + ", any other measure a restaurant manager could take, or simply holding)"
        if told else
        "(the basic channels are the average check, staffing, the daily opening window and investing in quality through "
        "renovation, equipment or training; you may also propose any other measure a restaurant manager could take, and "
        "the review will tell you whether the area supports it; or simply holding)")
    extra_effects = (
        ", an advertising campaign (any spend within the limit, aimed at one neighbourhood or at all of them: people of "
        "the target neighbourhood get to know your restaurant better, which raises your sales there for a few months "
        "before it fades), and customer solicitation in one neighbourhood (any spend within the limit: this month part "
        "of what that neighbourhood's people would have spent at the other four restaurants comes to you, at a small "
        "cost to your reputation)"
        + (f", a supply contract bid ({institutions}: each orders a fixed number of meals a month at a discount; whoever "
           "offers the highest discount above the institution's minimum wins a contract for its term; current contracts "
           "and terms are in the area report's 'contracts' block)" if contracts else "")
        + (", and an offer to buy another restaurant at a stated price (its owner may accept, refuse or counter)" if acquisitions else "")
        + "; the exact rules are in the area report's 'world_limits'" if told else "")
    window = (
        f"your daily opening window (open_from and open_to on the 24-hour clock, {int(rules.get('dayparts_hours_min', 4))} to "
        f"{int(rules.get('dayparts_hours_max', 24))} hours a day, 24 hours = open all day; people eat out mostly at breakfast, "
        "lunch and dinner and little at night, and at each hour they choose among the restaurants open then; your staff on "
        f"duty follow the expected custom hour by hour, never fewer than {int(rules.get('min_staff_on_duty', 2))} people, and "
        "are paid per staffed hour; utilities cost per open hour; the area report's 'units' block gives the figures)"
        if dayparts else
        f"a change of daily opening hours (at most {int(rules.get('hours_delta_max', 4))} hours per month, "
        f"{int(rules.get('opening_hours_min', 8))} to {int(rules.get('opening_hours_max', 18))} hours; wages and service "
        "capacity scale with hours and longer hours draw somewhat more customers)")
    costs = (
        "Costs differ between restaurants: your own wage per full-time-equivalent employee, occupancy cost, food, "
        "packaging and other operating cost rates and service capacity per employee are in your private 'operations' "
        "block ('my_cost_structure'), together with your fixed costs, break-even sales, last month's service load and "
        "which neighbourhoods last month's revenue came from; the area report's 'units' block has the area's reference "
        "values. Serving more customers than your staff can handle lowers your reputation, and a restaurant cannot serve "
        "more than about a quarter above its capacity: customers beyond that are turned away and eat elsewhere (your "
        "'operations' block shows how many you turned away). Your private 'month_report' block summarises last month's "
        "books (revenue, each cost line, profit, margin, cash), your capacity use, your share of the five restaurants' "
        "sales, the competitors' prices, staff, hours and last moves, and the changes from the month before. ")
    if rules.get("env_cost_index_enabled"):
        costs += ("Input costs move with the market: the area's monthly report states the level of food-and-packaging "
                  "costs and of wages relative to the start of the year, and your books carry those levels. ")
    brand = (" Your private 'my_brand' block describes your restaurant's brand, history and market position; the area "
             "report shows every restaurant's public brand profile and facts." if brand_shown else "")
    catalogue = (                                           # v0.9: capability cards
        " The area report's 'catalogue' states what every restaurant may adjust and within which limits, what the area "
        "has no channel for, and, for every restaurant including yours, its format (the dayparts its menu serves, the "
        "longest day it may open, delivery, seats), its current settings and the window its format allows; the review "
        "checks every plan against it before translating it. Opening in the hours of a daypart your menu does not serve "
        "draws only a small share of that hour's custom." if capability_cards_enabled(rules) else "")
    memory = (                                              # v0.9: working card, system-synced block, decision ledger
        " Your memory has two parts. 'working_card' is yours alone: five sections (goals_and_constraints, market_and_rivals, "
        "tested_facts, standing_decisions_and_open_questions, recent_experiences) that you rewrite in your private "
        "month-end review; nobody else reads or changes them, and writing something there changes nothing in the world. "
        "'system_sync' is written by the area's bookkeeper from the official records and you cannot change it: your "
        "restaurant's official state, the other four restaurants' current windows, prices and staff, and your decision "
        "ledger, in which every change you carry out is recorded with the reason and expected effect you gave and comes "
        "up for review after two months, when you must say from your books whether to keep it, drop it or wait for more "
        "data; plan parts the area did not carry out are listed there too."
        + (" Your 'operations' block carries last month's books by daypart and, before your first month, the bookkeeper's "
           "estimate of a month at your opening settings." if rules.get("report_dayparts_pnl") else "")
        + " Your working card ends with 'references': the addresses of your own records kept by the bookkeeper (lessons/M02, "
        "books/M02, plans/M02, ledger/D01-3, sections/<name>, profile), each with a one-line overview; a reference is not "
        "the record itself. If you need a record before deciding, put up to three addresses in \"read\" in your JSON: the "
        "records are returned to you and the same request is put to you again, once a month at most."
        + " Read the card and the ledger before you plan; a decision is carried out only through this month's plan."
        if memory_mode == "card" else "")
    who = (" About you, the manager: " + str(persona.get("personality_description", "")).strip()) if persona else ""
    days = int(rules["operating_days_per_month"])
    return (
        f"You manage one fast-food restaurant in {geo['name']}. {str(geo.get('description') or '').strip()} "
        f"The area is read as five neighbourhoods: {_neighbourhood_list(rules)}. Five fast-food restaurants in these "
        "neighbourhoods, yours among them, are the restaurants in this review; the other four are your competitors, and "
        "the area's many other eating places are where people eat when they do not come to one of the five. Your goals: "
        "stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), "
        "strongest (highest profit and cash) and most popular (best reputation) of the five. Each month, describe in "
        "your own words what your restaurant does this month: one or several concrete measures " + measures +
        " and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its "
        f"concrete effects: average check per customer ({pmin:g} to {pmax:g} dollars), a one-off cash spend this month "
        f"(all spending together at most {_money(rules['spend_max'])} dollars and not above your cash), a staffing change "
        f"(at most {int(rules['employees_delta_max'])} full-time-equivalent people per month, {int(rules['employees_min'])} to "
        f"{int(rules['employees_max'])} in total, hiring requires cash above {_money(rules['hire_cash_floor'])}), " + window +
        f", a lasting quality improvement for real investments (spend of at least {_money(rules['quality_spend_floor'])}), "
        "a temporary change in customer appeal for this month" + extra_effects + ". Only measures you actually state are "
        "carried out." + specific + " Plans that are vague, unaffordable or outside these limits are scaled down or "
        "rejected; a rejected plan means no change this month, and a plan that contains nothing the area can carry out "
        "has no effect that month. Each month you receive the start-of-month area report ('public_history' lists every "
        "restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each "
        "neighbourhood's people by age group and how many of them are fast-food customers; 'exogenous_events' lists "
        "changes to the area that took effect this month"
        + ("; 'briefing' gives the month's real conditions: consumer prices and input costs, employment and wages, consumer "
           "sentiment, transit ridership, the campus calendar, weather, events, street works and industry news, the same "
           "briefing the environment reads when it sets the month's demand and cost levels"
           if str(rules.get("briefing_audience", "environment")) == "all" else "")
        + "), your own private books (the 'operations' block) and your own "
        "memory, whose latest 'my_settlement' entry itemises every change to your restaurant last month: field, before, "
        "after, and what caused it. You do not see the other restaurants' plans for the current month. A month has "
        f"{days} operating days; all money is in US dollars. " + costs + "People in the area spend their fast-food "
        "budget partly at the five restaurants and partly elsewhere; customers choose by price, store quality, "
        "reputation, how well they know a restaurant, and distance." + brand + catalogue + memory + who
        + " Reply with JSON only, matching: " + json.dumps(PROPOSAL_SCHEMA_CARD if memory_mode == "card" else PROPOSAL_SCHEMA))


def real_place_adjudication_schema(rules: dict, shocks: bool = True) -> dict:
    """The answer format named in the real-place environment prompt (non-strict endpoints): the legacy schema with the
    area's limits, neighbourhood labels and, when enabled, the cost indices."""
    labels = [district_label(n, rules) for n in DISTRICT_NAMES]
    pmin, pmax = rules["price_min"], rules["price_max"]
    d, emin, emax = int(rules["employees_delta_max"]), int(rules["employees_min"]), int(rules["employees_max"])
    effects = {
        "price": f"null, or the new average check per customer {pmin:g}..{pmax:g}",
        "one_off_spend": f"cash paid this month for investments, promotions or other measures, 0..{_money(rules['spend_max'])} "
                         "(0 = none); all spending together (one_off_spend + advertising + solicitation) stays within "
                         f"{_money(rules['spend_max'])} and the restaurant's cash",
        "employees_delta": f"integer -{d}..{d}; the result must stay within {emin}..{emax} full-time-equivalent employees; "
                           f"hiring needs cash above {_money(rules['hire_cash_floor'])}",
    }
    hd = int(rules.get("hours_delta_max", 4))
    if dayparts_enabled(rules):
        effects.update({"hours_delta": f"integer -{hd}..{hd} change of daily opening hours at closing time (0 when open_from / open_to are given)",
                        "open_from": "null, or the new opening hour 0..23 when the plan states one",
                        "open_to": "null, or the new closing hour 1..24 (24 = midnight) when the plan states one"})
    else:
        effects["hours_delta"] = (f"integer -{hd}..{hd} change of daily opening hours; result {int(rules.get('opening_hours_min', 8))}.."
                                  f"{int(rules.get('opening_hours_max', 18))}")
    if rules.get("quality_investment_mode", "step") == "diminishing":
        effects["quality_delta"] = ("permanent quality gain: any positive number marks the spend as a quality investment "
                                    f"(one_off_spend >= {_money(rules['quality_spend_floor'])}); the area's rule sets the size of the gain")
    else:
        effects["quality_delta"] = f"permanent quality gain 0..{rules['quality_step']}, only when one_off_spend >= {_money(rules['quality_spend_floor'])}"
    effects["attractiveness_adjustment"] = "-0.2..0.2 temporary demand effect for this month only (promotions, deals, events)"
    effects["advertising"] = (f"null, or {{\"spend\": money, \"district\": \"{'|'.join(labels)}|all\"}}: a publicity campaign (flyers, "
                              "posters, social media, ads) that makes the restaurant better known among the people of the target "
                              "neighbourhood(s) for a few months; only when the plan describes such publicity")
    effects["solicitation"] = (f"null, or {{\"spend\": money, \"district\": \"{'|'.join(labels)}\"}}: staff approach the people of that "
                               "neighbourhood in person this month and divert some customers from the other restaurants, at some cost "
                               "to reputation; only when the plan describes approaching, canvassing or inviting customers")
    if rules.get("contracts_enabled"):
        ids = "|".join(i["id"] for i in (rules.get("institutions") or []))
        effects["contract_bid"] = (f"null, or {{\"institution\": \"{ids}\", \"discount\": fraction 0..{rules.get('contract_discount_max', 0.5)}}}: "
                                   "an offer to supply that institution's meals at the discount; only when the plan offers to supply, "
                                   "cater for or partner with an institution")
    if rules.get("acquisitions_enabled"):
        effects["acquisition"] = ("null, or {\"target\": \"MCD-n or the restaurant's name\", \"price\": money}: an offer to buy that "
                                  "restaurant for the price; only when the plan offers to buy another restaurant for a stated price")
    schema: dict = {"public_explanation": "string: one public announcement broadcast to every restaurant, written as the month's news"}
    if shocks:
        step, dstep, pct = rules["econ_index_step"], rules["district_demand_step"], rules["district_shock_pct"]
        schema["macro_shock"] = {"economic_index_multiplier": f"number {1 - step:g}..{1 + step:g} (1.0 = no change this month)",
                                 "note": "string"}
        schema["district_shocks"] = {"<neighbourhood label>": {
            "population_delta": f"integer within +/-{100 * pct:g}% of the neighbourhood's population (people moving in or out)",
            "demand_multiplier": f"number {1 - dstep:g}..{1 + dstep:g} (1.0 = none)",
            "note": "string"}}
        if rules.get("env_cost_index_enabled"):
            fr = rules.get("food_cost_index_range") or DEFAULT_RULES["food_cost_index_range"]
            wr = rules.get("wage_index_range") or DEFAULT_RULES["wage_index_range"]
            schema["cost_index"] = {"food": f"number {fr[0]:g}..{fr[1]:g}: level of food-and-packaging costs relative to the start of the run",
                                    "wages": f"number {wr[0]:g}..{wr[1]:g}: level of the wage bill relative to the start of the run",
                                    "note": "string"}
    schema["decisions"] = [{"agent_id": "string",
                            **({"check": "string: step one, the measures of the plan that are admissible under the restaurant's "
                                         "catalogue entry and the limits, and those that are not, with the reason"}
                               if capability_cards_enabled(rules) else {}),
                            "approved": "boolean", "reason": "string",
                            "public_summary": "one short public sentence saying what the restaurant did",
                            "effects": effects,
                            "basis": "string: for every non-zero effect, the words of the plan it was read from"}]
    return schema


def real_place_env_prompt(rules: dict, style: str = "free", shocks: bool = True, strict: bool = False) -> str:
    """The environment model's system prompt of a real-place world: the area by its real name, the five neighbourhoods,
    the limits in the area's money, the monthly briefing (real conditions) from which it sets the area's demand and,
    when enabled, the input-cost indices."""
    if style not in ENV_STYLES:
        raise ValueError(f"style must be one of {ENV_STYLES}")
    geo = geography(rules)
    if not geo:
        raise ValueError("real_place_env_prompt needs a world with a geography")
    labels = [district_label(n, rules) for n in DISTRICT_NAMES]
    pmin, pmax = rules["price_min"], rules["price_max"]
    d, emin, emax = int(rules["employees_delta_max"]), int(rules["employees_min"]), int(rules["employees_max"])
    hd = int(rules.get("hours_delta_max", 4))
    contracts, acquisitions = bool(rules.get("contracts_enabled")), bool(rules.get("acquisitions_enabled"))
    cost_index = bool(rules.get("env_cost_index_enabled")) and shocks
    hours = (f"hours_delta (-{hd}..{hd}, extends or shortens the day at closing time) or open_from and open_to (the new daily "
             f"window on the 24-hour clock, 0..24, when the plan states opening or closing times; a restaurant may open "
             f"{int(rules.get('dayparts_hours_min', 4))} to {int(rules.get('dayparts_hours_max', 24))} hours a day; staff on duty, "
             "wages and utilities follow the hours by the area's own rule)"
             if dayparts_enabled(rules) else
             f"hours_delta (-{hd}..{hd} daily opening hours; result {int(rules.get('opening_hours_min', 8))}.."
             f"{int(rules.get('opening_hours_max', 18))}; wages and capacity scale with hours)")
    quality = (("quality_delta (any positive number marks the spend as a quality investment, only with one_off_spend >= "
                f"{_money(rules['quality_spend_floor'])}; the area itself sets the size of the gain from the spend, with diminishing "
                f"returns and a quality ceiling of {rules['quality_max']}, so do not state a cap)")
               if rules.get("quality_investment_mode", "step") == "diminishing" else
               f"quality_delta (0..{rules['quality_step']}, only with one_off_spend >= {_money(rules['quality_spend_floor'])})")
    institutions = ", ".join(f"{i['name']} in {district_label(i['district'], rules)}" for i in (rules.get("institutions") or []))
    channels = (
        "advertising (null, or {spend, district or 'all'}: only for plans that describe publicity such as flyers, posters, "
        "social media, ads or sponsorship; people of the target neighbourhood get to know the restaurant better), "
        "solicitation (null, or {spend, district}: only for plans that describe staff approaching, canvassing, visiting or "
        "inviting the people of a neighbourhood in person, including street teams and sampling)"
        + (f", contract_bid (null, or {{institution, discount}}: only for plans that offer to supply, cater for or partner with "
           f"one of the area's institutions, {institutions}, giving the discount as a fraction such as 0.15)" if contracts else "")
        + (", acquisition (null, or {target, price}: only for plans that offer to buy another restaurant for a stated price; "
           "its owner decides afterwards)" if acquisitions else ""))
    no_channel = ("opening a second branch, borrowing money, changing the rent, " +
                  ("" if contracts else "supplying an institution under contract, ") +
                  ("" if acquisitions else "buying another restaurant, ") + "or acting for another restaurant")
    announcement = (
        "(2) Write one public announcement that all five restaurants will read: the month's news for the area in plain "
        "words, including the conditions you set and why. "
        if style == "free" else
        "(2) Write a short public note (two sentences at most) that all five restaurants will read: facts only, such as "
        "an area-wide condition or an event you set this month. The area publishes its own status report with every "
        "restaurant's changes, resulting state and each neighbourhood's population in any case, so do not repeat those. "
        "Do not advise, recommend, encourage or evaluate anyone's plans, and do not use words such as 'should', 'advised' "
        "or 'encouraged'. ")
    if shocks:
        step, dstep, pct = rules["econ_index_step"], rules["district_demand_step"], rules["district_shock_pct"]
        conditions = (
            "(3) Set the area's conditions for the month from the 'briefing' you receive with the report (the month's real "
            "prices, employment, consumer sentiment, transit ridership, campus calendar, weather, events, construction and "
            "industry news) and from what the report shows: macro_shock.economic_index_multiplier "
            f"{1 - step:g}..{1 + step:g} for area-wide fast-food demand this month relative to last month (consumer "
            "sentiment, employment, tourism, weather, holidays, city-wide events), demand_multiplier "
            f"{1 - dstep:g}..{1 + dstep:g} per neighbourhood for local effects relative to last month (office attendance, "
            "the campus calendar, street works, closures, street events; name the neighbourhood by its label), and "
            f"district 'flows' in whole people (migration in or out, total within +/-{100 * pct:g}% of the neighbourhood's "
            "population; 'population' here counts the people who eat in the area, residents, workers and students alike)"
            + ((f", and cost_index: the level of the restaurants' food-and-packaging costs ({(rules.get('food_cost_index_range') or DEFAULT_RULES['food_cost_index_range'])[0]:g}.."
                f"{(rules.get('food_cost_index_range') or DEFAULT_RULES['food_cost_index_range'])[1]:g}) and of their wage bill "
                f"({(rules.get('wage_index_range') or DEFAULT_RULES['wage_index_range'])[0]:g}..{(rules.get('wage_index_range') or DEFAULT_RULES['wage_index_range'])[1]:g}) "
                "relative to the start of the run, as levels, not changes (for example food 1.04 when input costs stand about 4% "
                "above their level at the start; wages 1.03 after a 3% minimum-wage rise); the report's 'cost_index_last_month' "
                "shows the levels you set last time, and a month without a new value keeps them") if cost_index else "")
            + ". Multipliers compound from month to month, so a condition that persists is set once and then left at 1.0, "
            "and a condition that ends is reversed. The report's 'demographics' block shows each neighbourhood's people by "
            "age band and how many of them are customers. Changes listed in 'exogenous_events' are already in effect this "
            "month; do not add them again. ")
    else:
        conditions = ("(3) The area's conditions for the month (economic index, neighbourhood demand, population) are set by "
                      "the area itself, not by you: you set no shocks and no flows. Changes listed in 'exogenous_events' are "
                      "already in effect. ")
    compact = (
        "Fill in every field of the answer schema (null for an effect object you do not set, 0 for a number you do not set, "
        "the current price or null for an unchanged price), keep each "
        if strict else
        "Keep the answer compact: in 'effects' write only the keys you set (leave out null or zero ones), leave out "
        "'macro_shock' when there is no change, list under 'district_shocks' only the neighbourhoods you change, keep each ")
    cards = capability_cards_enabled(rules)
    schema_text = ("Reply with JSON only, matching the answer schema: "
                   + json.dumps(adjudication_json_schema(shocks, str(rules.get("hours_model", "legacy")), cost_index=cost_index, check=cards))
                   if strict else "Reply with JSON only, matching: " + json.dumps(real_place_adjudication_schema(rules, shocks)))
    step_one = (
        # v0.9: with capability cards the review has two steps, admissibility against the restaurant's catalogue entry and
        # the limits, then translation of the admissible measures into effects
        "You see every restaurant's plan and the area report, never a restaurant's private notes. (1) For each restaurant, "
        "work in two steps. Step one, admissibility: the report's 'catalogue' states what every restaurant may adjust and "
        "within which limits, what the area has no channel for, and, per restaurant, its format (the dayparts its menu "
        "serves, the longest day it may open, delivery, seats), its current settings and the window its format allows. "
        "Check every measure of the plan against the catalogue and against the limits below and write the result in "
        "'check': which measures are admissible and which are "
        "not, with the reason (a window longer than the format allows, a number outside the limits, a second branch, "
        "borrowing, acting for another restaurant, and so on). A plan whose measures all fail is rejected (approved false, "
        "all effects zero, the reason naming the failure). A plan with some inadmissible measures is approved for its "
        "admissible measures only: name the failed ones in 'check' and in 'reason' and leave them out of the effects. "
        "Opening in the hours of a daypart the menu does not serve is admissible but draws little custom; note it in "
        "'check' instead of refusing it. Step two, translation: give a short reason, write a one-sentence public_summary, "
        "and translate the admissible measures into their concrete effects: "
        if cards else
        "(1) For each restaurant: decide whether its plan is approved, give a short reason, write a one-sentence "
        "public_summary, and translate the plan into its concrete effects: ")
    return (
        f"You are the environment of {geo['name']}. {str(geo.get('description') or '').strip()} The area is read as five "
        f"neighbourhoods: {_neighbourhood_list(rules)}. Five fast-food restaurants in these neighbourhoods are under review; "
        "the area's many other eating places are 'elsewhere'. You own none of the five and favour none. At the start of "
        "each month you receive the area report (including 'public_history': every restaurant's past actions and results "
        "and your own past announcements) together with every restaurant's plan for the month"
        + (" and a 'briefing' with the month's real conditions" if shocks else "") + ", and you return one adjudication. "
        + step_one +
        f"price (null or {pmin:g}..{pmax:g}, the "
        "restaurant's average check per customer), one_off_spend (cash for investments, promotions or other measures), "
        f"employees_delta (-{d}..{d} full-time-equivalent people; the result must stay within {emin}..{emax}; hiring requires "
        f"cash above {_money(rules['hire_cash_floor'])}), " + hours + ", " + quality + ", attractiveness_adjustment (-0.2..0.2, "
        "this month only, for promotions, deals, coupons, loyalty offers and events: record their cost as one_off_spend "
        "and their pull as attractiveness_adjustment), " + channels + ". Equipment, training, renovation and other real "
        "investments are one_off_spend with a quality_delta. Money for advertising or solicitation goes only inside those "
        "objects, not into one_off_spend as well. All spending together (one_off_spend + advertising + solicitation) stays "
        f"within {_money(rules['spend_max'])} and the restaurant's cash. Translate only what a plan itself states in its text "
        "or parameters: never add a measure the plan does not mention, never copy another restaurant's plan, and give for "
        "each restaurant a 'basis' naming the words of its plan each effect comes from. If a plan asks for something the "
        f"area has no channel for (for example {no_channel}), set approved to false with the reason 'no channel for ...' "
        "and all effects to zero instead of translating it into something else. Be proportionate and consistent across "
        "months and across restaurants: a small promotion is a small spend and a small adjustment; vague or impossible "
        "plans get zero effects; reject plans that break these limits or common sense. The restaurants differ in costs "
        "and in how many customers one employee can serve (the area report's 'units' block has the reference values); a "
        "restaurant serving more than its staff can handle loses reputation and turns customers away. Judge every plan by "
        "the same standard whatever the restaurant's brand or size. " + announcement + conditions +
        "Do not state revenue, profit, cash or sales figures; they follow from the effects you record. " + compact +
        "'reason', 'basis' and 'public_summary' under 25 words and the public text under 200 words. " + schema_text)


def status_report(event: dict, world: dict) -> str:
    """Deterministic, advice-free public status report built from the month-end settlement."""
    st = event["settlement"]
    rules = world["rules"]
    districts = {s["id"]: district_label(s["district"], rules) for s in world["stores"]}
    exec_by = {r["agent_id"]: r for r in event["executed_actions"]}
    lines = [f"Month {event['month']} status report."]
    for sid, f in st["stores"].items():
        changes = []
        eff = (exec_by.get(sid, {}).get("executed_action") or {}).get("effects", {}) or {}
        for key, label, fmt in (("price", "price", "{}"), ("opening_hours", "opening hours", "{} h/day"),
                                ("employees", "staff", "{} people"), ("quality", "quality", "{:.2f}")):
            x = f[key]
            if x["delta"]:
                changes.append(f"{label} {fmt.format(x['before'])} -> {fmt.format(x['after'])}")
        if "open_from" in f and (f["open_from"]["delta"] or f["opening_hours"]["delta"]):
            changes.append(f"opens from {int(f['open_from']['after']):02d}:00 for {f['opening_hours']['after']} hours a day")
        if f["flows"]["investment"]:
            changes.append(f"spent {f['flows']['investment']:,.0f}")
        if f["appeal_bonus_this_month"]["value"]:
            changes.append("ran a promotion")
        if isinstance(eff.get("advertising"), dict):
            ad = eff["advertising"]
            changes.append(f"advertised {'town-wide' if ad['district'] == 'all' else 'in ' + district_label(ad['district'], rules)} "
                           f"(spent {ad['spend']:,.0f})")
        if isinstance(eff.get("solicitation"), dict):
            so = eff["solicitation"]
            changes.append(f"sent staff to approach residents of {district_label(so['district'], rules)} (spent {so['spend']:,.0f})")
        if f["owner"]["before"] != f["owner"]["after"]:
            changes.append(f"owner {f['owner']['before']} -> {f['owner']['after']}")
        if f.get("contract_result"):
            changes.append(f"contract bid {f['contract_result']}")
        if f["flows"].get("units_turned_away"):
            changes.append(f"turned away customers worth about {int(round(f['flows']['units_turned_away']))} meals "
                           f"(more came than its staff and hours could serve)")
        outcome = f["plan_outcome"]["status"]
        if outcome == "no_effect":
            changes.append("its plan had no effect (nothing in it the town could carry out)")
        elif outcome in ("rejected_by_environment", "rejected_by_engine"):
            changes.append(f"its plan was not carried out ({f['plan_outcome']['reason'][:120]})")
        if f["status"]["before"] != f["status"]["after"]:
            changes.append(f"status {f['status']['before']} -> {f['status']['after']}")
        desc = "; ".join(changes) if changes else "no changes"
        lines.append(f"{sid} ({districts.get(sid, '?')}): {desc}. Now price {f['price']['after']}, "
                     f"{f['opening_hours']['after']} h/day, {f['employees']['after']} staff, quality "
                     f"{f['quality']['after']:.2f}, reputation {f['reputation']['after']:.3f}, {f['status']['after']}.")
    open_n = sum(1 for s in world["stores"] if s["status"] == "open")
    for e in event.get("entries", []):
        lines.append(e["note"] + ".")
    for c in event.get("closures", []):
        lines.append(c["note"] + ".")
    for a in event.get("acquisitions", []):
        lines.append(a["note"] + f"; {a['target']} now belongs to {a['buyer_owner']}.")
    for a in event.get("contract_awards", []):
        lines.append(a["note"] + ".")
    for c in event.get("contracts_ended", []):
        lines.append(c["note"] + ".")
    if not event.get("entries") and not event.get("closures"):
        lines.append(f"No restaurant opened or closed; {open_n} of {len(world['stores'])} restaurants are operating.")
    else:
        lines.append(f"{open_n} of {len(world['stores'])} restaurants are operating.")
    for name, d in st["town"]["districts"].items():
        p, fl = d["population"], d["flows"]
        parts = []
        births = fl["births"] + fl["births_environment"]
        deaths = fl["deaths"] + fl["deaths_environment"]
        if births:
            parts.append(f"{births} births")
        if deaths:
            parts.append(f"{deaths} deaths")
        exo = sum(fl["migration_exogenous"].values())
        if exo:
            parts.append(f"{exo:+d} residents moved in from outside the town" if exo > 0 else f"{exo:+d} residents left the town")
        env = sum(fl["migration_environment"].values())
        if env:
            parts.append(f"{env:+d} other migration")
        detail = ", ".join(parts) if parts else "unchanged"
        lines.append(f"{district_label(name, rules)}: population {p['before']} -> {p['after']} ({detail}); customer-equivalents "
                     f"{d['customer_equivalents']['before']:.1f} -> {d['customer_equivalents']['after']:.1f}.")
    t = st["town"]
    idx_b, idx_a = t["economic_index"]["before"], t["economic_index"]["after"]
    idx_text = f"{idx_b} -> {idx_a}" if idx_b != idx_a else f"{idx_a}"
    market = (f"residents' fast-food budget {t['market_budget']['value']:,.0f}, of which {t['spent_at_restaurants']['value']:,.0f} "
              f"was spent at the town's restaurants and {t['spent_elsewhere']['value']:,.0f} at home or in other food shops"
              if t.get("spent_elsewhere", {}).get("value") else f"market budget {t['market_budget']['value']:,.0f}")
    if t.get("contract_revenue", {}).get("value"):
        c = t.get("contracts", {})
        if c.get("drawn_from_free_custom"):
            market += (f"; {c.get('meals', 0)} meals worth {c['drawn_from_free_custom']:,.0f} of this budget were eaten on "
                       f"institutional contracts, paying the contract holders {t['contract_revenue']['value']:,.0f}")
        else:
            market += f"; institutional contracts added {t['contract_revenue']['value']:,.0f}"
    lines.append(f"Town: economic index {idx_text}; {market}; total population "
                 f"{sum(d['population']['before'] for d in t['districts'].values())} -> "
                 f"{sum(d['population']['after'] for d in t['districts'].values())}.")
    ci = event.get("cost_index_applied")                     # v0.8: input-cost indices set by the environment
    if ci:
        lines.append(f"Input costs this month: food and packaging at {100 * float(ci['food']):.0f}% and wages at "
                     f"{100 * float(ci['wages']):.0f}% of their level at the start of the run.")
    return " ".join(lines)


def default_offer_response(info: dict) -> dict:
    """Deterministic seller rule (mock restaurants and scripted policies): value the restaurant at cash plus
    `owner_valuation_profit_months` x last monthly profit (if positive); accept at or above that, counter at that
    value if the offer reaches 70% of it, otherwise refuse."""
    me = info["your_restaurant"]
    months = int(info.get("valuation_profit_months", 6))
    value = round(float(me["cash"]) + months * max(0.0, float(me.get("last_profit", 0.0))), 2)
    price = float(info["offered_price"])
    if price >= value:
        return {"decision": "accept", "counter_price": None, "reason": f"offer {price:,.0f} covers cash plus {months} months of profit"}
    if price >= 0.7 * value:
        return {"decision": "counter", "counter_price": value, "reason": f"restaurant valued at {value:,.0f}"}
    return {"decision": "reject", "counter_price": None, "reason": f"offer {price:,.0f} is far below the value of {value:,.0f}"}


def _offer_from(raw: Any) -> tuple[dict | None, list[str]]:
    if not isinstance(raw, dict):
        return None, [f"offer response is not a JSON object ({type(raw).__name__})"]
    decision = str(raw.get("decision", "") or "").strip().lower()
    if decision in ("accept", "accepted", "yes", "sell"):
        decision = "accept"
    elif decision in ("counter", "counter-offer", "counteroffer", "negotiate"):
        decision = "counter"
    elif decision in ("reject", "refuse", "decline", "no", "rejected", "refused"):
        decision = "reject"
    else:
        return None, [f"offer response decision {raw.get('decision')!r} not understood"]
    counter = to_float(raw.get("counter_price", raw.get("price")), None)
    if decision == "counter" and (counter is None or counter <= 0):
        return None, ["counter-offer without a positive counter_price"]
    return {"decision": decision, "counter_price": round(counter, 2) if decision == "counter" else None,
            "reason": str(raw.get("reason", ""))[:300]}, []


def _reflection_from(raw: Any) -> tuple[dict | None, list[str]]:
    if not isinstance(raw, dict):
        return None, [f"reflection is not a JSON object ({type(raw).__name__})"]
    lesson = str(raw.get("lesson", "") or "").strip()[:LESSON_MAX_CHARS]
    playbook = str(raw.get("playbook", "") or "").strip()[:PLAYBOOK_MAX_CHARS]
    if not lesson and not playbook:
        return None, ["reflection has neither lesson nor playbook"]
    return {"lesson": lesson, "playbook": playbook}, []


class _ReflectMixin:
    def respond_to_offer(self, info: dict):
        """The owner's answer to an offer for one of its restaurants: ({decision, counter_price, reason}, record)."""
        record: dict[str, Any] = {"owner": self.agent_id, "month": info["month"], "source": "", "status": "ok", "errors": []}
        if isinstance(self.llm, (MockRestaurantLLM, PolicyRestaurant)):
            out, errors = _offer_from(default_offer_response(info))
            record.update(source="rule", errors=errors)
            return out, record
        record["source"] = "llm"
        try:
            raw, call = self.llm.json(OFFER_SYSTEM_PROMPT, info,
                                      context={"role": "restaurant_offer", "agent_id": self.agent_id, "month": info["month"]})
        except LLMCallError as e:
            record.update(status="llm_call_failed", errors=[str(e)[:300]])
            return None, record
        out, errors = _offer_from(raw)
        record.update(attempts=[call], errors=errors, status="ok" if out else "invalid", raw_output=raw)
        return out, record

    def reflect(self, info: dict, stage: str | None = None):
        """Month-end note of one restaurant: ({lesson, playbook} or None, record). Scripted policies keep none.
        v0.9 memory_mode 'card': stage 'review' -> ({lesson, ledger_review, affected_sections}, record) and stage
        'update' -> ({sections}, record)."""
        record: dict[str, Any] = {"agent_id": self.agent_id, "month": info["month"], "source": "", "status": "ok",
                                  "errors": [], "attempts": [], **({"stage": stage} if stage else {})}
        if isinstance(self.llm, PolicyRestaurant):
            return None, {**record, "source": self.llm.model, "status": "skipped"}
        due_ids = [e["id"] for e in (info.get("ledger_due") or [])] if stage == "review" else []
        sections = list((info.get("sections_to_rewrite") or {}).keys()) if stage == "update" else []

        def parse(raw: Any):
            if stage == "review":
                return _card_review_from(raw, due_ids)
            if stage == "update":
                return _card_update_from(raw, sections)
            return _reflection_from(raw)

        reader = getattr(self, "_records_for", None)
        if isinstance(self.llm, MockRestaurantLLM):
            raw = self.llm.reflect(info, stage) if stage else self.llm.reflect(info)
            if stage == "review" and reader is not None:        # v0.9.1: one read round in the review stage
                reads, records = reader(raw, False)
                if records is not None:
                    record["reads"] = [{"requested": reads, "returned": [r for r in reads if records[r] != "no such record"]}]
                    raw = self.llm.reflect({**info, "records_read": records}, stage)
            out, errors = parse(raw)
            record.update(source="mock", errors=errors, status="ok" if out else "invalid")
            return out, record
        record["source"] = "llm"
        prompt = ({"review": getattr(self, "review_prompt", None), "update": getattr(self, "update_prompt", None)}.get(stage)
                  or getattr(self, "reflection_prompt", REFLECTION_SYSTEM_PROMPT))
        role = {"review": "restaurant_review", "update": "restaurant_card_update"}.get(stage, "restaurant_reflection")
        try:
            raw, call = self.llm.json(prompt, info, context={"role": role, "agent_id": self.agent_id, "month": info["month"]})
            calls = [call]
            if stage == "review" and reader is not None:
                reads, records = reader(raw, False)
                if records is not None:
                    record["reads"] = [{"requested": reads, "returned": [r for r in reads if records[r] != "no such record"]}]
                    info = {**info, "records_read": records,
                            "note": "the records you asked for are attached; now answer the same request with your review"}
                    raw, call = self.llm.json(prompt, info, context={"role": role, "agent_id": self.agent_id,
                                                                    "month": info["month"], "read_round": True})
                    calls.append(call)
        except LLMCallError as e:
            record.update(status="llm_call_failed", errors=[str(e)[:300]], attempts=[e.record])
            return None, record
        out, errors = parse(raw)
        record.update(attempts=calls, errors=errors, status="ok" if out else "invalid", raw_output=raw)
        return out, record


class RestaurantAgent(_ReflectMixin):
    """Proposes one free-form action per month from the frozen snapshot + its own private memory. v0.7: an owner
    ``persona`` (private; only this agent's own prompts carry it), ``profile_world`` and ``brand_shown`` select the
    matching system prompt."""

    def __init__(self, llm, agent_id: str, max_retries: int = 1, disclosure: str = "hidden", persona: dict | None = None,
                 profile_world: bool = False, brand_shown: bool = False, plan_detail: str = "legacy", hours_model: str = "legacy",
                 rules: dict | None = None, memory_mode: str = "playbook"):
        self.llm, self.agent_id, self.max_retries = llm, agent_id, max_retries
        self.persona = dict(persona) if persona else None
        self.plan_detail = plan_detail
        self.rules = rules                                 # v0.8: the world's rules (real-place geography -> labels, limits)
        if memory_mode not in MEMORY_MODES:
            raise ValueError(f"memory_mode must be one of {MEMORY_MODES}")
        self.memory_mode = memory_mode                     # v0.9: 'card' = working card + decision ledger + system_sync
        if geography(rules):                               # v0.8: real-place world, prompt built from the geography and the rules
            self.system_prompt = real_place_role_prompt(rules, disclosure=disclosure, persona=self.persona, brand_shown=brand_shown,
                                                        plan_detail=plan_detail, memory_mode=memory_mode)
        else:
            if memory_mode == "card":
                raise ValueError("memory_mode 'card' needs a real-place world (a profile set with a geography)")
            self.system_prompt = role_system_prompt(disclosure, profile_world=profile_world, persona=self.persona, brand_shown=brand_shown,
                                                   plan_detail=plan_detail, hours_model=hours_model)
        self.reflection_prompt = reflection_system_prompt(self.persona, rules=rules)
        self.review_prompt = card_review_prompt(rules, self.persona)
        self.update_prompt = card_update_prompt(rules, self.persona)
        self.record_reader = None                          # v0.9.1: set by simulate(): address -> the owner's own record

    def _records_for(self, raw: Any, used: bool) -> tuple[list[str], dict | None]:
        """The records an answer asks for with 'read' (at most READ_MAX, once per request), fetched through the reader."""
        reads = _requested_reads(raw)
        if not reads or used or self.record_reader is None:
            return [], None
        return reads, {r: (lambda v: v if v is not None else "no such record")(self.record_reader(r)) for r in reads}

    def propose(self, snapshot: dict, private: dict, manual: dict | None = None):
        month = snapshot["month"]
        record: dict[str, Any] = {"agent_id": self.agent_id, "month": month, "snapshot_hash": snapshot["snapshot_hash"],
                                  "source": "", "attempts": [], "raw_output": None,
                                  "validation": {"ok": True, "errors": []}, "fallback_applied": False}
        if private["store"].get("status", "open") != "open":
            prop = Proposal(self.agent_id, month, "hold", {}, "Store is closed", "", "hold")
            record.update(source="closed_store", validation={"ok": True, "errors": []})
            return prop.to_dict(), {**record, **prop.to_dict()}
        if manual is not None:                      # user-specified plan for this store and month
            raw = {"agent_id": self.agent_id, "month": month, **manual}
            prop, errors = validate_proposal(raw, self.agent_id, month)
            record.update(source="manual", raw_output=raw, validation={"ok": not errors, "errors": errors},
                          fallback_applied=bool(errors))
            return prop.to_dict(), {**record, **prop.to_dict()}
        info = {"agent_id": self.agent_id, "snapshot": snapshot, "private": private}
        if isinstance(self.llm, (MockRestaurantLLM, PolicyRestaurant)):
            raw = self.llm.decide(info)
            reads, records = self._records_for(raw, False)      # v0.9.1: one read round for the mock as well
            if records is not None:
                record["reads"] = [{"requested": reads, "returned": [r for r in reads if records[r] != "no such record"]}]
                raw = self.llm.decide({**info, "records_read": records})
            record["source"] = "mock" if isinstance(self.llm, MockRestaurantLLM) else self.llm.model
            record["raw_output"] = raw
            prop, errors = validate_proposal(raw, self.agent_id, month)
        else:
            record["source"] = "llm"
            prop, errors = None, ["no attempt made"]
            feedback = None
            records_read: dict | None = None               # v0.9.1: the records the owner asked for (once per month)
            for attempt in range(1, self.max_retries + 2):
                user = dict(localize(info, self.rules))     # v0.8: a real-place world shows the districts' real labels
                if feedback:
                    user["validation_feedback"] = feedback
                if records_read is not None:
                    user["records_read"] = records_read
                try:
                    raw, call = self.llm.json(self.system_prompt, user,
                                              context={"role": "restaurant", "agent_id": self.agent_id,
                                                       "month": month, "schema_attempt": attempt})
                    reads, fetched = self._records_for(raw, records_read is not None)
                    if fetched is not None:                 # the owner asked to read its records: answer once more
                        records_read = fetched
                        record.setdefault("reads", []).append({"attempt": attempt, "requested": reads,
                                                               "returned": [r for r in reads if fetched[r] != "no such record"]})
                        record["attempts"].append({"attempt": attempt, "status": "read_round", "reads": reads, "call": call})
                        user = {**user, "records_read": records_read,
                                "note": "the records you asked for are attached; now answer the same request with your plan"}
                        raw, call = self.llm.json(self.system_prompt, user,
                                                  context={"role": "restaurant", "agent_id": self.agent_id,
                                                           "month": month, "schema_attempt": attempt, "read_round": True})
                except LLMCallError as e:
                    record["attempts"].append({"attempt": attempt, "status": "llm_call_failed", "detail": e.record})
                    prop, errors = Proposal(self.agent_id, month, "hold", {}, "fallback: LLM call failed", "", "hold"), [str(e)[:300]]
                    break
                record["raw_output"] = raw
                prop, errors = validate_proposal(raw, self.agent_id, month)
                detail = (plan_detail_errors(prop.action, raw.get("parameters") if isinstance(raw, dict) else None, self.rules)
                          if not errors and self.plan_detail == "specific" and prop.action_type == OPEN_ACTION else [])
                record["attempts"].append({"attempt": attempt, "status": "ok" if not errors else "schema_invalid",
                                           "errors": errors, "detail_errors": detail, "call": call})
                last = attempt == self.max_retries + 1
                if detail:                           # v0.7.1: a vague plan goes back to the owner with the corrections needed
                    spec = record.setdefault("specificity", {"ok": False, "returned": 0, "errors": []})
                    spec["returned"] += 0 if last else 1
                    spec["errors"] = detail
                if not errors and not detail:
                    if "specificity" in record:
                        record["specificity"].update(ok=True, errors=[])
                    break
                if not errors and last:
                    break                            # still vague after the retries: submitted as it stands, flagged
                feedback = ({"previous_output_rejected": raw, "errors": errors,
                             "instruction": "Fix the errors and reply with valid JSON only"} if errors else
                            {"previous_plan_returned": raw, "corrections_needed": detail,
                             "instruction": "State every measure with its number, purpose and target, then reply with valid JSON only"})
        record["validation"] = {"ok": not errors, "errors": errors}
        record["fallback_applied"] = bool(errors)
        return prop.to_dict(), {**record, **prop.to_dict()}


class EnvironmentModel:
    """Replaceable interface: adjudicate(snapshot, proposals) -> Adjudication dict."""
    kind = "abstract"

    def adjudicate(self, snapshot: dict, proposals: list[dict], briefing: dict | None = None) -> dict:
        raise NotImplementedError


class RuleEnvironment(EnvironmentModel):
    """Deterministic rules only: structured actions via feasibility rules and a fixed attractiveness table;
    free-form actions via keyword/number heuristics (no semantics beyond that); no shocks."""
    kind = "rule_env"

    def __init__(self, rules: dict | None = None):
        self.rules = rules or DEFAULT_RULES

    def adjudicate(self, snapshot: dict, proposals: list[dict], briefing: dict | None = None) -> dict:
        rules = self.rules
        stores = {s["id"]: s for s in snapshot["stores"]}
        decisions, approved, rejected = {}, [], []
        for p in proposals:
            aid, at = p["agent_id"], p["action_type"]
            if at in VALID_ACTIONS:
                ok, code, msg = check_feasibility(stores[aid], at, p["parameters"], rules)
                adj = 0.0
                if ok and at == "marketing":
                    adj = round(0.04 + 0.04 * p["parameters"]["budget"] / rules["marketing_max"], 4)
                elif ok and at == "renovate":
                    adj = 0.02
                effects, src = effects_from_structured(at, p["parameters"], rules, adj), "structured_rules"
            else:
                effects = heuristic_effects(p.get("action", ""), p["parameters"], rules, stores[aid].get("district"))
                ok, code, msg, _, notes = check_effects(stores[aid], effects, rules)
                src = "environment"
                if ok and is_noop(effects):
                    msg = "rule_env could not map the free-form action to any numeric effect; no change"
            decisions[aid] = Decision(aid, ok, f"[{code}] {msg}", effects, src,
                                      f"{aid}: {p.get('action', at)[:90]}").to_dict()
            (approved if ok else rejected).append(f"{aid}:{p.get('action', at)[:40]}")
        text = (f"Month {snapshot['month']} (rule_env): no environment-generated shocks. "
                f"Approved: {'; '.join(approved) or 'none'}. Rejected: {'; '.join(rejected) or 'none'}.")
        return Adjudication(snapshot["month"], self.kind, "rule_env", text,
                            {"economic_index_multiplier": 1.0, "note": "rule_env: no macro shock",
                             "origin": "rule_env", "is_simulation_assumption": True},
                            {n: {"population_delta": 0, "demand_multiplier": 1.0, "note": "", "origin": "rule_env",
                                 "is_simulation_assumption": True} for n in DISTRICT_NAMES},
                            decisions).to_dict()


class EnvironmentUnavailable(RuntimeError):
    """v0.7: raised instead of the rule_env fallback when the run was told not to substitute the environment model."""

    def __init__(self, message: str, record: dict | None = None):
        super().__init__(message)
        self.record = record or {}


class EnvironmentAgent(EnvironmentModel):
    """LLM-backed environment (hybrid_env by default, or llm_env). Output is validated and clamped;
    on LLM failure it falls back to RuleEnvironment for that month and records the failure (``fallback='rule'``), or
    (v0.7, ``fallback='abort'``) raises EnvironmentUnavailable so the run stops and is marked incomplete rather than
    continuing with a judge that was not the one under study."""

    def __init__(self, llm, kind: str = "hybrid_env", rules: dict | None = None, fallback: str = "rule"):
        if kind not in ("hybrid_env", "llm_env"):
            raise ValueError("EnvironmentAgent kind must be hybrid_env or llm_env")
        if fallback not in ENV_FALLBACKS:
            raise ValueError(f"fallback must be one of {ENV_FALLBACKS}")
        self.llm, self.kind, self.rules, self.fallback_mode = llm, kind, rules or DEFAULT_RULES, fallback
        self.style = self.rules.get("environment_announcement_style", "free")
        self.fallback = RuleEnvironment(self.rules)
        shocks = self.rules.get("env_shocks_source", "model") == "model"
        strict = bool(getattr(llm, "strict_schema", False))       # Responses API, or reasoning chat (OpenRouter)
        hours_model = str(self.rules.get("hours_model", "legacy"))
        cost_index = bool(self.rules.get("env_cost_index_enabled")) and shocks        # v0.8
        if strict and getattr(llm, "schema", None) is None:
            llm.schema = adjudication_json_schema(shocks, hours_model, cost_index=cost_index,
                                                  check=capability_cards_enabled(self.rules))
        if geography(self.rules):                          # v0.8: real-place world
            self.prompt = real_place_env_prompt(self.rules, style=self.style, shocks=shocks, strict=strict)
        else:
            self.prompt = env_system_prompt(self.style, shocks=shocks, strict=strict,
                                            profile_world=bool(self.rules.get("store_profiles_enabled")),
                                            quality_mode=str(self.rules.get("quality_investment_mode", "step")),
                                            hours_model=hours_model)

    def adjudicate(self, snapshot: dict, proposals: list[dict], briefing: dict | None = None) -> dict:
        call = None
        if isinstance(self.llm, MockEnvironmentLLM):
            raw, source = self.llm.judge(snapshot, proposals), "mock"
        else:
            payload = {"snapshot": localize(snapshot, self.rules), "proposals": localize(proposals, self.rules),   # v0.8: real labels
                       "env_kind": self.kind}
            if briefing:                                   # v0.8: this month's real-world conditions (macro and local data)
                payload["briefing"] = briefing
            try:
                raw, call = self.llm.json(self.prompt, payload, context={"role": "environment", "month": snapshot["month"]})
                source = "llm"
            except LLMCallError as e:
                if self.fallback_mode == "abort":
                    raise EnvironmentUnavailable(f"environment model call failed in month {snapshot['month']} and the run "
                                                 f"does not allow a rule-based substitute: {str(e)[:300]}", e.record) from e
                out = self.fallback.adjudicate(snapshot, proposals)
                out.update(env_kind=self.kind, source="fallback_rule_env",
                           failure={"reason": "environment LLM call failed; deterministic rule_env used for this month",
                                    "detail": e.record})
                out["public_explanation"] = ("[Environment model unavailable this month; rule-based adjudication used] "
                                             + out["public_explanation"])
                return out
        adj = validate_adjudication(raw, snapshot, proposals, self.kind, self.rules, source)
        adj.llm_call = call
        return adj.to_dict()


def make_environment(kind: str, llm=None, rules: dict | None = None, fallback: str = "rule") -> EnvironmentModel:
    if kind == "rule_env":
        return RuleEnvironment(rules)
    if kind in ("hybrid_env", "llm_env"):
        if llm is None:
            raise ValueError(f"{kind} requires an environment LLM (mock or OpenAI-compatible)")
        return EnvironmentAgent(llm, kind, rules, fallback)
    raise ValueError(f"Unknown env kind {kind!r}; choose from {ENV_KINDS}")


# ============================================================================================
# 6. Simulation driver, persistence and CLI
# ============================================================================================
DELTA_COLUMNS = ["month", "entity", "field", "unit", "before", "delta", "after", "sources"]
POPULATION_COLUMNS = ["month", "district", "age_band", "before", "births", "deaths", "aging_in", "aging_out",
                      "migration_exogenous", "migration_environment", "births_environment", "deaths_environment", "after"]
LEDGER_COLUMNS = ["month", "store_id", "district", "status", "price", "units_sold", "revenue", "variable_cost",
                  "food_cost", "packaging_cost", "other_operating_cost", "occupancy_cost",
                  "wages", "rent", "investment", "operating_profit", "net_profit", "opening_cash", "ending_cash",
                  "employees", "opening_hours", "quality", "reputation", "service_load", "units_demanded",
                  "units_turned_away", "revenue_turned_away", "in_overdraft",
                  "advertising_spend", "solicitation_spend", "solicitation_gain", "solicitation_loss",
                  "contract_revenue", "contract_meals", "acquisition_paid", "sale_proceeds", "owner",
                  "action_executed", "action_status"]
FLOW_COLUMNS = ["month", "origin", "population", "customer_equivalents", "economic_index", "district_index", "budget_per_customer_equivalent",
                "district_budget", "destination_store", "share", "amount", "solicitation_transfer", "turned_away",
                "unallocated", "channel"]
RUN_FILES = ("prompts.jsonl", "events.jsonl", "snapshots.jsonl", "financial_ledger.csv", "district_flows.csv",
             "state_deltas.csv", "population.csv", "checkpoint.json", "summary.json",
             "final_world.json", "initial_world.json", "run_metadata.json")


ROLE_THINK_EXTRA = {"chat_template_kwargs": {"enable_thinking": True}}   # Qwen3 reasoning (vLLM-style field)


def build_models(mode: str, env_kind: str, seed: int, role_model=None, env_model=None, base_url=None,
                 timeout: float = 60.0, max_retries: int = 2, json_mode: bool = False, role_policy: str | None = None,
                 role_temperature: float = 0.2, role_max_tokens: int = 800, role_think: bool = False,
                 role_think_budget: int = 2500, role_base_url=None, env_base_url=None, env_api=None,
                 env_reasoning_effort: str = "low", env_max_output_tokens: int = 4000, api_budget_usd: float | None = None,
                 allow_remote_role: bool = False, role_api: str = "chat", role_reasoning_effort: str = "low",
                 role_budget_usd: float | None = None):
    """Role model and environment model for a run. ``role_policy`` replaces the restaurants by a scripted baseline
    policy (hold / random / heuristic); the environment still follows ``mode`` and ``env_kind``.
    ``role_temperature`` / ``role_max_tokens`` / ``role_think`` (Qwen3 reasoning before the answer, requested per
    call through ``chat_template_kwargs``) apply to the restaurant client only; the environment keeps 0.2 / 2500.
    ``role_think_budget`` is sent as ``thinking_budget``: the local server closes a reasoning block that has not
    finished within that many generated tokens and lets the model answer with the rest of ``max_tokens``."""
    if mode not in ("mock", "llm"):
        raise ValueError("mode must be 'mock' or 'llm'")
    role = PolicyRestaurant(role_policy, seed) if role_policy else None
    if mode == "mock":
        return role or MockRestaurantLLM(seed), (None if env_kind == "rule_env" else MockEnvironmentLLM(seed))
    ep = resolve_endpoints(role_model, env_model, base_url, role_base_url, env_base_url, env_api,
                           need_role=role is None, need_env=env_kind != "rule_env", allow_remote_role=allow_remote_role,
                           role_api=role_api)
    if role is None and role_api == "chat_reasoning":   # v0.8: a remote reasoning model as the restaurants (no temperature,
        role = OpenAICompatible(ep["role"]["model"], ep["role"]["base_url"], ep["role"]["api_key"], timeout, max_retries,
                                max_tokens=role_max_tokens, json_mode=json_mode, reasoning_effort=role_reasoning_effort,
                                budget_usd=role_budget_usd)                      # cost accounting and a spending cap)
    elif role is None:
        role = OpenAICompatible(ep["role"]["model"], ep["role"]["base_url"], ep["role"]["api_key"], timeout, max_retries,
                                temperature=role_temperature, max_tokens=role_max_tokens, json_mode=json_mode,
                                extra={**ROLE_THINK_EXTRA, "thinking_budget": role_think_budget} if role_think else None)
    env = None
    if env_kind != "rule_env":
        env = build_env_client(ep["env"], timeout, max_retries, env_reasoning_effort, env_max_output_tokens, api_budget_usd, json_mode)
    return role, env


def build_env_client(ep: dict, timeout: float = 60.0, max_retries: int = 2, reasoning_effort: str = "low",
                     max_output_tokens: int = 4000, budget_usd: float | None = None, json_mode: bool = False):
    """The environment model's client for a resolved endpoint: Responses API (api.openai.com), reasoning chat
    (OpenRouter relay of a reasoning model: no temperature, strict response_format, cost) or the legacy chat client."""
    if ep["api"] == "responses":
        return OpenAIResponses(ep["model"], ep["base_url"], ep["api_key"], timeout, max_retries, reasoning_effort=reasoning_effort,
                               max_output_tokens=max_output_tokens, budget_usd=budget_usd)
    if ep["api"] == "chat_reasoning":
        return OpenAICompatible(ep["model"], ep["base_url"], ep["api_key"], timeout, max_retries, max_tokens=max_output_tokens,
                                reasoning_effort=reasoning_effort, budget_usd=budget_usd)
    return OpenAICompatible(ep["model"], ep["base_url"], ep["api_key"], timeout, max_retries, max_tokens=2500, json_mode=json_mode)


def _is_local_url(url: str) -> bool:
    host = (urlparse(url).hostname or "").lower()
    return host in ("127.0.0.1", "localhost", "::1", "0.0.0.0") or host.startswith("192.168.") or host.startswith("10.")


def _persisted_env(name: str) -> str | None:
    """Windows only: a variable saved for the user or the machine (setx / System settings) that is not in this
    process's environment yet, which happens when the editor or terminal was started before the variable was set.
    Read straight from the registry into the program; the value is never printed or logged."""
    if os.name != "nt":
        return None
    try:
        import winreg
    except ImportError:          # pragma: no cover - not Windows
        return None
    for hive, path in ((winreg.HKEY_CURRENT_USER, "Environment"),
                       (winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment")):
        try:
            with winreg.OpenKey(hive, path) as key:
                value, _ = winreg.QueryValueEx(key, name)
            if value:
                return str(value)
        except OSError:
            continue
    return None


def env_var(name: str) -> tuple[str, str | None]:
    """(value, where) of a configuration variable: the process environment first, then (Windows) the saved user or
    machine variable. ``where`` is 'process', 'saved' or None; it is what the metadata records, never the value."""
    if name in os.environ:            # present in the process (an explicitly empty value means 'none': no fallback)
        v = os.environ[name]
        return (v, "process") if v else ("", None)
    v = _persisted_env(name)
    if v:
        return v, "saved"
    return "", None


def resolve_endpoints(role_model=None, env_model=None, base_url=None, role_base_url=None, env_base_url=None, env_api=None,
                      need_role: bool = True, need_env: bool = True, allow_remote_role: bool = False,
                      role_api: str = "chat") -> dict:
    """v0.7: two independent model connections. Restaurants: --role-model / ROLE_MODEL at --role-base-url / ROLE_BASE_URL
    (else the legacy --base-url / OPENAI_BASE_URL) with ROLE_API_KEY (else OPENAI_API_KEY). Environment: --env-model /
    ENV_MODEL at --env-base-url / ENV_BASE_URL (else the restaurants' endpoint) with ENV_API_KEY; the legacy OPENAI_API_KEY
    is accepted for the environment only when it shares the restaurants' endpoint or runs on a local host, so a remote
    environment model is never called with another key. Keys are returned for the clients and never logged: the
    metadata gets only the NAME of the variable each key came from. ``api``: 'responses' for api.openai.com (or
    --env-api responses), else the chat-completions client."""
    openai_url, _ = env_var("OPENAI_BASE_URL")
    legacy_url = base_url or openai_url or "https://api.openai.com/v1"
    role_url = role_base_url or env_var("ROLE_BASE_URL")[0] or legacy_url
    role_key, role_where = env_var("ROLE_API_KEY")
    role_key_src = f"ROLE_API_KEY ({role_where})" if role_key else None
    if not role_key:
        role_key, role_where = env_var("OPENAI_API_KEY")
        role_key_src = f"OPENAI_API_KEY ({role_where})" if role_key else None
    if not role_key and _is_local_url(role_url):          # a local server needs no real key: any non-empty string
        role_key, role_key_src = "local", "default-local"
    role_name = role_model or env_var("ROLE_MODEL")[0]
    env_name = env_model or env_var("ENV_MODEL")[0] or role_name
    env_url_var, _ = env_var("ENV_BASE_URL")
    env_url = env_base_url or env_url_var or legacy_url if (env_base_url or env_url_var or base_url or openai_url) else role_url
    env_key, env_where = env_var("ENV_API_KEY")
    if env_key:
        env_key_src = f"ENV_API_KEY ({env_where})"
    elif env_url.rstrip("/") == role_url.rstrip("/") or _is_local_url(env_url):
        env_key, env_key_src = role_key, role_key_src
    else:
        env_key, env_key_src = "", None
    env_host = (urlparse(env_url).hostname or "").lower()
    api = env_api or ("responses" if env_host.endswith("api.openai.com") else
                      "chat_reasoning" if env_host.endswith("openrouter.ai") else "chat")
    if api not in ENV_APIS:
        raise ValueError(f"env api must be one of {ENV_APIS}")
    if role_api not in ROLE_APIS:
        raise ValueError(f"role api must be one of {ROLE_APIS}")
    # v0.8: a remote restaurant model on the SAME host as the environment model may use the environment's key (one
    # account, one service); any other remote host still needs ROLE_API_KEY. The key itself is never logged.
    if not role_key and env_key and not _is_local_url(role_url) and \
            (urlparse(role_url).hostname or "").lower() == env_host:
        role_key, role_key_src = env_key, f"{env_key_src} (shared with the restaurants: same host)"
    if need_role:
        if not role_name:
            raise ValueError("Missing restaurant model name (use --role-model or ROLE_MODEL)")
        if not role_key:
            raise ValueError("Missing API key for the restaurant model: set ROLE_API_KEY (any non-empty string for the local "
                             "server) or the legacy OPENAI_API_KEY environment variable")
        if "/" in role_name and not _is_local_url(role_url) and not allow_remote_role:
            raise ValueError(f"The restaurant model {role_name!r} looks like a local Hugging Face model but its endpoint "
                             f"{urlparse(role_url).hostname} is not a local host; refusing to send the restaurants to a remote "
                             "service (set ROLE_BASE_URL to the local server, or pass allow_remote_role to override)")
    if need_env:
        if not env_name:
            raise ValueError("Missing environment model name (use --env-model or ENV_MODEL)")
        if not env_key:
            raise ValueError(f"ENV_API_KEY is not set. The environment model {env_name!r} at {urlparse(env_url).hostname} needs "
                             "its own key: set the ENV_API_KEY environment variable (the program reads it only from there and "
                             "never writes it anywhere). No other key is used for a remote environment model.")
    return {"role": {"model": role_name, "base_url": role_url, "api_key": role_key, "key_source": role_key_src, "api": role_api,
                     "local": _is_local_url(role_url)},
            "env": {"model": env_name, "base_url": env_url, "api_key": env_key, "key_source": env_key_src, "api": api,
                    "local": _is_local_url(env_url)}}


def endpoint_metadata(ep: dict | None) -> dict | None:
    """The endpoint description without the keys (for run_metadata.json)."""
    if ep is None:
        return None
    return {side: {k: v for k, v in d.items() if k != "api_key"} for side, d in ep.items()}


def simulate(months: int = 6, mode: str = "mock", seed: int = 42, output_dir: str = "outputs",
             role_model: str | None = None, env_model: str | None = None, base_url: str | None = None,
             scenario: Any = "baseline", env_kind: str = "hybrid_env", timeout: float = 60.0,
             max_retries: int = 2, bankruptcy_limit: float | None = None, quiet: bool = False,
             role_llm=None, env_llm=None, command: str | None = None, json_mode: bool = False,
             reveal_scenario: bool = False, actions: Any = None, env_style: str = "free",
             resume: bool = False, disclosure: str = "hidden", role_policy: str | None = None,
             reflection: bool = False, playbooks: Any = None, history_months: int | None = None,
             role_temperature: float = 0.2, role_max_tokens: int = 800, role_think: bool = False,
             role_think_budget: int = 2500, oracle_horizon: int = 3,
             profiles: Any = None, profile_rotation: int = 0, owner_profiles: Any = None,
             personality_mode: str = "neutral", personality_rotation: int = 0, personality_fixed: dict | None = None,
             brand_stories: bool = False, feedback_mode: str | None = None, distance_decay: float | None = None,
             quality_mode: str | None = None, env_shocks: str | None = None, env_fallback: str = "rule",
             role_base_url: str | None = None, env_base_url: str | None = None, env_api: str | None = None,
             env_reasoning_effort: str = "low", env_max_output_tokens: int = 4000, api_budget_usd: float | None = None,
             rule_overrides: dict | None = None, allow_remote_role: bool = False, plan_detail: str = "legacy",
             hours_model: str | None = None, role_fallback: str = "hold", role_api: str = "chat",
             role_reasoning_effort: str = "low", role_budget_usd: float | None = None, memory_mode: str = "playbook") -> dict:
    """Run the monthly pipeline and persist every artifact. Returns the final world state.

    v0.9: ``memory_mode`` 'card' replaces the playbook by the five-section working card, the decision ledger and the
    bookkeeper's system_sync block (implies the month-end review; real-place worlds only; kept across --resume).

    v0.7 options: ``profiles`` (restaurant profile file; heterogeneous stores), ``profile_rotation`` (which profile sits
    in which district), ``owner_profiles`` + ``personality_mode`` 'assigned' + ``personality_rotation`` (private owner
    personas, store i gets persona (i + rotation) mod n), ``brand_stories`` (show the brand stories), ``feedback_mode``,
    ``distance_decay``, ``quality_mode``, ``env_shocks`` ('scripted': the judge sets no shocks), ``env_fallback``
    ('abort': an environment-model failure stops the run and marks it incomplete instead of a rule_env month), the
    environment's own endpoint options and ``api_budget_usd`` (estimated spend cap for a Responses-API environment).

    A ``checkpoint.json`` is written after every month. With ``resume=True`` the run continues from the
    checkpoint in ``output_dir`` for ``months`` more months (scenario, mode, env_kind, env_style, seed and
    the reveal flag come from the checkpoint; ``actions`` is re-read, so new months can be scripted)."""
    if not (1 <= months <= 36):
        raise ValueError("Months must be 1..36")
    if env_kind not in ENV_KINDS:
        raise ValueError(f"env_kind must be one of {ENV_KINDS}")
    if env_style not in ENV_STYLES:
        raise ValueError(f"env_style must be one of {ENV_STYLES}")
    if disclosure not in DISCLOSURE_LEVELS:
        raise ValueError(f"disclosure must be one of {DISCLOSURE_LEVELS}")
    if role_policy is not None and role_policy not in POLICIES:
        raise ValueError(f"role_policy must be one of {POLICIES}")
    for value, allowed, label in ((personality_mode, PERSONALITY_MODES, "personality_mode"), (env_fallback, ENV_FALLBACKS, "env_fallback"),
                                  (memory_mode, MEMORY_MODES, "memory_mode"),
                                  (feedback_mode, FEEDBACK_MODES + (None,), "feedback_mode"),
                                  (quality_mode, QUALITY_MODES + (None,), "quality_mode"),
                                  (env_shocks, SHOCK_SOURCES + (None,), "env_shocks"), (env_api, ENV_APIS + (None,), "env_api"),
                                  (plan_detail, PLAN_DETAIL_MODES, "plan_detail"), (hours_model, HOURS_MODELS + (None,), "hours_model"),
                                  (role_fallback, ROLE_FALLBACKS, "role_fallback")):
        if value not in allowed:
            raise ValueError(f"{label} must be one of {[a for a in allowed if a is not None]}")
    output = Path(output_dir)
    ckpt_path = output / "checkpoint.json"
    ckpt = None
    if resume:
        if not ckpt_path.exists():
            raise FileNotFoundError(f"No checkpoint.json in {output}; run once without --resume first")
        ckpt = json.loads(ckpt_path.read_text(encoding="utf-8"))
        # the continuation must match the run it continues: these settings come from the checkpoint
        for key, value in (("mode", mode), ("env_kind", env_kind), ("env_style", env_style), ("seed", seed)):
            if ckpt[key] != value and not quiet:
                print(f"[resume] {key}={value!r} ignored; checkpoint uses {ckpt[key]!r}")
        mode, env_kind, env_style, seed = ckpt["mode"], ckpt["env_kind"], ckpt["env_style"], ckpt["seed"]
        scenario_cfg = ckpt["scenario_cfg"]
        if ckpt["world"]["month"] + months > 36:
            raise ValueError("Months must be 1..36 in total")
    else:
        scenario_cfg = load_scenario(scenario)
    scripted_plans = load_actions(scenario_cfg.get("scripted_actions"))   # v0.7: moves scripted by the scenario
    manual_plans = {**scripted_plans, **load_actions(actions)}
    output.mkdir(parents=True, exist_ok=True)
    if not resume:
        for name in RUN_FILES:                   # a re-run must not append to a previous run's logs
            (output / name).unlink(missing_ok=True)
        for old_msg in (output / "messages").glob("*.jsonl"):
            old_msg.unlink()
    started = datetime.fromisoformat(ckpt["started_at_utc"]) if ckpt else datetime.now(timezone.utc)
    elapsed_before = float(ckpt["duration_seconds"]) if ckpt else 0.0
    commands = list(ckpt["commands"]) if ckpt else []
    commands.append(command or " ".join(sys.argv))
    segments = list(ckpt["segments"]) if ckpt else []
    t0 = time.perf_counter()

    if ckpt:
        world = ckpt["world"]
    else:
        overrides = dict(rule_overrides or {})             # v0.7 world switches, applied after scenario and profile rules
        if distance_decay is not None:
            overrides["distance_decay"] = float(distance_decay)
        if quality_mode is not None:
            overrides["quality_investment_mode"] = quality_mode
        if env_shocks is not None:
            overrides["env_shocks_source"] = env_shocks
        if feedback_mode is not None:
            overrides["feedback_mode"] = feedback_mode
        if hours_model is not None:                        # v0.7.2
            overrides["hours_model"] = hours_model
        overrides["brand_stories_shown"] = bool(brand_stories)
        world = new_world(scenario_cfg, bankruptcy_limit, seed, profiles=profiles, profile_rotation=profile_rotation,
                          rule_overrides=overrides)
        if reveal_scenario:                      # "announced events" variant; default hides scenario + future events
            world["rules"]["reveal_scenario_to_agents"] = True
        world["rules"]["environment_announcement_style"] = env_style
        world["rules"]["mechanism_disclosure"] = disclosure
        world["rules"]["plan_detail"] = plan_detail              # v0.7.1: kept in the world so a resumed run keeps it
        world["rules"]["reflection_enabled"] = bool(reflection)
        if history_months is not None:           # bounded public history keeps prompts within the local model's VRAM
            world["rules"]["public_history_months"] = max(0, int(history_months))
        # v0.7 owner personas: private to each owner's own prompts; stored in the world (engine state, never in a
        # snapshot or bulletin) so a resumed run keeps the same owners
        personas = load_owner_profiles(owner_profiles) if owner_profiles is not None else []
        if personality_mode == "assigned" and not personas:
            raise ValueError("personality mode 'assigned' needs an owner profile file (--owner-profiles)")
        assignment = assign_personas(personas, [s["id"] for s in world["stores"]], personality_mode, personality_rotation,
                                     personality_fixed)
        by_pid = {p["persona_id"]: p for p in personas}
        world["owner_personas"] = {sid: by_pid[pid] for sid, pid in assignment.items()}
        world["owner_assignment"] = {"mode": personality_mode, "rotation": int(personality_rotation), "assignment": assignment,
                                     "owner_profiles": str(owner_profiles) if isinstance(owner_profiles, (str, Path)) else
                                     ("inline" if owner_profiles else None)}
    with_demographic_defaults(world)
    disclosure = world["rules"].get("mechanism_disclosure", "hidden")   # a resumed run keeps its own setting
    reflection = bool(world["rules"].get("reflection_enabled", False))
    initial_playbooks = load_playbooks(playbooks) if not ckpt else {}
    endpoints = None
    if role_llm is None and env_llm is None:
        if mode == "llm":
            endpoints = endpoint_metadata(resolve_endpoints(role_model, env_model, base_url, role_base_url, env_base_url, env_api,
                                                            need_role=role_policy is None, need_env=env_kind != "rule_env",
                                                            allow_remote_role=allow_remote_role, role_api=role_api))
        role_llm, env_llm = build_models(mode, env_kind, seed, role_model, env_model, base_url, timeout,
                                         max_retries, json_mode, role_policy, role_temperature, role_max_tokens,
                                         role_think, role_think_budget, role_base_url, env_base_url, env_api,
                                         env_reasoning_effort, env_max_output_tokens, api_budget_usd, allow_remote_role,
                                         role_api=role_api, role_reasoning_effort=role_reasoning_effort, role_budget_usd=role_budget_usd)
    environment = make_environment(env_kind, env_llm, world["rules"], fallback=env_fallback)
    if isinstance(role_llm, PolicyRestaurant):
        role_llm.horizon = int(oracle_horizon)
    for llm in (role_llm, env_llm):              # llm mode: keep the exact messages of every attempt
        if hasattr(llm, "prompt_log"):
            llm.prompt_log = output / "prompts.jsonl"
    agents_by_id: dict[str, RestaurantAgent] = {}

    def agent_for(sid: str) -> RestaurantAgent:
        if sid not in agents_by_id:
            persona = (world.get("owner_personas") or {}).get(sid)
            agents_by_id[sid] = RestaurantAgent(role_llm, sid, max_retries=max_retries, disclosure=disclosure, persona=persona,
                                                profile_world=bool(world["rules"].get("store_profiles_enabled")),
                                                brand_shown=bool(world["rules"].get("brand_stories_shown")),
                                                plan_detail=str(world["rules"].get("plan_detail", "legacy")),
                                                hours_model=str(world["rules"].get("hours_model", "legacy")),
                                                rules=world["rules"], memory_mode=memory_mode)
            if run_store is not None:                      # v0.9.1: the owner may read its own records by address
                agents_by_id[sid].record_reader = (lambda ref, _sid=sid: run_store.read_ref(_sid, ref))
        return agents_by_id[sid]
    engine = WorldEngine()
    incomplete: dict | None = None               # v0.7: set when the environment model fails and no substitute is allowed
    run_store: RunStore | None = None             # v0.9.1: per-restaurant record store (memory_mode 'card')
    if ckpt:
        store_ids = [s["id"] for s in world["stores"]]
        memories: dict[str, list] = {aid: list(ckpt["memories"].get(aid, [])) for aid in store_ids}
        memory_mode = str(ckpt.get("memory_mode", "playbook"))     # v0.9: the memory mode travels with the run
        reflection = reflection or memory_mode == "card"
        notes: dict[str, dict] = {aid: dict((ckpt.get("notes") or {}).get(aid)
                                            or (empty_card_notes() if memory_mode == "card" else {"playbook": "", "lessons": []}))
                                  for aid in store_ids}
        if memory_mode == "card":                                  # v0.9.1: the record files are canonical
            run_store = RunStore(output)
            for aid in store_ids:
                loaded = run_store.load_notes(aid)
                if loaded is not None:
                    notes[aid] = loaded
        ledger_rows, flow_rows = list(ckpt["ledger_rows"]), list(ckpt["flow_rows"])
        delta_rows, population_rows = list(ckpt["delta_rows"]), list(ckpt["population_rows"])
        counts = dict(ckpt["counts"])
        for llm, key in ((role_llm, "role_model"), (env_llm, "environment_model")):
            if hasattr(llm, "stats") and isinstance((ckpt.get("llm_stats") or {}).get(key), dict):
                llm.stats.update(ckpt["llm_stats"][key])
    else:
        reflection = reflection or memory_mode == "card"          # v0.9: the card is written in the month-end review
        memories = {s["id"]: [] for s in world["stores"]}
        notes = {s["id"]: (empty_card_notes(initial_playbooks.get(s["id"], "")) if memory_mode == "card" else
                           {"playbook": initial_playbooks.get(s["id"], ""), "lessons": []}) for s in world["stores"]}
        if dayparts_enabled(world["rules"]) and (memory_mode == "card" or world["rules"].get("report_dayparts_pnl")):
            preview = preview_hold_month(world, scenario_cfg)      # v0.9: the bookkeeper's reference month before month 1
            for s in world["stores"]:
                if s["id"] in preview:
                    s["prior_hourly_units"], s["prior_ledger"] = preview[s["id"]]["hourly_units"], preview[s["id"]]["ledger"]
        if memory_mode == "card":                                  # v0.9.1: one record directory per restaurant, judge, area
            run_store = RunStore(output)
            entries = ({r["profile_id"]: r for r in load_restaurant_profiles(profiles)["restaurants"]} if profiles is not None else {})
            for s in world["stores"]:
                nb = notes[s["id"]]
                run_store.write_profile(s["id"], s, entries.get(s.get("profile_id")), world["rules"])
                if s.get("prior_ledger"):
                    run_store.write_books(s["id"], 0, s["prior_ledger"], None,
                                          daypart_pnl(s, world["rules"], s.get("prior_hourly_units"), s["prior_ledger"]),
                                          note="reference month: the bookkeeper's estimate of a month at the opening settings, "
                                               "before any change and without the year's conditions")
                seed = nb["card"].get("standing_decisions_and_open_questions", "")
                if seed:
                    run_store.append_section(s["id"], "standing_decisions_and_open_questions", 0, 0, seed)
                run_store.write_card(s["id"], nb, system_sync_view(world, s, nb, world["rules"], 1),
                                     run_store.references(s["id"], nb, 1), 1)
            run_store.write_judge_prompt(getattr(environment, "prompt", "") or "")
        write_json(output / "initial_world.json", world)
        delta_rows, population_rows = [], []
        ledger_rows, flow_rows, counts = [], [], {"proposals": 0, "manual_proposals": 0, "executed": 0, "no_effect": 0,
                                                   "rejected_by_environment": 0, "rejected_by_engine": 0, "fallback_holds": 0,
                                                   "environment_fallbacks": 0, "bankruptcies": 0, "entries": 0,
                                                   "reflections": 0, "reflection_failures": 0}
    for _ in range(months):
        # 1. exogenous events + ONE frozen public snapshot (with public history)
        world, snapshot = engine.begin_month(world, scenario_cfg)
        if isinstance(role_llm, PolicyRestaurant):   # the oracle policies replay the engine from the current state
            role_llm.world, role_llm.scenario = world, scenario_cfg
        for s in world["stores"]:                 # entrants (v0.6.2) get an agent, an empty memory and empty notes
            memories.setdefault(s["id"], [])
            notes.setdefault(s["id"], empty_card_notes() if memory_mode == "card" else {"playbook": "", "lessons": []})
        agents = [agent_for(s["id"]) for s in world["stores"]]
        counts["entries"] = counts.get("entries", 0) + len(world.get("entries_this_month") or [])
        # 2. independent proposals: snapshot + own private view only (never other agents' proposals)
        proposals, records = [], []
        for a in agents:
            key = (snapshot["month"], a.agent_id)
            plan = manual_plans.get(key)
            p, rec = a.propose(snapshot, private_view(world, a.agent_id, memories[a.agent_id], notes[a.agent_id],
                                                      memory_mode=memory_mode, month=snapshot["month"],
                                                      references=(run_store.references(a.agent_id, notes[a.agent_id], snapshot["month"])
                                                                  if run_store is not None else None)), manual=plan)
            if rec.get("source") == "manual":
                if key in scripted_plans:
                    rec["source"] = "scripted"
                    counts["scripted_proposals"] = counts.get("scripted_proposals", 0) + 1
                else:
                    counts["manual_proposals"] += 1
            proposals.append(p)
            records.append(rec)
        # 2b. v0.7.2: with role_fallback='abort' a month in which every restaurant-model call failed stops the run here,
        #     before the judge is paid for adjudicating five substitute holds (an unreachable local server, for example)
        llm_recs = [r for r in records if r.get("source") == "llm"]
        failed = [r for r in llm_recs if any(a.get("status") == "llm_call_failed" for a in r.get("attempts", []))]
        if role_fallback == "abort" and llm_recs and len(failed) == len(llm_recs):
            detail = (failed[0].get("attempts") or [{}])[-1].get("detail") or {}
            incomplete = {"month": snapshot["month"], "reason": f"restaurant model unavailable in month {snapshot['month']}: every call "
                                                                f"failed ({str(detail.get('error') or detail)[:200]})",
                          "detail": {"agents": [r["agent_id"] for r in failed], "last_error": detail},
                          "note": "role_fallback='abort' forbids substitute holds; no environment call was made for this month; "
                                  "the months before this one are complete and the checkpoint allows --resume"}
            if not quiet:
                print(f"Month {snapshot['month']:02d} | restaurant model unavailable; run stopped before the environment call")
            break
        # 3. ONE unified adjudication over the full snapshot and all proposals
        briefing = briefing_for(scenario_cfg, snapshot["month"])      # v0.8: this month's real-world conditions, if any
        try:
            adjudication = environment.adjudicate(snapshot, proposals, briefing=briefing)
        except EnvironmentUnavailable as e:
            incomplete = {"month": snapshot["month"], "reason": str(e)[:600], "detail": e.record,
                          "note": "the environment model failed and env_fallback='abort' forbids a rule-based substitute; "
                                  "the months before this one are complete and the checkpoint allows --resume"}
            if not quiet:
                print(f"Month {snapshot['month']:02d} | environment model unavailable; run stopped: {str(e)[:200]}")
            break
        # 3b. offers to buy a restaurant are put to its owner (v0.6.2)
        if world["rules"].get("acquisitions_enabled"):
            negotiations = negotiate_acquisitions(world, proposals, adjudication, agent_for)
            counts["acquisition_offers"] = counts.get("acquisition_offers", 0) + len(negotiations)
            counts["acquisitions"] = counts.get("acquisitions", 0) + sum(1 for n in negotiations if n["outcome"] == "agreed")
        # 4. trusted deterministic settlement
        world_before = world
        world, event = engine.settle(world, snapshot, proposals, adjudication, records)
        if run_store is not None:                                  # v0.9.1: the month's records, one file each
            run_store.write_judge_month(event["month"], {"snapshot": localize(snapshot, world["rules"]),
                                                         "proposals": localize(proposals, world["rules"]), "briefing": briefing},
                                        adjudication)
            run_store.append_status_report(event["month"], event.get("status_report") or status_report(event, world))
            hist = public_history(world, 1)
            if hist:
                run_store.append_history(hist[-1])
            if snapshot.get("catalogue") is not None:
                run_store.write_catalogue(event["month"], snapshot["catalogue"])
            for rec in records:
                sid = rec["agent_id"]
                ex = next((r for r in event["executed_actions"] if r["agent_id"] == sid), None)
                d = (adjudication.get("decisions") or {}).get(sid) or {}
                run_store.write_plan(sid, event["month"],
                                     proposal={k: rec.get(k) for k in ("action", "parameters", "reasoning", "expected_effect", "action_type",
                                                                      "source", "validation", "specificity", "reads") if k in rec},
                                     decision={k: d.get(k) for k in ("approved", "environment_check", "reason", "public_summary",
                                                                     "effects", "effects_source") if k in d},
                                     outcome=({"status": ex.get("status"), "reason": ex.get("reason"), "notes": ex.get("notes", [])}
                                              if ex else None))
                row = next((r for r in event["ledger"] if r["store_id"] == sid), None)
                st = next((s for s in world["stores"] if s["id"] == sid), None)
                if row is not None and st is not None:
                    run_store.write_books(sid, event["month"], row, (event["settlement"]["stores"] or {}).get(sid),
                                          daypart_pnl(st, world["rules"], row=row) if world["rules"].get("report_dayparts_pnl") else None)
        if briefing:
            event["briefing"] = briefing
        # 4b. v0.7 'enhanced' feedback: the town's bookkeeper replays the month with each store holding (everything
        #     else as it happened) and tells the owner what last month's measure was worth
        if world["rules"].get("feedback_mode") == "enhanced":
            for s in world["stores"]:
                sid = s["id"]
                rec = next((r for r in event["executed_actions"] if r["agent_id"] == sid), None)
                if rec is None or s["status"] != "open" and rec["status"] != "executed":
                    continue
                if rec["status"] != "executed" or rec["executed_action"]["action_type"] == "hold":
                    s["last_counterfactual"] = {"month": event["month"], "profit_if_held": s["last_profit"], "actual_profit": s["last_profit"],
                                                "value_of_last_month_measure": 0.0,
                                                "note": "no measure was carried out last month, so holding is what happened"}
                    continue
                cf_props = [p if p["agent_id"] != sid else _hold_proposal(sid, event["month"]) for p in proposals]
                cf_adj = copy.deepcopy(adjudication)
                cf_adj["decisions"][sid] = Decision(sid, True, "counterfactual hold", empty_effects(), "structured_rules", "hold").to_dict()
                _, cf_event = engine.settle(world_before, snapshot, cf_props, cf_adj)
                cf_profit = next(r["net_profit"] for r in cf_event["ledger"] if r["store_id"] == sid)
                s["last_counterfactual"] = {"month": event["month"], "profit_if_held": cf_profit, "actual_profit": s["last_profit"],
                                            "value_of_last_month_measure": round(s["last_profit"] - cf_profit, 2),
                                            "note": "the town's bookkeeper replayed last month with your restaurant holding and "
                                                    "everything else as it happened; the difference is what your measure was worth "
                                                    "last month alone (lasting effects are not counted)"}
        # 5. identical public bulletin to every mailbox; private memories differ
        bulletin = event["public_bulletin"]
        message = {"received_at": {"sim_month": event["month"], "phase": "end_of_month"},
                   "bulletin_hash": stable_hash(bulletin), "bulletin": bulletin}
        for a in agents:
            append_jsonl(output / "messages" / f"{a.agent_id}.jsonl", message)
            store = next(s for s in world["stores"] if s["id"] == a.agent_id)
            ex = next(r for r in event["executed_actions"] if r["agent_id"] == a.agent_id)
            memories[a.agent_id].append({"month": event["month"],
                                         "my_proposal": ex["proposed"],
                                         "outcome": {"status": ex["status"], "reason": ex["reason"], "notes": ex.get("notes", [])},
                                         "executed_action": ex["executed_action"], "revenue": store["last_revenue"],
                                         "units_sold": store["last_units"], "net_profit": store["last_profit"],
                                         "cash": store["cash"], "reputation": store["reputation"],
                                         "public_explanation": bulletin["public_explanation"],
                                         "my_settlement": event["settlement"]["stores"][a.agent_id]})
        # 5a. decision ledger (v0.9, memory_mode 'card'): the engine writes it from the records before the owner reviews
        if memory_mode == "card":
            for a in agents:
                ex = next((r for r in event["executed_actions"] if r["agent_id"] == a.agent_id), None)
                settled = event["settlement"]["stores"].get(a.agent_id)
                if ex is None or settled is None:
                    continue
                prop = next((p for p in proposals if p["agent_id"] == a.agent_id), None)
                nb = notes[a.agent_id]
                new_entries = ledger_entries_from_month(event["month"], ex, settled, prop, world["rules"],
                                                        start_index=sum(1 for e in nb["ledger"] if e["month"] == event["month"]))
                nb["ledger"].extend(new_entries)
                if run_store is not None:
                    for e in new_entries:
                        run_store.append_ledger(a.agent_id, e)
        # 5b. month-end reflection (v0.6.1): each restaurant writes a lesson and revises its playbook; v0.9 card mode: a
        #     two-stage review (lesson, verdicts on the ledger entries due, affected sections; then those sections rewritten)
        if reflection:
            event["reflections"] = {}
            for a in agents:
                store = next(s for s in world["stores"] if s["id"] == a.agent_id)
                if store.get("status", "open") != "open":
                    continue
                ex = next(r for r in event["executed_actions"] if r["agent_id"] == a.agent_id)
                row = next(r for r in event["ledger"] if r["store_id"] == a.agent_id)
                info = {"agent_id": a.agent_id, "month": event["month"], "my_plan": ex["proposed"],
                        "outcome": {"status": ex["status"], "reason": ex["reason"], "notes": ex.get("notes", [])},
                        "executed_action": ex["executed_action"],
                        "my_results": {k: row[k] for k in ("price", "units_sold", "revenue", "wages", "rent", "investment",
                                                            "operating_profit", "net_profit", "ending_cash", "employees",
                                                            "opening_hours", "quality", "reputation", "service_load")},
                        "my_settlement": event["settlement"]["stores"][a.agent_id],
                        "town_report": bulletin["public_explanation"],
                        "previous_playbook": notes[a.agent_id]["playbook"],
                        "previous_lessons": notes[a.agent_id]["lessons"][-3:]}
                if memory_mode == "card":
                    nb = notes[a.agent_id]
                    due = [e for e in nb["ledger"] if e["status"] == "provisional" and int(e["review_month"]) <= event["month"]]
                    due_ids = [e["id"] for e in due]
                    info.pop("previous_playbook", None)
                    sync_now = system_sync_view(world, store, nb, world["rules"], event["month"] + 1)
                    card = card_view(nb)
                    if run_store is not None:                      # v0.9.1: the addresses of the owner's records
                        card["references"] = run_store.references(a.agent_id, nb, event["month"] + 1)
                    info.update({"working_card": card, "ledger_due": [_ledger_brief(e) for e in due],
                                 "books_by_daypart": (daypart_pnl(store, world["rules"], row=row)
                                                      if world["rules"].get("report_dayparts_pnl") else None),
                                 "public_status_report": event.get("status_report") or status_report(event, world),
                                 "competitors_now": sync_now["competitors_now"]})

                    def persist_card(sid: str = a.agent_id, nb_: dict = nb, st_: dict = store, touched: list | None = None) -> None:
                        """v0.9.1: write the ledger lines touched this month and the card as the owner will see it next month."""
                        if run_store is None:
                            return
                        for e in nb_["ledger"]:
                            if touched is not None and (e["id"] in touched or e.get("closed_month") == event["month"]):
                                run_store.append_ledger(sid, e)
                        run_store.write_card(sid, nb_, system_sync_view(world, st_, nb_, world["rules"], event["month"] + 1),
                                             run_store.references(sid, nb_, event["month"] + 1), event["month"] + 1)

                    out, rec = a.reflect(localize(info, world["rules"]), stage="review")
                    if rec.get("status") == "skipped":
                        persist_card(touched=[])
                        continue
                    counts["reflections"] += 1
                    if out is None:
                        counts["reflection_failures"] += 1
                        changed = apply_ledger_review(nb, [], event["month"])
                        event["reflections"][a.agent_id] = rec
                        persist_card(touched=due_ids + changed)
                        continue
                    changed = apply_ledger_review(nb, out["ledger_review"], event["month"])
                    if out["lesson"]:
                        nb["lessons"].append({"month": event["month"], "lesson": out["lesson"]})
                        if run_store is not None:
                            run_store.write_lesson(a.agent_id, event["month"], out["lesson"])
                    refresh_recent_experiences(nb)
                    written, rec_b = {}, None
                    if out["affected_sections"]:
                        info_b = {"agent_id": a.agent_id, "month": event["month"], "lesson": out["lesson"],
                                  "sections_to_rewrite": {s: {"current_text": nb["card"][s], "version": nb["card_versions"][s]}
                                                          for s in out["affected_sections"]},
                                  "sections_guide": {s: CARD_SECTIONS_GUIDE[s] for s in out["affected_sections"]},
                                  "official_state": sync_now["official_state"],
                                  "competitors_now": sync_now["competitors_now"],
                                  "public_status_report": event.get("status_report") or status_report(event, world),
                                  "ledger_verdicts_this_month": out["ledger_review"]}
                        out_b, rec_b = a.reflect(localize(info_b, world["rules"]), stage="update")
                        counts["card_updates"] = counts.get("card_updates", 0) + 1
                        if out_b is None:
                            counts["card_update_failures"] = counts.get("card_update_failures", 0) + 1
                        else:
                            written = write_card_sections(nb, out_b["sections"], event["month"])
                            if run_store is not None:
                                for sec, text in written.items():
                                    run_store.append_section(a.agent_id, sec, event["month"], nb["card_versions"][sec], text)
                    memories[a.agent_id][-1]["reflection"] = {"lesson": out["lesson"]}
                    event["reflections"][a.agent_id] = {**out, "ledger_changed": changed, "sections_written": written,
                                                        "review": rec, "update": rec_b}
                    if run_store is not None:
                        run_store.write_plan(a.agent_id, event["month"],
                                             review={"lesson": out["lesson"], "ledger_review": out["ledger_review"],
                                                     "affected_sections": out["affected_sections"],
                                                     "reads": rec.get("reads", [])},
                                             card_update={"sections_written": sorted(written)})
                    persist_card(touched=due_ids + changed)
                    continue
                out, rec = a.reflect(localize(info, world["rules"]))     # v0.8: real labels for a real-place world
                if rec.get("status") == "skipped":
                    continue
                counts["reflections"] += 1
                if out is None:
                    counts["reflection_failures"] += 1
                    event["reflections"][a.agent_id] = rec
                    continue
                notes[a.agent_id]["lessons"].append({"month": event["month"], "lesson": out["lesson"]})
                if out["playbook"]:
                    notes[a.agent_id]["playbook"] = out["playbook"]
                memories[a.agent_id][-1]["reflection"] = out
                event["reflections"][a.agent_id] = {**out, **rec}
        # 6. persistence
        append_jsonl(output / "events.jsonl", event)
        append_jsonl(output / "snapshots.jsonl", world)
        ledger_rows.extend(event["ledger"])
        flow_rows.extend(event["district_flows"])
        write_csv(output / "financial_ledger.csv", ledger_rows,
                  LEDGER_COLUMNS + [c for c in ("utilities", "open_from", "open_to", "staffed_hours_per_day",      # v0.7.2 dayparts
                                                "food_cost_index", "wage_index")                                    # v0.8 cost indices
                                    if any(c in r for r in ledger_rows)])
        write_csv(output / "district_flows.csv", flow_rows, FLOW_COLUMNS)
        d_rows, p_rows = settlement_rows(event["month"], event["settlement"])
        delta_rows.extend(d_rows)
        population_rows.extend(p_rows)
        write_csv(output / "state_deltas.csv", delta_rows, DELTA_COLUMNS)
        write_csv(output / "population.csv", population_rows, POPULATION_COLUMNS)
        counts["proposals"] += len(proposals)
        for r in event["executed_actions"]:
            counts[r["status"]] = counts.get(r["status"], 0) + 1
        counts["fallback_holds"] += sum(1 for r in records if r.get("fallback_applied"))
        counts["plans_returned_for_detail"] = counts.get("plans_returned_for_detail", 0) + sum(
            1 for r in records if (r.get("specificity") or {}).get("returned"))
        counts["vague_plans_submitted"] = counts.get("vague_plans_submitted", 0) + sum(
            1 for r in records if r.get("specificity") and not r["specificity"]["ok"])
        counts["contracts_awarded"] = counts.get("contracts_awarded", 0) + len(event.get("contract_awards", []))
        for acq in event.get("acquisitions", []):                 # the buyer's playbook travels with the purchase
            if acq["buyer"] in notes:
                notes[acq["target"]] = copy.deepcopy(notes[acq["buyer"]])
        counts["environment_fallbacks"] += 1 if adjudication.get("source") == "fallback_rule_env" else 0
        counts["bankruptcies"] += sum(1 for f in event["failures"] if f["type"] == "bankruptcy")
        llm_stats_now = {"role_model": getattr(role_llm, "stats", None), "environment_model": getattr(env_llm, "stats", None)}
        write_json(ckpt_path, {"version": VERSION, "world": world, "memories": memories,
                               "notes": ({} if run_store is not None else notes),      # v0.9.1: card mode keeps its notes in files
                               "memory": {"mode": memory_mode, "root": ("restaurants" if run_store is not None else None),
                                          "layout": (RECORD_LAYOUT if run_store is not None else None)},
                               "counts": counts, "memory_mode": memory_mode,
                               "ledger_rows": ledger_rows, "flow_rows": flow_rows, "delta_rows": delta_rows,
                               "population_rows": population_rows, "scenario_cfg": scenario_cfg,
                               "mode": mode, "env_kind": env_kind, "env_style": env_style, "seed": seed,
                               "started_at_utc": started.isoformat(),
                               "duration_seconds": round(elapsed_before + time.perf_counter() - t0, 3),
                               "commands": commands, "segments": segments + [world["month"] - sum(segments)],
                               "llm_stats": llm_stats_now})
        if not quiet:
            print(f"Month {world['month']:02d} | pop {event['total_population']} | idx {world['economic_index']:.3f} | "
                  f"market ${event['total_revenue']:,.0f} | "
                  + " ".join(f"{s['id']} ${s['last_profit']:+,.0f}" for s in world["stores"]))
            for r in event["executed_actions"]:
                if not quiet and mode == "llm":
                    print(f"    {r['agent_id']}: {r['proposed']['action'][:70]!r} -> {r['status']} "
                          f"[{describe_effects(r['executed_action']['effects'], world['rules'])}]")
            print("  settlement:")
            for line in settlement_summary_lines(event["settlement"]):
                print(line)

    write_json(output / "final_world.json", world)
    llm_stats = {"role_model": getattr(role_llm, "stats", None), "environment_model": getattr(env_llm, "stats", None)}
    segments = segments + [months if incomplete is None else world["month"] - sum(segments)]
    summary = {"version": VERSION, "mode": mode, "env_kind": env_kind, "scenario": world["scenario"]["name"],
               "status": "complete" if incomplete is None else "incomplete",
               **({"incomplete": incomplete} if incomplete else {}),
               "seed": seed, "months": world["month"], "segments": segments, "economic_index": world["economic_index"],
               "final_total_population": world["population_accounting"]["current_total"],
               "population_by_district": {n: d["population"] for n, d in world["districts"].items()},
               "population_by_age": {b: sum(d["age"][b] for d in world["districts"].values()) for b in world["rules"]["age_bands"]},
               "customer_equivalents": round(sum(customer_figures(d, world["rules"])["customer_equivalents"]
                                                 for d in world["districts"].values()), 2),
               "population_accounting": world["population_accounting"],
               "total_market_revenue_last_month": world["history"][-1]["total_revenue"] if world["history"] else None,
               "ledger_totals": world["ledger_totals"],
               "stores": [{"id": s["id"], "status": s["status"], "cash": s["cash"], "price": s["price"],
                           "employees": s["employees"], "opening_hours": s.get("opening_hours"),
                           "quality": s["quality"], "reputation": s["reputation"],
                           "cumulative_profit": s["cumulative_profit"]} for s in world["stores"]],
               "owners": {o: {"stores": [s["id"] for s in world["stores"] if s.get("owner", s["id"]) == o],
                              "cash": round(sum(s["cash"] for s in world["stores"] if s.get("owner", s["id"]) == o), 2),
                              "cumulative_profit": round(sum(s["cumulative_profit"] for s in world["stores"] if s.get("owner", s["id"]) == o), 2)}
                          for o in sorted({s.get("owner", s["id"]) for s in world["stores"]})},
               "contracts": world.get("contracts", {}), "owner_exits": world.get("owner_exits", []),
               "counts": counts, "llm_stats": llm_stats, "final_world_hash": stable_hash(world),
               "disclaimer": ("Synthetic toy simulation. Mock-mode results only verify the pipeline; "
                              "they are not model-performance findings. No real McDonald's data is used.")}
    write_json(output / "summary.json", summary)
    write_json(output / "run_metadata.json", {
        "command": commands[-1], "commands": commands, "segments": segments, "started_at_utc": started.isoformat(),
        "finished_at_utc": datetime.now(timezone.utc).isoformat(),
        "duration_seconds": round(elapsed_before + time.perf_counter() - t0, 3),
        "python": platform.python_version(), "platform": platform.platform(), "town_version": VERSION,
        "mode": mode, "env_kind": env_kind, "scenario": world["scenario"]["name"], "seed": seed, "months": world["month"],
        "role_model": getattr(role_llm, "model", "mock"), "env_model": getattr(env_llm, "model", "mock" if env_llm else None),
        "base_url": getattr(role_llm, "base_url", None), "llm_stats": llm_stats,
        "reveal_scenario_to_agents": bool(world["rules"].get("reveal_scenario_to_agents", False)),
        "environment_announcement_style": env_style,
        "mechanism_disclosure": world["rules"].get("mechanism_disclosure", "hidden"),
        "market_channels_enabled": bool(world["rules"].get("market_channels_enabled", False)),
        "role_policy": role_policy,
        "oracle_horizon": int(oracle_horizon) if role_policy in ("oracle", "oracle_solo") else None,
        "reflection_enabled": reflection,
        "memory_mode": memory_mode,
        "capability_cards_enabled": bool(world["rules"].get("capability_cards_enabled", False)),
        "playbook_file": str(playbooks) if isinstance(playbooks, (str, Path)) else ("inline" if playbooks else None),
        "actions_file": str(actions) if isinstance(actions, (str, Path)) else ("inline" if actions else None),
        "manual_plans": len(manual_plans),
        # v0.7
        "status": summary["status"], **({"incomplete": incomplete} if incomplete else {}),
        "endpoints": endpoints,
        "env_api": getattr(env_llm, "api", "chat" if env_llm is not None else None) if mode == "llm" and env_llm is not None else None,
        "env_reasoning_effort": getattr(env_llm, "reasoning_effort", None),
        "role_reasoning_effort": getattr(role_llm, "reasoning_effort", None),
        "env_fallback": env_fallback,
        "role_fallback": role_fallback,
        "api_budget_usd": api_budget_usd,
        "api_cost_usd_estimate": (getattr(env_llm, "stats", None) or {}).get("cost_usd_estimate") if env_llm is not None else None,
        "restaurant_profiles": str(profiles) if isinstance(profiles, (str, Path)) else ("inline" if profiles else None),
        "profile_set": world.get("profile_set"),
        "owner_assignment": world.get("owner_assignment"),
        "brand_stories_shown": bool(world["rules"].get("brand_stories_shown", False)),
        "plan_detail": world["rules"].get("plan_detail", "legacy"),
        "hours_model": world["rules"].get("hours_model", "legacy"),
        "district_rent_multiplier": world["rules"].get("district_rent_multiplier") or {},
        "feedback_mode": world["rules"].get("feedback_mode", "basic"),
        "distance_decay": world["rules"].get("distance_decay"),
        "quality_investment_mode": world["rules"].get("quality_investment_mode", "step"),
        "env_shocks_source": world["rules"].get("env_shocks_source", "model"),
        "scripted_plans": len(scripted_plans)})
    if incomplete is not None:
        raise EnvironmentUnavailable(f"run incomplete: {incomplete['reason']}", incomplete)
    return world


def main(argv: list[str] | None = None):
    ap = argparse.ArgumentParser(description="Mini Merchant Town (Agentopia-inspired prototype)")
    ap.add_argument("--months", type=int, default=6)
    ap.add_argument("--mode", choices=["mock", "llm"], default="mock")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--scenario", default="baseline", help="built-in name or path to a scenario JSON")
    ap.add_argument("--env-kind", choices=list(ENV_KINDS), default="hybrid_env")
    ap.add_argument("--env-style", choices=list(ENV_STYLES), default="free",
                    help="descriptive: the public announcement is an engine-built status report (facts only); the "
                         "environment model's text is appended only when it contains no advice")
    ap.add_argument("--role-model")
    ap.add_argument("--env-model")
    ap.add_argument("--base-url")
    ap.add_argument("--timeout", type=float, default=60.0, help="seconds per LLM HTTP call")
    ap.add_argument("--max-retries", type=int, default=2, help="retries per LLM call / schema re-prompts")
    ap.add_argument("--json-mode", action="store_true", help="send response_format=json_object (if the endpoint supports it)")
    ap.add_argument("--bankruptcy-limit", type=float, default=None,
                    help="close a store when cash < -limit (default: disabled, overdraft allowed)")
    ap.add_argument("--reveal-scenario", action="store_true",
                    help="show the scenario name/description/event list in every snapshot (announced events); "
                         "default: agents and environment see only already-applied events")
    ap.add_argument("--actions", default=None,
                    help="JSON file with manual monthly plans [{month, agent_id, action, parameters}]; listed "
                         "store-months use the plan instead of the model, the rest run as usual")
    ap.add_argument("--resume", action="store_true",
                    help="continue the run saved in --output-dir/checkpoint.json for --months more months "
                         "(re-reads --actions, so the next months can be scripted after looking at the results)")
    ap.add_argument("--disclosure", choices=list(DISCLOSURE_LEVELS), default="hidden",
                    help="hidden (default): the restaurants are told only the basic channels and that they may propose "
                         "other measures; told: advertising and solicitation are described to them as well")
    ap.add_argument("--role-policy", choices=list(POLICIES), default=None,
                    help="replace the restaurant model by a scripted baseline policy (hold / random / heuristic / "
                         "oracle = rule-aware lookahead owner / oracle_solo = only the first store optimises)")
    ap.add_argument("--oracle-horizon", type=int, default=3,
                    help="months the oracle policies look ahead when scoring a measure (default 3)")
    ap.add_argument("--reflection", action="store_true",
                    help="at the end of every month each restaurant writes a private lesson and revises its playbook, "
                         "which it sees again next month (kept across --resume)")
    ap.add_argument("--playbook-file", default=None,
                    help="JSON {agent_id or '*': text} with initial playbooks (new runs only)")
    ap.add_argument("--memory-mode", choices=list(MEMORY_MODES), default="playbook",
                    help="playbook (default): one private playbook plus recent lessons; card: the five-section working card, "
                         "the decision ledger and the bookkeeper's system_sync block (v0.9; implies --reflection; real-place "
                         "worlds only; kept across --resume)")
    ap.add_argument("--history-months", type=int, default=None,
                    help="months of public history in every snapshot (default: rule public_history_months, 12); "
                         "6 keeps prompts near 12-15k tokens in a 12-month run")
    ap.add_argument("--role-temperature", type=float, default=0.2,
                    help="sampling temperature of the restaurant model (default 0.2; the environment keeps 0.2)")
    ap.add_argument("--role-max-tokens", type=int, default=800,
                    help="completion budget of the restaurant model (default 800; use ~4000 with --role-think)")
    ap.add_argument("--role-think", action="store_true",
                    help="ask the restaurant model to reason before answering (Qwen3 enable_thinking, sent per "
                         "request as chat_template_kwargs; the local server strips the reasoning); environment unchanged")
    ap.add_argument("--role-think-budget", type=int, default=2500,
                    help="with --role-think: reasoning tokens allowed per restaurant call before the local server closes "
                         "the reasoning and asks for the answer (0 = unbounded); keep --role-max-tokens above it")
    # --- v0.7 ---
    ap.add_argument("--restaurant-profiles", default=None,
                    help="restaurant profile file (e.g. profiles/restaurants_v07.json): five restaurants with different "
                         "cash, prices, staff, cost rates, occupancy, productivity, quality, reputation, awareness and brands")
    ap.add_argument("--profile-rotation", type=int, default=0,
                    help="store i (district i) takes profile (i + rotation) mod n: rotates the brands through the districts")
    ap.add_argument("--owner-profiles", default=None, help="owner persona file (e.g. profiles/owners_v07.json)")
    ap.add_argument("--personality-mode", choices=list(PERSONALITY_MODES), default="neutral",
                    help="neutral: no persona text; assigned: each owner gets a private persona from --owner-profiles")
    ap.add_argument("--personality-rotation", type=int, default=0,
                    help="store i gets persona (i + rotation) mod n; over n rotations every persona runs every store once")
    ap.add_argument("--brand-stories", action="store_true",
                    help="show the brand stories: brand name and public profile to everyone, the full story to the owner")
    ap.add_argument("--feedback-mode", choices=list(FEEDBACK_MODES), default=None,
                    help="basic (default): settled figures only; enhanced: plus the bookkeeper's counterfactual estimate")
    ap.add_argument("--distance-decay", type=float, default=None, help="appeal decay per ring step (rule default 0.95)")
    ap.add_argument("--quality-mode", choices=list(QUALITY_MODES), default=None,
                    help="step (default): +0.03 for any spend >= 1000; diminishing: gain rises with the spend, concave")
    ap.add_argument("--env-shocks", choices=list(SHOCK_SOURCES), default=None,
                    help="model (default): the environment model may set bounded shocks; scripted: only scenario events do")
    ap.add_argument("--plan-detail", choices=list(PLAN_DETAIL_MODES), default="legacy",
                    help="specific: owners must state the number, purpose and target of every measure (price, hires, hours, "
                         "one amount per purpose with its district); a vague plan is sent back once per retry, then submitted flagged")
    ap.add_argument("--hours-model", choices=list(HOURS_MODELS), default=None,
                    help="legacy (default): one daily length 8..18; dayparts: 24-hour day with meal peaks, hour-by-hour customer "
                         "choice among the restaurants open then, staff paid per staffed hour, utilities per open hour, windows 4..24 h")
    ap.add_argument("--role-fallback", choices=list(ROLE_FALLBACKS), default="hold",
                    help="hold (default): a failed restaurant-model call becomes a hold for that store; abort: a month in which "
                         "every call failed stops the run before the environment model is called")
    ap.add_argument("--env-fallback", choices=list(ENV_FALLBACKS), default="rule",
                    help="rule (default): a failed environment call is replaced by rule_env for that month and recorded; "
                         "abort: the run stops and is marked incomplete")
    ap.add_argument("--role-base-url", default=None, help="restaurant model endpoint (default ROLE_BASE_URL, then --base-url / OPENAI_BASE_URL)")
    ap.add_argument("--env-base-url", default=None, help="environment model endpoint (default ENV_BASE_URL, then the restaurants' endpoint)")
    ap.add_argument("--env-api", choices=list(ENV_APIS), default=None,
                    help="responses: OpenAI Responses API with a strict JSON schema (default for api.openai.com); chat: chat completions")
    ap.add_argument("--env-reasoning-effort", choices=list(REASONING_EFFORTS), default="low",
                    help="reasoning effort of a Responses-API environment model (default low)")
    ap.add_argument("--env-max-output-tokens", type=int, default=4000)
    ap.add_argument("--api-budget-usd", type=float, default=None,
                    help="stop calling a Responses-API environment model once its estimated spend reaches this amount")
    ap.add_argument("--allow-remote-role", action="store_true",
                    help="allow a restaurant model whose name looks local (contains '/') on a non-local endpoint")
    ap.add_argument("--role-api", choices=list(ROLE_APIS), default="chat",
                    help="chat (default): chat completions with temperature; chat_reasoning: a remote reasoning model as the "
                         "restaurants (no temperature, reasoning effort, cost accounting; e.g. openai/gpt-6.1-sol via OpenRouter, "
                         "which may share ENV_API_KEY when it runs on the same host as the environment model)")
    ap.add_argument("--role-reasoning-effort", choices=list(REASONING_EFFORTS), default="low",
                    help="reasoning effort of a chat_reasoning restaurant model (default low)")
    ap.add_argument("--role-budget-usd", type=float, default=None,
                    help="stop calling a chat_reasoning restaurant model once its estimated spend reaches this amount")
    ap.add_argument("--output-dir", default="outputs")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    try:
        simulate(a.months, a.mode, a.seed, a.output_dir, a.role_model, a.env_model, a.base_url, a.scenario,
                 a.env_kind, a.timeout, a.max_retries, a.bankruptcy_limit, a.quiet,
                 command="python town.py " + " ".join(argv if argv is not None else sys.argv[1:]),
                 json_mode=a.json_mode, reveal_scenario=a.reveal_scenario, actions=a.actions, env_style=a.env_style,
                 resume=a.resume, disclosure=a.disclosure, role_policy=a.role_policy, reflection=a.reflection,
                 playbooks=a.playbook_file, memory_mode=a.memory_mode, history_months=a.history_months, role_temperature=a.role_temperature,
                 role_max_tokens=a.role_max_tokens, role_think=a.role_think, role_think_budget=a.role_think_budget,
                 oracle_horizon=a.oracle_horizon,
                 profiles=a.restaurant_profiles, profile_rotation=a.profile_rotation, owner_profiles=a.owner_profiles,
                 personality_mode=a.personality_mode, personality_rotation=a.personality_rotation,
                 brand_stories=a.brand_stories, feedback_mode=a.feedback_mode, distance_decay=a.distance_decay,
                 quality_mode=a.quality_mode, env_shocks=a.env_shocks, env_fallback=a.env_fallback,
                 role_base_url=a.role_base_url, env_base_url=a.env_base_url, env_api=a.env_api,
                 env_reasoning_effort=a.env_reasoning_effort, env_max_output_tokens=a.env_max_output_tokens,
                 api_budget_usd=a.api_budget_usd, allow_remote_role=a.allow_remote_role, plan_detail=a.plan_detail,
                 hours_model=a.hours_model, role_fallback=a.role_fallback, role_api=a.role_api,
                 role_reasoning_effort=a.role_reasoning_effort, role_budget_usd=a.role_budget_usd)
    except EnvironmentUnavailable as e:
        print(f"RUN INCOMPLETE: {e}", file=sys.stderr)
        sys.exit(3)


if __name__ == "__main__":
    main()
