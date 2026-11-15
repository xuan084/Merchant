# Evolution metrics

1 run(s) in 1 condition(s). Measures are read from the executed effects, never from the plan text. 'good decisions' = decisions with a positive 1-month counterfactual value.

| condition | runs | months | active store-months | measures per store | advertising first use | solicitation first use | advertising use | solicitation use | contract bids | acquisitions | closures | no_effect | rejected | repeat after gain | repeat after loss | good 1st half | good 2nd half | mean value 1m | total profit | best store profit | captured share end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_hidden | 1 | 12 | 0.98 | 6.20 | - | - | 0.00 | 0.00 | 0 | 0 | 0 | 1 | 0 | 0.50 | 0.54 | 0.10 | 0.32 | -2,479 | -83,636 | 9,565 | 0.80 |

## Measure usage (share of store-months)

| condition | price_cut | price_raise | quality | hire | layoff | hours_up | hours_down | promotion | advertising | solicitation | contract_bid | acquisition | spend_other | hold | no_effect | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_hidden | 0.13 | 0.07 | 0.55 | 0.32 | 0.00 | 0.25 | 0.00 | 0.25 | 0.00 | 0.00 | 0.00 | 0.00 | 0.10 | 0.02 | 0.02 | 0.00 |

## Spread of measures (first use -> second store)

| condition | advertising | solicitation | contract_bid | acquisition | promotion | quality | hire | hours_up | price_cut |
|---|---|---|---|---|---|---|---|---|---|
| A_hidden | first -; adopters 0; lag - | first -; adopters 0; lag - | first -; adopters 0; lag - | first -; adopters 0; lag - | first 6; adopters 5; lag 0 | first 1; adopters 5; lag 1 | first 1; adopters 5; lag 3 | first 1; adopters 5; lag 0 | first 1; adopters 5; lag 0 |

## Runs

| run | disclosure | reflection | policy | months | active | measures/store | ads | solicit | no_effect | good 1st | good 2nd | total profit | stores' cumulative profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_hidden_s1 | hidden | False | model | 12 | 0.98 | 6.2 | 0 | 0 | 1 | 0.10 | 0.32 | -83,636 | MCD-1 -37,924, MCD-2 -30,265, MCD-3 -18,793, MCD-4 9,565, MCD-5 -6,218 |