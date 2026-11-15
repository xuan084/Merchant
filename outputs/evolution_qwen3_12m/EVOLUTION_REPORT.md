# Evolution metrics

18 run(s) in 6 condition(s). Measures are read from the executed effects, never from the plan text. 'good decisions' = decisions with a positive 1-month counterfactual value.

| condition | runs | months | active store-months | measures per store | advertising first use | solicitation first use | advertising use | solicitation use | contract bids | acquisitions | closures | no_effect | rejected | repeat after gain | repeat after loss | good 1st half | good 2nd half | mean value 1m | total profit | best store profit | captured share end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 3 | 12.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | - | - | - | 346,487 ± 0 | 86,442 ± 0 | 0.75 ± 0.00 |
| base_random | 3 | 12.00 ± 0.00 | 0.91 ± 0.02 | 7.20 ± 0.20 | 1.33 ± 0.58 | 2.33 ± 1.15 | 0.11 ± 0.05 | 0.09 ± 0.02 | 6.67 ± 2.52 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.05 | 0.06 ± 0.05 | 0.46 ± 0.12 | 0.38 ± 0.10 | -62.89 ± 75.38 | 329,547 ± 28,281 | 84,986 ± 2,624 | 0.77 ± 0.01 |
| base_heuristic | 3 | 12.00 ± 0.00 | 1.00 ± 0.00 | 3.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.78 ± 0.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | -589 ± 0 | 316,132 ± 0 | 74,336 ± 0 | 0.79 ± 0.00 |
| A_hidden | 3 | 12.00 ± 0.00 | 1.00 ± 0.00 | 2.87 ± 0.64 | 2.50 ± 0.71 | - | 0.37 ± 0.33 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 19.00 ± 7.94 | - | 0.86 ± 0.06 | 0.00 ± 0.00 | 0.00 ± 0.00 | -6,565 ± 1,205 | 356,654 ± 152,561 | 119,555 ± 36,820 | 0.78 ± 0.02 |
| B_hidden_reflection | 3 | 12.00 ± 0.00 | 1.00 ± 0.00 | 2.87 ± 0.50 | 2.00 ± 0.00 | - | 0.13 ± 0.18 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 2.33 ± 0.58 | - | 0.93 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 | -4,807 ± 124 | 245,313 ± 312,338 | 87,041 ± 86,188 | 0.73 ± 0.01 |
| C_told_reflection | 3 | 12.00 ± 0.00 | 1.00 ± 0.00 | 3.20 ± 0.69 | 1.00 ± 0.00 | - | 0.79 ± 0.04 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 12.67 ± 2.31 | - | 0.87 ± 0.02 | 0.00 ± 0.00 | 0.00 ± 0.00 | -2,163 ± 325 | 44,084 ± 232,284 | 50,767 ± 51,368 | 0.80 ± 0.01 |

## Measure usage (share of store-months)

| condition | price_cut | price_raise | quality | hire | layoff | hours_up | hours_down | promotion | advertising | solicitation | contract_bid | acquisition | spend_other | hold | no_effect | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_random | 0.07 ± 0.01 | 0.06 ± 0.01 | 0.12 ± 0.04 | 0.07 ± 0.03 | 0.10 ± 0.03 | 0.04 ± 0.01 | 0.02 ± 0.03 | 0.11 ± 0.01 | 0.11 ± 0.05 | 0.09 ± 0.02 | 0.11 ± 0.04 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.09 ± 0.02 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_heuristic | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.77 ± 0.00 | 0.15 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.08 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| A_hidden | 0.00 ± 0.00 | 0.07 ± 0.05 | 0.57 ± 0.03 | 0.05 ± 0.06 | 0.00 ± 0.00 | 0.08 ± 0.11 | 0.00 ± 0.00 | 0.13 ± 0.20 | 0.37 ± 0.33 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.01 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.32 ± 0.13 |
| B_hidden_reflection | 0.03 ± 0.05 | 0.26 ± 0.19 | 0.28 ± 0.12 | 0.20 ± 0.06 | 0.00 ± 0.00 | 0.02 ± 0.02 | 0.00 ± 0.00 | 0.15 ± 0.04 | 0.13 ± 0.18 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.48 ± 0.24 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.04 ± 0.01 |
| C_told_reflection | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.45 ± 0.07 | 0.00 ± 0.00 | 0.25 ± 0.00 | 0.00 ± 0.00 | 0.17 ± 0.29 | 0.79 ± 0.04 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.21 ± 0.04 |

## Spread of measures (first use -> second store)

| condition | advertising | solicitation | contract_bid | acquisition | promotion | quality | hire | hours_up | price_cut |
|---|---|---|---|---|---|---|---|---|---|
| base_hold | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - |
| base_random | first 1.33 ± 0.58; adopters 4.00 ± 1.73; lag 3.00 ± 4.36 | first 2.33 ± 1.15; adopters 3.67 ± 0.58; lag 1.00 ± 1.73 | first 2.67 ± 0.58; adopters 3.67 ± 0.58; lag 1.67 ± 1.15 | first -; adopters 0.00 ± 0.00; lag - | first 3.33 ± 3.21; adopters 4.00 ± 0.00; lag 0.33 ± 0.58 | first 2.33 ± 1.53; adopters 4.33 ± 0.58; lag 1.67 ± 1.53 | first 1.67 ± 0.58; adopters 3.33 ± 0.58; lag 0.67 ± 1.15 | first 4.67 ± 2.31; adopters 2.00 ± 0.00; lag 2.33 ± 0.58 | first 2.67 ± 1.53; adopters 3.67 ± 0.58; lag 1.00 ± 0.00 |
| base_heuristic | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 3.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first 2.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - |
| A_hidden | first 2.50 ± 0.71; adopters 2.33 ± 2.08; lag 0.50 ± 0.71 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 1.50 ± 0.71; adopters 1.33 ± 1.53; lag 1 | first 1.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first 1.00 ± 0.00; adopters 1.33 ± 0.58; lag 1 | first 2.00 ± 0.00; adopters 1.67 ± 2.08; lag 0 | first -; adopters 0.00 ± 0.00; lag - |
| B_hidden_reflection | first 2.00 ± 0.00; adopters 1.67 ± 0.58; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 4.33 ± 4.04; adopters 1.33 ± 0.58; lag 2 | first 1.00 ± 0.00; adopters 3.00 ± 1.73; lag 0.00 ± 0.00 | first 2.67 ± 0.58; adopters 1.33 ± 0.58; lag 0 | first 1.50 ± 0.71; adopters 1.00 ± 1.00; lag 1 | first 3; adopters 0.33 ± 0.58; lag - |
| C_told_reflection | first 1.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 7; adopters 1.67 ± 2.89; lag 0 | first -; adopters 0.00 ± 0.00; lag - | first 5.00 ± 0.00; adopters 4.33 ± 0.58; lag 1.33 ± 0.58 | first 1.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - |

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
| A_hidden_s1 | hidden | False | model | 12 | 1.00 | 3.6 | 37 | 0 | 0 | 0.00 | 0.00 | 206,194 | MCD-1 78,275, MCD-2 -39,847, MCD-3 24,047, MCD-4 53,582, MCD-5 90,136 |
| A_hidden_s2 | hidden | False | model | 12 | 1.00 | 2.4 | 0 | 0 | 0 | 0.00 | 0.00 | 352,536 | MCD-1 31,001, MCD-2 107,681, MCD-3 38,075, MCD-4 103,521, MCD-5 72,258 |
| A_hidden_s3 | hidden | False | model | 12 | 1.00 | 2.6 | 30 | 0 | 0 | 0.00 | 0.00 | 511,231 | MCD-1 97,728, MCD-2 105,509, MCD-3 55,719, MCD-4 91,428, MCD-5 160,847 |
| B_hidden_reflection_s1 | hidden | True | model | 12 | 1.00 | 2.4 | 20 | 0 | 0 | 0.00 | 0.00 | 324,814 | MCD-1 53,371, MCD-2 18,365, MCD-3 21,931, MCD-4 86,292, MCD-5 144,856 |
| B_hidden_reflection_s2 | hidden | True | model | 12 | 1.00 | 2.8 | 2 | 0 | 0 | 0.00 | 0.00 | 510,217 | MCD-1 107,992, MCD-2 63,625, MCD-3 92,191, MCD-4 118,121, MCD-5 128,287 |
| B_hidden_reflection_s3 | hidden | True | model | 12 | 1.00 | 3.4 | 1 | 0 | 0 | 0.00 | 0.00 | -99,093 | MCD-1 -20,233, MCD-2 -19,793, MCD-3 -21,635, MCD-4 -12,020, MCD-5 -25,412 |
| C_told_reflection_s1 | told | True | model | 12 | 1.00 | 2.8 | 46 | 0 | 0 | 0.00 | 0.00 | -81,712 | MCD-1 -29,232, MCD-2 21,217, MCD-3 -5,552, MCD-4 -53,003, MCD-5 -15,142 |
| C_told_reflection_s2 | told | True | model | 12 | 1.00 | 2.8 | 50 | 0 | 0 | 0.00 | 0.00 | 312,134 | MCD-1 21,422, MCD-2 110,081, MCD-3 32,648, MCD-4 50,065, MCD-5 97,918 |
| C_told_reflection_s3 | told | True | model | 12 | 1.00 | 4.0 | 46 | 0 | 0 | 0.00 | 0.00 | -98,169 | MCD-1 -23,990, MCD-2 -24,739, MCD-3 -33,878, MCD-4 -36,564, MCD-5 21,003 |