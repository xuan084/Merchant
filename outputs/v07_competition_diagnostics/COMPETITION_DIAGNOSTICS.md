# Competition diagnostics (v0.7)

Profiles: `C:\Users\wjtoh\Desktop\Merchant\小镇\town_agentopia_prototype\profiles\restaurants_v07.json`; quality mode `diminishing`; rule_env, no shocks, month 1, one store moves and the others hold. Every number is the engine's settlement of that single month.

| decay | outside share (baseline) | restaurant revenue (baseline) | mean home share | mean rival loss ratio | mean max rival impact | neighbours first (of 5) | stores with a rival losing >1% |
|---|---|---|---|---|---|---|---|
| 0.95 | 25.0% | 134,967 | 51% | 0.67 | -2.4% | 5 | 5 |
| 0.8 | 25.0% | 134,967 | 46% | 0.68 | -2.4% | 5 | 5 |
| 0.7 | 25.0% | 134,967 | 42% | 0.69 | -2.4% | 5 | 5 |
| 0.55 | 25.0% | 134,967 | 38% | 0.69 | -2.3% | 3 | 5 |
| 0.45 | 25.0% | 134,967 | 35% | 0.70 | -2.3% | 3 | 5 |

### distance_decay = 0.95

Influence matrix of a 10% price cut: row = actor, column = revenue change of that store in % of its baseline (the actor's own cell is its gain).

| actor \ affected | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 | outside option | actor profit change |
|---|---|---|---|---|---|---|---|
| MCD-1 (North) | **+10.9%** | -2.5% | -1.6% | -1.7% | -2.6% | -1,114 | +2,021 |
| MCD-2 (East) | -2.3% | **+11.0%** | -2.4% | -1.5% | -1.4% | -1,033 | +1,878 |
| MCD-3 (South) | -1.3% | -2.1% | **+11.4%** | -2.1% | -1.3% | -899 | +1,580 |
| MCD-4 (West) | -1.4% | -1.3% | -2.2% | **+11.2%** | -2.3% | -948 | +1,794 |
| MCD-5 (Central) | -2.2% | -1.3% | -1.4% | -2.3% | **+4.9%** | +686 | +756 |

| store | home share | demanded gain (-10% price) | rival loss ratio | max rival impact | two most affected | neighbours first |
|---|---|---|---|---|---|---|
| MCD-1 (North) | 45% | +3,313 | 0.6639 | -2.6% | MCD-2, MCD-5 | yes |
| MCD-2 (East) | 53% | +3,078 | 0.6644 | -2.4% | MCD-1, MCD-3 | yes |
| MCD-3 (South) | 47% | +2,772 | 0.6757 | -2.1% | MCD-2, MCD-4 | yes |
| MCD-4 (West) | 50% | +2,893 | 0.6723 | -2.3% | MCD-5, MCD-3 | yes |
| MCD-5 (Central) | 59% | +2,969 | 0.6705 | -2.3% | MCD-1, MCD-4 | yes |

All moves (actor revenue / profit change this month; rivals' total revenue change):

| actor | move | status | actor revenue | actor profit | rivals total | outside | town profit |
|---|---|---|---|---|---|---|---|
| MCD-1 | price_-5% | executed | +1,582 (+5.2%) | +965 | -1,049 | -533 | +340 |
| MCD-1 | price_-10% | executed | +3,313 (+10.9%) | +2,021 | -2,199 | -1,114 | +711 |
| MCD-1 | advertising_home_500 | executed | +337 (+1.1%) | -294 | -193 | -144 | -409 |
| MCD-1 | quality_1000 | executed | +351 (+1.2%) | -786 | -233 | -118 | -924 |
| MCD-1 | hours_+2 | executed | +873 (+2.9%) | -1,134 | -579 | -294 | -1,479 |
| MCD-1 | contract_home_min | executed | +2,516 (+8.3%) | +1,535 | -1,736 | -1,300 | +500 |
| MCD-2 | price_-5% | executed | +1,470 (+5.2%) | +897 | -976 | -495 | +317 |
| MCD-2 | price_-10% | executed | +3,078 (+11.0%) | +1,878 | -2,045 | -1,033 | +662 |
| MCD-2 | advertising_home_500 | executed | +892 (+3.2%) | +44 | -525 | -366 | -268 |
| MCD-2 | quality_1000 | executed | +380 (+1.4%) | -768 | -252 | -128 | -918 |
| MCD-2 | hours_+2 | executed | +812 (+2.9%) | -963 | -538 | -273 | -1,283 |
| MCD-2 | contract_home_min | executed | +3,028 (+10.8%) | +1,847 | -2,368 | -1,650 | +440 |
| MCD-3 | price_-5% | executed | +1,321 (+5.4%) | +753 | -892 | -429 | +211 |
| MCD-3 | price_-10% | executed | +2,772 (+11.4%) | +1,580 | -1,873 | -899 | +442 |
| MCD-3 | advertising_home_500 | executed | +600 (+2.5%) | -158 | -360 | -240 | -377 |
| MCD-3 | quality_1000 | executed | +246 (+1.0%) | -860 | -166 | -80 | -961 |
| MCD-3 | hours_+2 | executed | +729 (+3.0%) | -1,043 | -492 | -237 | -1,342 |
| MCD-3 | contract_home_min | executed | +2,517 (+10.3%) | +1,435 | -1,797 | -1,200 | +339 |
| MCD-4 | price_-5% | executed | +1,369 (+5.3%) | +848 | -919 | -449 | +307 |
| MCD-4 | price_-10% | executed | +2,893 (+11.2%) | +1,794 | -1,945 | -948 | +647 |
| MCD-4 | advertising_home_500 | executed | +929 (+3.6%) | +76 | -559 | -370 | -251 |
| MCD-4 | quality_1000 | executed | +328 (+1.3%) | -797 | -220 | -108 | -926 |
| MCD-4 | hours_+2 | executed | +761 (+3.0%) | -778 | -511 | -250 | -1,079 |
| MCD-4 | contract_home_min | executed | +3,294 (+12.8%) | +2,042 | -2,356 | -1,562 | +661 |
| MCD-5 | price_-5% | executed | +1,405 (+5.3%) | +815 | -941 | -464 | +244 |
| MCD-5 | price_-10% | executed | +1,304 (+4.9%) | +756 | -1,990 | +686 | -450 |
| MCD-5 | advertising_home_500 | executed | +1,807 (+6.8%) | +548 | -1,116 | -691 | -131 |
| MCD-5 | quality_1000 | executed | +314 (+1.2%) | -818 | -211 | -104 | -945 |
| MCD-5 | hours_+2 | executed | +782 (+2.9%) | -796 | -524 | -258 | -1,114 |
| MCD-5 | contract_home_min | executed | +2,898 (+10.9%) | +1,681 | -4,040 | -358 | -776 |

### distance_decay = 0.8

Influence matrix of a 10% price cut: row = actor, column = revenue change of that store in % of its baseline (the actor's own cell is its gain).

| actor \ affected | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 | outside option | actor profit change |
|---|---|---|---|---|---|---|---|
| MCD-1 (North) | **+11.3%** | -2.6% | -1.8% | -1.9% | -2.6% | -1,129 | +2,108 |
| MCD-2 (East) | -2.4% | **+11.3%** | -2.5% | -1.7% | -1.6% | -1,018 | +1,946 |
| MCD-3 (South) | -1.5% | -2.1% | **+11.8%** | -2.1% | -1.5% | -909 | +1,649 |
| MCD-4 (West) | -1.6% | -1.5% | -2.2% | **+11.7%** | -2.3% | -948 | +1,855 |
| MCD-5 (Central) | -2.2% | -1.5% | -1.6% | -2.3% | **+6.9%** | +270 | +1,045 |

| store | home share | demanded gain (-10% price) | rival loss ratio | max rival impact | two most affected | neighbours first |
|---|---|---|---|---|---|---|
| MCD-1 (North) | 40% | +3,456 | 0.6735 | -2.6% | MCD-2, MCD-5 | yes |
| MCD-2 (East) | 48% | +3,214 | 0.6759 | -2.5% | MCD-1, MCD-3 | yes |
| MCD-3 (South) | 42% | +2,892 | 0.6858 | -2.1% | MCD-2, MCD-4 | yes |
| MCD-4 (West) | 45% | +2,992 | 0.6832 | -2.3% | MCD-5, MCD-3 | yes |
| MCD-5 (Central) | 54% | +3,036 | 0.6825 | -2.3% | MCD-1, MCD-4 | yes |

All moves (actor revenue / profit change this month; rivals' total revenue change):

| actor | move | status | actor revenue | actor profit | rivals total | outside | town profit |
|---|---|---|---|---|---|---|---|
| MCD-1 | price_-5% | executed | +1,649 (+5.4%) | +1,006 | -1,110 | -539 | +345 |
| MCD-1 | price_-10% | executed | +3,456 (+11.3%) | +2,108 | -2,328 | -1,129 | +722 |
| MCD-1 | advertising_home_500 | executed | +327 (+1.1%) | -300 | -195 | -132 | -417 |
| MCD-1 | quality_1000 | executed | +366 (+1.2%) | -777 | -246 | -120 | -923 |
| MCD-1 | hours_+2 | executed | +910 (+3.0%) | -1,112 | -612 | -298 | -1,476 |
| MCD-1 | contract_home_min | executed | +2,703 (+8.8%) | +1,649 | -1,923 | -1,300 | +503 |
| MCD-2 | price_-5% | executed | +1,533 (+5.4%) | +935 | -1,035 | -497 | +319 |
| MCD-2 | price_-10% | executed | +3,191 (+11.3%) | +1,946 | -2,172 | -1,018 | +654 |
| MCD-2 | advertising_home_500 | executed | +861 (+3.0%) | +25 | -527 | -334 | -288 |
| MCD-2 | quality_1000 | executed | +396 (+1.4%) | -758 | -268 | -129 | -917 |
| MCD-2 | hours_+2 | executed | +846 (+3.0%) | -943 | -571 | -275 | -1,282 |
| MCD-2 | contract_home_min | executed | +3,264 (+11.6%) | +1,991 | -2,604 | -1,650 | +443 |
| MCD-3 | price_-5% | executed | +1,377 (+5.6%) | +785 | -944 | -433 | +212 |
| MCD-3 | price_-10% | executed | +2,892 (+11.8%) | +1,649 | -1,984 | -909 | +445 |
| MCD-3 | advertising_home_500 | executed | +575 (+2.3%) | -172 | -357 | -217 | -390 |
| MCD-3 | quality_1000 | executed | +256 (+1.1%) | -854 | -176 | -81 | -960 |
| MCD-3 | hours_+2 | executed | +759 (+3.1%) | -1,026 | -520 | -239 | -1,341 |
| MCD-3 | contract_home_min | executed | +2,692 (+11.0%) | +1,534 | -1,972 | -1,200 | +333 |
| MCD-4 | price_-5% | executed | +1,413 (+5.5%) | +876 | -965 | -448 | +306 |
| MCD-4 | price_-10% | executed | +2,992 (+11.7%) | +1,855 | -2,044 | -948 | +648 |
| MCD-4 | advertising_home_500 | executed | +890 (+3.5%) | +52 | -555 | -335 | -274 |
| MCD-4 | quality_1000 | executed | +338 (+1.3%) | -790 | -231 | -107 | -927 |
| MCD-4 | hours_+2 | executed | +786 (+3.1%) | -763 | -536 | -249 | -1,080 |
| MCD-4 | contract_home_min | executed | +3,528 (+13.8%) | +2,187 | -2,590 | -1,562 | +666 |
| MCD-5 | price_-5% | executed | +1,434 (+5.5%) | +832 | -978 | -456 | +239 |
| MCD-5 | price_-10% | executed | +1,802 (+6.9%) | +1,045 | -2,072 | +270 | -209 |
| MCD-5 | advertising_home_500 | executed | +1,720 (+6.6%) | +498 | -1,097 | -624 | -168 |
| MCD-5 | quality_1000 | executed | +321 (+1.2%) | -814 | -219 | -102 | -946 |
| MCD-5 | hours_+2 | executed | +798 (+3.1%) | -787 | -544 | -254 | -1,117 |
| MCD-5 | contract_home_min | executed | +3,396 (+13.0%) | +1,970 | -4,397 | -499 | -701 |

### distance_decay = 0.7

Influence matrix of a 10% price cut: row = actor, column = revenue change of that store in % of its baseline (the actor's own cell is its gain).

| actor \ affected | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 | outside option | actor profit change |
|---|---|---|---|---|---|---|---|
| MCD-1 (North) | **+11.5%** | -2.6% | -2.0% | -2.0% | -2.6% | -1,137 | +2,161 |
| MCD-2 (East) | -2.4% | **+11.0%** | -2.5% | -1.8% | -1.8% | -854 | +1,893 |
| MCD-3 (South) | -1.6% | -2.1% | **+12.0%** | -2.1% | -1.6% | -915 | +1,691 |
| MCD-4 (West) | -1.7% | -1.6% | -2.2% | **+11.9%** | -2.2% | -947 | +1,891 |
| MCD-5 (Central) | -2.2% | -1.6% | -1.7% | -2.3% | **+8.2%** | -2 | +1,229 |

| store | home share | demanded gain (-10% price) | rival loss ratio | max rival impact | two most affected | neighbours first |
|---|---|---|---|---|---|---|
| MCD-1 (North) | 37% | +3,542 | 0.6789 | -2.6% | MCD-2, MCD-5 | yes |
| MCD-2 (East) | 44% | +3,297 | 0.6823 | -2.5% | MCD-1, MCD-3 | yes |
| MCD-3 (South) | 39% | +2,966 | 0.6914 | -2.1% | MCD-2, MCD-4 | yes |
| MCD-4 (West) | 42% | +3,049 | 0.6893 | -2.2% | MCD-5, MCD-3 | yes |
| MCD-5 (Central) | 50% | +3,071 | 0.6892 | -2.3% | MCD-1, MCD-4 | yes |

All moves (actor revenue / profit change this month; rivals' total revenue change):

| actor | move | status | actor revenue | actor profit | rivals total | outside | town profit |
|---|---|---|---|---|---|---|---|
| MCD-1 | price_-5% | executed | +1,689 (+5.5%) | +1,030 | -1,146 | -543 | +348 |
| MCD-1 | price_-10% | executed | +3,542 (+11.5%) | +2,161 | -2,405 | -1,137 | +728 |
| MCD-1 | advertising_home_500 | executed | +319 (+1.0%) | -306 | -195 | -124 | -422 |
| MCD-1 | quality_1000 | executed | +374 (+1.2%) | -772 | -254 | -120 | -923 |
| MCD-1 | hours_+2 | executed | +932 (+3.0%) | -1,098 | -632 | -300 | -1,475 |
| MCD-1 | contract_home_min | executed | +2,831 (+9.2%) | +1,727 | -2,051 | -1,300 | +505 |
| MCD-2 | price_-5% | executed | +1,571 (+5.5%) | +958 | -1,071 | -500 | +321 |
| MCD-2 | price_-10% | executed | +3,103 (+11.0%) | +1,893 | -2,249 | -854 | +554 |
| MCD-2 | advertising_home_500 | executed | +834 (+2.9%) | +9 | -522 | -312 | -302 |
| MCD-2 | quality_1000 | executed | +406 (+1.4%) | -752 | -277 | -129 | -917 |
| MCD-2 | hours_+2 | executed | +866 (+3.1%) | -930 | -591 | -276 | -1,281 |
| MCD-2 | contract_home_min | executed | +3,422 (+12.1%) | +2,088 | -2,762 | -1,650 | +445 |
| MCD-3 | price_-5% | executed | +1,411 (+5.7%) | +804 | -975 | -436 | +213 |
| MCD-3 | price_-10% | executed | +2,966 (+12.0%) | +1,691 | -2,051 | -915 | +446 |
| MCD-3 | advertising_home_500 | executed | +554 (+2.2%) | -184 | -352 | -202 | -398 |
| MCD-3 | quality_1000 | executed | +262 (+1.1%) | -850 | -181 | -81 | -960 |
| MCD-3 | hours_+2 | executed | +778 (+3.1%) | -1,015 | -537 | -240 | -1,341 |
| MCD-3 | contract_home_min | executed | +2,809 (+11.4%) | +1,601 | -2,089 | -1,200 | +330 |
| MCD-4 | price_-5% | executed | +1,439 (+5.6%) | +892 | -992 | -448 | +306 |
| MCD-4 | price_-10% | executed | +3,049 (+11.9%) | +1,891 | -2,102 | -947 | +648 |
| MCD-4 | advertising_home_500 | executed | +857 (+3.4%) | +31 | -546 | -311 | -290 |
| MCD-4 | quality_1000 | executed | +344 (+1.4%) | -787 | -237 | -107 | -927 |
| MCD-4 | hours_+2 | executed | +800 (+3.1%) | -754 | -551 | -249 | -1,080 |
| MCD-4 | contract_home_min | executed | +3,684 (+14.4%) | +2,284 | -2,747 | -1,562 | +669 |
| MCD-5 | price_-5% | executed | +1,450 (+5.6%) | +841 | -999 | -451 | +236 |
| MCD-5 | price_-10% | executed | +2,119 (+8.2%) | +1,229 | -2,117 | -2 | -52 |
| MCD-5 | advertising_home_500 | executed | +1,651 (+6.4%) | +457 | -1,072 | -579 | -193 |
| MCD-5 | quality_1000 | executed | +324 (+1.3%) | -812 | -223 | -101 | -947 |
| MCD-5 | hours_+2 | executed | +806 (+3.1%) | -783 | -555 | -251 | -1,118 |
| MCD-5 | contract_home_min | executed | +3,712 (+14.4%) | +2,153 | -4,633 | -580 | -659 |

### distance_decay = 0.55

Influence matrix of a 10% price cut: row = actor, column = revenue change of that store in % of its baseline (the actor's own cell is its gain).

| actor \ affected | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 | outside option | actor profit change |
|---|---|---|---|---|---|---|---|
| MCD-1 (North) | **+11.8%** | -2.6% | -2.2% | -2.2% | -2.6% | -1,148 | +2,228 |
| MCD-2 (East) | -2.4% | **+10.4%** | -2.4% | -2.0% | -2.0% | -610 | +1,806 |
| MCD-3 (South) | -1.8% | -2.1% | **+12.3%** | -2.1% | -1.8% | -925 | +1,747 |
| MCD-4 (West) | -1.8% | -1.8% | -2.2% | **+12.3%** | -2.2% | -946 | +1,936 |
| MCD-5 (Central) | -2.1% | -1.8% | -1.8% | -2.2% | **+10.1%** | -393 | +1,487 |

| store | home share | demanded gain (-10% price) | rival loss ratio | max rival impact | two most affected | neighbours first |
|---|---|---|---|---|---|---|
| MCD-1 (North) | 33% | +3,652 | 0.6857 | -2.6% | MCD-2, MCD-5 | yes |
| MCD-2 (East) | 39% | +3,406 | 0.6901 | -2.4% | MCD-1, MCD-3 | yes |
| MCD-3 (South) | 34% | +3,065 | 0.6982 | -2.1% | MCD-2, MCD-1 | no |
| MCD-4 (West) | 37% | +3,122 | 0.6969 | -2.2% | MCD-1, MCD-5 | no |
| MCD-5 (Central) | 45% | +3,111 | 0.6975 | -2.2% | MCD-1, MCD-4 | yes |

All moves (actor revenue / profit change this month; rivals' total revenue change):

| actor | move | status | actor revenue | actor profit | rivals total | outside | town profit |
|---|---|---|---|---|---|---|---|
| MCD-1 | price_-5% | executed | +1,740 (+5.6%) | +1,061 | -1,193 | -547 | +351 |
| MCD-1 | price_-10% | executed | +3,652 (+11.8%) | +2,228 | -2,505 | -1,148 | +736 |
| MCD-1 | advertising_home_500 | executed | +302 (+1.0%) | -316 | -191 | -111 | -430 |
| MCD-1 | quality_1000 | executed | +386 (+1.2%) | -765 | -264 | -121 | -922 |
| MCD-1 | hours_+2 | executed | +959 (+3.1%) | -1,081 | -658 | -302 | -1,473 |
| MCD-1 | contract_home_min | executed | +3,024 (+9.8%) | +1,845 | -2,244 | -1,300 | +508 |
| MCD-2 | price_-5% | executed | +1,621 (+5.7%) | +989 | -1,119 | -503 | +323 |
| MCD-2 | price_-10% | executed | +2,961 (+10.4%) | +1,806 | -2,351 | -610 | +406 |
| MCD-2 | advertising_home_500 | executed | +787 (+2.8%) | -20 | -508 | -279 | -322 |
| MCD-2 | quality_1000 | executed | +419 (+1.5%) | -745 | -289 | -130 | -917 |
| MCD-2 | hours_+2 | executed | +894 (+3.1%) | -913 | -617 | -277 | -1,280 |
| MCD-2 | contract_home_min | executed | +3,660 (+12.9%) | +2,233 | -3,000 | -1,650 | +448 |
| MCD-3 | price_-5% | executed | +1,457 (+5.9%) | +830 | -1,017 | -440 | +214 |
| MCD-3 | price_-10% | executed | +3,065 (+12.3%) | +1,747 | -2,140 | -925 | +450 |
| MCD-3 | advertising_home_500 | executed | +518 (+2.1%) | -205 | -338 | -179 | -411 |
| MCD-3 | quality_1000 | executed | +271 (+1.1%) | -846 | -189 | -82 | -960 |
| MCD-3 | hours_+2 | executed | +802 (+3.2%) | -1,001 | -560 | -242 | -1,341 |
| MCD-3 | contract_home_min | executed | +2,984 (+12.0%) | +1,701 | -2,264 | -1,200 | +324 |
| MCD-4 | price_-5% | executed | +1,472 (+5.8%) | +912 | -1,025 | -446 | +305 |
| MCD-4 | price_-10% | executed | +3,122 (+12.3%) | +1,936 | -2,176 | -946 | +647 |
| MCD-4 | advertising_home_500 | executed | +798 (+3.1%) | -5 | -524 | -275 | -314 |
| MCD-4 | quality_1000 | executed | +352 (+1.4%) | -782 | -245 | -107 | -927 |
| MCD-4 | hours_+2 | executed | +818 (+3.2%) | -743 | -570 | -248 | -1,080 |
| MCD-4 | contract_home_min | executed | +3,917 (+15.4%) | +2,428 | -2,979 | -1,562 | +673 |
| MCD-5 | price_-5% | executed | +1,466 (+5.8%) | +850 | -1,023 | -444 | +232 |
| MCD-5 | price_-10% | executed | +2,563 (+10.1%) | +1,487 | -2,170 | -393 | +175 |
| MCD-5 | advertising_home_500 | executed | +1,531 (+6.1%) | +388 | -1,019 | -512 | -230 |
| MCD-5 | quality_1000 | executed | +327 (+1.3%) | -810 | -228 | -99 | -948 |
| MCD-5 | hours_+2 | executed | +815 (+3.2%) | -777 | -568 | -247 | -1,121 |
| MCD-5 | contract_home_min | executed | +4,157 (+16.4%) | +2,411 | -4,980 | -677 | -607 |

### distance_decay = 0.45

Influence matrix of a 10% price cut: row = actor, column = revenue change of that store in % of its baseline (the actor's own cell is its gain).

| actor \ affected | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 | outside option | actor profit change |
|---|---|---|---|---|---|---|---|
| MCD-1 (North) | **+11.9%** | -2.6% | -2.3% | -2.3% | -2.6% | -1,153 | +2,264 |
| MCD-2 (East) | -2.4% | **+10.0%** | -2.4% | -2.1% | -2.1% | -454 | +1,745 |
| MCD-3 (South) | -1.9% | -2.1% | **+12.5%** | -2.1% | -1.9% | -931 | +1,780 |
| MCD-4 (West) | -1.9% | -1.9% | -2.2% | **+12.5%** | -2.2% | -946 | +1,960 |
| MCD-5 (Central) | -2.1% | -1.8% | -1.9% | -2.1% | **+11.3%** | -641 | +1,645 |

| store | home share | demanded gain (-10% price) | rival loss ratio | max rival impact | two most affected | neighbours first |
|---|---|---|---|---|---|---|
| MCD-1 (North) | 31% | +3,712 | 0.6894 | -2.6% | MCD-2, MCD-5 | yes |
| MCD-2 (East) | 36% | +3,469 | 0.6941 | -2.4% | MCD-1, MCD-3 | yes |
| MCD-3 (South) | 31% | +3,122 | 0.7017 | -2.1% | MCD-2, MCD-1 | no |
| MCD-4 (West) | 34% | +3,161 | 0.7009 | -2.2% | MCD-1, MCD-5 | no |
| MCD-5 (Central) | 41% | +3,128 | 0.7019 | -2.1% | MCD-1, MCD-4 | yes |

All moves (actor revenue / profit change this month; rivals' total revenue change):

| actor | move | status | actor revenue | actor profit | rivals total | outside | town profit |
|---|---|---|---|---|---|---|---|
| MCD-1 | price_-5% | executed | +1,768 (+5.7%) | +1,078 | -1,218 | -549 | +353 |
| MCD-1 | price_-10% | executed | +3,712 (+11.9%) | +2,264 | -2,559 | -1,153 | +740 |
| MCD-1 | advertising_home_500 | executed | +289 (+0.9%) | -324 | -187 | -102 | -435 |
| MCD-1 | quality_1000 | executed | +392 (+1.3%) | -761 | -270 | -122 | -922 |
| MCD-1 | hours_+2 | executed | +975 (+3.1%) | -1,072 | -672 | -303 | -1,472 |
| MCD-1 | contract_home_min | executed | +3,153 (+10.2%) | +1,923 | -2,373 | -1,300 | +510 |
| MCD-2 | price_-5% | executed | +1,650 (+5.8%) | +1,007 | -1,145 | -505 | +324 |
| MCD-2 | price_-10% | executed | +2,861 (+10.0%) | +1,745 | -2,408 | -454 | +311 |
| MCD-2 | advertising_home_500 | executed | +750 (+2.6%) | -43 | -492 | -257 | -336 |
| MCD-2 | quality_1000 | executed | +426 (+1.5%) | -740 | -296 | -130 | -916 |
| MCD-2 | hours_+2 | executed | +909 (+3.2%) | -904 | -631 | -278 | -1,279 |
| MCD-2 | contract_home_min | executed | +3,817 (+13.4%) | +2,328 | -3,157 | -1,650 | +450 |
| MCD-3 | price_-5% | executed | +1,483 (+5.9%) | +845 | -1,040 | -443 | +215 |
| MCD-3 | price_-10% | executed | +3,122 (+12.5%) | +1,780 | -2,191 | -931 | +452 |
| MCD-3 | advertising_home_500 | executed | +490 (+2.0%) | -221 | -326 | -164 | -419 |
| MCD-3 | quality_1000 | executed | +276 (+1.1%) | -843 | -193 | -82 | -960 |
| MCD-3 | hours_+2 | executed | +817 (+3.3%) | -993 | -573 | -244 | -1,340 |
| MCD-3 | contract_home_min | executed | +3,098 (+12.4%) | +1,766 | -2,378 | -1,200 | +321 |
| MCD-4 | price_-5% | executed | +1,489 (+5.9%) | +923 | -1,043 | -446 | +305 |
| MCD-4 | price_-10% | executed | +3,161 (+12.5%) | +1,960 | -2,215 | -946 | +646 |
| MCD-4 | advertising_home_500 | executed | +754 (+3.0%) | -33 | -503 | -251 | -329 |
| MCD-4 | quality_1000 | executed | +356 (+1.4%) | -779 | -249 | -106 | -927 |
| MCD-4 | hours_+2 | executed | +827 (+3.3%) | -737 | -580 | -248 | -1,081 |
| MCD-4 | contract_home_min | executed | +4,068 (+16.0%) | +2,522 | -3,131 | -1,562 | +675 |
| MCD-5 | price_-5% | executed | +1,473 (+5.9%) | +855 | -1,034 | -439 | +230 |
| MCD-5 | price_-10% | executed | +2,836 (+11.3%) | +1,645 | -2,195 | -641 | +319 |
| MCD-5 | advertising_home_500 | executed | +1,443 (+5.8%) | +337 | -975 | -468 | -253 |
| MCD-5 | quality_1000 | executed | +328 (+1.3%) | -809 | -230 | -98 | -949 |
| MCD-5 | hours_+2 | executed | +818 (+3.3%) | -775 | -574 | -244 | -1,122 |
| MCD-5 | contract_home_min | executed | +4,430 (+17.7%) | +2,569 | -5,203 | -727 | -582 |

