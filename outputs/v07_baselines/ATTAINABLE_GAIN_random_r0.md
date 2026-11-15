# Share of the attainable gain (per store)

Capped world (service capacity cap on), each run under its own recorded shocks, the other stores as recorded. Per store: `hold` = it holds all year; `actual` = its recorded decisions; `oracle` = the rule-aware lookahead policy (horizon 3 months). `share` = (actual - hold) / (oracle - hold): 0 = as good as doing nothing, 1 = as good as the oracle, negative = worse than doing nothing. `recorded` is the run's own figure (played without the cap). The town row sums the stores (share = sum of gains captured / sum of attainable gains).

| run | store | recorded | actual (capped) | hold | oracle | attainable gain | share | oracle's measures |
|---|---|---|---|---|---|---|---|---|
| base_random_r0_s1 | MCD-1 | 70,896 | 70,896 | 55,147 | 117,133 | +61,986 | +25% | {"hold": 4, "Set the menu price": 2, "Offer the factory in East a supply contr": 2, "Offer the university in Central a supply": 1, "Run an advertising campaign with flyers ": 1, "Offer the office park in West a supply c": 1, "Run a one-month promotion with meal deal": 1} |
| base_random_r0_s1 | MCD-2 | 76,767 | 76,767 | 62,891 | 103,840 | +40,949 | +34% | {"hold": 5, "Run an advertising campaign with flyers ": 2, "Offer the office park in West a supply c": 2, "Offer the university in Central a supply": 1, "Lay off 1 employee": 1, "Offer the school in North a supply contr": 1} |
| base_random_r0_s1 | MCD-3 | 52,702 | 52,702 | 15,439 | 85,104 | +69,665 | +53% | {"hold": 5, "Set the menu price": 4, "Offer the university in Central a supply": 2, "Offer the factory in East a supply contr": 1} |
| base_random_r0_s1 | MCD-4 | 35,095 | 35,095 | 59,723 | 122,707 | +62,983 | -39% | {"hold": 5, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Run an advertising campaign with flyers ": 2, "Offer the factory in East a supply contr": 1} |
| base_random_r0_s1 | MCD-5 | 54,323 | 54,323 | 52,277 | 90,718 | +38,442 | +5% | {"Run an advertising campaign with flyers ": 7, "Offer the factory in East a supply contr": 2, "Offer the university in Central a supply": 2, "hold": 1} |
| base_random_r0_s1 | town | 289,783 | 289,783 | 245,478 | 519,503 | +274,025 | +16% |  |
