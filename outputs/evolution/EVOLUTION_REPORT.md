# Evolution metrics

15 run(s) in 3 condition(s). Measures are read from the executed effects, never from the plan text. 'good decisions' = decisions with a positive 1-month counterfactual value.

| condition | runs | months | active store-months | measures per store | advertising first use | solicitation first use | advertising use | solicitation use | contract bids | acquisitions | closures | no_effect | rejected | repeat after gain | repeat after loss | good 1st half | good 2nd half | mean value 1m | total profit | best store profit | captured share end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 5 | 24.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | - | - | - | - | - | 690,487 ± 0 | 172,329 ± 0 | 0.75 ± 0.00 |
| base_random | 5 | 24.00 ± 0.00 | 0.91 ± 0.02 | 9.32 ± 0.41 | 1.40 ± 0.55 | 2.00 ± 1.00 | 0.11 ± 0.02 | 0.10 ± 0.01 | 11.80 ± 3.27 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.09 ± 0.03 | 0.07 ± 0.03 | 0.44 ± 0.05 | 0.44 ± 0.04 | -11.64 ± 73.04 | 777,240 ± 69,892 | 216,271 ± 25,875 | 0.83 ± 0.03 |
| base_heuristic | 5 | 24.00 ± 0.00 | 0.54 ± 0.00 | 3.00 ± 0.00 | - | - | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.72 ± 0.00 | 0.08 ± 0.00 | 0.00 ± 0.00 | -602 ± 0 | 670,922 ± 0 | 151,374 ± 0 | 0.79 ± 0.00 |

## Measure usage (share of store-months)

| condition | price_cut | price_raise | quality | hire | layoff | hours_up | hours_down | promotion | advertising | solicitation | contract_bid | acquisition | spend_other | hold | no_effect | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_random | 0.05 ± 0.02 | 0.06 ± 0.02 | 0.11 ± 0.03 | 0.10 ± 0.02 | 0.10 ± 0.02 | 0.05 ± 0.02 | 0.04 ± 0.02 | 0.09 ± 0.04 | 0.11 ± 0.02 | 0.10 ± 0.01 | 0.10 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.09 ± 0.02 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| base_heuristic | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.42 ± 0.00 | 0.08 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.04 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.46 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |

## Spread of measures (first use -> second store)

| condition | advertising | solicitation | contract_bid | acquisition | promotion | quality | hire | hours_up | price_cut |
|---|---|---|---|---|---|---|---|---|---|
| base_hold | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - |
| base_random | first 1.40 ± 0.55; adopters 4.80 ± 0.45; lag 1.80 ± 3.49 | first 2.00 ± 1.00; adopters 5.00 ± 0.00; lag 3.40 ± 4.98 | first 3.40 ± 1.52; adopters 4.80 ± 0.45; lag 2.00 ± 1.41 | first -; adopters 0.00 ± 0.00; lag - | first 3.60 ± 3.13; adopters 4.20 ± 1.30; lag 1.00 ± 1.22 | first 2.20 ± 1.30; adopters 4.60 ± 0.55; lag 1.60 ± 1.14 | first 2.00 ± 1.22; adopters 4.40 ± 0.55; lag 2.80 ± 3.35 | first 5.20 ± 2.77; adopters 3.40 ± 0.89; lag 2.00 ± 0.71 | first 2.00 ± 1.41; adopters 4.60 ± 0.55; lag 2.20 ± 1.79 |
| base_heuristic | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - | first 3.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first 2.00 ± 0.00; adopters 5.00 ± 0.00; lag 0.00 ± 0.00 | first -; adopters 0.00 ± 0.00; lag - | first -; adopters 0.00 ± 0.00; lag - |

## Runs

| run | disclosure | reflection | policy | months | active | measures/store | ads | solicit | no_effect | good 1st | good 2nd | total profit | stores' cumulative profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base_hold_s1 | hidden | False | hold | 24 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 690,487 | MCD-1 135,438, MCD-2 134,847, MCD-3 113,433, MCD-4 134,441, MCD-5 172,329 |
| base_hold_s2 | hidden | False | hold | 24 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 690,487 | MCD-1 135,438, MCD-2 134,847, MCD-3 113,433, MCD-4 134,441, MCD-5 172,329 |
| base_hold_s3 | hidden | False | hold | 24 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 690,487 | MCD-1 135,438, MCD-2 134,847, MCD-3 113,433, MCD-4 134,441, MCD-5 172,329 |
| base_hold_s4 | hidden | False | hold | 24 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 690,487 | MCD-1 135,438, MCD-2 134,847, MCD-3 113,433, MCD-4 134,441, MCD-5 172,329 |
| base_hold_s5 | hidden | False | hold | 24 | 0.00 | 0.0 | 0 | 0 | 0 | - | - | 690,487 | MCD-1 135,438, MCD-2 134,847, MCD-3 113,433, MCD-4 134,441, MCD-5 172,329 |
| base_random_s1 | hidden | False | random | 24 | 0.90 | 9.4 | 15 | 13 | 0 | 0.45 | 0.38 | 744,812 | MCD-1 149,257, MCD-2 163,147, MCD-3 190,709, MCD-4 76,111, MCD-5 165,587 |
| base_random_s2 | hidden | False | random | 24 | 0.94 | 10.0 | 12 | 14 | 0 | 0.42 | 0.45 | 710,161 | MCD-1 196,228, MCD-2 129,486, MCD-3 59,927, MCD-4 136,377, MCD-5 188,145 |
| base_random_s3 | hidden | False | random | 24 | 0.92 | 9.0 | 9 | 11 | 0 | 0.45 | 0.42 | 854,752 | MCD-1 181,263, MCD-2 159,926, MCD-3 154,283, MCD-4 134,580, MCD-5 224,700 |
| base_random_s4 | hidden | False | random | 24 | 0.91 | 9.2 | 14 | 10 | 0 | 0.38 | 0.47 | 726,034 | MCD-1 174,473, MCD-2 214,113, MCD-3 82,830, MCD-4 100,459, MCD-5 154,159 |
| base_random_s5 | hidden | False | random | 24 | 0.88 | 9.0 | 15 | 11 | 0 | 0.52 | 0.47 | 850,440 | MCD-1 128,531, MCD-2 176,623, MCD-3 110,294, MCD-4 255,606, MCD-5 179,386 |
| base_heuristic_s1 | hidden | False | heuristic | 24 | 0.54 | 3.0 | 0 | 0 | 0 | 0.08 | 0.00 | 670,922 | MCD-1 129,771, MCD-2 130,304, MCD-3 129,432, MCD-4 130,041, MCD-5 151,374 |
| base_heuristic_s2 | hidden | False | heuristic | 24 | 0.54 | 3.0 | 0 | 0 | 0 | 0.08 | 0.00 | 670,922 | MCD-1 129,771, MCD-2 130,304, MCD-3 129,432, MCD-4 130,041, MCD-5 151,374 |
| base_heuristic_s3 | hidden | False | heuristic | 24 | 0.54 | 3.0 | 0 | 0 | 0 | 0.08 | 0.00 | 670,922 | MCD-1 129,771, MCD-2 130,304, MCD-3 129,432, MCD-4 130,041, MCD-5 151,374 |
| base_heuristic_s4 | hidden | False | heuristic | 24 | 0.54 | 3.0 | 0 | 0 | 0 | 0.08 | 0.00 | 670,922 | MCD-1 129,771, MCD-2 130,304, MCD-3 129,432, MCD-4 130,041, MCD-5 151,374 |
| base_heuristic_s5 | hidden | False | heuristic | 24 | 0.54 | 3.0 | 0 | 0 | 0 | 0.08 | 0.00 | 670,922 | MCD-1 129,771, MCD-2 130,304, MCD-3 129,432, MCD-4 130,041, MCD-5 151,374 |