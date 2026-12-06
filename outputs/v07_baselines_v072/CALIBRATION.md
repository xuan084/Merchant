# v0.7 world calibration

Profiles `C:\Users\wjtoh\Desktop\Merchant\小镇\town_agentopia_prototype\profiles\restaurants_v07.json`, distance_decay 0.7, quality mode `diminishing`, hours model `dayparts`, rule_env, no shocks. Deterministic engine runs; no model.

## 1. Hold for 12 months at every profile rotation

Store slot i (MCD-(i+1), district i) runs profile (i + rotation) mod 5; every store holds all year.

| rotation | MCD-1 (North) | MCD-2 (East) | MCD-3 (South) | MCD-4 (West) | MCD-5 (Central) | town |
|---|---|---|---|---|---|---|
| 0 | leader: 60,851 (rep 1.00) | value: 60,078 (rep 1.00) | premium: 20,173 (rep 1.00) | efficient: 68,062 (rep 1.00) | challenger: 45,524 (rep 0.99) | 254,688 |
| 1 | value: 64,734 (rep 0.99) | premium: 19,158 (rep 1.00) | efficient: 61,717 (rep 1.00) | challenger: 45,077 (rep 1.00) | leader: 59,536 (rep 1.00) | 250,222 |
| 2 | premium: 25,382 (rep 1.00) | efficient: 64,055 (rep 1.00) | challenger: 43,010 (rep 1.00) | leader: 57,883 (rep 1.00) | value: 62,656 (rep 0.98) | 252,985 |
| 3 | efficient: 69,729 (rep 1.00) | challenger: 43,178 (rep 1.00) | leader: 52,997 (rep 1.00) | value: 63,571 (rep 0.99) | premium: 25,342 (rep 1.00) | 254,818 |
| 4 | challenger: 47,069 (rep 1.00) | leader: 53,361 (rep 1.00) | value: 60,563 (rep 1.00) | premium: 23,673 (rep 1.00) | efficient: 72,207 (rep 1.00) | 256,872 |

Per profile across its five locations (12-month hold profit):

| profile | North | East | South | West | Central | mean |
|---|---|---|---|---|---|---|
| challenger | 47,069 | 43,178 | 43,010 | 45,077 | 45,524 | 44,772 |
| efficient | 69,729 | 64,055 | 61,717 | 68,062 | 72,207 | 67,154 |
| leader | 60,851 | 53,361 | 52,997 | 57,883 | 59,536 | 56,926 |
| premium | 25,382 | 19,158 | 20,173 | 23,673 | 25,342 | 22,746 |
| value | 64,734 | 60,078 | 60,563 | 63,571 | 62,656 | 62,320 |

## 2. Value of single measures in month 1 (lookahead 3 months, rivals holding; value = profit minus holding)

| measure | MCD-1 (leader) | MCD-2 (value) | MCD-3 (premium) | MCD-4 (efficient) | MCD-5 (challenger) |
|---|---|---|---|---|---|
| hire 1 | -3,592 | -2,164 | -3,750 | -3,750 | -1,950 |
| lay off 1 | +1,869 | +123 | +3,448 | +2,084 | -22 |
| hours +2 | +2,399 | +1,955 | +1,957 | +2,600 | +1,784 |
| hours -2 | -1,703 | -1,950 | -546 | -2,022 | -1,720 |
| price -0.5 | +1,397 | +266 | +1,467 | +1,759 | +149 |
| price +0.5 | -2,031 | -1,109 | -1,383 | -1,983 | -630 |
| advertising home 500 | -139 | +107 | +191 | +669 | +604 |
| advertising home 1500 | -706 | -187 | +3 | +878 | +656 |
| promotion 500 | +47 | -186 | +4 | +63 | -223 |
| open 7-22 | +12,330 | +9,357 | +10,133 | +12,402 | +7,783 |
| open 7-23 | +13,714 | +10,432 | +11,274 | +13,852 | +8,680 |
| open 11-23 | +954 | +490 | +1,048 | +878 | +372 |
| open 6-24 | +16,345 | +12,628 | +13,457 | +16,683 | +10,674 |
| open 0-24 (all day) | +16,568 | +12,887 | +12,473 | +16,927 | +10,475 |
| open 11-21 (10 h) | -1,020 | -1,240 | -228 | -1,311 | -1,099 |
| quality 1000 | -420 | -593 | -555 | -361 | -692 |
| quality 2500 | -1,391 | -1,724 | -1,650 | -1,279 | -1,912 |
| quality 5000 | -3,488 | -3,942 | -3,840 | -3,348 | -4,199 |
| quality 10000 | -8,283 | -8,800 | -8,683 | -8,156 | -9,092 |
| contract home (min discount) | +5,129 | +4,039 | +5,495 | +7,010 | +5,685 |

## 3. Quality investment tiers (rivals holding; uplift = monthly profit difference in month 2; payback = first month in which cumulative profit catches up with holding; value_24m = cumulative difference after 24 months)

| store | spend | quality gain | monthly uplift | payback month | value 24m |
|---|---|---|---|---|---|
| MCD-1 (leader) | 1,000 | +0.0165 | +193 | 6 | +3,600 |
| MCD-1 (leader) | 2,500 | +0.0316 | +369 | 7 | +6,289 |
| MCD-1 (leader) | 5,000 | +0.0432 | +504 | 10 | +6,985 |
| MCD-1 (leader) | 10,000 | +0.0491 | +572 | 18 | +3,606 |
| MCD-2 (value) | 1,000 | +0.0165 | +135 | 8 | +1,854 |
| MCD-2 (value) | 2,500 | +0.0316 | +257 | 11 | +2,940 |
| MCD-2 (value) | 5,000 | +0.0432 | +350 | 16 | +2,403 |
| MCD-2 (value) | 10,000 | +0.0491 | +397 | >24 | -1,604 |
| MCD-3 (premium) | 1,000 | +0.0165 | +148 | 7 | +2,463 |
| MCD-3 (premium) | 2,500 | +0.0316 | +283 | 9 | +4,119 |
| MCD-3 (premium) | 5,000 | +0.0432 | +386 | 14 | +4,031 |
| MCD-3 (premium) | 10,000 | +0.0491 | +438 | 24 | +257 |
| MCD-4 (efficient) | 1,000 | +0.0165 | +213 | 5 | +4,090 |
| MCD-4 (efficient) | 2,500 | +0.0316 | +407 | 7 | +7,219 |
| MCD-4 (efficient) | 5,000 | +0.0432 | +551 | 10 | +7,968 |
| MCD-4 (efficient) | 10,000 | +0.0491 | +614 | 17 | +4,491 |
| MCD-5 (challenger) | 1,000 | +0.0165 | +102 | 11 | +1,141 |
| MCD-5 (challenger) | 2,500 | +0.0316 | +195 | 15 | +1,576 |
| MCD-5 (challenger) | 5,000 | +0.0432 | +265 | 22 | +557 |
| MCD-5 (challenger) | 10,000 | +0.0491 | +301 | >24 | -3,698 |
