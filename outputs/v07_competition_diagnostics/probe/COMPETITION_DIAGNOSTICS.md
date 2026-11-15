# Competition diagnostics (v0.7)

Profiles: `C:\Users\wjtoh\Desktop\Merchant\小镇\town_agentopia_prototype\profiles\restaurants_v07.json`; quality mode `diminishing`; rule_env, no shocks, month 1, one store moves and the others hold. Every number is the engine's settlement of that single month.

| decay | outside share (baseline) | restaurant revenue (baseline) | mean home share | mean rival loss ratio | mean max rival impact | neighbours first (of 5) | stores with a rival losing >1% |
|---|---|---|---|---|---|---|---|
| 0.95 | 25.0% | 134,967 | 51% | 43.02 | -2.3% | 5 | 5 |
| 0.7 | 25.0% | 134,967 | 43% | 1.18 | -2.3% | 5 | 5 |
| 0.45 | 25.0% | 134,967 | 35% | 0.99 | -2.3% | 3 | 5 |

### distance_decay = 0.95

Influence matrix of a 10% price cut: row = actor, column = revenue change of that store in % of its baseline (the actor's own cell is its gain).

| actor \ affected | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 | outside option | actor profit change |
|---|---|---|---|---|---|---|---|
| MCD-1 (North) | **+11.1%** | -2.4% | -1.5% | -1.6% | -2.4% | -1,070 | +1,961 |
| MCD-2 (East) | -2.4% | **+7.8%** | -2.5% | -1.5% | -1.4% | -189 | +1,430 |
| MCD-3 (South) | -1.2% | -2.0% | **+11.5%** | -2.1% | -1.2% | -857 | +1,494 |
| MCD-4 (West) | -1.4% | -1.3% | -2.3% | **+11.2%** | -2.2% | -949 | +1,792 |
| MCD-5 (Central) | -2.3% | -1.4% | -1.4% | -2.4% | **+0.0%** | +2,019 | +6 |

| store | home share | rival loss ratio | max rival impact | two most affected | neighbours first |
|---|---|---|---|---|---|
| MCD-1 (North) | 45% | 0.667 | -2.4% | MCD-2, MCD-5 | yes |
| MCD-2 (East) | 52% | 0.9166 | -2.5% | MCD-1, MCD-3 | yes |
| MCD-3 (South) | 48% | 0.6787 | -2.1% | MCD-2, MCD-4 | yes |
| MCD-4 (West) | 50% | 0.6718 | -2.3% | MCD-5, MCD-3 | yes |
| MCD-5 (Central) | 59% | 212.1444 | -2.4% | MCD-1, MCD-4 | yes |

All moves (actor revenue / profit change this month; rivals' total revenue change):

| actor | move | status | actor revenue | actor profit | rivals total | outside | town profit |
|---|---|---|---|---|---|---|---|
| MCD-1 | price_-5% | executed | +1,534 (+5.3%) | +936 | -1,022 | -512 | +315 |
| MCD-1 | price_-10% | executed | +3,214 (+11.1%) | +1,961 | -2,144 | -1,070 | +660 |
| MCD-1 | advertising_home_500 | executed | +433 (+1.5%) | -236 | -251 | -182 | -389 |
| MCD-1 | quality_1000 | executed | +341 (+1.2%) | -792 | -227 | -114 | -930 |
| MCD-1 | hours_+2 | executed | +847 (+2.9%) | -1,358 | -564 | -283 | -1,701 |
| MCD-1 | contract_home_min | executed | +2,568 (+8.8%) | +1,567 | -1,788 | -1,300 | +476 |
| MCD-2 | price_-5% | executed | +1,506 (+5.2%) | +949 | -993 | -512 | +357 |
| MCD-2 | price_-10% | executed | +2,271 (+7.8%) | +1,430 | -2,081 | -189 | +190 |
| MCD-2 | advertising_home_500 | executed | +900 (+3.1%) | +67 | -523 | -377 | -243 |
| MCD-2 | quality_1000 | executed | +377 (+1.3%) | -762 | -249 | -129 | -910 |
| MCD-2 | hours_+2 | executed | +831 (+2.9%) | -935 | -548 | -283 | -1,261 |
| MCD-2 | contract_home_min | executed | +2,945 (+10.1%) | +1,856 | -2,285 | -1,650 | +499 |
| MCD-3 | price_-5% | executed | +1,271 (+5.5%) | +712 | -862 | -409 | +179 |
| MCD-3 | price_-10% | executed | +2,667 (+11.5%) | +1,494 | -1,810 | -857 | +376 |
| MCD-3 | advertising_home_500 | executed | +591 (+2.5%) | -169 | -359 | -232 | -392 |
| MCD-3 | quality_1000 | executed | +247 (+1.1%) | -862 | -167 | -79 | -965 |
| MCD-3 | hours_+2 | executed | +701 (+3.0%) | -1,274 | -475 | -226 | -1,568 |
| MCD-3 | contract_home_min | executed | +2,580 (+11.1%) | +1,445 | -1,860 | -1,200 | +292 |
| MCD-4 | price_-5% | executed | +1,368 (+5.3%) | +848 | -918 | -450 | +300 |
| MCD-4 | price_-10% | executed | +2,891 (+11.2%) | +1,792 | -1,942 | -949 | +632 |
| MCD-4 | advertising_home_500 | executed | +931 (+3.6%) | +77 | -559 | -373 | -254 |
| MCD-4 | quality_1000 | executed | +328 (+1.3%) | -797 | -220 | -108 | -928 |
| MCD-4 | hours_+2 | executed | +761 (+3.0%) | -778 | -511 | -250 | -1,083 |
| MCD-4 | contract_home_min | executed | +3,279 (+12.7%) | +2,033 | -2,341 | -1,562 | +644 |
| MCD-5 | price_-5% | executed | +1,446 (+5.2%) | +867 | -960 | -486 | +283 |
| MCD-5 | price_-10% | executed | +10 (+0.0%) | +6 | -2,028 | +2,019 | -1,229 |
| MCD-5 | advertising_home_500 | executed | +1,616 (+5.8%) | +470 | -980 | -636 | -128 |
| MCD-5 | quality_1000 | executed | +315 (+1.1%) | -811 | -209 | -106 | -938 |
| MCD-5 | hours_+2 | executed | +805 (+2.9%) | -767 | -534 | -271 | -1,092 |
| MCD-5 | contract_home_min | executed | +1,603 (+5.8%) | +962 | -3,849 | +745 | -1,387 |

### distance_decay = 0.7

Influence matrix of a 10% price cut: row = actor, column = revenue change of that store in % of its baseline (the actor's own cell is its gain).

| actor \ affected | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 | outside option | actor profit change |
|---|---|---|---|---|---|---|---|
| MCD-1 (North) | **+11.6%** | -2.5% | -1.9% | -1.9% | -2.5% | -1,093 | +2,097 |
| MCD-2 (East) | -2.5% | **+6.9%** | -2.5% | -1.9% | -1.8% | +272 | +1,276 |
| MCD-3 (South) | -1.5% | -2.0% | **+12.2%** | -2.1% | -1.5% | -870 | +1,594 |
| MCD-4 (West) | -1.7% | -1.6% | -2.2% | **+11.9%** | -2.2% | -949 | +1,893 |
| MCD-5 (Central) | -2.3% | -1.7% | -1.7% | -2.4% | **+3.0%** | +1,371 | +481 |

| store | home share | rival loss ratio | max rival impact | two most affected | neighbours first |
|---|---|---|---|---|---|
| MCD-1 (North) | 38% | 0.6819 | -2.5% | MCD-2, MCD-5 | yes |
| MCD-2 (East) | 44% | 1.1341 | -2.5% | MCD-1, MCD-3 | yes |
| MCD-3 (South) | 40% | 0.6943 | -2.1% | MCD-2, MCD-4 | yes |
| MCD-4 (West) | 42% | 0.689 | -2.2% | MCD-5, MCD-3 | yes |
| MCD-5 (Central) | 51% | 2.7108 | -2.4% | MCD-1, MCD-4 | yes |

All moves (actor revenue / profit change this month; rivals' total revenue change):

| actor | move | status | actor revenue | actor profit | rivals total | outside | town profit |
|---|---|---|---|---|---|---|---|
| MCD-1 | price_-5% | executed | +1,638 (+5.5%) | +999 | -1,117 | -522 | +323 |
| MCD-1 | price_-10% | executed | +3,438 (+11.6%) | +2,097 | -2,344 | -1,093 | +677 |
| MCD-1 | advertising_home_500 | executed | +408 (+1.4%) | -251 | -252 | -156 | -405 |
| MCD-1 | quality_1000 | executed | +363 (+1.2%) | -779 | -247 | -116 | -928 |
| MCD-1 | hours_+2 | executed | +904 (+3.1%) | -1,324 | -616 | -288 | -1,697 |
| MCD-1 | contract_home_min | executed | +2,880 (+9.8%) | +1,757 | -2,100 | -1,300 | +479 |
| MCD-2 | price_-5% | executed | +1,613 (+5.5%) | +1,016 | -1,094 | -518 | +363 |
| MCD-2 | price_-10% | executed | +2,025 (+6.9%) | +1,276 | -2,297 | +272 | -95 |
| MCD-2 | advertising_home_500 | executed | +848 (+2.9%) | +34 | -525 | -323 | -278 |
| MCD-2 | quality_1000 | executed | +404 (+1.4%) | -746 | -274 | -130 | -909 |
| MCD-2 | hours_+2 | executed | +890 (+3.0%) | -898 | -604 | -286 | -1,258 |
| MCD-2 | contract_home_min | executed | +3,344 (+11.4%) | +2,107 | -2,684 | -1,650 | +510 |
| MCD-3 | price_-5% | executed | +1,353 (+5.8%) | +758 | -939 | -414 | +179 |
| MCD-3 | price_-10% | executed | +2,846 (+12.2%) | +1,594 | -1,976 | -870 | +375 |
| MCD-3 | advertising_home_500 | executed | +543 (+2.3%) | -196 | -348 | -194 | -412 |
| MCD-3 | quality_1000 | executed | +262 (+1.1%) | -853 | -182 | -80 | -965 |
| MCD-3 | hours_+2 | executed | +746 (+3.2%) | -1,249 | -517 | -228 | -1,568 |
| MCD-3 | contract_home_min | executed | +2,868 (+12.3%) | +1,606 | -2,148 | -1,200 | +277 |
| MCD-4 | price_-5% | executed | +1,441 (+5.6%) | +893 | -992 | -449 | +299 |
| MCD-4 | price_-10% | executed | +3,053 (+11.9%) | +1,893 | -2,103 | -949 | +632 |
| MCD-4 | advertising_home_500 | executed | +860 (+3.4%) | +33 | -547 | -313 | -293 |
| MCD-4 | quality_1000 | executed | +345 (+1.4%) | -786 | -237 | -107 | -929 |
| MCD-4 | hours_+2 | executed | +801 (+3.1%) | -753 | -551 | -249 | -1,084 |
| MCD-4 | contract_home_min | executed | +3,670 (+14.3%) | +2,275 | -2,733 | -1,562 | +649 |
| MCD-5 | price_-5% | executed | +1,499 (+5.5%) | +900 | -1,026 | -474 | +276 |
| MCD-5 | price_-10% | executed | +801 (+3.0%) | +481 | -2,173 | +1,371 | -840 |
| MCD-5 | advertising_home_500 | executed | +1,491 (+5.5%) | +395 | -955 | -536 | -187 |
| MCD-5 | quality_1000 | executed | +326 (+1.2%) | -805 | -223 | -103 | -940 |
| MCD-5 | hours_+2 | executed | +834 (+3.1%) | -750 | -570 | -263 | -1,097 |
| MCD-5 | contract_home_min | executed | +2,395 (+8.9%) | +1,437 | -4,450 | +555 | -1,275 |

### distance_decay = 0.45

Influence matrix of a 10% price cut: row = actor, column = revenue change of that store in % of its baseline (the actor's own cell is its gain).

| actor \ affected | MCD-1 | MCD-2 | MCD-3 | MCD-4 | MCD-5 | outside option | actor profit change |
|---|---|---|---|---|---|---|---|
| MCD-1 (North) | **+12.1%** | -2.5% | -2.2% | -2.2% | -2.5% | -1,110 | +2,198 |
| MCD-2 (East) | -2.5% | **+5.9%** | -2.5% | -2.2% | -2.2% | +710 | +1,106 |
| MCD-3 (South) | -1.8% | -2.0% | **+12.6%** | -2.0% | -1.8% | -884 | +1,674 |
| MCD-4 (West) | -1.9% | -1.9% | -2.2% | **+12.4%** | -2.2% | -949 | +1,965 |
| MCD-5 (Central) | -2.2% | -1.9% | -1.9% | -2.2% | **+5.8%** | +728 | +922 |

| store | home share | rival loss ratio | max rival impact | two most affected | neighbours first |
|---|---|---|---|---|---|
| MCD-1 (North) | 31% | 0.6921 | -2.5% | MCD-2, MCD-5 | yes |
| MCD-2 (East) | 36% | 1.4044 | -2.5% | MCD-1, MCD-3 | yes |
| MCD-3 (South) | 31% | 0.7043 | -2.0% | MCD-2, MCD-1 | no |
| MCD-4 (West) | 34% | 0.7006 | -2.2% | MCD-5, MCD-1 | no |
| MCD-5 (Central) | 42% | 1.4738 | -2.2% | MCD-1, MCD-4 | yes |

All moves (actor revenue / profit change this month; rivals' total revenue change):

| actor | move | status | actor revenue | actor profit | rivals total | outside | town profit |
|---|---|---|---|---|---|---|---|
| MCD-1 | price_-5% | executed | +1,715 (+5.7%) | +1,046 | -1,187 | -528 | +328 |
| MCD-1 | price_-10% | executed | +3,604 (+12.1%) | +2,198 | -2,494 | -1,110 | +689 |
| MCD-1 | advertising_home_500 | executed | +369 (+1.2%) | -275 | -240 | -129 | -421 |
| MCD-1 | quality_1000 | executed | +380 (+1.3%) | -768 | -263 | -117 | -927 |
| MCD-1 | hours_+2 | executed | +945 (+3.2%) | -1,298 | -654 | -291 | -1,694 |
| MCD-1 | contract_home_min | executed | +3,197 (+10.7%) | +1,950 | -2,417 | -1,300 | +483 |
| MCD-2 | price_-5% | executed | +1,698 (+5.7%) | +1,070 | -1,173 | -524 | +368 |
| MCD-2 | price_-10% | executed | +1,756 (+5.9%) | +1,106 | -2,466 | +710 | -368 |
| MCD-2 | advertising_home_500 | executed | +767 (+2.6%) | -17 | -500 | -267 | -315 |
| MCD-2 | quality_1000 | executed | +424 (+1.4%) | -733 | -293 | -131 | -908 |
| MCD-2 | hours_+2 | executed | +936 (+3.2%) | -869 | -647 | -289 | -1,255 |
| MCD-2 | contract_home_min | executed | +3,747 (+12.6%) | +2,361 | -3,087 | -1,650 | +521 |
| MCD-3 | price_-5% | executed | +1,419 (+6.0%) | +795 | -999 | -420 | +179 |
| MCD-3 | price_-10% | executed | +2,989 (+12.6%) | +1,674 | -2,106 | -884 | +377 |
| MCD-3 | advertising_home_500 | executed | +476 (+2.0%) | -233 | -319 | -157 | -430 |
| MCD-3 | quality_1000 | executed | +274 (+1.2%) | -846 | -193 | -81 | -965 |
| MCD-3 | hours_+2 | executed | +781 (+3.3%) | -1,229 | -550 | -231 | -1,568 |
| MCD-3 | contract_home_min | executed | +3,151 (+13.3%) | +1,764 | -2,431 | -1,200 | +263 |
| MCD-4 | price_-5% | executed | +1,493 (+5.9%) | +926 | -1,046 | -447 | +297 |
| MCD-4 | price_-10% | executed | +3,169 (+12.4%) | +1,965 | -2,220 | -949 | +631 |
| MCD-4 | advertising_home_500 | executed | +758 (+3.0%) | -30 | -505 | -253 | -332 |
| MCD-4 | quality_1000 | executed | +357 (+1.4%) | -779 | -250 | -107 | -929 |
| MCD-4 | hours_+2 | executed | +829 (+3.3%) | -736 | -581 | -248 | -1,085 |
| MCD-4 | contract_home_min | executed | +4,056 (+15.9%) | +2,515 | -3,118 | -1,562 | +651 |
| MCD-5 | price_-5% | executed | +1,530 (+5.8%) | +918 | -1,068 | -462 | +269 |
| MCD-5 | price_-10% | executed | +1,538 (+5.8%) | +922 | -2,266 | +728 | -454 |
| MCD-5 | advertising_home_500 | executed | +1,317 (+5.0%) | +290 | -881 | -437 | -245 |
| MCD-5 | quality_1000 | executed | +332 (+1.3%) | -801 | -232 | -100 | -942 |
| MCD-5 | hours_+2 | executed | +850 (+3.2%) | -740 | -593 | -257 | -1,100 |
| MCD-5 | contract_home_min | executed | +3,131 (+11.9%) | +1,879 | -5,040 | +408 | -1,188 |

