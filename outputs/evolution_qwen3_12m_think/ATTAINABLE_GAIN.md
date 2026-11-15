# Share of the attainable gain (per store)

Capped world (service capacity cap on), each run under its own recorded shocks, the other stores as recorded. Per store: `hold` = it holds all year; `actual` = its recorded decisions; `oracle` = the rule-aware lookahead policy (horizon 3 months). `share` = (actual - hold) / (oracle - hold): 0 = as good as doing nothing, 1 = as good as the oracle, negative = worse than doing nothing. `recorded` is the run's own figure (played without the cap). The town row sums the stores (share = sum of gains captured / sum of attainable gains).

| run | store | recorded | actual (capped) | hold | oracle | attainable gain | share | oracle's measures |
|---|---|---|---|---|---|---|---|---|
| A_hidden_s1 | MCD-1 | -37,924 | -37,924 | 47,859 | 105,451 | +57,592 | -149% | {"hold": 3, "Run an advertising campaign with flyers ": 3, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Offer the factory in East a supply contr": 2} |
| A_hidden_s1 | MCD-2 | -30,265 | -30,265 | 52,442 | 116,046 | +63,603 | -130% | {"Run an advertising campaign with flyers ": 5, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Offer the office park in West a supply c": 2, "hold": 1} |
| A_hidden_s1 | MCD-3 | -18,793 | -18,793 | 38,261 | 101,958 | +63,698 | -90% | {"hold": 3, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Run an advertising campaign with flyers ": 2, "Offer the factory in East a supply contr": 2, "Lay off 1 employee": 1} |
| A_hidden_s1 | MCD-4 | 9,565 | 9,565 | 45,751 | 105,627 | +59,877 | -60% | {"Run an advertising campaign with flyers ": 5, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Offer the factory in East a supply contr": 2, "hold": 1} |
| A_hidden_s1 | MCD-5 | -6,218 | -6,218 | 64,422 | 116,139 | +51,717 | -137% | {"Run an advertising campaign with flyers ": 6, "Offer the factory in East a supply contr": 2, "Set the menu price": 2, "Offer the university in Central a supply": 2} |
| A_hidden_s1 | town | -83,636 | -83,636 | 248,734 | 545,221 | +296,487 | -112% |  |
