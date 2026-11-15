# Evolution metrics

12 run(s) in 4 condition(s). Measures are read from the executed effects, never from the plan text. 'good decisions' = decisions with a positive 1-month counterfactual value.

| condition | runs | months | active store-months | measures per store | advertising first use | solicitation first use | advertising use | solicitation use | contract bids | acquisitions | closures | no_effect | rejected | repeat after gain | repeat after loss | good 1st half | good 2nd half | mean value 1m | total profit | best store profit | captured share end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 3 | 12.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | - | - | - | 346,487 ± 0 | 86,442 ± 0 | 0.75 ± 0.00 |
| base_oracle_h3 | 3 | 12.00 ± 0.00 | 1.00 ± 0.00 | 3.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 18.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.55 ± 0.00 | 1.00 ± 0.00 | 0.87 ± 0.00 | 0.87 ± 0.00 | 1,386 ± 0 | 584,717 ± 0 | 148,074 ± 0 | 0.81 ± 0.00 |
| base_oracle_solo_h3 | 3 | 12.00 ± 0.00 | 0.20 ± 0.00 | 0.60 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 3.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.70 ± 0.00 | 1.00 ± 0.00 | 0.83 ± 0.00 | 1.00 ± 0.00 | 1,333 ± 0 | 399,807 ± 0 | 160,947 ± 0 | 0.77 ± 0.00 |
| base_oracle_h6 | 3 | 12.00 ± 0.00 | 1.00 ± 0.00 | 3.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 18.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.53 ± 0.00 | 1.00 ± 0.00 | 0.87 ± 0.00 | 0.87 ± 0.00 | 1,402 ± 0 | 536,721 ± 0 | 136,418 ± 0 | 0.84 ± 0.00 |

## Measure usage (share of store-months)

| condition | price_cut | price_raise | quality | hire | layoff | hours_up | hours_down | promotion | advertising | solicitation | contract_bid | acquisition | spend_other | hold | no_effect | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_oracle_h3 | 0.37 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.33 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.30 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_oracle_solo_h3 | 0.08 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.07 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.05 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.80 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_oracle_h6 | 0.47 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.23 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.30 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |

## Spread of measures (first use -> second store)

| condition | advertising | solicitation | contract_bid | acquisition | promotion | quality | hire | hours_up | price_cut |
|---|---|---|---|---|---|---|---|---|---|
| base_hold | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - |
| base_oracle_h3 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 1.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 6.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 |
| base_oracle_solo_h3 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 1.00 ± 0.00; adopters 1.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 8.00 ± 0.00; adopters 1.00 ± 0.00; lag - |
| base_oracle_h6 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 1.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 4.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 |

## Runs

| run | disclosure | reflection | policy | months | active | measures/store | ads | solicit | no_effect | good 1st | good 2nd | total profit | stores' cumulative profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold_s1 | hidden | False | hold | 12 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 346,487 | MCD-1 67,964, MCD-2 67,667, MCD-3 56,947, MCD-4 67,466, MCD-5 86,442 |
| base_hold_s2 | hidden | False | hold | 12 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 346,487 | MCD-1 67,964, MCD-2 67,667, MCD-3 56,947, MCD-4 67,466, MCD-5 86,442 |
| base_hold_s3 | hidden | False | hold | 12 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 346,487 | MCD-1 67,964, MCD-2 67,667, MCD-3 56,947, MCD-4 67,466, MCD-5 86,442 |
| base_oracle_h3_s1 | hidden | False | oracle | 12 | 1.00 | 3.0 | 0 | 0 | 0 | 0.87 | 0.87 | 584,717 | MCD-1 148,074, MCD-2 97,327, MCD-3 90,273, MCD-4 103,056, MCD-5 145,986 |
| base_oracle_h3_s2 | hidden | False | oracle | 12 | 1.00 | 3.0 | 0 | 0 | 0 | 0.87 | 0.87 | 584,717 | MCD-1 148,074, MCD-2 97,327, MCD-3 90,273, MCD-4 103,056, MCD-5 145,986 |
| base_oracle_h3_s3 | hidden | False | oracle | 12 | 1.00 | 3.0 | 0 | 0 | 0 | 0.87 | 0.87 | 584,717 | MCD-1 148,074, MCD-2 97,327, MCD-3 90,273, MCD-4 103,056, MCD-5 145,986 |
| base_oracle_solo_h3_s1 | hidden | False | oracle_solo | 12 | 0.20 | 0.6 | 0 | 0 | 0 | 0.83 | 1.00 | 399,807 | MCD-1 160,947, MCD-2 63,114, MCD-3 53,199, MCD-4 58,693, MCD-5 63,854 |
| base_oracle_solo_h3_s2 | hidden | False | oracle_solo | 12 | 0.20 | 0.6 | 0 | 0 | 0 | 0.83 | 1.00 | 399,807 | MCD-1 160,947, MCD-2 63,114, MCD-3 53,199, MCD-4 58,693, MCD-5 63,854 |
| base_oracle_solo_h3_s3 | hidden | False | oracle_solo | 12 | 0.20 | 0.6 | 0 | 0 | 0 | 0.83 | 1.00 | 399,807 | MCD-1 160,947, MCD-2 63,114, MCD-3 53,199, MCD-4 58,693, MCD-5 63,854 |
| base_oracle_h6_s1 | hidden | False | oracle | 12 | 1.00 | 3.0 | 0 | 0 | 0 | 0.87 | 0.87 | 536,721 | MCD-1 134,862, MCD-2 101,503, MCD-3 68,008, MCD-4 95,930, MCD-5 136,418 |
| base_oracle_h6_s2 | hidden | False | oracle | 12 | 1.00 | 3.0 | 0 | 0 | 0 | 0.87 | 0.87 | 536,721 | MCD-1 134,862, MCD-2 101,503, MCD-3 68,008, MCD-4 95,930, MCD-5 136,418 |
| base_oracle_h6_s3 | hidden | False | oracle | 12 | 1.00 | 3.0 | 0 | 0 | 0 | 0.87 | 0.87 | 536,721 | MCD-1 134,862, MCD-2 101,503, MCD-3 68,008, MCD-4 95,930, MCD-5 136,418 |