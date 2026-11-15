# Evolution metrics

9 run(s) in 3 condition(s). Measures are read from the executed effects, never from the plan text. 'good decisions' = decisions with a positive 1-month counterfactual value.

| condition | runs | months | active store-months | measures per store | advertising first use | solicitation first use | advertising use | solicitation use | contract bids | acquisitions | closures | no_effect | rejected | repeat after gain | repeat after loss | good 1st half | good 2nd half | mean value 1m | total profit | best store profit | captured share end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 3 | 12.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | - | - | - | 346,487 ± 0 | 86,442 ± 0 | 0.75 ± 0.00 |
| base_random | 3 | 12.00 ± 0.00 | 0.91 ± 0.02 | 7.20 ± 0.20 | 1.33 ± 0.58 | 2.33 ± 1.15 | 0.11 ± 0.05 | 0.09 ± 0.02 | 6.67 ± 2.52 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.05 | 0.06 ± 0.05 | 0.46 ± 0.12 | 0.38 ± 0.10 | -62.89 ± 75.38 | 329,547 ± 28,281 | 84,986 ± 2,624 | 0.77 ± 0.01 |
| base_heuristic | 3 | 12.00 ± 0.00 | 1.00 ± 0.00 | 3.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.78 ± 0.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | -589 ± 0 | 316,132 ± 0 | 74,336 ± 0 | 0.79 ± 0.00 |

## Measure usage (share of store-months)

| condition | price_cut | price_raise | quality | hire | layoff | hours_up | hours_down | promotion | advertising | solicitation | contract_bid | acquisition | spend_other | hold | no_effect | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_random | 0.07 ± 0.01 | 0.06 ± 0.01 | 0.12 ± 0.04 | 0.07 ± 0.03 | 0.10 ± 0.03 | 0.04 ± 0.01 | 0.02 ± 0.03 | 0.11 ± 0.01 | 0.11 ± 0.05 | 0.09 ± 0.02 | 0.11 ± 0.04 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.09 ± 0.02 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_heuristic | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.77 ± 0.00 | 0.15 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.08 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |

## Spread of measures (first use -> second store)

| condition | advertising | solicitation | contract_bid | acquisition | promotion | quality | hire | hours_up | price_cut |
|---|---|---|---|---|---|---|---|---|---|
| base_hold | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - |
| base_random | first 1.33 ± 0.58; adopters 4.00 ± 1.73; lag 3.00 ± 4.36 | first 2.33 ± 1.15; adopters 3.67 ± 0.58; lag 1.00 ± 1.73 | first 2.67 ± 0.58; adopters 3.67 ± 0.58; lag 1.67 ± 1.15 | first -; adopters 0.00 ± 0.00; lag - | first 3.33 ± 3.21; adopters 4.00 ± 0.00; lag 0.33 ± 0.58 | first 2.33 ± 1.53; adopters 4.33 ± 0.58; lag 1.67 ± 1.53 | first 1.67 ± 0.58; adopters 3.33 ± 0.58; lag 0.67 ± 1.15 | first 4.67 ± 2.31; adopters 2.00 ± 0.00; lag 2.33 ± 0.58 | first 2.67 ± 1.53; adopters 3.67 ± 0.58; lag 1.00 ± 0.00 |
| base_heuristic | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 3.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first 2.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - |

## Runs

| run | disclosure | reflection | policy | months | active | measures/store | ads | solicit | no_effect | good 1st | good 2nd | total profit | stores' cumulative profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold_s1 | hidden | False | hold | 12 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 346,487 | MCD-1 67,964, MCD-2 67,667, MCD-3 56,947, MCD-4 67,466, MCD-5 86,442 |
| base_hold_s2 | hidden | False | hold | 12 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 346,487 | MCD-1 67,964, MCD-2 67,667, MCD-3 56,947, MCD-4 67,466, MCD-5 86,442 |
| base_hold_s3 | hidden | False | hold | 12 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 346,487 | MCD-1 67,964, MCD-2 67,667, MCD-3 56,947, MCD-4 67,466, MCD-5 86,442 |
| base_random_s1 | hidden | False | random | 12 | 0.88 | 7.0 | 9 | 7 | 0 | 0.56 | 0.31 | 321,742 | MCD-1 67,243, MCD-2 74,543, MCD-3 81,967, MCD-4 25,934, MCD-5 72,056 |
| base_random_s2 | hidden | False | random | 12 | 0.92 | 7.2 | 8 | 5 | 0 | 0.33 | 0.50 | 305,988 | MCD-1 77,615, MCD-2 70,167, MCD-3 3,888, MCD-4 67,607, MCD-5 86,711 |
| base_random_s3 | hidden | False | random | 12 | 0.92 | 7.4 | 3 | 5 | 0 | 0.50 | 0.34 | 360,911 | MCD-1 86,281, MCD-2 59,763, MCD-3 53,495, MCD-4 79,356, MCD-5 82,016 |
| base_heuristic_s1 | hidden | False | heuristic | 12 | 1.00 | 3.0 | 0 | 0 | 0 | 0.17 | 0.00 | 316,132 | MCD-1 60,615, MCD-2 61,461, MCD-3 58,310, MCD-4 61,411, MCD-5 74,336 |
| base_heuristic_s2 | hidden | False | heuristic | 12 | 1.00 | 3.0 | 0 | 0 | 0 | 0.17 | 0.00 | 316,132 | MCD-1 60,615, MCD-2 61,461, MCD-3 58,310, MCD-4 61,411, MCD-5 74,336 |
| base_heuristic_s3 | hidden | False | heuristic | 12 | 1.00 | 3.0 | 0 | 0 | 0 | 0.17 | 0.00 | 316,132 | MCD-1 60,615, MCD-2 61,461, MCD-3 58,310, MCD-4 61,411, MCD-5 74,336 |