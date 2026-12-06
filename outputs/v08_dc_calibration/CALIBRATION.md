# Real-place calibration: dc_foggy_dupont_2025

World: central Washington, DC, between the George Washington University campus and Dupont Circle. Population (people who eat in the area) 79,100; budget_per_person 14.595956; outside option share at the start 0.6; hours model dayparts; 30 operating days; wage per FTE per month 3,795.

## 1. Month-1 hold: targets vs. achieved

| store | window | FTE | price | revenue target | revenue M1 | error | meals/month | capacity use | wages (share) | occupancy (share) | utilities (share) | food+pack (share) | other (share) | margin | reported chain margin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| McDonald's (1916 M St NW) | 00-24 | 18 | 11.0 | 330,500 | 330,488 | -0.0% | 30,044 | 0.85 | 101,231 (30.6%) | 33,050 (10.0%) | 9,900 (3.0%) | 101,129 (30.6%) | 42,963 (13.0%) | 12.8% | - |
| Chipotle Mexican Grill (2000 Pennsylvania Ave NW) | 11-23 | 18 | 17.0 | 267,750 | 267,764 | +0.0% | 15,751 | 0.85 | 67,099 (25.1%) | 13,388 (5.0%) | 6,696 (2.5%) | 79,794 (29.8%) | 30,525 (11.4%) | 26.2% | - |
| Shake Shack (Dupont Circle) | 10-00 | 23 | 19.0 | 329,333 | 329,349 | +0.0% | 17,334 | 0.85 | 92,445 (28.1%) | 25,359 (7.7%) | 8,232 (2.5%) | 92,876 (28.2%) | 40,510 (12.3%) | 21.2% | - |
| CAVA (1222 Connecticut Ave NW) | 11-22 | 17 | 15.5 | 238,750 | 238,767 | +0.0% | 15,404 | 0.85 | 61,083 (25.6%) | 17,429 (7.3%) | 5,973 (2.5%) | 69,959 (29.3%) | 23,877 (10.0%) | 25.3% | - |
| Domino's Pizza (2029 K St NW) | 10-00 | 9 | 27.0 | 114,690 | 114,701 | +0.0% | 4,248 | 0.85 | 36,567 (31.9%) | 6,881 (6.0%) | 2,293 (2.0%) | 36,704 (32.0%) | 17,205 (15.0%) | 13.1% | - |

## 2. Calibrated parameters

| store | brand_appeal | meals per FTE per day | awareness (home) | quality |
|---|---|---|---|---|
| McDonald's (1916 M St NW) | 0.9125 | 44.171 | 0.97 | 1.0 |
| Chipotle Mexican Grill (2000 Pennsylvania Ave NW) | 1.1621 | 34.933 | 0.97 | 1.08 |
| Shake Shack (Dupont Circle) | 1.3963 | 27.904 | 0.95 | 1.25 |
| CAVA (1222 Connecticut Ave NW) | 1.1852 | 37.529 | 0.95 | 1.18 |
| Domino's Pizza (2029 K St NW) | 0.5698 | 17.288 | 0.92 | 0.95 |

## 3. Hold baseline, 12 months (every store holds; no environment shocks)

| store | revenue M1 | revenue M12 | cumulative net profit | cash end | reputation end | meals turned away (total) |
|---|---|---|---|---|---|---|
| McDonald's (1916 M St NW) | 330,488 | 330,488 | 506,567 | 1,006,567 | 1.000 | 0 |
| Chipotle Mexican Grill (2000 Pennsylvania Ave NW) | 267,764 | 267,764 | 843,149 | 1,243,149 | 1.000 | 0 |
| Shake Shack (Dupont Circle) | 329,349 | 329,349 | 839,122 | 1,334,122 | 1.000 | 0 |
| CAVA (1222 Connecticut Ave NW) | 238,767 | 238,767 | 725,360 | 1,085,360 | 1.000 | 0 |
| Domino's Pizza (2029 K St NW) | 114,701 | 114,701 | 180,606 | 352,606 | 1.000 | 0 |

Town (five stores) cumulative net profit over 12 months: 3,094,804.

## 4. Monthly net profit matrix

| month | McDonald's (1916 M St NW) | Chipotle Mexican Grill (2000 Pennsylvania Ave NW) | Shake Shack (Dupont Circle) | CAVA (1222 Connecticut Ave NW) | Domino's Pizza (2029 K St NW) |
|---|---|---|---|---|---|
| 1 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 2 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 3 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 4 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 5 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 6 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 7 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 8 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 9 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 10 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 11 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
| 12 | 42,214 | 70,262 | 69,927 | 60,447 | 15,050 |
