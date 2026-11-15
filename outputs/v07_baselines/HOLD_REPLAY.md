# All-hold replay (fair baseline)

Each run replayed with every store holding under its own recorded shocks. `value of actions` = actual - all-hold; a negative value means the stores' actions earned less than doing nothing would have.

| run | months | actual profit | all-hold profit | value of actions | share | final index |
|---|---|---|---|---|---|---|
| base_random_r0_s1 | 12 | 289,783 | 322,027 | -32,245 | -10.0% | 1.0 |
| base_heuristic_r0_s1 | 12 | 289,885 | 322,027 | -32,142 | -10.0% | 1.0 |
| base_oracle_r0_s1 | 12 | 382,601 | 322,027 | +60,574 | +18.8% | 1.0 |
