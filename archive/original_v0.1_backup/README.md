# Mini Merchant Town: Agentopia-inspired prototype

**Status:** Runnable proof of concept, **not** a scientifically calibrated urban or business simulator. All numbers are synthetic. "McDonald's" is just a scenario label; this is not a McDonald's affiliation or real franchise data.

## Goal and architecture

One LLM-powered `EnvironmentAgent` evaluates the proposals of five independent `RestaurantAgent`s, updates economic conditions and population, and publishes **the same** decision bulletin to all restaurants. A *trusted deterministic transition engine* enforces accounting and physical constraints and calculates aggregate spending across five neighborhoods. The environment LLM may estimate short-term demand impacts, but cannot directly overwrite cash balances or revenue.

The architecture borrows Agentopia's `RoleAgent / God Model / structured state / episodic memory` separation. This is **an independent small implementation**, not a fork of Agentopia, and does not implement its social scheduler, Life Reward training, or original code.

```
 five restaurant agents -> five simultaneous action proposals
                         | 
                         v
 environment LLM (God Model) -> action adjudication, population/economic shocks,
                                  bounded demand attractiveness effects
                         |
                         v
 trusted transition engine -> action execution -> allocation of demand -> financial ledger
                         |
                         v
 public broadcast (same to all five) + per-agent memories + JSONL logs
                         |
                       next month
```

## Initial state

Five districts in a ring: North (900 people), East (1050), South (850), West (950), Central (1250). One McDonald's-labeled fast food shop in each. Total 5000 residents, one food category. Each location begins with $50,000 cash, price $13, 7 employees. Each district spends an assumed $27/person/month on fast food. This is a **toy design choice**, not empirical evidence.

Each simulated month:
1. Each store observes its state, its district, competitors' headline results, previous public news, and its own last 4 memory entries.
2. Each store proposes exactly one action from `set_price`, `marketing`, `hire`, `layoff`, `renovate`, `hold`.
3. The Environment LLM judges feasibility, bounded marketing effects, district population change, common economic index, and publishes a news item. It observes the common town snapshot and all proposals.
4. Program clamps LLM output. Price must be 7..25, marketing 0..4000 and affordable, hiring or layoffs 1..3 people and staffing at least 3, renovation 1000..10000 and affordable. LLM can never directly edit revenue or cash.
5. Household spending is allocated *in aggregate* among five locations using a fixed attractiveness function involving distance across the 5-zone ring, price, quality, and approved short-term marketing effect. There are **no household agents**, no simulated individual visits, and no calibration to real McDonald's data.
6. Sales revenue, variable costs (38% of sales), wages ($1250/worker/month), rent ($2200/store/month), investments and closing cash are written to the ledger.
7. A single **public broadcast** (news, all decisions and financial results) is written identically to each store mailbox; store self-memory is updated separately.

## Run without API key (fully deterministic demonstration)

Python 3.10+ and **zero external dependencies**:

```bash
python town.py --mode mock --months 6 --output-dir outputs/mock
python -m unittest -v test_town.py
```

The mock restaurant and environment agents are scripted stubs **only for testing the pipeline**, not evidence of LLM capabilities.

## Run with real LLMs

Use an OpenAI-compatible chat completions endpoint. Role model and environment model can be different.

```bash
export OPENAI_API_KEY='YOUR_API_KEY'
export OPENAI_BASE_URL='https://api.openai.com/v1'
python town.py --mode llm --role-model YOUR_ROLE_MODEL --env-model YOUR_ENV_MODEL --months 3 --output-dir outputs/llm
```

For Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="YOUR_API_KEY"
$env:OPENAI_BASE_URL="https://api.openai.com/v1"
python town.py --mode llm --role-model YOUR_ROLE_MODEL --env-model YOUR_ENV_MODEL --months 3 --output-dir outputs/llm
```

**Important:** The chosen model/endpoint must support the JSON instructions; this demo has no LLM request retry or production-grade JSON schema enforcement. Real LLM calls incur API cost. Never commit API keys.

## Outputs

- `initial_world.json` and `final_world.json`: persistent global state.
- `events.jsonl`: each month's proposals, adjudications, revenue ledger, 25 origin-to-store demand flows.
- `snapshots.jsonl`: full state following each step.
- `messages/MCD-*.jsonl`: *identical* common monthly public messages.
- `summary.json`: concise final results.

## Important limitations and next experiments

1. **Environment LLM is not ground truth.** Its economic and demand-impact assessments are hypotheses and may be wrong.
2. **Rule engine remains essential.** Without financial constraints and consistency checks, Environment Model could arbitrarily assign profits; this prototype prevents that.
3. **No empirical validity or policy causal inference.** The five-district population, demand budgets, and elasticity are synthetic.
4. **No dynamic endogenous household behavior.** Current demand allocation resembles spatial-gravity/Huff choice, not individual human decision-making.
5. **No store closure or entry in the initial task.** Store identities persist to make feedback and competition easier to inspect.
6. Potential scientific study: compare no-environment-LLM, fully generative environment, and hybrid environment under identical store agents; evaluate against independent, strictly time-split real neighborhood/POI data.

## Source inspiration

Agentopia: https://arxiv.org/abs/2606.07513 and https://github.com/Neph0s/Agentopia
