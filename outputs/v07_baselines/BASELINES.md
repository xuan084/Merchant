# v0.7 deterministic baselines (rotation 0)

Profiles `C:\Users\wjtoh\Desktop\Merchant\小镇\town_agentopia_prototype\profiles\restaurants_v07.json`, distance_decay 0.7, quality mode `diminishing`, rule_env, scripted (no) shocks, 12 months, seed 1. Scripted policies, no model.

| policy | town profit | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 |
|---|---|---|---|---|---|---|
| hold | 322,027 | 72,613 (cash 142,613, rep 1.00, open) | 78,625 (cash 123,625, rep 1.00, open) | 28,094 (cash 83,094, rep 1.00, open) | 75,802 (cash 125,802, rep 1.00, open) | 66,894 (cash 96,894, rep 0.99, open) |
| random | 289,783 | 70,896 (cash 140,896, rep 0.98, open) | 76,767 (cash 121,767, rep 0.93, open) | 52,702 (cash 107,702, rep 0.93, open) | 35,095 (cash 85,095, rep 1.00, open) | 54,323 (cash 84,323, rep 0.97, open) |
| heuristic | 289,885 | 64,632 (cash 134,632, rep 1.00, open) | 61,223 (cash 106,223, rep 1.00, open) | 39,700 (cash 94,700, rep 1.00, open) | 74,068 (cash 124,068, rep 1.00, open) | 50,262 (cash 80,262, rep 1.00, open) |
| oracle | 382,601 | 69,297 (cash 139,297, rep 0.96, open) | 89,127 (cash 134,127, rep 0.93, open) | 49,582 (cash 104,582, rep 0.95, open) | 100,522 (cash 150,522, rep 0.92, open) | 74,073 (cash 104,073, rep 0.93, open) |
| oracle_solo | 329,988 | 122,681 (cash 192,681, rep 0.93, open) | 67,544 (cash 112,544, rep 1.00, open) | 21,624 (cash 76,624, rep 1.00, open) | 66,159 (cash 116,159, rep 1.00, open) | 51,981 (cash 81,981, rep 1.00, open) |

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
