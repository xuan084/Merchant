# Mini Merchant Town — Agentopia-inspired prototype (v0.3)

> **接手必读 / Start here:** `HANDOFF_zh.md`（2026-12-07 现状交接：文件地图、运行方式、实验总表、待决定事项）和 `CLAUDE.md`（工作规则）。

> **v0.7 (2026-11-15): competitive restaurant world, owner personas, separate environment endpoint.** Five fictional
> burger chains with different economics and brand stories (`profiles/restaurants_v07.json`), five private owner personas
> (`profiles/owners_v07.json`), scripted town conditions, diminishing quality returns, a structured month report, the
> environment model on its own endpoint and key (`ENV_BASE_URL` / `ENV_API_KEY`, Responses API, strict schema) while the
> restaurants stay on the local server (`ROLE_BASE_URL` / `ROLE_API_KEY`). Everything is gated: worlds saved earlier
> replay unchanged and the default prompts are byte-identical to 0.6.12 (`prompts/frozen_prompts_v0612.json`).
> Documentation: `docs/V0.7_WORLD_DESIGN.md`, `V0.7_COMPETITION_CALIBRATION.md`, `V0.7_PERSONALITY_DESIGN.md`,
> `V0.7_ENVIRONMENT_API.md`, `V0.7_EXPERIMENT_PLAN.md`, `V0.7_FINANCIAL_KPI_REFERENCE.md`, `V0.7_VALIDATION_REPORT.md`.
> **0.7.1 (2026-11-18):** occupancy cost = site cost x district rent factor (Central 1.25 ... South 0.85, a world rule in the
> profile files), and `--plan-detail specific`: owners must state the number, purpose and target of every measure, a vague
> plan is returned once per retry with the corrections needed, then submitted flagged. Both default off for saved worlds.
> **0.7.2 (2026-11-19):** `--hours-model dayparts`: a 24-hour day with meal peaks; residents choose hour by hour among the
> restaurants open then; a restaurant opens any window from 4 to 24 hours (`open_from` / `open_to`), staff on duty follow
> the custom and are paid per staffed hour, utilities cost per open hour. Default `legacy` keeps the old 8-18 hour rule.
> `--role-fallback abort` stops a run before the judge is paid when every restaurant-model call failed in a month.
> `python v07_full_report.py RUN_DIR` writes the full Chinese report of a run (backgrounds, two tables per month, year matrices).
> `python plot_monthly_pnl.py RUN_DIR` (real-place runs) draws each store's monthly revenue and operating cost against the FY2024 financial-report levels (`monthly_pnl_vs_real.png` + `.csv` in the run directory).
> `python hold_same_conditions.py RUN_DIR` replays the same months with every store holding under the conditions the judge set in that run (the fair baseline); `python card_run_stats.py RUN_DIR` summarises a card-mode run (reads by store and stage, ledger verdicts, sections rewritten, admissibility checks, cost); `python report_texts.py RUN_DIR` collects every text the full report renders into a translation skeleton. `python plot_profit_vs_hold.py RUN_DIR` draws each store's monthly net profit against the same-conditions hold with the month's executed action under each month (`profit_vs_hold.png` + `.csv`).
> **0.9.2 (2026-11-27):** longer text caps (`ACTION_TEXT_MAX` 1000, `EVIDENCE_TEXT_MAX` 600, `LEDGER_TEXT_MAX` 500); with
> reasoning effort high the owners' plans and ledger evidence were being cut mid-word, and the judge read the cut plan text.
> **0.9.1 (2026-11-25):** in `--memory-mode card` every run keeps one record directory per restaurant (`restaurants/<id>/`:
> profile, card, sections, ledger, lessons, books, plans), the judge's prompt and monthly packs (`judge/`) and the area's public
> records (`public/`); the card refers to records by address and an owner may ask for up to three of them with `"read"` before
> answering; the files are canonical (resume rebuilds the cards from them). See CHANGELOG 0.9.1.
> **0.9.0 (2026-11-25):** working cards and capability catalogue (after AgenTRPG / Agentopia, see docs/MEMORY_CARD_DESIGN_zh.md).
> `--memory-mode card` gives each owner a five-section private working card, an engine-written decision ledger (every executed
> change with its stated reason, due for review after two months) and a read-only `system_sync` block; the month-end review
> runs in two stages (lesson + ledger verdicts, then the affected sections rewritten). A profile's `capabilities` (dayparts
> served, longest day, delivery, seats) with `rules.capability_cards_enabled` bind the hourly demand split and the window,
> and give the judge a per-store `catalogue` it checks every plan against (step one) before translating it (step two).
> `rules.report_dayparts_pnl` adds last month's books by daypart to the owner's report. All off by default (v0.8.0 byte-identical).
> **0.8.0 (2026-11-19):** real-place worlds. A profile set may carry `world.geography` (real labels, populations and
> distances for the five district slots), stores name their `home_district` and carry public `facts`, and the models see
> only the real names (`localize`). A scenario may carry monthly `briefings` (real conditions) that the environment model
> reads; `rules.env_cost_index_enabled` lets it set the month's food and wage cost levels. `profiles/dc_foggy_dupont_2025.json`
> + `scenarios/dc_2025.json`: McDonald's, Chipotle, Shake Shack, CAVA and Domino's in central Washington, DC, with the
> chains' FY2024 unit economics in US dollars and the twelve months of 2025; `python calibrate_real.py profiles/dc_foggy_dupont_2025.json`
> calibrates and runs the hold baseline; `docs/REAL_PLACE_DC_2025_zh.md` is the background pack. Defaults unchanged
> (prompts frozen in `prompts/frozen_prompts_v072.json`; `python -m unittest test_town_v08` adds 12 tests).
>
> ```bash
> python -m unittest test_town.py test_town_v07.py            # 110 + 52 tests, no network
> python competition_diagnostics.py                          # distance-decay sweep -> outputs/v07_competition_diagnostics
> python calibrate_v07.py                                    # hold at every rotation, measure values, baselines -> outputs/v07_baselines
> python town.py --mode mock --role-policy oracle --env-kind rule_env --months 12 --restaurant-profiles profiles/restaurants_v07.json \
>        --quality-mode diminishing --env-shocks scripted --output-dir outputs/v07_baselines/oracle_demo
> # restaurants: local Qwen3-8B; environment: gpt-6.1-sol (ENV_API_KEY from the environment only)
> python check_llm_connections.py
> python eval_mapper.py --model gpt-6.1-sol --env-shocks scripted --budget-usd 1.5
> python town.py --mode llm --months 2 --role-model Qwen/Qwen3-8B --env-model gpt-6.1-sol --env-fallback abort --env-shocks scripted \
>        --quality-mode diminishing --restaurant-profiles profiles/restaurants_v07.json --brand-stories \
>        --owner-profiles profiles/owners_v07.json --personality-mode assigned --personality-rotation 0 --history-months 6 \
>        --api-budget-usd 0.5 --plan-detail specific --output-dir outputs/v07_smoke/joint_2m
> # v0.8 real place: five real restaurants in Washington, DC, the environment reads the 2025 monthly briefings
> python town.py --mode llm --months 12 --role-model Qwen/Qwen3-8B --env-model gpt-6.1-sol --env-fallback abort --role-fallback abort \
>        --restaurant-profiles profiles/dc_foggy_dupont_2025.json --scenario scenarios/dc_2025.json --brand-stories \
>        --plan-detail specific --history-months 6 --api-budget-usd 1.0 --output-dir outputs/v08_dc/run1
> python v07_month_report.py outputs/v07_smoke/joint_12m                  # month-by-month Chinese report of an llm run
> python calibrate_v07.py --hours-model dayparts --out outputs/v07_baselines_v072   # baselines under the hourly model
> python run_evolution.py --config evolution_config_v07.json --out outputs/v07 --dry-run   # the A-E matrix
> ```
>
> Environment variables: `ROLE_MODEL`, `ROLE_BASE_URL` (default `http://127.0.0.1:8008/v1` via `--role-base-url`),
> `ROLE_API_KEY` (any non-empty string for the local server), `ENV_MODEL`, `ENV_BASE_URL`, `ENV_API_KEY`. The legacy
> `OPENAI_API_KEY` / `OPENAI_BASE_URL` pair still drives both roles when they share one local endpoint. Keys are never
> written to any file; `run_metadata.json` records only the name of the variable each key came from.

**Status:** runnable, tested proof of concept. **Not** a calibrated urban or business simulator.
All numbers are synthetic. "McDonald's" is a scenario label only: no real McDonald's data, no brand
affiliation. The design borrows the *Role Agent / Environment (God) Model / external persistent state /
per-agent memory* separation from Agentopia ([arXiv:2606.07513](https://arxiv.org/abs/2606.07513),
[code](https://github.com/Neph0s/Agentopia)); this is an **independent small implementation**, not a
fork or replica, and implements none of Agentopia's scheduler, reward training or original code.

Standard library only (Python 3.10+). No API key is needed for `mock` mode. No frontend, no database.

**v0.3:** restaurant agents act **free-form** (no fixed action menu); the environment model interprets each
action into bounded *effects*; both the agents and the environment model see the **public history** of
every store. The legacy structured actions remain accepted as a subset.

```bash
python town.py --mode mock --months 6 --seed 42 --scenario baseline                 --output-dir outputs/baseline
python town.py --mode mock --months 6 --seed 42 --scenario central_population_boost --output-dir outputs/central_population_boost
python -m unittest -v test_town.py          # 110 tests, no network
python run_experiments.py                   # tests + both scenarios (+ rule_env / llm_env variants) -> RUN_REPORT.md
```

## 1. Architecture: three roles, one trusted engine

| Component | Class | May read | May write |
|---|---|---|---|
| **Restaurant agents** (×5) | `RestaurantAgent` | the frozen public snapshot (incl. public history), its own private store view, its own memory | one free-form `Proposal` per month |
| **Environment model** (×1) | `EnvironmentModel` → `RuleEnvironment` / `EnvironmentAgent` | the frozen snapshot (incl. public history) + all five proposals at once | one `Adjudication`: approvals, **interpreted bounded effects**, public explanation, **bounded** shocks |
| **World engine** | `WorldEngine` | everything | **the only writer of world state**: actions, demand, money, population, reputation |

```
 begin_month ──► exogenous scenario events ──► ONE frozen snapshot (hash) ─┬─► RestaurantAgent ×5 (independent proposals)
                                                                           │
                                       ONE unified adjudication ◄──────────┴─► EnvironmentModel (snapshot + 5 proposals)
                                                │
 settle ──► clamp shocks ──► re-check effect bounds / cash ──► apply effects ──► allocate demand ──► ledger ──► reputation ──► bankruptcy
                                                │
 ONE public bulletin ──► identical copy to messages/MCD-1..5.jsonl ──► private memories ──► persist ──► next month
```

**Proposed / approved / executed are distinct.** A proposal can be approved by the environment yet
rejected by the engine (e.g. over budget); every outcome carries a `status`
(`executed`, `rejected_by_environment`, `rejected_by_engine`) and a reason code, and all failures are
logged in `events.jsonl` (`failures[]`). Malformed model output never disappears: it is stored as
`raw_output`, the validation errors are recorded, and a safe `hold` is substituted (`fallback_applied`).

## 2. Message protocol

**Proposal** (`Proposal` dataclass, validated by `validate_proposal`). The agent writes what it does in its
own words; there is no action menu. Numbers go into `parameters` as free-form hints:

```json
{"agent_id": "MCD-1", "month": 3,
 "action": "Launch a weekday student lunch deal at 11.5 and hand out flyers near the campus",
 "parameters": {"price": 11.5, "spend": 600},
 "reasoning": "...", "expected_effect": "..."}
```

`action_type` is set to `open` for such proposals. Writing `hold` (or "no change") means doing nothing.
Legacy structured proposals (`action_type` in `set_price | marketing | hire | layoff | renovate | hold` with
the parameters below) are still accepted as a subset and translated to effects by fixed rules.

**Effects** are the only levers the simulated world has. The environment model interprets every free-form
action into them; the engine re-checks them:

| effect | engine bounds |
|---|---|
| `price` | null, or 7 <= price <= 25 |
| `one_off_spend` | 0 <= spend <= 10,000 and <= cash (paid this month; promotions, renovation, equipment, events, hours...) |
| `employees_delta` | integer -3..+3; result 3..20 employees; hiring needs cash > 10,000 |
| `quality_delta` | 0..0.03 permanent quality gain, only when `one_off_spend` >= 1,000 (else dropped with a note) |
| `attractiveness_adjustment` | -0.2..+0.2 temporary demand effect for this month only |

Legacy structured bounds: `set_price` 7..25; `marketing` budget 0..4,000; `hire`/`layoff` 1..3; `renovate`
1,000..10,000 (quality +0.03). A violation of any bound rejects the whole action (`rejected_by_engine`);
over-range `quality_delta` / `attractiveness_adjustment` are trimmed, not rejected.

**Adjudication** (`Adjudication` / `Decision` dataclasses, validated and clamped by `validate_adjudication`):

```json
{"public_explanation": "...",
 "macro_shock": {"economic_index_multiplier": 0.95, "note": "..."},
 "district_shocks": {"Central": {"population_delta": 4, "demand_multiplier": 1.0, "note": "..."}},
 "decisions": [{"agent_id": "MCD-1", "approved": true, "reason": "...",
                "public_summary": "MCD-1 launched a student lunch deal",
                "effects": {"price": 11.5, "one_off_spend": 600, "employees_delta": 0,
                            "quality_delta": 0, "attractiveness_adjustment": 0.04}}]}
```

| field | clamp |
|---|---|
| `economic_index_multiplier` | 0.8..1.2 per month; index stays within 0.6..1.5 |
| `population_delta` | +/-2 % of the district population per month; population >= 0 and <= 3x initial |
| `demand_multiplier` | 0.9..1.1 per month; district index stays within 0.7..1.3 |
| `effects` | see the table above; applied only to executed actions |
| missing decision | treated as **rejected** and logged; missing effects for a free-form action = no change (logged) |

The environment model has **no field** for revenue, profit, cash, sales or absolute population; any
such keys in its output are ignored. Its shocks are flagged `is_simulation_assumption: true`.

**State** (`new_world()`): districts (`population`, `economic_index`, `max_population`), stores
(`price`, `employees`, `cash`, `quality`, `reputation`, `status`, `history`, ...), `announcements`
(public bulletin headlines), `ledger_totals`, `population_accounting`, `rules` (every synthetic
constant), `scenario`, `seed`.

## 3. Information visibility

| who | sees | never sees |
|---|---|---|
| Restaurant agent | frozen start-of-month snapshot: all districts, every store's public row (price, employees, cash, quality, reputation, last results), **`public_history`** (last 12 months: every store's price, employees, revenue, profit, cash, reputation, executed action and status, plus the town index, population, market revenue and the environment's public explanation), exogenous events, world limits; own full store record; own last 6 memory entries | other agents' **current-month** proposals; hidden demand parameters (only in `rules`) |
| Environment model | the same snapshot (so the same public history, including its own past explanations) + all five validated proposals | nothing of the next month |
| Everyone (bulletin) | explanation, applied shocks, exogenous events, populations, every store's ledger row, every action with proposed text vs. executed effects, status and reason | private reasoning / memories |

Fairness is enforced structurally: proposals are collected from all five agents before the environment
is called; each proposal records the `snapshot_hash` it saw; settlement is proven order-invariant in
tests. Private memories legitimately differ; public state is identical. The history window is
`rules.public_history_months` (default 12) to bound prompt size.

## 4. Numerical economic rules (synthetic; all in `DEFAULT_RULES`)

Initial scene: North 900, East 1050, South 850, West 950, Central 1250 residents (5,000); one store
per district with cash 50,000, price 13, 7 employees, quality 1.0, reputation 1.0. Districts form a
ring (distance 0..2).

Per month, after shocks and actions:

1. **District budget** = population × 27 × global_economic_index × district_index.
2. **Attractiveness** of store *s* for district *h* (open stores only):
   `exp(−0.95·dist(h,s)) · (13/price)^1.35 · quality · reputation · (1 + attractiveness_adjustment)`.
3. **Allocation**: each district budget is split in proportion to attractiveness; rounding residual goes
   to the top-weighted store so **Σ flows = budget exactly** (logged as `conservation_check`). If no
   store is open the budget is recorded as `unallocated`. Nothing is sold twice.
4. **Units** = revenue / price. **Variable cost** = 38 % of revenue; **wages** = 1,250 × employees;
   **rent** = 2,200; **investment** = marketing budget or renovation amount (deducted at execution).
   `operating_profit = revenue − variable − wages − rent`; `net_profit = operating − investment`;
   `ending_cash = opening_cash + net_profit` (asserted every month).
5. **Reputation**: service load = units / (employees × 330). Load > 1 moves reputation toward
   `1 − 0.3·(load−1)` (floor 0.7); otherwise it recovers toward 1.0 at 25 %/month. This is what makes
   `hire`/`layoff` matter.
6. **Negative cash** = overdraft (allowed; spending actions are refused while cash is insufficient).
   Optional `--bankruptcy-limit L`: a store whose month-end cash < −L is `closed` (no revenue, wages or
   rent; forced `hold`; demand re-allocated among open stores). Disabled by default.
7. **Population accounting** each month: `start − exogenous − environment = end`, cumulative totals in
   `population_accounting`; town total = sum of districts.

Given the initial state, the approved actions, the scenario and the seed, settlement is deterministic:
re-running produces byte-identical artifacts (except `run_metadata.json` timestamps).

## 5. Environment kinds (replaceable interface for later comparisons)

| `--env-kind` | approvals / explanation | free-form actions -> effects | structured (legacy) actions | shocks |
|---|---|---|---|---|
| `rule_env` | deterministic bounds, templated text | keyword + number heuristics (`heuristic_effects`), no semantics | feasibility rules + fixed attractiveness table | none (only scenario events) |
| `hybrid_env` (default) | LLM (or mock), validated | LLM interpretation, clamped | executed as proposed; LLM may only add attractiveness for marketing/renovate (its other effects are recorded, not applied) | LLM-proposed, clamped |
| `llm_env` | LLM, validated | LLM interpretation, clamped | LLM effects override the structured translation (bounded) | LLM-proposed, clamped |

In every kind the economics are settled only by `WorldEngine`. When the environment LLM fails after
retries, the month is adjudicated by `rule_env` and flagged `source: fallback_rule_env`.

## 6. Modes and API configuration

- `--mode mock` (default): `MockRestaurantLLM` (five seeded scripted styles writing free-form actions
  with numeric hints) and `MockEnvironmentLLM` (keyword interpretation; scripted downturn month 3,
  recovery month 4, small Central inflow month 2; ad spend above 2,000 scaled down; prices above 20
  refused). The script deliberately produces one malformed proposal (month 3), one over-cap refit
  (month 5, engine rejection) and one over-priced menu (month 6, environment rejection) so the
  fallback and rejection paths are visible in every run. **Mock results verify the pipeline only;
  they are not model-performance findings.**
- `--mode llm`: any OpenAI-compatible `/chat/completions` endpoint, stdlib `urllib` only.

```bash
export OPENAI_API_KEY='...'                    # never committed; read from the environment only
export OPENAI_BASE_URL='https://api.openai.com/v1'   # or --base-url
python town.py --mode llm --role-model ROLE_MODEL --env-model ENV_MODEL --months 3 \
               --timeout 60 --max-retries 2 --output-dir outputs/llm_trial   # add --json-mode if the endpoint supports response_format
```

PowerShell: `$env:OPENAI_API_KEY="..."; $env:OPENAI_BASE_URL="..."`. `ROLE_MODEL` / `ENV_MODEL`
environment variables are honoured as defaults. Cost: 5 role calls + 1 environment call per month
(prompt ≈ snapshot + proposals as JSON, a few thousand tokens); `summary.json → llm_stats` reports
calls, attempts, failures, tokens and latency. Each call has a timeout and `--max-retries` retries with
backoff; invalid JSON or schema errors trigger one re-prompt with the validation errors, then a logged
`hold`. Prompt size grows with the public history (bounded at 12 months). LLM runs are **not**
reproducible across runs even with the same seed.

### Free local model (no API key): `local_qwen_server.py`

`local_qwen_server.py` is a ~100-line stdlib HTTP server that exposes a locally cached HuggingFace
model (default `Qwen/Qwen2.5-7B-Instruct`, bf16 on CUDA) as `/v1/chat/completions`. It needs a Python
environment with `torch` (CUDA), `transformers` and `accelerate`, and the weights in the HuggingFace cache
(`--allow-download` to fetch them). No grammar-constrained decoding: JSON compliance relies on the prompt.
Generation runs with the MATH SDPA kernel excluded (cuDNN attention; see CHANGELOG 0.3.0 for why), under a
VRAM cap (`--memory-fraction`, default 0.9: overflow fails fast as HTTP 500 instead of paging to system
memory) and a per-generation `--max-time` (default 240 s). The two earlier attempts that stalled on this
were later deleted at the user's request (months 3-6 of the first fell back to `rule_env`; the second stopped at month 4).
LLM run directories (each has `LLM_RUN_REPORT.md`, a Chinese `REPORT_zh.md`, and `prompts/` or
`prompts.jsonl` with the exact text sent):

| directory | version | note |
|---|---|---|
| `outputs/llm_qwen25_7b_baseline` | 0.5.0 | current engine; two stores extend hours in month 1, then all hold (environment "advised to maintain") |
| `outputs/llm_qwen25_7b_central_population_boost` | 0.5.0 | current engine; opening-hours arms race to the 18 h cap, one engine rejection (20 h), event re-application blocked |
| `outputs/llm_qwen25_7b_baseline_descriptive_env` | 0.5.1 | `--env-style descriptive`; no all-hold loop, three distinct strategies, MCD-2 wins on quality |
| `outputs/llm_qwen25_7b_central_population_boost_descriptive_env` | 0.5.1 | `--env-style descriptive`; first hiring in any run (3 stores, month 3); MCD-3 repeats an unprofitable plan into losses; environment invents hires for MCD-5 |
| `outputs/llm_qwen25_7b_baseline_v0.3.3_prompts`, `..._central_population_boost_v0.3.3_prompts` | 0.3.3 | pre-demographics engine; quality/promotion herding, loyalty programs |

Superseded runs (v0.3.0-v0.3.2 prompts, the scenario-name leak, the two failed server attempts) were deleted on
2026-11-07 at the user's request; their headline numbers survive in the comparison tables of the two
`REPORT_zh.md` files and in `CHANGELOG.md`.

Runs with different prompt versions are single samples at temperature 0.2 and are not clean counterfactuals.
The 7B model is very sensitive to wording: listing "or no change" as a separate alternative (v0.3.2) made it
hold in 25/25 month-1 samples, versus 3/25 without the phrase; the environment model's interpretation of the
same action type (e.g. a loyalty program) also varies between runs (+0.10, +0.05 or 0 attractiveness).

Second server fix (v0.3.1): with cuDNN attention the first generation at any new prompt length ran at
~3 tok/s because cuDNN builds an execution plan per KV length, so every environment adjudication hit the
240 s cap once and succeeded only on retry. The server now disables transformers' `enable_gqa` path
(K/V heads are expanded, the memory-efficient kernel runs, cuDNN stays as fallback). Measured on the
RTX 4090: 28-30 tok/s at 5k prompt tokens, 25 at 8.6k, 19 at 13.7k, first and second call alike;
~14 tok/s at 20k; 31k tokens is impractically slow and 51k fails fast with CUDA OOM (HTTP 500), so
keep `public_history_months` such that prompts stay under ~15k tokens.

```bash
python local_qwen_server.py --model Qwen/Qwen2.5-7B-Instruct --port 8008      # in the torch environment
python local_qwen_server.py --model Qwen/Qwen3-8B --port 8008 --memory-fraction 0.95   # Qwen3: thinking off (--think to allow it)
# 12-month runs: add --history-months 6 to town.py (or history_months in the matrix config) to keep prompts under ~15k tokens
# restaurants only: --role-think (Qwen3 reasoning, sent per request) --role-think-budget 2500 --role-temperature 0.7
#   --role-max-tokens 3300 --timeout 1200; the judge keeps 0.2/2500. ~200-250 s per restaurant call on a 4090
#   (~4 h per 12-month run); the reasoning text is kept as reasoning_text in prompts.jsonl
export OPENAI_API_KEY=local OPENAI_BASE_URL=http://127.0.0.1:8008/v1          # any non-empty key
python town.py --mode llm --months 6 --seed 42 --scenario baseline \
               --role-model Qwen/Qwen2.5-7B-Instruct --env-model Qwen/Qwen2.5-7B-Instruct \
               --timeout 600 --output-dir outputs/llm_qwen25_7b_baseline
python llm_run_report.py outputs/llm_qwen25_7b_baseline --md outputs/llm_qwen25_7b_baseline/LLM_RUN_REPORT.md
```

`show_prompts.py <run_dir> [--month M --agent MCD-3|env] [--dump]` prints (or, with `--dump`, writes to
`<run_dir>/prompts/`) the exact system prompt, user JSON, raw model output and the verdict/execution for
every call; runs without `prompts.jsonl` are reconstructed by replaying the engine and verified against the
recorded `snapshot_hash`.

`llm_run_report.py` turns any llm-mode run directory into a month-by-month markdown report (free-text
proposals, environment reasons, applied effects, rejections, validation issues, token and latency cost),
followed by a "feedback -> next-month reaction" table (month m verdict beside each agent's month m+1
proposal and private reasoning) and an environment-trajectory table (index, population, market revenue,
revenue and cash rankings per month).

## 6b. Units and cost structure

One decision period is one month of **25 operating days**. Costs and capacity are defined per operating day
in `DEFAULT_RULES` and the monthly figures are derived (`derive_monthly_rules`); a scenario may override the
daily units (`daily_wage_per_employee`, `daily_rent`, `meals_per_employee_per_day`,
`operating_days_per_month`) or a monthly figure directly (`wage_per_employee`, `rent`, `capacity_per_employee`).

| unit | per operating day | per month (25 days) |
|---|---|---|
| wage per employee | 50 | 1,250 |
| rent | 88 | 2,200 |
| service capacity per employee | 13.2 meals | 330 meals (above this load reputation falls; v0.6.12: at most 25% above capacity is served, the rest is turned away and spent elsewhere) |
| opening hours | 12 per day (8..18, change <= 4 per month) | wages and capacity scale with hours/12; appeal x (hours/12)^0.25 |
| variable cost | 38 % of revenue (ingredients, packaging) | |
| resident fast-food budget | | 27 per resident |
| price | per meal, 7..25 | |

Every snapshot carries this table as `units` (public), plus the age bands and their consumption weights. Each
store's private view carries an `operations`
block: employees, wages and rent per month, fixed costs, service capacity in meals, last month's meals sold and
service load, and break-even meals per month at the current price.

## 6d. Demographics (v0.5)

Each district's residents are kept in four integer age bands with fast-food consumption weights:

| band | initial share | consumption weight |
|---|---|---|
| `age_0_4` | 5 % | 0 (not customers) |
| `age_5_14` | 10 % | 0.5 |
| `age_15_64` | 70 % | 1.0 |
| `age_65_plus` | 15 % | 0.5 |

`potential_customers` = residents aged 5+, `customer_equivalents` = sum of residents x weight. A district's
monthly budget is `customer_equivalents x budget_per_customer_equivalent x indices`; the per-equivalent budget is
calibrated in `new_world` so the initial market equals `budget_per_person` (27) x 5000 = 135,000.

At the start of every month the engine applies deterministic baseline flows with fractional carry-over
(`apply_baseline_demographics`): births (0.1 % of residents per month, into `age_0_4`), deaths (0.4 % per month
of the 65+ band, tiny rates elsewhere) and ageing between bands (expected 60 / 120 / 600 months per band). Then
scenario events are applied (optionally to a given `age_band`, default `age_15_64`). During settlement the
environment model may add bounded `flows` per district: extra births and deaths (at most twice the baseline, min
2), and migration by band (total within +/-2 % of the district; never in the same direction as this month's
external event). Everything is reconciled in the settlement's `conservation` check. `rules.demographics_enabled`
switches the baseline flows off; worlds saved before v0.5 load with demographics off.

## 6e. Month-end structured settlement (v0.5)

Every month `events.jsonl` (and the public bulletin, and each agent's memory as `my_settlement`) carries a
`settlement` block: for each store every field as `{unit, before, delta, after, sources}` (employees, opening
hours, price, quality, reputation, service capacity, appeal bonus, cash, status) plus the month's flows (meals,
revenue, costs, profit, service load); for the town the economic index and, per district, population and age
bands before/after, all population flows (births, deaths, ageing, external migration, environment migration,
environment births/deaths), potential customers, customer equivalents, district index and budget. Sources are
`plan` (the store's own plan as approved by the environment, with the interpreted effect), `environment`,
`external_event`, `engine` or `derived`. Flat CSVs: `state_deltas.csv` (one row per field change) and
`population.csv` (one row per district x age band x month). The console prints a compact version each month.

## 6f. Descriptive environment (`--env-style descriptive`, v0.5.1)

By default (`free`) the environment model writes the public announcement itself; small models tend to turn it
into advice ("all restaurants are advised to maintain..."), which the agents then follow. With
`--env-style descriptive` the environment model is prompted to report facts only and the public text the
restaurants read is an engine-built status report from the settlement: what each restaurant changed and its
current state, whether any restaurant opened or closed, each district's population change with its causes,
and the town index and market budget. The model's own text is appended as "Environment note" only when it
contains no advice words (`ADVICE_PATTERN`); otherwise it is withheld and `events.jsonl` records
`environment_text_filtered: true` (the raw text stays in `adjudication.public_explanation`). Advice-like
`public_summary` texts are replaced by the store's own plan wording in the public history. Approval and
effects interpretation are unchanged: the restaurants decide, the environment adjudicates.

## 6g. Step-by-step runs (`--resume`, v0.5.2)

Every month ends with `checkpoint.json` in the output directory (world, agent memories, counters, CSV rows,
settings). `--resume` continues that run for `--months` more months: mode, scenario, env_kind, env_style and
seed are taken from the checkpoint, `--actions` is re-read, and all output files are appended, so a run can
be steered one month at a time:

```bash
python town.py --mode llm --months 1 --actions my_plans.json --output-dir outputs/steer ...   # month 1
# read the console settlement / REPORT, edit my_plans.json (add month-2 entries), then:
python town.py --mode llm --months 1 --actions my_plans.json --output-dir outputs/steer --resume ...   # month 2
```

A resumed mock run is identical to a straight run of the same length (tested). `summary.json` and
`run_metadata.json` report the total months, the `segments` run so far and every command used.

## 6h. Market channels, basis guard and disclosure (v0.6.0)

The v0.6 world is no longer zero-sum and has two market channels besides price, staff, hours and quality:

| mechanism | state / effect | rule |
|---|---|---|
| outside option | `districts[d].outside_option_weight` (fixed), flow rows `destination_store: outside` | residents' budget 180,000; the outside option takes 25 % at the start, less when the restaurants become more appealing |
| awareness / advertising | `stores[].awareness[d]` 0.5..1; effect `advertising {spend, district or "all"}` | appeal x (1 + awareness - 0.5); gap closes by 1 - exp(-spend_per_district/1500); fades 30 %/month |
| solicitation | effect `solicitation {spend, district}` | diverts 0.2 x (1 - exp(-spend/1000)) of the district's spending at the *other* restaurants to the solicitor this month; reputation -0.01 per 1000 (max 0.03) |

All spending (one-off + advertising + solicitation) stays within 10,000 and the cash. **Basis guard:** for a
free-form plan the engine keeps only effects that the plan's own words or parameter names give a basis for
(`EFFECT_BASIS`); dropped effects are listed in `executed_actions[].notes` and the kept ones in `basis`. A plan
that is approved but has no executable content is recorded as **`no_effect`** (visible to everyone, with the
reason), unless its wording is a hold. The environment is told to reject plans the town has no channel for
("no channel for ...") and to give a `basis` per decision (`environment_basis`).

`--disclosure hidden` (default) tells the restaurants only the basic channels and that they may propose any
other measure; `--disclosure told` describes advertising and solicitation and lists their rules in
`world_limits`. The setting is stored in the world (`mechanism_disclosure`), kept across `--resume` and recorded
in `run_metadata.json`. Worlds saved before v0.6 load with `market_channels_enabled: false` (no outside option,
channels dropped with a note), so their replays are unchanged.

## 6i. Baselines, counterfactual decision values and mapper evaluation (v0.6.0)

```bash
python town.py --mode mock --role-policy heuristic --env-kind rule_env --months 24 --output-dir outputs/base_heuristic
python town.py --mode mock --role-policy random    --env-kind rule_env --months 24 --seed 1 --output-dir outputs/base_random
python decision_value.py outputs/llm_run            # -> decision_values.csv: value_1m / value_3m per store-month
python hold_replay.py outputs/llm_run --md fair.md  # all-hold replay under the run's own shocks (fair baseline)
python attainable_gain.py outputs/llm_run --md gain.md  # per-store share of the attainable gain (hold / actual / oracle, rivals as recorded)
OPENAI_API_KEY=local OPENAI_BASE_URL=http://127.0.0.1:8008/v1 python eval_mapper.py --model Qwen/Qwen2.5-7B-Instruct
```

`--role-policy hold|random|heuristic|oracle|oracle_solo` replaces the restaurant model by a scripted policy (`oracle` knows the engine and keeps the best of ~40 candidate measures by a `--oracle-horizon`-month replay; `oracle_solo` lets only MCD-1 do so) (the environment is
unchanged; with `rule_env` the run is deterministic). `decision_value.py` replays every store-month with that
store holding while everything else is replayed as recorded, so every decision gets a counterfactual value
(1 month, and 3 months with the store holding throughout). `eval_mapper.py` scores an environment model on
`eval/mapper_cases.json` (65 labelled plans) before and after the basis guard and writes `eval/mapper_eval_*.md`.

## 6j. Reflection, the experiment matrix and behavioural metrics (v0.6.1)

```bash
python town.py --mode llm --months 24 --env-style descriptive --disclosure hidden --reflection ...   # one condition
python run_evolution.py --config evolution_config.json --out outputs/evolution          # the whole matrix, resumable
python run_evolution.py --only base_hold base_random base_heuristic --months 24         # baselines only (no model)
python evolution_metrics.py outputs/evolution/*_s1 --md metrics.md                      # metrics for chosen runs
```

With `--reflection` every restaurant writes a private lesson and revises its playbook at the end of each month and
sees both again next month (`my_notes` in its private JSON; the system prompt does not change). `--playbook-file`
seeds initial playbooks. `run_evolution.py` runs the conditions in `evolution_config.json` for several seeds as
separate processes (skipping finished runs, resuming partial ones), values every decision, and writes
`EVOLUTION_REPORT.md`: measure usage and first use per condition, spread between stores, repeat-after-gain vs
repeat-after-loss, share of positive-value decisions in the first vs second half, profits and captured market
share. A 24-month LLM run with reflection makes 11 model calls a month (about 45 min with the local 7B).

```bash
python run_generations.py --out outputs/generations --generations 3 --seeds 1 2 3 --months 12 --disclosure hidden ...
```

`run_generations.py` (v0.6.3) adds selection: the playbooks written by the most profitable restaurants of one
generation become the initial playbooks of the next (`--inherit best|ranked`, `--top`); `lineage.json` keeps the
inherited texts and `GENERATIONS_REPORT.md` compares the generations.

## 6k. Closures, entrants, supply contracts and acquisitions (v0.6.2)

The number of restaurants and owners can change:

| mechanism | trigger | what happens |
|---|---|---|
| closure | month-end cash below -20,000 (`bankruptcy_limit`, overridable) | status `closed`, no revenue or costs, forced hold |
| entry | a district without an open restaurant for 2 months | a new restaurant `MCD-n` with a new owner and 50,000 cash opens there; it gets its own agent, memory and notes |
| supply contract | effect `contract_bid {institution, discount}` | the institution (school in North, factory in East, clinic in South, office park in West, university in Central; 300-800 meals a month, minimum discount 10-15 %) takes the highest discount offered this month for six months; its members eat those meals instead of choosing freely (v0.6.4): `contract_substitution_share` (default 1.0) of their value at the holder's price leaves the district's free budget before the split, the holder is paid price x (1 - discount), the members keep the discount; flow rows carry `channel` free_choice / contract |
| acquisition | effect `acquisition {target, price}` | the target's owner accepts, counters or refuses (`OFFER_SYSTEM_PROMPT` for LLM owners, a cash-plus-six-months-of-profit rule for scripted ones); on agreement the buyer pays, becomes the owner and plans for that restaurant too; the seller banks the price in another restaurant or leaves |

A plan that states its own numbers for a bid or an offer (a `discount` for a named institution, an `offer` /
`acquisition_price` for a named restaurant) gets that effect from its parameters directly
(`explicit_channel_effects`, source `environment+parameters`); the environment still approves or rejects the
plan and every engine check applies. This keeps the two channels usable when the environment model fails to
map them (the local 7B rejected explicit purchase offers as "no channel").

Every outcome is public: `new_restaurants` in the snapshot, `entries` / `closures` / `acquisitions` /
`contract_awards` / `contracts_ended` in the event and settlement, sentences in the status report, `owner` and
`contract_result` per store, `negotiations` in the adjudication record. `summary.json` reports `owners`,
`contracts` and `owner_exits`. Scenario `overrides.stores` sets a store's initial cash, price, employees,
quality, reputation or opening hours for experiments. In the `hidden` condition the restaurants learn about
contracts and acquisitions only from the public record; in `told` the prompt and `world_limits` describe them.

## 6c. Manual monthly plans (`--actions`)

A JSON file (a list, or `{"actions": [...]}`) can fix what a store does in a given month; every other
store-month is decided by the model (or the mock) as usual, so single-store what-if experiments are possible:

```json
[
  {"month": 2, "agent_id": "MCD-1", "action": "Cut the price to 10 and hand out flyers",
   "parameters": {"price": 10, "spend": 800}, "reasoning": "test an aggressive move"},
  {"month": 2, "agent_id": "MCD-3", "action": "hold"}
]
```

```bash
python town.py --mode llm --months 6 --actions my_plans.json --output-dir outputs/whatif ...
```

Manual plans go through the same pipeline (environment interpretation, engine bounds); their records carry
`source: manual`, `summary.json` counts them as `manual_proposals`, and `run_metadata.json` records the file.
With all five stores scripted and `--env-kind rule_env` a run is fully deterministic. A ready-to-edit template
is `examples/manual_plans_example.json`.

## 7. Scenarios

`--scenario NAME` loads `scenarios/NAME.json`; a path to your own JSON also works.

- `baseline`: no exogenous events.
- `central_population_boost`: at the **start of month 3** Central's population is multiplied by 1.30
  once (rounded; capped at 3× initial). Town total = sum of districts, so the total rises by the same
  amount. The event is recorded with `origin: external`, `status: already_applied`, and appears
  in the month-3 snapshot/bulletin (`exogenous_events`) **only once it has happened**; the environment
  model is instructed not to re-apply it (its own deltas stay within ±2 %), and it is reconciled
  separately from environment shocks in `population_accounting`.

**Prompt policy (v0.3.2).** Everything the models read (system prompts, snapshot keys and notes, event
records) is written from inside the town: role, goal, limits, costs, what arrives each month, output
format. Project labels, research constraints and design notes never go into a prompt; they belong in this
README and in `CHANGELOG.md`. The exact text sent in each run is in that run's `prompts.jsonl`.

**Information policy (v0.3.1).** Snapshots and bulletins carry neither the scenario name nor its
description or future event list: agents and the environment model only ever see events that the
engine has already applied (`exogenous_events`, plus the public history). Before v0.3.1 the snapshot
field `scenario` exposed the name `central_population_boost`, which a 7B model read as a forecast of
the month-3 event ("announcement effect"). To study announced events deliberately, pass
`--reveal-scenario` (or set `rules.reveal_scenario_to_agents` in a scenario override); the choice is
recorded in `run_metadata.json` as `reveal_scenario_to_agents`. `summary.json` and
`run_metadata.json` (persistence, never shown to models) keep the scenario name.

Event types: `population_change` (`relative_change` or `absolute_change`) and
`economic_index_change` (`multiplier`). `overrides.rules` may override any constant;
`overrides.bankruptcy_limit` sets the closure threshold.

## 8. Output structure (per `--output-dir`)

| file | content |
|---|---|
| `initial_world.json`, `final_world.json` | full state before month 1 / after the last month |
| `events.jsonl` | one line per month: `proposals[]` (schema fields + `raw_output`, `validation`, `attempts`, `snapshot_hash`), `adjudication` (validated + `raw_output` + `validation.issues` + `llm_call`), `shocks_applied`, `executed_actions[]` (proposed text / interpreted effects / applied effects / status / reason_code), `failures[]`, `ledger[]`, `district_flows[]` (25), `population_accounting`, `conservation_check`, `public_bulletin` |
| `snapshots.jsonl` | world state after each month |
| `state_deltas.csv` | month-end settlement, long format: month, entity (store / district / town), field, unit, before, delta, after, sources |
| `population.csv` | per month x district x age band: before, births, deaths, ageing in/out, external and environment migration, after |
| `checkpoint.json` | state after the last completed month, for `--resume` |
| `prompts.jsonl` (llm mode) | every model attempt verbatim: `role` (restaurant/environment), `agent_id`, `month`, the two `messages` actually sent (system prompt + user JSON), `raw_text` answered, usage, latency, status |
| `financial_ledger.csv` | per store-month: price, units_sold, revenue, variable_cost, wages, rent, investment, operating/net profit, opening/ending cash, employees, quality, reputation, service_load, action status |
| `district_flows.csv` | per district-month: budget and the amount allocated to each store and to the outside option (+ `solicitation_transfer`, `unallocated`) |
| `decision_values.csv` (optional) | written by `decision_value.py`: counterfactual value of every store-month decision |
| `messages/MCD-*.jsonl` | the identical public bulletin per month with `received_at` (simulated month/phase) and `bulletin_hash` |
| `summary.json` | final figures, counts of executed/rejected/fallback actions, LLM stats, `final_world_hash` |
| `run_metadata.json` | command line, wall-clock times, Python/platform (the only non-deterministic file) |

`run_experiments.py` writes `RUN_REPORT.md` (commands, test statistics, reproducibility check, tables
read from the output files, verified / unverified items).

## 9. Limitations

1. **Environment model output is not ground truth.** Its shocks and judgements are assumptions; the
   engine clamps them, it cannot make them right.
2. **No empirical validity.** Populations, budgets, elasticities, capacity and reputation rules are toy
   choices; nothing is calibrated to McDonald's or any real town. Revenue figures are not forecasts.
3. **No household agents.** Demand allocation is a spatial-gravity / Huff-style share model.
4. **Mock agents are scripts.** They exist to exercise validation, rejection and fallback paths; they
   do not represent LLM behaviour.
7. **Free-form actions are only as meaningful as the environment's interpretation.** Under `rule_env`
   the mapping is a keyword heuristic; under the LLM kinds it is the model's judgement, clamped. The
   same text can be interpreted differently across months or models; the interpretation is logged
   (`interpreted_effects`, `environment_effects`) so it can be audited.
5. **No real-LLM run has been executed in this repository** (no API key available); `llm` mode is
   covered by mocked-HTTP tests only.
6. Entry, closure, contracts and acquisitions (v0.6.2) follow simple deterministic rules (fixed institutions,
   a two-month vacancy before entry, a cash-plus-profit valuation for scripted sellers); none is calibrated.
8. **The market channels are synthetic.** Awareness, the outside option and solicitation follow simple closed
   forms chosen for the research design, not estimates from data.

See `CHANGELOG.md` for every rule, unit and state change made in v0.2 and v0.3 relative to the original v0.1.
