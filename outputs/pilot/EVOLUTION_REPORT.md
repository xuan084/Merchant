# Evolution metrics

3 run(s) in 3 condition(s). Measures are read from the executed effects, never from the plan text. 'good decisions' = decisions with a positive 1-month counterfactual value.

| condition | runs | months | active store-months | measures per store | advertising first use | solicitation first use | advertising use | solicitation use | no_effect | rejected | repeat after gain | repeat after loss | good 1st half | good 2nd half | mean value 1m | total profit | best store profit | captured share end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_hidden | 1 | 6 | 1.00 | 3 | - | - | 0.00 | 0.00 | 0 | 7 | 0.40 | 0.69 | 0.27 | 0.12 | -1,048 | 119,701 | 35,749 | 0.76 |
| B_hidden_reflection | 1 | 6 | 0.27 | 0.80 | - | - | 0.00 | 0.00 | 0 | 2 | 0 | 0.60 | 0.20 | 0.00 | -1,857 | 120,615 | 41,771 | 0.76 |
| C_told_reflection | 1 | 6 | 0.80 | 1.60 | 2 | - | 0.30 | 0.00 | 0 | 0 | 0 | 1 | 0.08 | 0.00 | -1,441 | 70,775 | 24,816 | 0.77 |

## Measure usage (share of store-months)

| condition | price_cut | price_raise | quality | hire | layoff | hours_up | hours_down | promotion | advertising | solicitation | spend_other | hold | no_effect | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_hidden | 0.07 | 0.00 | 0.53 | 0.13 | 0.00 | 0.37 | 0.13 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.23 |
| B_hidden_reflection | 0.03 | 0.00 | 0.00 | 0.17 | 0.00 | 0.10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.73 | 0.00 | 0.07 |
| C_told_reflection | 0.03 | 0.00 | 0.00 | 0.77 | 0.00 | 0.00 | 0.00 | 0.00 | 0.30 | 0.00 | 0.03 | 0.20 | 0.00 | 0.00 |

## Spread of measures (first use -> second store)

| condition | advertising | solicitation | promotion | quality | hire | hours_up | price_cut |
|---|---|---|---|---|---|---|---|
| A_hidden | first -; adopters 0; lag - | first -; adopters 0; lag - | first -; adopters 0; lag - | first 1; adopters 5; lag 1 | first 1; adopters 3; lag 0 | first 2; adopters 3; lag 0 | first 1; adopters 2; lag 0 |
| B_hidden_reflection | first -; adopters 0; lag - | first -; adopters 0; lag - | first -; adopters 0; lag - | first -; adopters 0; lag - | first 1; adopters 2; lag 0 | first 2; adopters 1; lag - | first 1; adopters 1; lag - |
| C_told_reflection | first 2; adopters 2; lag 1 | first -; adopters 0; lag - | first -; adopters 0; lag - | first -; adopters 0; lag - | first 1; adopters 4; lag 0 | first -; adopters 0; lag - | first 1; adopters 1; lag - |

## Runs

| run | disclosure | reflection | policy | months | active | measures/store | ads | solicit | no_effect | good 1st | good 2nd | total profit | stores' cumulative profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_hidden_s1 | hidden | False | model | 6 | 1.00 | 3.0 | 0 | 0 | 0 | 0.27 | 0.12 | 119,701 | MCD-1 35,749, MCD-2 24,716, MCD-3 29,375, MCD-4 6,912, MCD-5 22,949 |
| B_hidden_reflection_s1 | hidden | True | model | 6 | 0.27 | 0.8 | 0 | 0 | 0 | 0.20 | 0.00 | 120,615 | MCD-1 32,919, MCD-2 25,028, MCD-3 31,511, MCD-4 -10,613, MCD-5 41,771 |
| C_told_reflection_s1 | told | True | model | 6 | 0.80 | 1.6 | 9 | 0 | 0 | 0.08 | 0.00 | 70,775 | MCD-1 16,921, MCD-2 8,342, MCD-3 24,816, MCD-4 6,428, MCD-5 14,268 |