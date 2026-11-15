# Evolution metrics

12 run(s) in 4 condition(s). Measures are read from the executed effects, never from the plan text. 'good decisions' = decisions with a positive 1-month counterfactual value.

| condition | runs | months | active store-months | measures per store | advertising first use | solicitation first use | advertising use | solicitation use | contract bids | acquisitions | closures | no_effect | rejected | repeat after gain | repeat after loss | good 1st half | good 2nd half | mean value 1m | total profit | best store profit | captured share end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 3 | 12.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | - | - | - | 346,487 ± 0 | 86,442 ± 0 | 0.75 ± 0.00 |
| base_oracle_h3 | 3 | 12.00 ± 0.00 | 0.85 ± 0.00 | 4.20 ± 0.00 | 2.00 ± 0.00 | - | 0.25 ± 0.00 | 0.00 ± 0.00 | 20.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 0.44 ± 0.00 | 0.54 ± 0.00 | 0.40 ± 0.00 | 708 ± 0 | 437,549 ± 0 | 103,777 ± 0 | 0.78 ± 0.00 |
| base_oracle_solo_h3 | 3 | 12.00 ± 0.00 | 0.18 ± 0.00 | 0.80 ± 0.00 | 2.00 ± 0.00 | - | 0.05 ± 0.00 | 0.00 ± 0.00 | 4.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.20 ± 0.00 | 0.00 ± 0.00 | 0.60 ± 0.00 | 0.50 ± 0.00 | 315 ± 0 | 351,819 ± 0 | 119,295 ± 0 | 0.76 ± 0.00 |
| base_oracle_h6 | 3 | 12.00 ± 0.00 | 0.97 ± 0.00 | 5.40 ± 0.00 | 3.00 ± 0.00 | - | 0.17 ± 0.00 | 0.00 ± 0.00 | 19.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.15 ± 0.00 | 0.33 ± 0.00 | 0.53 ± 0.00 | 0.43 ± 0.00 | 512 ± 0 | 416,044 ± 0 | 101,673 ± 0 | 0.81 ± 0.00 |

## Measure usage (share of store-months)

| condition | price_cut | price_raise | quality | hire | layoff | hours_up | hours_down | promotion | advertising | solicitation | contract_bid | acquisition | spend_other | hold | no_effect | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_oracle_h3 | 0.10 ± 0.00 | 0.03 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 0.02 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.25 ± 0.00 | 0.00 ± 0.00 | 0.33 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.15 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_oracle_solo_h3 | 0.05 ± 0.00 | 0.02 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.05 ± 0.00 | 0.00 ± 0.00 | 0.07 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.82 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_oracle_h6 | 0.23 ± 0.00 | 0.00 ± 0.00 | 0.10 ± 0.00 | 0.00 ± 0.00 | 0.08 ± 0.00 | 0.07 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.32 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.03 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |

## Spread of measures (first use -> second store)

| condition | advertising | solicitation | contract_bid | acquisition | promotion | quality | hire | hours_up | price_cut |
|---|---|---|---|---|---|---|---|---|---|
| base_hold | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - |
| base_oracle_h3 | first 2.00 ± 0.00; adopters 5.00 ± 0.00; lag 1.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first 1.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 8.00 ± 0.00; adopters 1.00 ± 0.00; lag - | first 2.00 ± 0.00; adopters 4.00 ± 0.00; lag 2.00 ± 0.00 |
| base_oracle_solo_h3 | first 2.00 ± 0.00; adopters 1.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 1.00 ± 0.00; adopters 1.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 3.00 ± 0.00; adopters 1.00 ± 0.00; lag - |
| base_oracle_h6 | first 3.00 ± 0.00; adopters 5.00 ± 0.00; lag 2.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first 1.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 4.00 ± 0.00; adopters 4.00 ± 0.00; lag 2.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first 7.00 ± 0.00; adopters 4.00 ± 0.00; lag 1.00 ± 0.00 | first 2.00 ± 0.00; adopters 5.00 ± 0.00; lag 2.00 ± 0.00 |

## Runs

| run | disclosure | reflection | policy | months | active | measures/store | ads | solicit | no_effect | good 1st | good 2nd | total profit | stores' cumulative profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold_s1 | hidden | False | hold | 12 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 346,487 | MCD-1 67,964, MCD-2 67,667, MCD-3 56,947, MCD-4 67,466, MCD-5 86,442 |
| base_hold_s2 | hidden | False | hold | 12 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 346,487 | MCD-1 67,964, MCD-2 67,667, MCD-3 56,947, MCD-4 67,466, MCD-5 86,442 |
| base_hold_s3 | hidden | False | hold | 12 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 346,487 | MCD-1 67,964, MCD-2 67,667, MCD-3 56,947, MCD-4 67,466, MCD-5 86,442 |
| base_oracle_h3_s1 | hidden | False | oracle | 12 | 0.85 | 4.2 | 15 | 0 | 0 | 0.54 | 0.40 | 437,549 | MCD-1 103,777, MCD-2 90,542, MCD-3 64,346, MCD-4 78,327, MCD-5 100,556 |
| base_oracle_h3_s2 | hidden | False | oracle | 12 | 0.85 | 4.2 | 15 | 0 | 0 | 0.54 | 0.40 | 437,549 | MCD-1 103,777, MCD-2 90,542, MCD-3 64,346, MCD-4 78,327, MCD-5 100,556 |
| base_oracle_h3_s3 | hidden | False | oracle | 12 | 0.85 | 4.2 | 15 | 0 | 0 | 0.54 | 0.40 | 437,549 | MCD-1 103,777, MCD-2 90,542, MCD-3 64,346, MCD-4 78,327, MCD-5 100,556 |
| base_oracle_solo_h3_s1 | hidden | False | oracle_solo | 12 | 0.18 | 0.8 | 3 | 0 | 0 | 0.60 | 0.50 | 351,819 | MCD-1 119,295, MCD-2 56,816, MCD-3 51,041, MCD-4 58,836, MCD-5 65,832 |
| base_oracle_solo_h3_s2 | hidden | False | oracle_solo | 12 | 0.18 | 0.8 | 3 | 0 | 0 | 0.60 | 0.50 | 351,819 | MCD-1 119,295, MCD-2 56,816, MCD-3 51,041, MCD-4 58,836, MCD-5 65,832 |
| base_oracle_solo_h3_s3 | hidden | False | oracle_solo | 12 | 0.18 | 0.8 | 3 | 0 | 0 | 0.60 | 0.50 | 351,819 | MCD-1 119,295, MCD-2 56,816, MCD-3 51,041, MCD-4 58,836, MCD-5 65,832 |
| base_oracle_h6_s1 | hidden | False | oracle | 12 | 0.97 | 5.4 | 10 | 0 | 0 | 0.53 | 0.43 | 416,044 | MCD-1 101,673, MCD-2 85,812, MCD-3 61,273, MCD-4 78,647, MCD-5 88,638 |
| base_oracle_h6_s2 | hidden | False | oracle | 12 | 0.97 | 5.4 | 10 | 0 | 0 | 0.53 | 0.43 | 416,044 | MCD-1 101,673, MCD-2 85,812, MCD-3 61,273, MCD-4 78,647, MCD-5 88,638 |
| base_oracle_h6_s3 | hidden | False | oracle | 12 | 0.97 | 5.4 | 10 | 0 | 0 | 0.53 | 0.43 | 416,044 | MCD-1 101,673, MCD-2 85,812, MCD-3 61,273, MCD-4 78,647, MCD-5 88,638 |