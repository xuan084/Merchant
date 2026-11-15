# v0.7 world calibration

Profiles `C:\Users\wjtoh\Desktop\Merchant\小镇\town_agentopia_prototype\profiles\restaurants_v07.json`, distance_decay 0.7, quality mode `diminishing`, rule_env, no shocks. Deterministic engine runs; no model.

## 1. Hold for 12 months at every profile rotation

Store slot i (MCD-(i+1), district i) runs profile (i + rotation) mod 5; every store holds all year.

| rotation | MCD-1 (North) | MCD-2 (East) | MCD-3 (South) | MCD-4 (West) | MCD-5 (Central) | town |
|---|---|---|---|---|---|---|
| 0 | leader: 72,613 (rep 1.00) | value: 78,625 (rep 1.00) | premium: 28,094 (rep 1.00) | efficient: 75,802 (rep 1.00) | challenger: 66,894 (rep 0.99) | 322,027 |
| 1 | value: 80,448 (rep 0.99) | premium: 33,318 (rep 1.00) | efficient: 66,937 (rep 1.00) | challenger: 56,219 (rep 1.00) | leader: 85,358 (rep 1.00) | 322,280 |
| 2 | premium: 34,862 (rep 1.00) | efficient: 74,315 (rep 1.00) | challenger: 50,295 (rep 1.00) | leader: 71,099 (rep 1.00) | value: 91,371 (rep 0.98) | 321,941 |
| 3 | efficient: 76,209 (rep 1.00) | challenger: 56,587 (rep 1.00) | leader: 62,357 (rep 1.00) | value: 80,513 (rep 0.99) | premium: 45,757 (rep 1.00) | 321,422 |
| 4 | challenger: 57,503 (rep 1.00) | leader: 69,732 (rep 1.00) | value: 72,209 (rep 1.00) | premium: 34,713 (rep 1.00) | efficient: 88,565 (rep 1.00) | 322,722 |

Per profile across its five locations (12-month hold profit):

| profile | North | East | South | West | Central | mean |
|---|---|---|---|---|---|---|
| challenger | 57,503 | 56,587 | 50,295 | 56,219 | 66,894 | 57,499 |
| efficient | 76,209 | 74,315 | 66,937 | 75,802 | 88,565 | 76,366 |
| leader | 72,613 | 69,732 | 62,357 | 71,099 | 85,358 | 72,232 |
| premium | 34,862 | 33,318 | 28,094 | 34,713 | 45,757 | 35,349 |
| value | 80,448 | 78,625 | 72,209 | 80,513 | 91,371 | 80,633 |

## 2. Value of single measures in month 1 (lookahead 3 months, rivals holding; value = profit minus holding)

| measure | MCD-1 (leader) | MCD-2 (value) | MCD-3 (premium) | MCD-4 (efficient) | MCD-5 (challenger) |
|---|---|---|---|---|---|
| hire 1 | -3,750 | -3,711 | -3,750 | -3,750 | -3,653 |
| lay off 1 | +3,677 | +3,286 | +3,750 | +3,693 | +3,248 |
| hours +2 | -3,301 | -2,750 | -3,058 | -2,265 | -2,250 |
| hours -2 | +2,926 | +2,121 | +2,859 | +2,038 | +1,754 |
| price -0.5 | +2,344 | +2,310 | +1,467 | +2,136 | +1,782 |
| price +0.5 | -2,189 | -2,358 | -1,383 | -1,983 | -1,775 |
| advertising home 500 | -75 | +547 | +191 | +669 | +1,470 |
| advertising home 1500 | -567 | +765 | +3 | +1,018 | +2,680 |
| promotion 500 | +144 | +42 | +4 | +64 | -21 |
| quality 1000 | -318 | -297 | -555 | -361 | -468 |
| quality 2500 | -1,196 | -1,160 | -1,650 | -1,279 | -1,486 |
| quality 5000 | -3,222 | -3,175 | -3,840 | -3,335 | -3,618 |
| quality 10000 | -7,981 | -7,929 | -8,683 | -8,109 | -8,433 |
| contract home (min discount) | +5,154 | +5,845 | +4,812 | +6,825 | +6,498 |

## 3. Quality investment tiers (rivals holding; uplift = monthly profit difference in month 2; payback = first month in which cumulative profit catches up with holding; value_24m = cumulative difference after 24 months)

| store | spend | quality gain | monthly uplift | payback month | value 24m |
|---|---|---|---|---|---|
| MCD-1 (leader) | 1,000 | +0.0165 | +227 | 5 | +4,409 |
| MCD-1 (leader) | 2,500 | +0.0316 | +434 | 6 | +7,834 |
| MCD-1 (leader) | 5,000 | +0.0432 | +592 | 9 | +9,093 |
| MCD-1 (leader) | 10,000 | +0.0491 | +672 | 15 | +5,998 |
| MCD-2 (value) | 1,000 | +0.0165 | +232 | 5 | +3,926 |
| MCD-2 (value) | 2,500 | +0.0316 | +443 | 6 | +6,889 |
| MCD-2 (value) | 5,000 | +0.0432 | +604 | 9 | +7,776 |
| MCD-2 (value) | 10,000 | +0.0491 | +685 | 17 | +4,489 |
| MCD-3 (premium) | 1,000 | +0.0165 | +148 | 7 | +2,463 |
| MCD-3 (premium) | 2,500 | +0.0316 | +283 | 9 | +4,119 |
| MCD-3 (premium) | 5,000 | +0.0432 | +386 | 14 | +4,031 |
| MCD-3 (premium) | 10,000 | +0.0491 | +438 | 24 | +257 |
| MCD-4 (efficient) | 1,000 | +0.0165 | +213 | 5 | +4,091 |
| MCD-4 (efficient) | 2,500 | +0.0316 | +407 | 7 | +7,218 |
| MCD-4 (efficient) | 5,000 | +0.0432 | +555 | 10 | +8,256 |
| MCD-4 (efficient) | 10,000 | +0.0491 | +630 | 16 | +5,046 |
| MCD-5 (challenger) | 1,000 | +0.0165 | +177 | 6 | +2,695 |
| MCD-5 (challenger) | 2,500 | +0.0316 | +336 | 9 | +4,534 |
| MCD-5 (challenger) | 5,000 | +0.0432 | +458 | 13 | +4,590 |
| MCD-5 (challenger) | 10,000 | +0.0491 | +519 | 22 | +876 |
