# CHANGELOG

## 0.7.0 (2026-11-15) — competitive restaurant world, owner personas, separate environment endpoint

- **Restaurant profiles** (`profiles/restaurants_v07.json`, `--restaurant-profiles`, `--profile-rotation`): five fictional
  burger chains with different cash, price, staff, hours, food / packaging / other operating cost rates, occupancy cost,
  service productivity (meals per employee per day), quality, reputation and per-district baseline awareness, plus a
  brand story (`--brand-stories` shows name + public profile to everyone and the full story to the owner). Economics and
  brand text are separate blocks; the story changes no number. `restaurants_homogeneous_v07.json` reproduces the legacy
  store (hold 12 months at decay 0.95 = 346,487 as before, cents apart). Store ids stay with the districts; profiles rotate.
- **Ledger cost split**: `food_cost`, `packaging_cost`, `other_operating_cost`, `occupancy_cost` (legacy `variable_cost` =
  their sum, `rent` kept); per-store helpers `store_cost_rates / store_wage_per_employee / store_occupancy_cost /
  store_capacity`. Legacy stores (no `economics`) use the town rules, so saved runs replay unchanged (verified on 0.6.7,
  0.6.9 and 0.6.12 runs with hold_replay / decision_value.verify).
- **Structured month report** (`report_version 2`, private view `month_report`): financials, operations, competition
  (market share, sales by district, competitors' price / staff / hours / last move), feedback (month-over-month, plans
  not carried out); `my_cost_structure`; `--feedback-mode enhanced` adds the engine's own counterfactual of last month
  (profit if the store had held). Engine-only keys no longer appear raw in the private view.
- **Quality investment with diminishing returns** (`--quality-mode diminishing`): gain = 0.05 x (1 - exp(-spend / 2500));
  the judge only marks a spend as a quality investment, the engine sets the gain. Legacy `step` rule kept (default).
- **Scripted town conditions** (`--env-shocks scripted`): the environment model's macro / district shocks are ignored and
  recorded as validation issues; new scenario event `district_demand_change`; scenario `scripted_actions` replace the
  model's plan for listed store-months (`source: scripted`); institutions may have `available_from_month`. Five
  competition-stimulus scenarios `scenarios/v07_*.json`.
- **Owner personas** (`profiles/owners_v07.json`, `--owner-profiles`, `--personality-mode assigned`,
  `--personality-rotation k`): store i gets persona (i + k) mod 5; the description is appended to that owner's plan and
  reflection prompts only; never in snapshots, bulletins or the environment's prompt (tested). Stored in the world
  (`owner_personas`, `owner_assignment`) so `--resume` keeps it; `run_metadata.owner_assignment`.
- **Two model connections**: `resolve_endpoints` (ROLE_MODEL / ROLE_BASE_URL / ROLE_API_KEY for the restaurants,
  ENV_MODEL / ENV_BASE_URL / ENV_API_KEY for the environment; legacy OPENAI_* still works when both share an endpoint or
  the environment is local; a remote environment without ENV_API_KEY is a clear error; a local-looking restaurant model
  on a remote host is refused unless `--allow-remote-role`). New `OpenAIResponses` client (POST /responses, developer +
  user input, `reasoning.effort`, strict JSON schema `adjudication_json_schema`, `store: false`, no temperature; cached and
  reasoning tokens, `cost_usd_estimate` from the published list price of gpt-6.1-sol, `--api-budget-usd` guard).
  `env_system_prompt(style, shocks, strict, profile_world)` builds the judge prompt variants from the frozen text.
  `--env-fallback abort` stops a run whose environment model fails and marks it `status: incomplete` (exit code 3)
  instead of substituting rule_env silently (`rule` keeps the old behaviour and counts fallbacks).
- **Prompts frozen**: `prompts/frozen_prompts_v0612.json`; with default arguments every v0.7 prompt builder reproduces
  the 0.6.12 text byte for byte (tested). The restaurant prompt for profile worlds replaces the town-wide cost sentence
  by a pointer to the store's own cost structure and month report.
- **Tools**: `competition_diagnostics.py` (distance-decay sweep, influence matrix), `calibrate_v07.py` (hold at every
  rotation, value of single measures, quality tiers, hold / random / heuristic / oracle / oracle_solo baselines),
  `check_llm_connections.py` (two-endpoint check without printing keys), `personality_metrics.py` (behaviour and persona
  metrics per store-year), `eval_mapper.py` (environment endpoint, Responses API, cost, early stop),
  `run_evolution.py` (v0.7 flags, `rotations` expansion), `evolution_config_v07.json` (conditions A-E).
- **Results**: distance decay changes where a store's custom comes from (home share 51% -> 35% between 0.95 and 0.45)
  but not how much a rival loses (a 10% price cut costs each rival 1.3-2.6% of revenue at every decay; 67-70% of the
  gain comes from rivals); 0.70 chosen (neighbours stay the most affected). Hold 12 months in the new world 322,027
  (five rotations 321k-323k; no store fails; premium weakest at 28k; Central adds ~12k to any profile); oracle 382,601
  (+18.8%), oracle_solo MCD-1 +69%. Quality tiers pay back in 5-9 months at 1,000-2,500, 15-24 months at 10,000.
- **Tests**: 110 (test_town.py, three tests clear the new env variables) + 37 (test_town_v07.py) = 147. Online parts
  (gpt-6.1-sol connection, 73-case eval, joint smoke) not run: ENV_API_KEY absent in this session; 0 USD spent. A
  1-month Qwen3-8B owner-side smoke with rule_env ran (`outputs/v07_smoke/qwen_owners_ruleenv_1m`).
- Docs: `docs/V0.7_*.md` (financial KPI reference, world design, competition calibration, personality design,
  environment API, experiment plan, validation report).

## 0.6.12 (2026-11-12) — service capacity cap (found by the oracle)

- The 0.6.11 oracle exposed a hole in the economics: nothing limited how many meals a store could serve, overload
  only lowered reputation (floor 0.7), so the best policy was 3 employees and a price of 7 (town +69% over
  holding, reputation 0.72). Now an open store serves at most capacity x (1 + `capacity_overload_max`, 0.25)
  meals a month, contracted meals first; the free-choice custom beyond that is turned away in every district in
  proportion and the money is spent elsewhere (`outside` flow; `unallocated` in worlds without channels). The
  reputation rule uses the demanded load, so queues still hurt. New fields: ledger `units_demanded`,
  `units_turned_away`, `revenue_turned_away`; flow rows `turned_away`; event `turned_away`; settlement flows;
  the status report says 'turned away customers worth about N meals'; the private `operations` block shows
  `max_meals_per_month_before_turning_customers_away` and `last_month_meals_turned_away`, and
  `last_month_service_load` is the demanded load; the units block and the restaurant system prompt state the
  rule (in-world wording; prompts of finished runs are frozen in their prompts.jsonl). Rule-gated:
  `service_capacity_cap_enabled` (True in new worlds, absent = off in saved worlds, so every earlier run
  replays unchanged; verified with hold_replay on the 0.6.8 matrix). In the finished LLM runs the cap would
  have bound in 103 store-months (loads up to 1.65 in the months the judge raised the index), never in the
  hold baselines.
- `attainable_gain.py RUN_DIR ...`: per-store ceilings. For every store the recorded months are replayed three
  times in the capped world under the run's recorded shocks with the rivals' recorded moves: the store holding,
  the store as recorded, the store run by the oracle (`town.oracle_plan` with `shocks` and `others`, which replay
  the recorded environment shocks and rival effects inside the lookahead). `share` = (actual - hold) /
  (oracle - hold); the town row sums the stores. Writes ATTAINABLE_GAIN.md / attainable_gain.csv. The all-store
  greedy oracle (`--role-policy oracle`) is kept as a baseline but is a weak ceiling under competition: its
  stores bid for the same contract expecting to win alone (in A_hidden_s1's shocks it ended 666 below holding).
- Results in the capped world (rule_env, index 1.0, 12 months; the seed does not matter without shocks): hold
  346,487; oracle for all stores 437,549 (+26%; advertising 15 store-months, contracts 20 bids, price 12-12.5,
  layoffs 7, reputation ~0.93 from running near capacity); MCD-1 alone against holding rivals 119,295 vs 67,964
  (+75%). Before the cap (`outputs/oracle_12m_uncapped_v0611`) the same oracle reached 584,717 with 3 employees
  and a price of 7. Per-store shares of the 9-run matrix + the reasoning run (`ATTAINABLE_GAIN.md` in each output
  dir): all 50 store-years below holding (town shares -105% .. -211%); attainable gain 28k-65k per store-year
  (median 45k, 36% of hold); the oracle's measures there: advertising 149, hold 115, university contract 63,
  factory contract 59, price 51, hours +2 46 (only in boosted-index months), office park 38. Report:
  `outputs/oracle_12m/REPORT_zh.md`. Tests: 110.

## 0.6.11 (2026-11-12) — oracle baseline: the attainable gain above holding

- `--role-policy oracle`: a rule-aware owner. Each month, for each store, every candidate measure (price +-0.5/1,
  hire/lay off 1, hours +-2, quality 1000, promotion 500, advertising 500-2000 per district or 1000-5000 town-wide,
  solicitation 500-2000 at home, a bid for every institution at its minimum discount and +5 points) is scored by
  replaying the engine `--oracle-horizon` months ahead (default 3; the other stores hold, the store itself holds
  after the measure) and the best one is kept if it beats holding by at least 1. `oracle_solo`: only the first
  store (MCD-1) optimises, the others hold, which isolates one store's attainable gain from the arms race.
  `simulate` hands the policy the current world and scenario (`PolicyRestaurant.world/.scenario`), the
  reasoning field records the hold and best lookahead scores, `run_metadata.json` records `oracle_horizon`,
  `run_evolution.py` forwards `oracle_horizon`. Purpose: the research metric 'share of the attainable gain'
  (LLM - hold) / (oracle - hold) needs an upper bound that knows the rules. Tests: 106.

## 0.6.10 (2026-11-12) — reasoning text kept; result of the first reasoning run

- `local_qwen_server.py` returns the reasoning block as `message.reasoning_content` (the answer stays in
  `content`); the client keeps it as `reasoning_text` (first 12,000 characters) in the call record and in
  `prompts.jsonl`. The 0.6.9 run below discarded the reasoning, which is why only token counts exist for it.
- `evolution_config_qwen3_12m_think.json`: timeout 1200 (was 600). In the 0.6.9 run three consecutive calls
  for one store slowed to 2.6-3.4 tok/s (cause unknown; the other 59 calls ran at 13 tok/s), hit the 600 s
  client timeout and left MCD-1 with a fallback hold in month 12. Tests: 103.
- **Result of `outputs/evolution_qwen3_12m_think/A_hidden_s1`** (v0.6.9, 12 months, seed 1, restaurants
  reasoning on at temperature 0.7 with a 2,500-token budget, judge unchanged; 3.9 h, 60 restaurant calls,
  749k prompt + 154k completion tokens): town total -83,636 against an all-hold replay of 359,666 (value of
  actions -443,301, -123%; the 0.2/no-reasoning A_hidden_s1 was -69%). Economic index stayed 1.0 all year
  (the judge set no boost this time). Plans were never repeated verbatim after a profit drop (0/39; before:
  14/22) and all five stores differed every month, but the content stayed inside the basic channels: every
  store cut its price to 12.5, raised hours to the 18-h cap by month 7, hired 1 per month (staff 7 -> 10-12),
  spent 1,000-10,000 per month on quality/promotions; advertising 0 store-months (before: 37), solicitation /
  bids / acquisitions 0. Town wages rose from 51k to 103k per month while revenue stayed at 138-148k, so the
  town lost money from month 7 on. 50 of 59 restaurant calls hit the reasoning budget. New judge failure seen
  in month 12: the environment model assigned MCD-3's numbers (spend 10,000, hire 1) to MCD-2 and vice versa
  and turned MCD-4's quality spend into a hire (3 of 59 judged store-months; 0 such swaps in the 9 earlier
  runs). Report: `outputs/evolution_qwen3_12m_think/REPORT_zh.md`.

## 0.6.9 (2026-11-12) — restaurant sampling options (reasoning on, higher temperature)

- New `--role-temperature` (default 0.2), `--role-max-tokens` (default 800) and `--role-think` for the restaurant
  client only (plans and reflections); the environment model keeps temperature 0.2 / 2500 tokens. `--role-think`
  sends `chat_template_kwargs.enable_thinking=true` with every restaurant request (the vLLM-style field);
  `local_qwen_server.py` now honours that field per request (its global `--think` stays the default) and, as
  before, returns only the text after the reasoning block. `run_evolution.py` forwards `role_temperature`,
  `role_max_tokens`, `role_think` from a condition's args. `prompts.jsonl` records keep `temperature` and
  `max_tokens` and gain `extra` when such fields were sent. No prompt text, rule or unit changed, so earlier
  runs stay replayable and comparable. Motivation: in the 0.6.8 matrix every call ran at temperature 0.2 with
  reasoning off, which explains identical plans across stores and months as much as the model does.
- `--role-think-budget` (default 2500): with `--role-think` the request also carries `thinking_budget`; the local
  server closes a reasoning block that has not finished within that many generated tokens ("Time is up; I
  will answer now." + `</think>`) and lets the model answer with the rest of `max_tokens` (the Qwen3 budget
  technique). Server usage now reports all generated tokens as `completion_tokens` plus
  `completion_tokens_details.reasoning_tokens`; the client records `reasoning_tokens` in `prompts.jsonl`.
  Smoke test (1 month, A hidden, seed 1, reasoning on, temperature 0.7, 4000 tokens): Qwen3-8B reasons ~3,000
  tokens per plan at ~11 tok/s on this machine, i.e. ~300 s per restaurant call; the five stores produced five
  different plans (0.2 without reasoning: one or two); no reasoning leaked into an answer; one call hit the
  4,000 cap inside its reasoning and needed a retry, hence the budget. Tests: 102.

## 0.6.8 (2026-11-11) — all-hold replay as the fair baseline; reduced Qwen3-8B matrix finished

- New `hold_replay.py`: replays a run with every store holding under its own recorded adjudication (macro and
  district shocks set by the environment model), after the replay fidelity check of `decision_value.py`.
  `value_of_actions` = actual total profit - all-hold total. Needed because the Qwen3-8B environment raised
  the town economic index on its own in 6 of 9 runs (x1.1 per month in months 1-3, up to 1.5) while the
  scripted baselines run under `rule_env` with index 1.0, so raw totals are not comparable. Tests: 99.
- Results of `outputs/evolution_qwen3_12m` (12 months x 3 seeds, Qwen3-8B as restaurants and environment,
  0 failed calls in 1,008): in all 9 LLM runs the stores' actions earned less than holding under the same
  conditions (A hidden -37..-69%, B hidden+reflection -40..-129%, C told+reflection -57..-124%); 3 runs ended
  with a town-wide loss. Advertising was used (A 37%, B 13%, C 79% of store-months), solicitation, contract
  bids and acquisitions never; no store closed. See `outputs/evolution_qwen3_12m/REPORT_zh.md`.

## 0.6.7 (2026-11-11) — limit rejections the engine disagrees with are overturned

- Observed with Qwen3-8B as environment (third matrix start, months 2-3): plans with spend 10000 (the limit
  itself) were rejected as "Spend exceeds the allowed limit of 10000" and three of five restaurants repeated
  the same rejected plan every month. New `limit_override` (`LIMIT_PATTERN`): a rejection whose reason cites
  a limit / cap / maximum is overturned when the keyword mapping of the plan's own numbers passes the basis
  guard and `check_effects`; those numbers then bind (source `environment+parameters`), the issue is logged
  and the reason is prefixed `[engine: limit rejection overturned ...]`. Real limit breaches (the engine's
  check fails) and rejections for other reasons stand. Same principle as the v0.6.3 no-channel override: the
  engine, not the model, knows the town's rules. Tests: 98.

## 0.6.6 (2026-11-11) — compact prompts (the history window alone was not enough)

- Measured on the second Qwen3-8B attempt: a restaurant's month-3 prompt was 33k characters (14.7k tokens)
  and grew ~12k characters a month because the month report (`public_explanation`, ~2.9k characters) was
  repeated three times per month (public_history row, announcements block, memory item) and every memory
  item carried its full `my_settlement` (~2.3k characters). With a 6-month window the steady state would
  have been ~85k characters (35k tokens), the size that ran out of VRAM in the first attempt.
- `public_history` rows carry the report text only for the last `public_history_report_months` months
  (new rule, default 2; worlds saved earlier get 12 = unchanged); older rows keep every store's price,
  staff, hours, revenue, units, profit, cash, quality, reputation, action and status.
- The snapshot's `announcements` block holds the latest report only (was the last 3).
- The private memory view drops the report (it is public) and keeps `my_settlement` for the latest month only;
  the stored memory, events, bulletins and prompts.jsonl of earlier runs are unchanged. Role prompt sentence
  about `my_settlement` adjusted. Tests: 97.
- Environment prompt: leave out `macro_shock` when there is no shock and list only changed districts under
  `district_shocks` (Qwen3-8B wrote all five districts with zero flows, ~600 tokens a month); in descriptive
  style the model writes a two-sentence public note instead of its own status report (the engine's report is
  published anyway and the model's text is appended as 'Environment note').

## 0.6.5 (2026-11-11) — bounded history window, compact environment answers (Qwen3-8B first attempt)

- First Qwen3-8B matrix attempt (`outputs/evolution_qwen3_12m_attempt1_oom`, kept as a record) failed: with
  12 months of public history the prompts reached 20-22k tokens by month 10 and the 8B model ran out of VRAM
  on the 24 GB card (every restaurant call failed from month 6 of A_hidden_s1, so all five stores 'held' for
  the rest of the year), and the environment's answers (effects objects full of nulls, long reasons) were cut
  at 2,000 tokens in months 2-5, so the rule-based fallback adjudicated those months.
- `--history-months N` (simulate `history_months`, run_evolution `history_months`): sets
  `public_history_months` of the new world; the matrix config uses 6 (prompts plateau near 12-15k tokens).
- Environment prompt: one added sentence asking for compact answers (only the effect keys that are set,
  reason / basis / public_summary under 25 words, public text under 150 words); environment `max_tokens`
  2,000 -> 2,500. Earlier runs keep their exact prompts in `prompts.jsonl`.
- Server: run with `--memory-fraction 0.95` for Qwen3-8B. Tests: 96.

## 0.6.4 (2026-11-11) — contract meals substitute for free-choice meals; Qwen3 server support

- **Contracts are no longer extra demand.** The user's rule: an institution's members eat their contracted meals
  instead of choosing freely (people do not eat only on contract, but a contracted meal is not an extra meal).
  New rule `contract_substitution_share` (default 1.0): that share of the contracted meals' value, at the
  holder's price, leaves the institution's district budget before the split among restaurants and the outside
  option; the holder is still paid price x (1 - discount) per meal (`contract_revenue`) and the members keep the
  discount. The holder therefore gains the contract minus its own former share of that custom, rivals in the
  district and the outside option lose their shares. Flow rows carry a `channel` (`free_choice` | `contract`; the
  contract row is the holder's contract revenue), `event.contract_substitution` and the conservation check
  record draw / new_demand / saving (identity: budgets + new_demand = flows + unallocated + saving), settlement
  districts get `eaten_on_contract`, `town.contracts` gets meals / drawn_from_free_custom / saving_to_members,
  and the status report says "N meals worth X of this budget were eaten on institutional contracts". Told prompt
  and snapshot rule text updated. Worlds saved before 0.6.4 get share 0.0 (the old extra-demand rule) so that
  their replays stay exact. Reason: with extra demand the random policy beat every baseline just by bidding
  (24 months x 5 seeds: random 777,240 vs hold 690,487); halving the meals was rejected as unrealistic.
- **Local server: Qwen3.** `local_qwen_server.py` passes `enable_thinking=False` to Qwen3 chat templates
  (`--think` to allow reasoning) and cuts any generated reasoning block before the answer.
- Reduced matrix config `evolution_config_qwen3_12m.json` (12 months x seeds 1-3, Qwen3-8B, baselines first).
  Tests: 95.

## 0.6.3 (2026-11-10) — cross-generation playbook inheritance, explicit channel parameters

- **Explicit channel parameters bind directly.** A free-form plan that states a purchase offer with a price
  (`offer` / `acquisition_price` / `max_price` ... and a named restaurant) or a contract bid with a discount
  (`discount` ... and a named institution) gets that effect from its own parameters
  (`explicit_channel_effects`, source `environment+parameters`), logged as a validation issue; the environment
  still decides approval and the basis guard, the cash checks and the owner's answer still apply. Reason: the
  7B environment rejected explicit purchase offers as "no channel" even after the prompt listed acquisitions.
  A rejection whose reason says "no channel" (`NO_CHANNEL_PATTERN`) is overturned when the plan carries such an
  explicit bid or offer (`no_channel_override`; the engine, not the model, knows the town's channels); any other
  rejection stands. An offer is explicit when a price is stated (parameter or "for 55,000" in the text), a bid
  when its discount is. Re-scored 7B mapper evaluation with these rules: 52/73 (71 %), both explicit purchase offers now carried. Tests: 95.
- **`run_generations.py`**: generation 0 runs a condition with `--reflection` for several seeds; the playbooks of
  the `--top` most profitable restaurants (cumulative profit, read from `checkpoint.json` notes) become the next
  generation's initial playbooks (`--inherit best`: one playbook for everyone; `ranked`: the top playbooks handed
  to MCD-1.. in rank order), and so on for `--generations`. Only the text is inherited: same world, prompts and
  seeds. Runs are `gen<g>_s<seed>` (resumable, skipped when finished); `lineage.json` records which restaurant's
  playbook was inherited and its text; `GENERATIONS_REPORT.md` compares the generations with
  `evolution_metrics.py`. `--mode mock --env-kind rule_env` checks the pipeline without a model. Tests: 94.
- **Mapper evaluation on the final prompt** (`eval/mapper_eval_Qwen_Qwen2.5-7B-Instruct.md`, 73 plans): 50/73
  executed as labelled after the guard (68 %), 9 invented effects (mostly an appeal bonus or a duplicate spend
  next to a channel), 22 missed (loyalty programmes / "marketing efforts" recorded as plain spend; renovation
  without quality; both explicit purchase offers rejected as "no channel" although the prompt now lists
  acquisitions); 6 of 10 no-channel plans explicitly rejected, 2 approved with no effect, 2 translated
  (r38 "acquire MCD-3 for 55,000" became "spend 1000 on quality" once more). Consequence: explicit contract /
  acquisition parameters now bind directly (`explicit_channel_effects`, below).
- **Told-mode smoke run** (`outputs/v063_smoke_told`, 6 months, reflection, current engine): advertising used
  by MCD-3 (South, every month from month 2) and MCD-4 (West), opening hours pushed to 16-18 and staff to 11,
  no contract bid and no purchase offer in 30 plans even though both were described; 1/27 valued decisions
  positive. The 7B does not pick up contracts or acquisitions from the prompt alone.
- **Pilot** (`outputs/pilot`, v0.6.1 code frozen in a copy, 6 months, seed 1, Qwen2.5-7B, descriptive
  environment; Chinese report `outputs/pilot/REPORT_zh.md`): A hidden / no reflection: quality investments and
  opening-hour changes repeated verbatim from month 3, 7 engine rejections (hours out of range) that the stores
  kept re-proposing, no advertising, 5/23 valued decisions positive. B hidden + reflection: 73 % holds; the
  playbooks talk about "targeted marketing campaigns" and "loyalty programmes" but the plans never do them;
  MCD-4 hired twice and extended hours into losses. C told + reflection: advertising used by two stores from
  month 2 (East, West; 1,500 a month), but every store hired almost every month (77 % of store-months), total
  profit 70,775 vs about 120,000 in A/B. Decision quality fell in the second half in all three; the basis guard
  dropped 13 invented or duplicated effects. Baselines (24 months, 5 seeds, current engine): hold 690,487, random
  777,240 ± 69,892 (it wins by bidding for supply contracts: the contract terms are generous and may need
  reducing), heuristic 670,922.

## 0.6.2 (2026-11-10) — closures and entrants, supply contracts, acquisitions

The set of restaurants is no longer fixed at five (user decision 2026-11-10: five is the starting point).

- **Exit and entry.** `bankruptcy_limit` defaults to 20,000 (rule `bankruptcy_limit_default`; `--bankruptcy-limit`
  or a scenario override still win; `entry_exit_enabled: false` disables both). A district without an open
  restaurant for `entry_delay_months` (2) months gets a new one at the start of the next month (`MCD-n`, new owner,
  50,000 cash, `opened_month`); `simulate` creates its agent, memory, notes and mailbox on the fly, `--actions`
  accepts any `MCD-n`. Snapshot `new_restaurants`, event `entries` / `closures`, settlement
  `town.restaurants`, status report sentences ("A new restaurant, MCD-6, opened in South this month."). Scenario
  `overrides.stores` can set a store's initial cash / price / employees / quality / reputation / hours.
- **Owners.** Every store has an `owner` (initially itself); the private view lists `your_other_restaurants`;
  `summary.json` has an `owners` block (stores, cash, cumulative profit) and `owner_exits`.
- **Supply contracts.** Five institutions (rule `institutions`: school in North 400 meals / 10 %, factory in East
  600 / 15 %, clinic in South 300 / 10 %, office park in West 500 / 10 %, university in Central 800 / 15 %; six-month
  terms). Effect `contract_bid {institution, discount}` (institution by id, kind, name or district; discount as a
  fraction, 0..0.5). The engine ends expired contracts, then awards each free institution to the highest discount
  at or above its minimum (tie: lower menu price, then id); the holder sells the meals every month at
  price x (1 - discount) as extra demand (ledger `contract_revenue`, `contract_meals`; they count toward the
  service load). Bid outcomes go to `executed_actions[].contract_result`, awards/ends to the event, settlement
  (`stores[].contract`, `town.contracts`) and status report; snapshot `contracts` lists active contracts (and, when
  told, the institutions and the rule). Conservation checks use `district_revenue`.
- **Acquisitions.** Effect `acquisition {target, price}` (target by id or district). New pipeline step 3b
  (`negotiate_acquisitions`, between adjudication and settlement): the offer must have a basis in the plan, a valid
  other restaurant and be affordable; the target's owner then answers (`respond_to_offer`: LLM owners get
  `OFFER_SYSTEM_PROMPT` and the target's books; mock and policy owners use `default_offer_response`: value = cash +
  6 x last profit, accept at value, counter at value from 70 % of it, refuse below). A counter up to
  `acquisition_counter_tolerance` (10 %) above the offer, or up to the plan's `max_price`, is accepted for the
  buyer. Agreed offers stay in the decision with `agreed_price`; others are removed with a `negotiation_note`.
  Settlement: the buyer pays (ledger `acquisition_paid`, outside the 10,000 spending cap and outside net profit:
  cash identity is opening + net profit - acquisition_paid + sale_proceeds), the target's `owner` changes, the
  seller banks the price in another restaurant it owns (`sale_proceeds`) or leaves the town (`owner_exits`); the
  buyer's playbook is copied to the bought store. Records: `adjudication.negotiations`, event `acquisitions`,
  settlement `stores[].owner` with source, status report ("MCD-1 bought MCD-3 (South) from MCD-3 for 82,596;
  MCD-3 now belongs to MCD-1."), `prompts.jsonl` role `restaurant_offer`. Counts: `entries`, `contracts_awarded`,
  `acquisition_offers`, `acquisitions`.
- **Prompts.** Environment: `contract_bid` / `acquisition` mapping rules; "no channel" examples no longer include
  buying a restaurant. Told restaurants hear about contracts and acquisitions (plus `world_limits.acquisition`,
  `contracts.institutions`); hidden restaurants hear nothing until contracts or purchases show up in public.
- Keyword mapper (`heuristic_effects`) maps contract and acquisition wording; the random policy bids for its
  district's institution. `evolution_metrics.py` counts `contract_bid` / `acquisition` measures, closures and
  acquisitions, reads store ids from the final world; `decision_value.py` values entrants from their first month.
  `eval/mapper_cases.json` gains 8 contract / acquisition cases (73). Tests: 93 (4 new).

## 0.6.1 (2026-11-10) — reflection, experiment runner, behavioural metrics

- **Reflection** (`--reflection`, rule `reflection_enabled`, kept across `--resume`): after settlement every open
  restaurant writes a private `lesson` (<= 600 chars) and revises its `playbook` (<= 800 chars) from its plan,
  outcome, ledger row, settlement and the public text (`REFLECTION_SYSTEM_PROMPT`, in-world wording, names no
  mechanism). The notes come back next month as `private.my_notes` (playbook + last four lessons); the restaurant
  system prompt is unchanged, so conditions differ only in the JSON they receive. Stored in `checkpoint.json`
  (`notes`), `events.jsonl` (`reflections`, with call records and failures), the memory entry (`reflection`) and
  `prompts.jsonl` (role `restaurant_reflection`). `--playbook-file` seeds initial playbooks ({"MCD-1": ..., "*": ...})
  for generation experiments. Scripted policies keep no notes. Counts: `reflections`, `reflection_failures`.
- **`run_evolution.py`**: runs `evolution_config.json` (conditions x seeds, default A hidden / B hidden+reflection /
  C told+reflection / three baselines, 24 months, seeds 1-5) as separate `town.py` processes; skips finished runs,
  resumes partial ones, computes decision values after each run, writes `outputs/evolution/EVOLUTION_REPORT.md` and
  `metrics.json`. `--only`, `--seeds`, `--months`, `--dry-run`, `--metrics-only`.
- **`evolution_metrics.py`**: measures per store-month read from executed effects (price_cut/raise, quality, hire,
  layoff, hours up/down, promotion, advertising, solicitation, spend_other; hold / no_effect / rejected), first use
  per measure and per store, diversity, spread (first use -> second store), repeat rate after a gain vs after a
  loss (from `decision_values.csv`, computed if missing), share of positive-value decisions first vs second half,
  profits and captured market share; grouped by condition with mean ± sd.
- Mapper evaluation of the local Qwen2.5-7B environment (`eval/mapper_eval_Qwen_Qwen2.5-7B-Instruct*.md`, 65 plans,
  one pass): after the basis guard and the engine checks 45/65 plans are executed exactly as labelled, 0 invented
  effects, all 9 no-channel plans explicitly rejected ("no channel for ..."); the misses are omissions (promotions
  without an appeal effect, renovation without quality) and four over-rejections (sponsorship, door-to-door,
  equipment + training, approaching customers in another district). The environment prompt now gives mapping
  examples for those cases; `eval_mapper.py --rescore` re-scores saved judgements, and 'guarded' now means what
  the engine would execute (basis guard + bounds + duplicate-spend rule; a price equal to the current price is
  no effect). Keyword mapper: 59/65.
- `decision_value.py` exposes `compute()` / `write_rows()`; replays of executed plans bypass the basis guard (the
  recorded effects already passed it) and verify the ledger month by month. Tests: 86 (7 new).

## 0.6.0 (2026-11-10) — market channels, basis guard, disclosure conditions, baselines, decision values

Research goal (docs/PLAN_v0.6_business_evolution.md): can LLM restaurants discover and keep using business
measures (publicity, soliciting customers, later contracts and acquisitions) that raise their returns? Decisions
taken with the user on 2026-11-10: five restaurants are the starting point, not a constant (closures, acquisitions
and new entrants will be allowed and recorded, v0.6.2); the market channels are hidden from the restaurants by
default, with a "told" condition as the control.

- **Basis guard.** For a free-form plan the engine keeps only the effects that have a basis in the plan's own text
  or parameter names (`EFFECT_BASIS`, `basis_check`); the rest are dropped with a note (`executed_actions[].notes`,
  `basis`). The environment can no longer invent measures or copy them from other plans (v0.5 steer run: three
  "acquire MCD-3" plans became three different things). Structured legacy actions are unaffected.
- **`no_effect` status.** An approved plan whose effects are all zero after the guard, and whose wording is not a
  hold (`HOLD_PATTERN`), is recorded as `no_effect` with the reason "nothing in the plan could be carried out"; it
  appears in the public history, the status report and the store's memory (`outcome.notes`). Hold-like wording
  stays `executed / no change`.
- **Environment prompt.** Effects schema gains `advertising {spend, district|all}` and `solicitation {spend,
  district}`; the environment must translate only what a plan states, never copy another plan, give a `basis`
  for each effect (`environment_basis`), reject "no channel" plans explicitly (buying a restaurant, a second
  branch, loans, acting for another restaurant), and record channel money only inside the channel objects.
- **Outside option.** Residents' fast-food budget is 180,000 (`budget_per_customer_equivalent` recalibrated); a
  fixed-weight outside option (home cooking / other food shops, `outside_option_share_initial` 0.25) takes 25 % at
  the start, so the restaurants still start with 135,000 but the market grows or shrinks with their appeal. New
  `district_flows` rows with `destination_store: outside`; `event.outside_spending`; settlement/status report show
  "spent at the restaurants / elsewhere". `outside_option_share_initial: 0` restores the zero-sum world.
- **Awareness and advertising.** Each store has `awareness[district]` (0.5..1, appeal x (1 + awareness - 0.5)),
  fading 30 % a month toward 0.5 (`decay_awareness` in `begin_month`). Advertising closes the gap by
  1 - exp(-spend_per_district / 1500) in the target district(s). Settlement field `awareness` per district with
  sources (fade / plan); `state_deltas.csv` rows `awareness_<district>`.
- **Solicitation.** Diverts 0.2 x (1 - exp(-spend/1000)) of what the target district's residents would have spent
  at the other restaurants to the soliciting store (zero-sum, outside option untouched, deterministic order) and
  costs 0.01 reputation per 1000 spent (max 0.03). Ledger columns `advertising_spend`, `solicitation_spend`,
  `solicitation_gain`, `solicitation_loss`; flow column `solicitation_transfer`.
- **Spending.** All channels count toward the 10,000 monthly cap and the cash check (`total_spend`); a
  `one_off_spend` that buys nothing (no quality, no promotion) next to a channel spend is treated as the same money
  recorded twice and dropped (found in the first 7B smoke run: 500 marketing counted as 500 + 500).
- **Disclosure.** `--disclosure hidden|told` (rule `mechanism_disclosure`, kept across `--resume`): the restaurants'
  system prompt (`role_system_prompt`) names only the basic channels and invites "any other measure" in `hidden`;
  `told` describes advertising and solicitation and adds their rules to `world_limits`; the private view shows
  `awareness` only when told. Both prompts tell the restaurants that residents also eat at home or elsewhere and
  that customers choose partly by how well they know a restaurant. Private `operations` gains
  `last_month_revenue_by_customer_district`.
- **Advice filter relaxed.** `strateg*`, `focus on`, `aim to` removed from `ADVICE_PATTERN` (every 7B status text
  was withheld because of "strategies"); imperative words stay.
- **Baseline policies.** `--role-policy hold|random|heuristic` (`PolicyRestaurant`) replaces the restaurant model;
  with `--env-kind rule_env` a baseline run is fully deterministic. `heuristic_effects` understands the new channels
  (district mentions, `advertising_spend` / `solicitation_spend` hints, no invented spend for hours-only plans).
- **`decision_value.py RUN_DIR`.** Replays the run with one store holding per store-month (others' executed effects
  and shocks as recorded) and writes `decision_values.csv` with 1-month and 3-month counterfactual values; verifies
  the replay against the recorded snapshot hashes and ledgers first.
- **`eval_mapper.py`.** Scores an environment model on `eval/mapper_cases.json` (65 labelled plans: 44 real ones
  from earlier 7B runs and the user's steering file, 21 synthetic) before and after the basis guard: exact
  interpretations, invented / missed effects, no-channel plans rejected vs. translated. The keyword mapper scores
  60/65 after the guard (its misses: no-channel plans with a `spend` hint, multi-district plans).
- `llm_run_report.py` shows hours / ads / solicitation effects, dropped effects, the no_effect count and the
  market split; `show_prompts.py` picks the role/environment prompt from the run's settings. Tests: 79 (10 new).
- First 7B smoke run (`outputs/v060_smoke_hidden`, 3 months, hidden, descriptive): pipeline works end to end; the
  environment used the advertising channel for MCD-3's "increase marketing efforts to boost customer awareness"
  and returned a `basis` for every decision; no hallucinated effects in 15 decisions; the duplicate-spend bug
  above was found here and fixed afterwards (that run still carries it).

## 0.5.2 (2026-11-09) — checkpoints and month-by-month steering

- `checkpoint.json` is written after every month (world, memories, counters, CSV rows, settings, commands,
  segments, LLM stats). `--resume` (or `simulate(resume=True)`) continues the run in `--output-dir` for `--months`
  more months; scenario, mode, env_kind, env_style, seed and reveal flag come from the checkpoint, `--actions` is
  re-read so the next months can be scripted after inspecting the results; outputs are appended, `initial_world.json`
  is kept. A resumed mock run reproduces a straight run exactly. `summary.json` / `run_metadata.json` carry the
  total months, `segments` and all commands. Tests: 69 (3 new).

## 0.5.1 (2026-11-09) — descriptive environment mode

- `--env-style descriptive` (rule `environment_announcement_style`): the environment model gets a facts-only
  variant of its prompt (`ENV_SYSTEM_PROMPT_DESCRIPTIVE`), and the public text the restaurants read is an
  engine-built `status_report` (per-store changes and current state, no new restaurants / closures, per-district
  population changes with causes, town index and market budget). The model's text is appended as an
  "Environment note" only if `ADVICE_PATTERN` finds no advice words; otherwise it is withheld
  (`event.environment_text_filtered`). Advice-like `public_summary` texts fall back to the store's own wording.
  `free` (default) is unchanged. `run_metadata.json` records the style. Tests: 66 (3 new).
- The v0.5.0 code and results are archived as `小镇/archives/town_agentopia_prototype_v0.5.0_baseline_20261109.zip`.
- Both scenarios run in descriptive mode (`outputs/llm_qwen25_7b_*_descriptive_env`, 528 s / 554 s). Findings: the
  all-hold loop did not occur; agents cite the status report's facts; first hiring in any run (month 3 of the
  central scenario); the environment model interpreted hires into plans that never mentioned staff (MCD-5, four
  months) and approved two above-cap opening-hour requests (engine rejected); baseline filter withheld the
  environment text every month ("focus on" / "strategies"), central run only once.

## 0.5.0 (2026-11-09) — age-band demographics, environment flows, opening hours, structured settlement

- **Demographics.** Districts keep four integer age bands (0-4 / 5-14 / 15-64 / 65+, shares 5/10/70/15 %) with
  consumption weights 0 / 0.5 / 1 / 0.5. Demand is now `customer_equivalents x budget_per_customer_equivalent`
  (calibrated so the initial market is still 135,000). Baseline births, deaths and ageing are applied by the
  engine at the start of each month with fractional carry-over (integer people, deterministic). Scenario
  population events may name an `age_band` (default 15-64). Snapshot gains a public `demographics` block.
- **Environment flows.** `district_shocks[d].flows` = extra births / deaths (bounded by twice the baseline,
  minimum 2) and migration by age band (total within +/-2 %; same-direction migration on top of this month's
  external event is dropped with a logged issue). The legacy scalar `population_delta` still works (15-64).
- **Opening hours lever.** Store field `opening_hours` (default 12, range 8..18), effect `hours_delta` (+/-4 per
  month). Wages and service capacity scale with hours/12, appeal with (hours/12)^0.25. New ledger column.
- **Month-end structured settlement.** `event.settlement` / `bulletin.settlement` / memory `my_settlement`: every
  store and town field as before -> delta -> after with unit and source (plan approved by the environment,
  environment, external event, engine, derived); conservation checks for population and revenue; new CSVs
  `state_deltas.csv` and `population.csv`; compact console print; `llm_run_report.py` gains settlement tables.
- Prompts: both mention opening hours, the demographics block and the settlement. `summary.json` adds
  `population_by_age` and `customer_equivalents`. Worlds saved before v0.5 load with demographics off.
- Tests: 63 (5 new). Mock results change (baseline flows); `RUN_REPORT.md` regenerated.
- Both scenarios re-run with the local Qwen2.5-7B (`outputs/llm_qwen25_7b_*`, 420 s / 456 s, 0 retries); the
  v0.3.3 runs are kept with a `_v0.3.3_prompts` suffix. Findings: the environment uses the new flows every month
  within bounds; its third attempt to re-apply the month-3 event was zeroed by the same-direction rule; the
  opening-hours lever triggered an arms race to the 18 h cap in the central run (one 20 h request rejected by
  the engine); the baseline fell back into the all-hold loop after month 1.

## 0.4.0 (2026-11-09) — structured units and manual monthly plans

- **Units.** One month = 25 operating days. Wages (50 per employee per day), rent (88 per day) and service
  capacity (13.2 meals per employee per day) are defined per operating day; the monthly figures (1,250 / 2,200 /
  330, unchanged) are derived unless a scenario overrides them directly (`derive_monthly_rules`). Every snapshot
  carries a public `units` block (`cost_structure`), and each store's private view an `operations` block (fixed
  costs, capacity, last month's meals and service load, break-even meals). Both prompts state the daily units and
  the capacity rule. Mock results are unchanged; snapshot hashes change (new key).
- **Manual plans.** `--actions FILE` (or `simulate(actions=...)`) fixes a store's plan for given months
  (`load_actions`, validated: month >= 1, known agent, non-empty action, no duplicates). Listed store-months skip
  the model and carry `source: manual`; everything else runs normally; `counts.manual_proposals` and
  `run_metadata.actions_file` record it.
- `show_prompts.py` recognises the v0.3.3 snapshot layout (no `units` block). Tests: 58 (4 new).

## 0.3.3 (2026-11-07) — competitive goal for the restaurant agents

- `ROLE_SYSTEM_PROMPT`: the goal now reads "stay solvent, earn as much cumulative profit as possible, and become
  the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation)
  restaurant in town" (user request).
- The v0.3.2 phrase "... partnerships) or no change" is reverted to the v0.3.1 form "... partnerships, or simply
  holding)": `outputs/prompt_ablation_month1_v0.3.2.md` showed it alone caused the all-hold runs (25/25 holds
  with it, 3/25 without), and a re-check with the new goal gave 23/25 vs 2/25. Holding stays available.
- Both scenarios re-run (`outputs/llm_qwen25_7b_baseline`, `outputs/llm_qwen25_7b_central_population_boost`,
  ~4.5 min each, 0 retries); the v0.3.2 runs were archived with a `_v0.3.2_prompts` suffix and then deleted
  (see below). Findings: stores act
  again but mildly (quality investment, promotions, loyalty programs, price cuts of 0.1-0.5); the environment
  re-applied the month-3 population event once more (clamped to +32 by the engine) and gave loyalty programs no
  demand effect in the central run; still no hiring anywhere.
- Superseded run directories deleted at the user's request (v0.3.0 baseline, v0.3.1 central, both v0.3.2
  all-hold runs, the scenario-name-leak run, the two failed server attempts). Only the two v0.3.3 runs remain.

## 0.3.2 (2026-11-07) — prompts contain only in-world information

- **Both system prompts rewritten.** Project labels and research notes that had leaked from the task
  instructions and the working conversation are gone: "Agentopia-inspired toy town", "the 'McDonald's' label
  is a scenario tag only; no real brand data", "there is NO fixed menu of actions", "simulation assumptions",
  "deterministic engine", "you are not told which scenario is running". The models now read only their role,
  goal, limits, monthly costs, what arrives each month and the output format. Behavioural rules and bounds
  are unchanged.
- Snapshot note reworded ("changes listed in exogenous_events took effect at the start of this month");
  exogenous event records carry `origin: external` (was `scenario_exogenous`); the built-in scenario's event
  note no longer says "scenario assumption". Snapshot hashes change accordingly.
- `show_prompts.py --freeze` writes `prompts.jsonl` from a hash-verified reconstruction of a run made with
  the same code version; used to freeze the exact v0.3.1 prompts of
  `outputs/llm_qwen25_7b_central_population_boost` before this change. Reconstruction recognises the v0.3.0
  and v0.3.1 snapshot layouts.
- Both scenarios re-run with the local Qwen2.5-7B under the new prompts (`outputs/llm_qwen25_7b_baseline`,
  `outputs/llm_qwen25_7b_central_population_boost`, ~4 min each, 0 retries); earlier runs kept with
  `_v0.3.0_prompts` / `_v0.3.1_prompts` suffixes (deleted on 2026-11-07, see 0.3.3). Finding: with this wording the 7B model holds in all 60
  proposals; the environment approves with zero effects and repeats its announcement verbatim.

## 0.3.1 (2026-11-07) — scenario identity and future events hidden from the models

- **Bug fix (information leak).** The public snapshot and bulletin carried `scenario: <name>`; with
  `central_population_boost` the local Qwen2.5-7B run read the name as a forecast and all five stores acted
  on "the central population boost" from month 1, two months before the event. Both fields are removed.
  Agents and the environment model now see only events the engine has already applied (`exogenous_events`,
  each record now `status: already_applied`) plus the public history. A snapshot key
  `exogenous_events_note` states this policy.
- New rule `reveal_scenario_to_agents` (default `False`) and CLI flag `--reveal-scenario` restore the
  previous "announced events" behaviour on purpose (snapshot gets the full `scenario` block);
  `run_metadata.json` records `reveal_scenario_to_agents`. `summary.json` keeps the scenario name
  (persistence only).
- Prompts: agents are told they are not informed about the scenario or future events; the environment
  prompt refers to `already_applied` entries and forbids re-applying them as shocks.
- Prompt persistence: in llm mode every attempt's exact messages (system prompt + user JSON), raw answer,
  usage and latency go to `prompts.jsonl`; `show_prompts.py` prints or dumps them per month/agent and
  reconstructs (hash-verified) the prompts of runs made before this change.
- Snapshot hashes change (field removed); mock runs stay deterministic. Tests: 54 (4 new).
- `local_qwen_server.py`: cuDNN attention rebuilt an execution plan for every new KV length, so the first
  generation at a new prompt length crawled at ~3 tok/s (each environment call hit `--max-time` once and
  passed on retry). The server now patches `transformers.integrations.sdpa_attention.use_gqa_in_sdpa` to
  return False (K/V heads expanded, memory-efficient kernel, cuDNN fallback, MATH still excluded):
  28-30 tok/s at 5k tokens, 25 at 8.6k, 19 at 13.7k on the RTX 4090, cold and warm alike.
- The leaked LLM run was kept as `outputs/llm_qwen25_7b_central_population_boost_attempt1_scenario_name_visible`
  (deleted on 2026-11-07, see 0.3.3);
  `outputs/llm_qwen25_7b_central_population_boost` is the re-run under the corrected policy.

## 0.3.0 (2026-11-06) — open-ended actions and public history

- **No fixed action menu.** Proposals are free text (`action`) plus numeric hints (`parameters`);
  `action_type` becomes `open`. The environment model interprets each action into bounded `effects`
  (`price`, `one_off_spend` <= 10,000, `employees_delta` +/-3, `quality_delta` <= 0.03 with spend >= 1,000,
  `attractiveness_adjustment` +/-0.2) and the engine re-checks and applies them (`check_effects`). The
  legacy structured actions remain a subset (`effects_from_structured`), with their original bounds.
- **Adjudication schema**: `modified_action` and the flat `attractiveness_adjustment` are replaced by
  per-decision `effects` + `public_summary` (the flat field is still tolerated). `hybrid_env` executes
  structured actions as proposed (environment effects recorded only, except attractiveness for
  marketing/renovate); `llm_env` lets the environment's effects override; both interpret free-form text.
- **Public history** in every snapshot (`public_history`, last `rules.public_history_months` = 12
  months): per month the town index, population, market revenue, the environment's public explanation
  and every store's price, employees, revenue, units, profit, cash, quality, reputation, executed action
  and status. Both the restaurant agents and the environment model receive it.
- `rule_env` maps free text with a deterministic keyword/number heuristic (`heuristic_effects`), used
  also by the mock environment; vague text without numbers yields no change (logged).
- Prompts rewritten accordingly (no menu for agents; interpretation duty for the environment).
- Client: optional `--json-mode` (`response_format: json_object`), larger `max_tokens` for the
  environment (2000), HTTP error bodies captured. `run_metadata.json` records the base URL.
- Mock script now emits free-form actions; rejection demonstrations moved to month 6 (price 22 refused
  by the environment) and month 5 (refit 12,000 refused by the engine); month 4 ad spend 2,500 is
  scaled to 2,000 by the environment and executed.
- Store history rows gained `action_text`, `price`, `employees`, `quality`; ledger `action_executed`
  now holds the public description plus applied effects.
- Tests: 50 (8 new for free-form validation, interpretation, bounds, no-op logging, heuristics, history).
- Added `local_qwen_server.py` (stdlib OpenAI-compatible server over a locally cached HuggingFace model,
  used to run the prototype with a free local Qwen2.5-7B-Instruct) and `llm_run_report.py` (month-by-month
  markdown report for llm-mode runs).
- `local_qwen_server.py`: root-caused and fixed a stall that hit the first two local baseline attempts once
  prompts passed ~4.5-6k tokens (public history grows the prompt by ~1.3k tokens/month). transformers passes
  `enable_gqa=True` to SDPA for Qwen2; on Windows there is no flash kernel and the memory-efficient kernel
  rejects GQA, so torch silently used the MATH kernel (a [28, L, L] fp32 matrix, ~16 GiB at 8k tokens) and the
  driver paged VRAM to system memory for hours. Generation now runs under `sdpa_kernel` without MATH (cuDNN
  attention, O(L) memory; verified against the math reference), with `--memory-fraction` (default 0.9) so an
  overflow raises OOM -> HTTP 500 -> client retry/fallback instead of hanging, `--max-time` (240 s) per
  generation, `empty_cache()` after each call and start-of-call logging. `llm_run_report.py`:
  feedback-to-reaction and environment-trajectory sections.

## 0.2.0 (2026-11-06) — hardening pass per `CODEX_INSTRUCTION_Mini_Merchant_Town_20261106.md`

The original 0.1 sources are preserved verbatim in `../_original_backup/` and the original zip
`../mini_merchant_town_agentopia.zip`; the original sample outputs were moved to
`outputs/_original_v0.1_mock/` (old file format, kept for reference only).

### Protocol / state (instruction section A)
- **Proposal schema** changed from `{store_id, action, value, reason}` to
  `{agent_id, month, action_type, parameters, reasoning, expected_effect}` (`Proposal` dataclass).
  The legacy form is still accepted by `validate_proposal` / `apply_month`.
- **Adjudication schema** changed to `{public_explanation, macro_shock, district_shocks, decisions[...]}`
  with per-agent `{approved, reason, modified_action, attractiveness_adjustment}` (`Adjudication`,
  `Decision` dataclasses). Previous `impact` multiplier (0.8–1.2) became `attractiveness_adjustment`
  (−0.2..+0.2, applied as `1 + adj`, numerically equivalent).
- All model output is validated and clamped (`validate_proposal`, `validate_adjudication`); every
  clamp or defect is recorded in `validation.issues` / `validation.errors`, raw model output is kept.
  Invalid proposals become a logged safe `hold` (never silently dropped).
- Three statuses are now explicit per action: `proposed` → `approved` (environment) → `executed`
  (engine). Statuses: `executed`, `rejected_by_environment`, `rejected_by_engine`; schema fallbacks
  are flagged `fallback_applied`.
- Store state: `staff` renamed to `employees`; added `status` (open/closed), `reputation`,
  `last_units`, `in_overdraft`, `history`. World state: `public_news` renamed to `announcements`;
  added `rules` (all synthetic constants), `scenario`, `seed`, `bankruptcy_limit`, `ledger_totals`,
  `population_accounting`; districts gained `economic_index`, `initial_population`, `max_population`.
- Environment model cannot write revenue, profit, cash, sales or arbitrary population: macro multiplier
  clamped to ±20 % per month (index 0.6..1.5), district population delta clamped to ±2 % per month,
  district demand multiplier 0.9..1.1 (district index 0.7..1.3), population never negative and capped
  at 3× the initial district population.

### Rules fixed or added (recorded as required)
- **Month indexing bug fixed**: the mock environment keyed its shocks on `world.month` (months
  completed), so the "month 3 downturn" showed up in month 4 of the logs and the Central inflow
  scripted for month 2 appeared in month 3. The snapshot now carries the decision month (1-based) and
  the mock keys on that.
- **Re-run bug fixed**: re-running into the same `--output-dir` appended to `events.jsonl`,
  `snapshots.jsonl` and the mailboxes. Run files are now truncated at the start of a run.
- **Exact conservation**: district budgets are allocated in cents with the rounding residual assigned
  to the top-weighted store, so Σ flows == district budget exactly; `conservation_check` is logged.
- **Units sold** added (`revenue / price`) for the ledger; non-negative by construction.
- **Reputation dynamics** added so staffing matters (in 0.1 hiring had no benefit): service load =
  units / (employees × 330); load > 1 pulls reputation toward `1 − 0.3·(load−1)` (floor 0.7),
  otherwise it recovers toward 1.0 at 25 %/month. Reputation multiplies attractiveness. Synthetic.
- **Per-district economic index** added (multiplies the global index in the district budget).
- **Staff upper bound** (20) added; previous rules (price 7..25, marketing 0..4000, hire/layoff 1..3,
  ≥3 employees, hiring needs cash > 10,000, renovation 1,000..10,000 → quality +0.03 up to 1.4)
  unchanged.
- **Negative cash** is allowed as overdraft (spending actions are refused when cash is insufficient);
  optional `--bankruptcy-limit` closes a store whose month-end cash < −limit (no wages/rent/revenue,
  forced `hold`, demand re-allocated among open stores). Disabled by default.
- Mock restaurant agents are now **heterogeneous and seeded** (five scripted styles) and deliberately
  emit one malformed proposal, one over-cap renovation and one over-ordinance ad budget so that the
  fallback and rejection paths appear in every mock run. In 0.1 all five stores took identical actions.

### Run flow (section B)
- `WorldEngine.begin_month` applies exogenous scenario events, then freezes ONE public snapshot
  (with `snapshot_hash`); every agent receives the same snapshot plus only its own private view.
- Environment reads the snapshot and all five proposals once; settlement is order-invariant.
- One bulletin object is written identically to the five mailboxes with a simulated receipt time.

### Modes, CLI, scenarios (section C)
- `OpenAICompatible` gained timeout, bounded retries with backoff, JSON extraction, usage/latency
  accounting, structured per-attempt records; `LLMCallError` triggers a logged `hold` (agents) or a
  logged rule-based adjudication for that month (environment).
- CLI additions: `--seed`, `--scenario`, `--env-kind {rule_env,hybrid_env,llm_env}`, `--timeout`,
  `--max-retries`, `--bankruptcy-limit`, `--quiet`; existing flags unchanged.
- Scenario JSON files under `scenarios/` (`baseline`, `central_population_boost`), with explicit
  separation between exogenous events (`origin: scenario_exogenous`) and environment-generated shocks.

### Environment interface
- `EnvironmentModel` interface with `RuleEnvironment` (`rule_env`), `EnvironmentAgent`
  (`hybrid_env` default, `llm_env`). Differences: `hybrid_env` applies attractiveness adjustments only
  to marketing/renovation and treats a requested `modified_action` as a rejection; `llm_env` executes
  a feasible `modified_action` and allows adjustments for any executed action. Both settle economics
  only through the engine.

### Outputs (section E)
- Added `financial_ledger.csv`, `district_flows.csv`, `run_metadata.json`, richer `events.jsonl`,
  `summary.json` counts/LLM stats/final-world hash, `RUN_REPORT.md` generated by `run_experiments.py`.

### Tests
- `test_town.py` rewritten: 42 tests covering instruction items D1–D8 (see RUN_REPORT.md).
