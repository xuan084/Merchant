# v0.7 deterministic baselines (rotation 0)

Profiles `C:\Users\wjtoh\Desktop\Merchant\小镇\town_agentopia_prototype\profiles\restaurants_v07.json`, distance_decay 0.7, quality mode `diminishing`, hours model `dayparts`, rule_env, scripted (no) shocks, 12 months, seed 1. Scripted policies, no model.

| policy | town profit | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 |
|---|---|---|---|---|---|---|
| hold | 254,688 | 60,851 (cash 130,851, rep 1.00, open) | 60,078 (cash 105,078, rep 1.00, open) | 20,173 (cash 75,173, rep 1.00, open) | 68,062 (cash 118,062, rep 1.00, open) | 45,524 (cash 75,524, rep 0.99, open) |
| random | 236,220 | 61,269 (cash 131,269, rep 0.96, open) | 57,659 (cash 102,659, rep 0.91, open) | 36,342 (cash 91,342, rep 0.92, open) | 43,830 (cash 93,830, rep 1.00, open) | 37,120 (cash 67,120, rep 0.97, open) |
| heuristic | 179,768 | 42,042 (cash 112,042, rep 1.00, open) | 39,114 (cash 84,114, rep 1.00, open) | 14,049 (cash 69,049, rep 1.00, open) | 55,060 (cash 105,060, rep 1.00, open) | 29,503 (cash 59,503, rep 1.00, open) |
| oracle | 393,152 | 79,688 (cash 149,688, rep 0.93, open) | 84,856 (cash 129,856, rep 0.92, open) | 61,102 (cash 116,102, rep 0.94, open) | 107,766 (cash 157,766, rep 0.93, open) | 59,740 (cash 89,740, rep 0.93, open) |
| oracle_solo | 327,257 | 150,384 (cash 220,384, rep 0.97, open) | 59,158 (cash 104,158, rep 1.00, open) | 17,665 (cash 72,665, rep 1.00, open) | 60,773 (cash 110,773, rep 1.00, open) | 39,277 (cash 69,277, rep 1.00, open) |

Oracle measures (rotation 0, all five stores optimising):

| measure | store-months |
|---|---|
| Set the menu price | 14 |
| Run an advertising campaign with flyers and post | 8 |
| Lay off 1 employee | 7 |
| Offer the university in Central a supply contrac | 6 |
| Offer the factory in East a supply contract at a | 6 |
| hold | 4 |
| Open from 0 to 24 | 3 |
| Open from 6 to 24 | 3 |
| Offer the school in North a supply contract at a | 3 |
| Offer the office park in West a supply contract  | 2 |
| Offer the clinic in South a supply contract at a | 2 |
| Open from 7 to 23 | 1 |
| Extend daily opening hours by 2 | 1 |
