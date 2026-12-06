# v0.7 deterministic baselines (rotation 0)

Profiles `C:\Users\wjtoh\Desktop\Merchant\小镇\town_agentopia_prototype\profiles\restaurants_v07.json`, distance_decay 0.7, quality mode `diminishing`, rule_env, scripted (no) shocks, 12 months, seed 1. Scripted policies, no model.

| policy | town profit | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 |
|---|---|---|---|---|---|---|
| hold | 324,727 | 75,973 (cash 145,973, rep 1.00, open) | 77,425 (cash 122,425, rep 1.00, open) | 32,774 (cash 87,774, rep 1.00, open) | 77,062 (cash 127,062, rep 1.00, open) | 61,494 (cash 91,494, rep 0.99, open) |
| random | 292,483 | 74,256 (cash 144,256, rep 0.98, open) | 75,567 (cash 120,567, rep 0.93, open) | 57,382 (cash 112,382, rep 0.93, open) | 36,355 (cash 86,355, rep 1.00, open) | 48,923 (cash 78,923, rep 0.97, open) |
| heuristic | 292,585 | 67,992 (cash 137,992, rep 1.00, open) | 60,023 (cash 105,023, rep 1.00, open) | 44,380 (cash 99,380, rep 1.00, open) | 75,328 (cash 125,328, rep 1.00, open) | 44,862 (cash 74,862, rep 1.00, open) |
| oracle | 385,301 | 72,657 (cash 142,657, rep 0.96, open) | 87,927 (cash 132,927, rep 0.93, open) | 54,262 (cash 109,262, rep 0.95, open) | 101,782 (cash 151,782, rep 0.92, open) | 68,673 (cash 98,673, rep 0.93, open) |
| oracle_solo | 332,688 | 126,041 (cash 196,041, rep 0.93, open) | 66,344 (cash 111,344, rep 1.00, open) | 26,304 (cash 81,304, rep 1.00, open) | 67,419 (cash 117,419, rep 1.00, open) | 46,581 (cash 76,581, rep 1.00, open) |

Oracle measures (rotation 0, all five stores optimising):

| measure | store-months |
|---|---|
| Set the menu price | 16 |
| Run an advertising campaign with flyers and post | 10 |
| Offer the factory in East a supply contract at a | 7 |
| Offer the university in Central a supply contrac | 5 |
| Lay off 1 employee | 5 |
| Offer the office park in West a supply contract  | 4 |
| hold | 4 |
| Extend daily opening hours by 2 | 4 |
| Offer the clinic in South a supply contract at a | 2 |
| Offer the school in North a supply contract at a | 2 |
| Send staff to South to approach residents in per | 1 |
