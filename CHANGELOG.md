# CHANGELOG

## 0.9.2 (2026-11-27) — wider text caps before the 12-month card run

Found in run4 (`outputs/v09_dc/run4_card_high_6m`): with reasoning effort high the owners write longer plans and evidence,
and three caps cut them mid-word. No economic rule, prompt text or settlement changes (194 tests unchanged).

- `ACTION_TEXT_MAX` 1000 (was a literal 400): the plan text kept in the proposal, shown to the judge and written to
  events / plans. In run4 four month-1 plans reached the old cap and the judge read the cut text (amounts were inside).
- `EVIDENCE_TEXT_MAX` 600 (was 300): evidence sentence of a ledger verdict (`apply_ledger_review`, `_card_review_from`).
- `LEDGER_TEXT_MAX` 500 (was 240): reason / expected text of a ledger entry and the area's reason for a plan not carried out.
- Validation run `outputs/v09_dc/run5_card_high_12m` (2026-12-04, 12 months, gpt-6.1-sol owners and judge at reasoning
  effort high via modelhub.renlab.ai, 235 calls, 0 failures, 9.65 USD by list price; the hub reports no billed cost):
  town +14.7% vs the same-conditions hold (first half −9.7%, second half +55.5%; the three shutdown-and-recovery months
  contribute 93%). `read` 11 rounds / 29 addresses (28 books, 1 ledger entry), all in reviews; 116 verdicts 29 keep /
  72 need_more_data / 15 drop (55 of the need_more_data from six entries re-judged every month); 60/60 plans
  admissible; 32 were returned once by the specificity check, every one a false positive on a negated mention
  ("no advertising or promotions this month") - the v0.7.1 validator does not read negation (to fix). Details: docs/REAL_PLACE_DC_2025_zh.md 6g, the run's
  MY_SUMMARY_zh.md.
- `plot_profit_vs_hold.py`: a run longer than 8 months is drawn in two wide columns (three rows), action labels wrap
  one measure per line, and the month count in the panel captions follows the run instead of saying 6.

## 0.9.1 (2026-11-25) — per-restaurant record store and references by address

The storage follows AgenTRPG's per-persona directories now (0.9.0 had borrowed the concepts but kept every owner's
notes inside `checkpoint.json`). Card mode only; playbook mode and all engine results unchanged (194 tests). The
v0.9.0 card-mode prompts are frozen in `prompts/frozen_prompts_v090.json` (the four texts run3 used plus the post-run
review / update texts); `test_town_v09` checks run3's recorded prompts against them.

- **`RunStore`** (`town.py`): every run in `--memory-mode card` writes, under its output directory,
  `restaurants/<id>/` with `profile.json` (brand, facts, capability card, economics, calibration), `card.json` (the
  working card as the owner sees it: sections with versions and refs, the references catalogue, system_sync),
  `sections/<section>.jsonl` (persistent layer, one full version per line), `ledger/decisions.jsonl` (one full entry per
  line, the last line of an id is current), `lessons/Mxx.md`, `books/Mxx.json` (ledger row, itemised settlement, books by
  daypart; `M00` = the reference month) and `plans/Mxx.json` (plan, the judge's decision and check, outcome, review
  verdicts, card update, reads); `judge/prompt.txt` and `judge/Mxx.json` (what the judge received and answered);
  `public/status_reports.jsonl`, `public/history.jsonl`, `public/catalogue.json`. `RECORD_LAYOUT` documents the files
  and is written into the checkpoint's `memory` block. The files are canonical: the checkpoint carries no notes in card
  mode and a resumed run rebuilds every card and ledger from the files (`RunStore.load_notes`).
- **References by address**: the card ends with a program-generated `references` catalogue (profile, non-empty
  sections, the last 10 lessons, up to 13 months of books, the last 10 plans, the ledger entries active or closed last
  month, each with a one-line overview). Ledger entries carry `evidence_refs` (`plans/Mxx`, `books/Mxx`) and each
  verdict names the month's books. An owner may put up to `READ_MAX` (3) addresses in `"read"` in its plan or its review:
  the records come back (`records_read`) and the same request is put once more (`RestaurantAgent._records_for`,
  `RunStore.read_ref`; only the owner's own records, only the address forms `lessons|books|plans/Mxx`, `ledger/Dxx-n`,
  `sections/<name>`, `profile`; a bad address returns "no such record"). The reads are recorded in the proposal record
  (`reads`), the review record, `plans/Mxx.json` and prompts.jsonl (`read_round`). `PROPOSAL_SCHEMA_CARD` adds the
  optional field; `real_place_role_prompt(memory_mode="card")` and `card_review_prompt` describe it.
- Mock restaurant model exercises both read rounds (month-2 plan: two real addresses and one bad one; reviews: the
  earliest lesson). Tests: `RecordStoreTests` (layout, references, reads and their refusal, resume from the files alone,
  frozen v0.9.0 prompts).
- Validation run `outputs/v09_dc/run4_card_high_6m` (2026-11-25, 6 months, gpt-6.1-sol owners and judge both at
  reasoning effort high, 5.08 USD): owners used `read` 8 times (17 addresses, all `books/Mxx`; 1 in a plan, 7 in reviews
  at ledger-review time); 55 verdicts (11 keep / 40 need_more_data / 4 drop) all citing books; 30/30 plans admissible;
  town −0.4% vs the same-conditions hold over 6 months (month 1 −124,867, every later month ahead). New tools:
  `card_run_stats.py` (reads, verdicts, sections, checks, cost of a card-mode run), `report_texts.py` (translation
  skeleton of every text FULL_REPORT_zh.md renders). Details: docs/REAL_PLACE_DC_2025_zh.md 6f, the run's MY_SUMMARY_zh.md.
  `v07_full_report.py`: translation lookup ignores surrounding whitespace; the hold footnote describes the same-conditions
  replay instead of the 12-month baseline files. Found in run4 and left unchanged for now: `Proposal.action` is cut to
  400 characters and the judge receives the cut text; ledger verdict evidence is cut to 300 characters.
- `plot_profit_vs_hold.py RUN_DIR`: per-store monthly net profit vs the same-conditions hold replay, the executed action
  written under each month, plus a whole-area panel (monthly and cumulative difference); `profit_vs_hold.png/.csv`.

## 0.9.0 (2026-11-25) — working cards, decision ledger, capability catalogue (after AgenTRPG / Agentopia)

Everything is gated: with `capability_cards_enabled` off and `--memory-mode playbook` (the defaults) v0.8.0 worlds, prompts
and settlements are byte-identical (`prompts/frozen_prompts_v080.json`, checked in `test_town_v09.py`). The design
borrows from AgenTRPG's summary-card memory, commitment ledger, system-sync block and three-way split of role / god /
engine (docs/MEMORY_CARD_DESIGN_zh.md) and keeps our monthly JSON interface, the judge-and-engine translation and the
deterministic settlement.

- **Capability cards** (`capabilities` in a restaurant profile: `dayparts_served`, `max_daily_hours`, `delivery`, `seats`,
  `notes`; validated, public in every store view). With `rules.capability_cards_enabled` (DC profile: on) a store keeps
  only `dayparts_capability_offshare` (0.2) of its appeal in the hours of dayparts its menu does not serve, its window is
  capped at `max_daily_hours` (`check_effects`), and the snapshot carries a per-store **`catalogue`** (`store_catalogue`):
  format, current settings, what it may adjust within which limits (average check, staffing, window, quality investment,
  promotion, advertising, solicitation, spending) and what the area has no channel for. Found in run2: three stores
  without a breakfast menu tripled the area's breakfast meals by opening at 6-7; with the cards their breakfast share is
  small. The hold baseline of the DC world is unchanged (nobody opens outside its dayparts at the start).
- **Two-step judge** (`real_place_env_prompt` with cards): step one, admissibility of every measure against the
  restaurant's catalogue entry and the limits, written to a new `check` field of each decision (strict schema and
  prompt schema, `Decision.environment_check`); a plan with some inadmissible measures is approved for the admissible
  ones only; step two, translation into effects as before. The judge is told it never sees a restaurant's private notes.
- **Books by daypart** (`daypart_pnl`, `rules.report_dayparts_pnl`, DC profile: on): the owner's `operations` block
  carries last month's meals, revenue, wages of the staff on duty, utilities, food/packaging/other cost and contribution
  per band (night, breakfast, late morning, lunch, afternoon, dinner, late evening), closed bands marked; before the
  first month the bookkeeper's reference month (`preview_hold_month`: a hold month at the opening settings) is shown.
  Found in run2: McDonald's closed the night hours on a text prior ("night trade is thin") although the night band was
  worth about +4-5k a month; the figure now stands in its report.
- **Working card + decision ledger** (`--memory-mode card`, real-place worlds; implies the month-end review; kept across
  `--resume`): the owner's private `working_card` has five bounded sections (goals_and_constraints, market_and_rivals,
  tested_facts, standing_decisions_and_open_questions, recent_experiences; 800 characters each; the last one is written
  by the bookkeeper from the owner's lessons). The engine writes a **decision ledger** from the records: every executed
  change (average check, staffing, window, quality investment, promotion, advertising, solicitation) with the owner's
  stated reason and expected effect, due for review two months later; plan parts the area did not carry out appear once
  as `not_carried_out` with the area's reason. A read-only **`system_sync`** block (official state, the competitors as
  they stand, the ledger with the entries due) is rendered by the bookkeeper. The month-end review has two stages:
  `card_review_prompt` (lesson, a verdict keep / drop / need_more_data with evidence for every entry due, the sections to
  rewrite) and `card_update_prompt` (those sections rewritten, the rest untouched, versions and history kept). An entry
  due and unanswered three times expires. The owner prompt states what it writes itself (the card, through the review)
  and what it cannot change (system_sync, the ledger, the world: decisions act only through the monthly plan).
- Mock restaurant model answers both stages; `MockEnvironmentLLM` unchanged; `v07_full_report.py` prints the ledger
  verdicts and the rewritten sections in the month blocks; `run_metadata` records `memory_mode` and the cards flag.
- Tests: `test_town_v09.py` (frozen v0.8.0 prompts and hold month, capability cards and the breakfast share, window cap,
  books by daypart summing to the ledger, ledger / review parsing, a 3-month mock card run with resume, the judge's
  payload carrying the catalogue and never the cards).
- **Validation run** `outputs/v09_dc/run3_card_3m` (2026-11-25; 3 months; gpt-6.1-sol owners with `--memory-mode card`,
  gpt-6.1-sol judge with the catalogue; 1.29 USD; FULL_REPORT_zh.md with translations, MY_SUMMARY_zh.md, chart):
  nobody opened before 10:00 (Chipotle: "without introducing breakfast"); all 15 plans admissible with a filled `check`;
  McDonald's closed 00-05 but kept 23:00 citing the reference books ("overnight contribution slightly negative", the
  00-05 band is -99 at the opening settings; the earlier "+4-5k a month" figure had included the 23:00 hour); the first
  17 ledger entries due were all answered with figures (14 need_more_data, 2 keep, 1 drop); town -29% vs the
  same-conditions hold over 3 months (run2's first 3 months: -36%), almost all of it month-1 spending (97k quality, 21k
  ads, 6 hires). Found and fixed after the run: the review stages had not received the public status report or the
  rivals' state, so every `market_and_rivals` section said no rival information was supplied (`public_status_report`
  and `competitors_now` now go to both stages; test added). `plot_monthly_pnl.py` handles runs shorter than 12 months.
- `hold_same_conditions.py RUN_DIR [--months N]`: the same-conditions hold baseline as a repository tool (replays the
  run's months from its initial world with every store holding under the recorded adjudications; deterministic, no model
  calls); writes `hold_same_conditions_ledger.csv` and `hold_same_conditions.json` (hold and run totals per store, the
  differences, and the flat `{store: total, town: total}` form the report generator's `--hold` reads). Reproduces the
  saved run2 totals to the cent.

## 0.8.0 (2026-11-19) — real-place worlds: five real restaurants in Washington, DC, 2025

All gated: a world without `world.geography`, briefings and `env_cost_index_enabled` reproduces 0.7.2 byte for byte
(prompts frozen in `prompts/frozen_prompts_v072.json`; 110 + 52 legacy tests unchanged; 12 new tests in `test_town_v08.py`).

- **Geography** (`profiles/*.json` → `world.geography`): the five internal district slots keep their names; the geography
  gives each a real label, its population (the people who eat in the area), its age-band shares and a distance matrix in
  ring steps (`district_distance`, used by `appeal`). Profiles name their `home_district` by label (two stores may share
  a district; `profile_rotation` must be 0) and carry public `facts` (address, opening year, hours) shown in the public
  store view. The models only ever see the labels: `localize()` renames slots in the snapshot, private view, judge
  payload and reflection input; `normalize_district()`, `mentioned_district()`, `find_store()` and `validate_adjudication`
  read labels (and 'whole area' wordings) back; engine texts (status report, closure notes, `describe_effects`) use labels.
- **Per-store `reference_price` and `brand_appeal`** (economics fields): the price elasticity acts on a store's own
  reference (a pizza order and a burger meal are not compared), `brand_appeal` is the pull of the brand beyond price,
  quality, awareness and distance (calibrated; default 1.0).
- **Monthly briefings** (`scenarios/*.json` → `briefings`: month, title, text, data): the environment model receives the
  month's briefing in its payload (`briefing`), the event records it; `rules.briefing_audience` 'all' puts it in the owners'
  snapshot too. `briefing_for(scenario, month)`.
- **Environment-set input-cost indices** (`rules.env_cost_index_enabled`, ranges `food_cost_index_range` 0.85-1.25 and
  `wage_index_range` 0.9-1.2): the judge's `cost_index {food, wages, note}` is validated and clamped, carried forward when
  absent (`resolve_cost_index`), applied in the ledger to the food/packaging rates and the wage bill (`food_cost_index`,
  `wage_index` columns), shown in the status report and as `cost_index_last_month` in the snapshot; strict schema and the
  `Adjudication` record carry it.
- **Real-place prompts** (`real_place_role_prompt`, `real_place_env_prompt`, `real_place_adjudication_schema`,
  `reflection_system_prompt(rules=)`): built from the geography and the rules (real neighbourhood names, dollar limits,
  the briefing instruction, the cost indices, only the channels the world enables); selected automatically by
  `RestaurantAgent(rules=...)` and `EnvironmentAgent` when the world has a geography. The specificity checker
  (`plan_detail_errors(..., rules)`) accepts a neighbourhood label or 'area-wide' as the advertising target and names the
  labels in its correction (found in the first DC smoke run, where 'advertising in Dupont Circle' was returned as vague).
- `v07_full_report.py` handles real-place runs: labels (`label_zh`), public facts, a per-month "环境调控" block (briefing,
  macro and neighbourhood multipliers, cost indices, the judge's announcement) and the geography in the configuration
  section; section 1.4 documents what the environment model receives each month (read from `prompts.jsonl`: payload
  parts and fields, the four controls and their bounds, a table of the monthly briefings) and section 1.5 the sources of
  every starting figure (10-K / FDD value, store page, estimate or calibration; `_calibration.basis_zh` in the profile).
- `plot_monthly_pnl.py RUN_DIR [--title ...]` (2026-11-21): one panel per store with the run's monthly revenue and
  operating cost (one-off investment as a wash above the cost line), the FY2024 financial-report levels as reference
  lines (monthly revenue = chain AUV / 12 from `_calibration.monthly_revenue_target`; monthly cost = revenue x (1 -
  restaurant-level margin)) and the chain's FY2025 same-store change and margin in each panel's subtitle; writes
  `monthly_pnl_vs_real.png` and its table `monthly_pnl_vs_real.csv` into the run directory. Rendered for
  `outputs/v08_dc/run1` and `outputs/v08_dc/run2_bigmodel_reflection`.
- **Washington, DC profile set** `profiles/dc_foggy_dupont_2025.json`: McDonald's 1916 M St NW, Chipotle 2000 Pennsylvania
  Ave NW, Shake Shack 1216 18th St NW, CAVA 1222 Connecticut Ave NW, Domino's 2029 K St NW in five sub-areas (Dupont
  Circle, Golden Triangle, Foggy Bottom, West End, Farragut Square); FY2024 unit economics of each chain (10-K / FDD),
  US-dollar rules (FTE wage 3,795/month from the DC minimum wage, 30 operating days, spend cap 60,000, price = average
  check 5-60), contracts, acquisitions, entry and demographic drift disabled. `scenarios/dc_2025.json`: twelve monthly
  briefings of 2025 (BLS prices and employment, consumer sentiment, Metrorail ridership, the campus calendar, weather,
  events, street works, the shutdown, industry moves). `calibrate_real.py` sets budget, FTE, capacity and brand pull so
  that the month-1 hold reproduces each store's FY2024 monthly revenue (error < 0.1%; margins 12.8 / 26.2 / 21.2 / 25.3 /
  13.1% against reported 13.0 / 26.7 / 21.4 / 25.0 / 12-15%) and writes `outputs/v08_dc_calibration/CALIBRATION.md`.
  Background pack and sources: `docs/REAL_PLACE_DC_2025_zh.md`; site selection: `docs/REAL_PLACE_CANDIDATES_zh.md`.

- **Big-model restaurants** (`--role-api chat_reasoning`, `--role-reasoning-effort`, `--role-budget-usd`): the restaurant
  model may be a remote reasoning model reached through chat completions (no temperature, `max_completion_tokens`,
  reasoning effort, cached and reasoning tokens, cost estimate and a spending cap, as the environment client has had since
  v0.7). A remote restaurant model on the same host as the environment model may share `ENV_API_KEY` (any other remote
  host still needs `ROLE_API_KEY`); the key source is recorded by name only. `--reflection` works with it as before.

## 0.7.2 (2026-11-19) — opening hours by the hour

- **Hours model `dayparts`** (`--hours-model dayparts`, `rules.hours_model`, run_evolution `hours_model`; default `legacy`,
  every saved world replays unchanged). The day has 24 hours with a demand profile (`rules.hourly_demand_profile`:
  breakfast 6-9 about 19% of the day's custom, lunch 12-14 24%, dinner 18-21 29%, night 0-5 4%). A restaurant opens a
  window (`open_from` + `opening_hours`, 4 to 24 hours a day, 24 = all day; the legacy 12 hours are 10:00-22:00). At each
  hour the residents of each district choose among the restaurants open then and the outside option (a closed restaurant
  gets none of that hour's custom), solicitation diverts within the hour, and a restaurant serves at most its hourly
  capacity x (1 + overload) in that hour, so lunch and dinner bind first. Staff on duty follow the expected custom hour by
  hour (`staffing_share`: proportional to the hour's weight, never below `min_staff_on_duty` = 2 people, never above the
  headcount) and are paid per staffed hour (`store_wages`); utilities cost `utility_cost_per_open_hour` per open hour per
  operating day (`store_utilities`; the profile file sets 2.5-4.0 per restaurant, town reference 3.0). Calibrated so that
  the default window with the whole headcount costs exactly the legacy wages and serves exactly the legacy capacity
  (`_reference_staffed_hours`), and the residents' budget is scaled by 1 / (share of the day inside the default window)
  (`dayparts_budget_scale`, x1.36) so that five restaurants on the default window see the legacy demand; the custom of
  the other hours is extra and reachable only by opening then. The legacy hours appeal factor is replaced by coverage.
- Effects: the judge may record `open_from` / `open_to` (parse_effects; strict schema; the basis guard asks for the
  same basis as an hours change); `check_effects` turns a window or an `hours_delta` into the new window within 4..24
  hours; `is_noop` counts a pure shift of the window as a change; rule_env maps `open_from` / `open_to` parameters;
  oracle candidates and `calibrate_v07.py` measure values include whole windows (7-22, 7-23, 11-23, 6-24, 0-24, 11-21).
- Books: ledger rows (and the CSV, only under dayparts) carry `utilities`, `open_from`, `open_to`, `staffed_hours_per_day`;
  `event["hourly"]` has the profile, open hours, staff on duty, meals served and turned away by hour; the private
  `operations` block shows the window, staff and capacity by hour, utilities, last month's meals and turned-away custom
  by hour; the units block's `opening_hours` describes the hourly model (customers by time of day and by hour, staffing,
  utilities, budget note); settlement, status report and `v07_month_report.py` show the window.
- Prompts (gated; defaults byte-identical to 0.6.12; the v0.7.1 variants were frozen first in
  `prompts/frozen_prompts_v071.json` and are checked): the owner prompt describes the window and the day's rhythm and the
  specific-plan sentence asks for `open_from` / `open_to`; the judge prompt and its schema text name the window fields;
  the plan validator knows the window words and parameters.
- `--role-fallback abort` (`simulate(role_fallback=...)`, run_evolution `role_fallback`; default `hold` = the old behaviour):
  a month in which every restaurant-model call failed (an unreachable local server, for example) stops the run before the
  environment model is called, so no money is spent judging five substitute holds; the run is marked incomplete and can be
  resumed. Found when the first dayparts smoke run (`outputs/v07_smoke/dayparts_2m`) ran against a stopped local server: ten
  fallback holds, two paid judge calls (0.045 USD), nothing learned.
- `v07_full_report.py RUN_DIR [--translations zh.json] [--summary my_summary.md] [--hold hold.json] [--previous RUN_DIR]`:
  the approved full Chinese report (backgrounds, two tables per month with one column per figure, year matrices, my
  summary); under dayparts it adds the window, staffed hours, utilities and a meals-by-hour line.
- Tests 110 + 52 (`HoursModelTests`: legacy untouched, default-window calibration to the cent, window checks, hour-by-hour
  allocation with money conservation and replay, prompts / schema / units / validator, mock run writing the new books,
  role-fallback abort).

## 0.7.1 (2026-11-18) — district rents, specific plans

- **District rent factors** (`rules.district_rent_multiplier`, set in both v0.7 profile files: Central 1.25, East 1.05,
  West 0.95, North 0.90, South 0.85, mean 1.0): a restaurant's occupancy cost is its own site cost times the factor of
  the district it stands in (`store_occupancy_cost`), so the centre is the dearest place to trade and a brand that
  rotates into Central pays more. The public units block lists the factors (`occupancy_by_district`); ledger, private
  books and month report carry the effective figure. Default `{}` keeps every saved world flat (replays unchanged); the
  homogeneous control reproduces the legacy world with the factors overridden to `{}`.
- **Specific plans** (`--plan-detail specific`, `rules.plan_detail`, run_evolution `plan_detail`): the owners' prompt asks
  for the number, purpose and target of every measure (price as a number, hires / layoffs as a count, hours as a delta,
  one amount per purpose with the advertising district) and says that the review reads only the action text and the
  parameters; `plan_detail_errors` returns a vague plan to the owner with the corrections needed (money without a
  purpose, several purposes with one sum, a hire / hours / price change without its number, advertising without a
  district) for up to `--max-retries` further attempts; a plan still vague after that is submitted as it stands and
  flagged (`proposal.specificity`, `counts.plans_returned_for_detail`, `counts.vague_plans_submitted`). Default
  `legacy`: prompts byte-identical to 0.6.12, no check.
- Validator rules after the first 12-month run (`outputs/v07_smoke/joint_12m`, which ran with the first version and had
  12 of its 17 returns caused by false positives): a price change needs a change verb next to 'price' or a number
  ('maintain its current price', 'premium pricing' no longer trip it); advertising counts as a purpose only on a method
  word (advertising, campaign, flyers, marketing ...), 'brand awareness' is a goal; 'several purposes, one sum' fires
  only when two or more purposes have no amount of their own (one stated sub-amount implies the remainder); a channel
  named by its method word while other money is stated but no amount for it is returned ('advertising is named but
  has no amount'). Replayed over that run's 60 plans the refined rules return 5 (all genuine).
- Judge prompt under `quality_investment_mode diminishing` (`env_system_prompt(quality_mode=...)`, gated): the quality_delta
  sentence and schema note say the town sets the size of the gain instead of naming the legacy 0.03 cap, which the judge
  had been repeating in its public announcements while the engine applied 0.035-0.049. Defaults unchanged.
- `parse_effects` under `quality_investment_mode diminishing` accepts the judge's quality mark up to `quality_delta_max`
  (0.05) instead of the legacy 0.03 step: with the new judge wording the judge writes the rule's own figures
  (0.0349, 0.0432, 0.05) and every month was logged as 'clamped to 0.03' although check_effects sets the gain anyway.
  Step mode unchanged.
- Validator: 'promotional campaign' / 'promotion campaign' counts as a promotion, not as advertising without an amount
  (second 12-month run, `outputs/v07_smoke/joint_12m_v2`, 1 of its 12 returns).
- `v07_month_report.py RUN_DIR`: month-by-month Chinese report of an llm run (brands, owners and opening conditions; per
  month each proposal with its returned drafts, the judge's decision, basis and effects, what the engine executed, and the
  store's demand / sales / turned-away / revenue / profit / cash / awareness / reputation moves; twelve-month tally).
- Recalibration with the rent factors in `outputs/v07_baselines_v071/` (`V0.7_WORLD_DESIGN.md` 6.4): measure values and
  quality paybacks unchanged (rent is a fixed cost), per-profile means over the five locations unchanged, Central's
  location premium shrinks from +11-13k to +0-3k; hold 324,727, oracle 385,301 at rotation 0.
- `evolution_config_v07.json` sets `plan_detail: specific`; VERSION 0.7.1; tests 110 + 44.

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
  Later the same day: `chat_reasoning` client mode (OpenAICompatible with `reasoning_effort`, `max_completion_tokens`,
  strict `response_format`, no temperature, OpenRouter's reported cost) auto-selected for openrouter.ai, because the
  user's key is an OpenRouter key and OpenRouter relays `openai/gpt-6.1-sol` at the same list price; `env_var()` reads
  a variable from the process environment first and, on Windows, from the saved user / machine variable when the
  editor was started before the variable was set (an explicitly empty process variable means 'none');
  `check_llm_connections.py` redacts key fragments echoed in server errors.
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
- **Tests**: 110 (test_town.py, three tests clear the new env variables) + 39 (test_town_v07.py) = 149.
- **Online checks (evening, gpt-6.1-sol via OpenRouter)**: connection check passed (`outputs/v07_smoke/connection_check.json`);
  2-month joint smoke `outputs/v07_smoke/joint_2m` complete with 0 fallbacks (10 owner calls, 2 judge calls, judge
  billed 0.051 USD); 73-case mapper eval `eval/mapper_eval_openai_gpt-6.1-sol_chat_reasoning_scripted.md`: 61/73
  (84%) exactly as labelled, 0 invented effects, 0 wrong values/districts, 9/9 no-channel plans rejected, 7/7 holds;
  the 12 misses are vague 'marketing'/'promotion' wording given no effect (strict reading), the eval set's
  price-equals-current-price convention (4) and acquisition offers above the snapshot's cash (3, rule-correct).
  Qwen2.5-7B (0.6.3) scored 71% guarded with 9 invented effects; the keyword mapper 89% but 0/9 rejections.
  Earlier the same day a 1-month Qwen3-8B owner-side smoke with rule_env ran (`outputs/v07_smoke/qwen_owners_ruleenv_1m`).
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
