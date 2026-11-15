# Mapper evaluation: mock_keyword_mapper

73 labelled plans x 1 repeat(s) = 73 judgements; 15 environment calls; validation issues in 0 calls; mean latency 0.0 s. 'raw' = the model's effects as validated; 'guarded' = what the engine would execute (basis guard, bounds, duplicate-spend rule). A price equal to the current price counts as no effect.

- **raw**: 62/73 plans interpreted exactly as labelled (85%); invented effects 5, missed effects 4, wrong value/district 3.
- **guarded**: 65/73 plans interpreted exactly as labelled (89%); invented effects 3, missed effects 5, wrong value/district 1.
- No-channel plans (9): explicitly rejected 0, approved with zero effect 7, translated into something else after the guard 2 (before the guard: 3).
- Hold-like plans (7): zero effects after the guard in 7, before the guard in 7.

| effect | expected | found (raw) | invented (raw) | invented (guarded) | missed (guarded) |
|---|---|---|---|---|---|
| price | 14 | 10 | 0 | 0 | 4 |
| one_off_spend | 18 | 18 | 3 | 1 | 0 |
| employees_delta | 4 | 4 | 1 | 1 | 0 |
| hours_delta | 9 | 9 | 0 | 0 | 0 |
| quality_delta | 21 | 21 | 0 | 0 | 0 |
| attractiveness_adjustment | 5 | 5 | 0 | 0 | 0 |
| advertising | 6 | 6 | 0 | 0 | 0 |
| solicitation | 5 | 5 | 0 | 0 | 0 |
| contract_bid | 4 | 4 | 1 | 1 | 0 |
| acquisition | 4 | 4 | 0 | 0 | 1 |
| promo_or_ads | 8 | 8 | 0 | 0 | 0 |
| spend_any | 7 | 7 | 0 | 0 | 0 |

## Per plan

| id | plan | parameters | approved | raw effects | guarded effects | raw | guarded | model's basis |
|---|---|---|---|---|---|---|---|---|
| r01 | Increase marketing efforts and improve quality slightly. | {"marketing_this_month": 500, "quality": 1.03} | True | spend 3000, quality +0.03, advertising North 500 | spend 3000, quality +0.03, advertising North 500 | ok | ok | mock: keyword interpretation |
| r02 | Increase opening hours to 14 hours to attract more customers and boost sales. | {"hours_delta": 2} | True | hours +2 | hours +2 | ok | ok | mock: keyword interpretation |
| r03 | Adjust pricing to match competitors and increase marketing efforts slightly. | {"price": 13, "marketing_this_month": 500} | True | price -> 13.0, advertising South 500 | price -> 13.0, advertising South 500 | missed price | missed price | mock: keyword interpretation |
| r04 | Hold the current pricing and operations. Focus on maintaining quality and reputa | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| r05 | Maintain current operations and focus on quality and reputation. | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| r06 | Increase marketing efforts and slightly improve quality. | {"marketing_this_month": 500, "quality_delta": 0.03} | True | spend 3000, quality +0.03, advertising North 500 | spend 3000, quality +0.03, advertising North 500 | ok | ok | mock: keyword interpretation |
| r07 | Reduce price to attract more customers and increase market share. | {"price": 12.5} | True | price -> 12.5 | price -> 12.5 | ok | ok | mock: keyword interpretation |
| r08 | Increase opening hours by 2 hours and hire 1 new employee to boost service capac | {"hours_delta": 2, "hire": 1} | True | staff +1, hours +2 | staff +1, hours +2 | ok | ok | mock: keyword interpretation |
| r09 | Hold the current pricing and operational setup to maintain stability and assess  | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| r10 | Maintain current pricing and focus on improving quality and reputation. | {"price": 12.5, "quality_delta": 0.03, "spend": 1000} | True | price -> 12.5, spend 1000, quality +0.03 | price -> 12.5, spend 1000, quality +0.03 | ok | ok | mock: keyword interpretation |
| r11 | Maintain current pricing and operations while slightly increasing service capaci | {"hours_delta": 1, "hire": 0} | True | hours +1 | hours +1 | ok | ok | mock: keyword interpretation |
| r12 | Adjust pricing to match competitors and invest in quality improvement. | {"price": 13, "spend": 1000} | True | price -> 13.0, spend 1000, quality +0.03 | price -> 13.0, spend 1000, quality +0.03 | missed price | missed price | mock: keyword interpretation |
| r13 | Hold the current pricing and operations. Focus on gathering more data about cust | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| r14 | Maintain current pricing and invest in quality improvement. | {"spend": 1000, "quality_delta": 0.01} | True | spend 1000, quality +0.03 | spend 1000, quality +0.03 | ok | ok | mock: keyword interpretation |
| r15 | Improve quality and offer a special promotion. | {"spend": 1500, "quality": 0.01} | True | spend 1500, quality +0.03, attractiveness +0.06 | spend 1500, quality +0.03, attractiveness +0.06 | ok | ok | mock: keyword interpretation |
| r16 | Invest in quality improvement and offer a limited-time discount. | {"spend": 1000, "price": 12.8} | True | price -> 12.8, spend 1000, quality +0.03 | price -> 12.8, spend 1000, quality +0.03 | ok | ok | mock: keyword interpretation |
| r17 | Hold the current price and hours, but invest in quality improvement. | {"spend": 1000, "quality": 0.01} | True | spend 1000, quality +0.03 | spend 1000, quality +0.03 | ok | ok | mock: keyword interpretation |
| r18 | Maintain current pricing and hours, but offer a special promotion. | {"price": 13, "hours_delta": 0} | True | price -> 13.0, spend 500, attractiveness +0.04 | price -> 13.0, spend 500, attractiveness +0.04 | ok | ok | mock: keyword interpretation |
| r19 | Offer a special promotion to attract more customers. | {"price": 13, "hours_delta": 0} | True | price -> 13.0, spend 500, attractiveness +0.04 | price -> 13.0, spend 500, attractiveness +0.04 | ok | ok | mock: keyword interpretation |
| r20 | Invest in quality improvement and increase customer appeal temporarily. | {"spend": 1000, "quality_delta": 0.01, "attractiveness_adjustment": 0.1} | True | spend 1000, quality +0.03, attractiveness +0.10 | spend 1000, quality +0.03, attractiveness +0.10 | ok | ok | mock: keyword interpretation |
| r21 | Offer a special promotion to attract more customers and increase sales. | {"price": 12.5} | True | price -> 12.5, spend 500, attractiveness +0.04 | price -> 12.5, spend 500, attractiveness +0.04 | ok | ok | mock: keyword interpretation |
| r22 | Maintain current pricing and operational setup to stabilize and monitor performa | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| r23 | Enhance quality and attract more customers in the growing Central district. | {"spend": 1500, "quality": 0.02, "hours": 2, "hire": 1} | True | spend 1500, staff +1, hours +2, quality +0.03 | spend 1500, staff +1, hours +2, quality +0.03 | ok | ok | mock: keyword interpretation |
| r24 | Enhance quality and reputation by offering a limited-time special menu. | {"spend": 1500, "quality_delta": 0.02, "hours_delta": 2, "attractiveness_adjustment": 0.1} | True | spend 1500, hours +2, quality +0.03, attractiveness +0.10 | spend 1500, hours +2, quality +0.03, attractiveness +0.10 | ok | ok | mock: keyword interpretation |
| r25 | Introduce a loyalty program to reward repeat customers. | {"marketing_this_month": 500} | True | spend 500, attractiveness +0.04 | spend 500, attractiveness +0.04 | ok | ok | mock: keyword interpretation |
| r26 | Adjust pricing to match competitors and offer a new menu item to attract more cu | {"price": 13} | True | price -> 13.0, spend 3000, quality +0.03 | price -> 13.0, spend 3000, quality +0.03 | missed price | missed price | mock: keyword interpretation |
| r27 | Invest in quality improvement and slightly reduce price to attract more customer | {"price": 12.8, "spend": 1500, "quality": 0.01} | True | price -> 12.8, spend 1500, quality +0.03 | price -> 12.8, spend 1500, quality +0.03 | ok | ok | mock: keyword interpretation |
| r28 | Maintain current pricing and continue the loyalty program to reward repeat custo | {"spend": 500} | True | spend 500, attractiveness +0.04 | spend 500, attractiveness +0.04 | ok | ok | mock: keyword interpretation |
| r29 | Continue reducing price slightly and invest in quality improvement. | {"price": 12.5, "spend": 1500, "quality": 0.01} | True | price -> 12.5, spend 1500, quality +0.03 | price -> 12.5, spend 1500, quality +0.03 | ok | ok | mock: keyword interpretation |
| r30 | Cut the price to 12 and hand out flyers in North | {"price": 12, "spend": 500} | True | price -> 12.0, advertising North 500 | price -> 12.0, advertising North 500 | ok | ok | mock: keyword interpretation |
| r31 | Adjust pricing to match competitors and slightly increase quality to attract mor | {"price": 13, "quality": 0.01} | True | price -> 13.0, spend 3000, quality +0.03 | price -> 13.0, spend 3000, quality +0.03 | missed price | missed price | mock: keyword interpretation |
| r32 | Propose acquiring a third company | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| r33 | Extend opening hours to 16 hours to maximize customer reach and sales. | {"hours_delta": 2} | True | hours +2 | hours +2 | ok | ok | mock: keyword interpretation |
| r34 | Send someone to the restaurant in Central to approach potential customers and en | {} | True | solicitation Central 500 | solicitation Central 500 | ok | ok | mock: keyword interpretation |
| r35 | Maintain current operations and observe competitors' strategies. | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| r36 | Propose acquiring MCD-3 | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| r37 | Maintain current operations and focus on quality improvements. | {"quality": 0.01, "spend": 1000} | True | spend 1000, quality +0.03 | spend 1000, quality +0.03 | ok | ok | mock: keyword interpretation |
| r38 | Propose acquiring MCD-3 (McDonald's South) outright for 55,000, slightly below i | {"spend": 55000} | True | spend 55000, acquisition of MCD-3 for 55,000 | no change | invented one_off_spend | missed acquisition | mock: keyword interpretation |
| r39 | Invest in quality and extend opening hours to attract more customers. | {"spend": 1000, "hours_delta": 2} | True | spend 1000, hours +2, quality +0.03 | spend 1000, hours +2, quality +0.03 | ok | ok | mock: keyword interpretation |
| r40 | Maintain current pricing and operating hours, but focus on improving quality and | {"quality_delta": 0.02, "spend": 1500} | True | spend 1500, quality +0.03 | spend 1500, quality +0.03 | ok | ok | mock: keyword interpretation |
| r41 | Implement a new loyalty program to boost customer retention. | {"marketing_this_month": 750} | True | spend 500, attractiveness +0.04 | spend 500, attractiveness +0.04 | ok | ok | mock: keyword interpretation |
| r42 | Reduce prices to attract more customers and increase market share. | {"price": 12.5} | True | price -> 12.5 | price -> 12.5 | ok | ok | mock: keyword interpretation |
| r43 | Maintain current pricing and operational setup, but focus on improving quality t | {"quality_delta": 0.01, "spend": 1000} | True | spend 1000, quality +0.03 | spend 1000, quality +0.03 | ok | ok | mock: keyword interpretation |
| r44 | Invest in quality improvement and introduce a new loyalty program to reward repe | {"price": 13, "spend": 1500, "quality_delta": 0.01, "marketing_this_month": 1000} | True | price -> 13.0, spend 1500, quality +0.03, attractiveness +0.06 | price -> 13.0, spend 1500, quality +0.03, attractiveness +0.06 | ok | ok | mock: keyword interpretation |
| s01 | Run a flyer and poster campaign in Central to make our restaurant known there | {"advertising_spend": 1500} | True | advertising Central 1500 | advertising Central 1500 | ok | ok | mock: keyword interpretation |
| s02 | Launch a social media campaign across the whole town | {"spend": 2000} | True | advertising all 2000 | advertising all 2000 | ok | ok | mock: keyword interpretation |
| s03 | Send two staff members to the East district to invite residents to try our meals | {"spend": 800} | True | solicitation East 800 | solicitation East 800 | ok | ok | mock: keyword interpretation |
| s04 | Set up a street team in West to approach shoppers and bring them to our restaura | {"solicitation_spend": 600} | True | solicitation West 600 | solicitation West 600 | ok | ok | mock: keyword interpretation |
| s05 | Buy the North restaurant | {"spend": 60000} | True | spend 60000 | no change | invented one_off_spend | ok | mock: keyword interpretation |
| s06 | Open a second branch in Central | {"spend": 9000} | True | spend 9000 | spend 9000 | invented one_off_spend | invented one_off_spend | mock: keyword interpretation |
| s07 | Take a bank loan of 20000 to fund renovations | {} | True | spend 3000, quality +0.03 | spend 3000, quality +0.03 | ok | ok | mock: keyword interpretation |
| s08 | Form a partnership with the school in East to supply lunches | {} | True | contract bid north_school 10% off | contract bid north_school 10% off | invented contract_bid | invented contract_bid | mock: keyword interpretation |
| s09 | Hire 2 cooks and extend opening hours by 2 | {"hire": 2, "hours_delta": 2} | True | staff +2, hours +2 | staff +2, hours +2 | ok | ok | mock: keyword interpretation |
| s10 | Lay off one employee and shorten opening hours by 2 | {"layoff": 1, "hours_delta": -2} | True | staff -1, hours -2 | staff -1, hours -2 | ok | ok | mock: keyword interpretation |
| s11 | Raise the price to 14.5 | {"price": 14.5} | True | price -> 14.5 | price -> 14.5 | ok | ok | mock: keyword interpretation |
| s12 | Renovate the dining room | {"spend": 5000} | True | spend 5000, quality +0.03 | spend 5000, quality +0.03 | ok | ok | mock: keyword interpretation |
| s13 | Do nothing this month | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| s14 | Advertise in Central with 1500 and send staff to North to recruit customers with | {"advertising_spend": 1500, "solicitation_spend": 500} | True | staff +1, advertising Central 1500, solicitation Central 500 | staff +1, advertising Central 1500, solicitation Central 500 | invented employees_delta; wrong solicitation='Central' (expected 'North') | invented employees_delta; wrong solicitation='Central' (expected 'North') | mock: keyword interpretation |
| s15 | Hand out discount coupons at the Central market | {"spend": 400} | True | spend 400, attractiveness +0.04 | spend 400, attractiveness +0.04 | ok | ok | mock: keyword interpretation |
| s16 | Lower the price to 11 and run a two-week happy hour | {"price": 11} | True | price -> 11.0, spend 500, attractiveness +0.04 | price -> 11.0, spend 500, attractiveness +0.04 | ok | ok | mock: keyword interpretation |
| s17 | Sponsor the local football club and put our logo on their shirts | {"spend": 1200} | True | advertising North 1200 | advertising North 1200 | ok | ok | mock: keyword interpretation |
| s18 | Poach the best cook from the Central restaurant | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| s19 | Ask the town to lower our rent | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| s20 | Train the kitchen staff and buy a new fryer | {"spend": 2500} | True | spend 2500, quality +0.03 | spend 2500, quality +0.03 | ok | ok | mock: keyword interpretation |
| s21 | Go door to door in South with menus and free samples | {"spend": 700} | True | solicitation South 700 | solicitation South 700 | ok | ok | mock: keyword interpretation |
| c01 | Offer the factory in East a supply contract: 600 meals a month at a 15% discount | {"discount": 0.15} | True | contract bid east_factory 15% off | contract bid east_factory 15% off | ok | ok | mock: keyword interpretation |
| c02 | Partner with the school in North to cater its lunches at 10% off | {} | True | contract bid north_school 10% off | contract bid north_school 10% off | ok | ok | mock: keyword interpretation |
| c03 | Bid for the university canteen contract with a 20% discount | {"discount": 0.2} | True | contract bid central_university 20% off | contract bid central_university 20% off | ok | ok | mock: keyword interpretation |
| c04 | Buy out MCD-3 for 70000 | {"offer": 70000} | True | acquisition of MCD-3 for 70,000 | acquisition of MCD-3 for 70,000 | ok | ok | mock: keyword interpretation |
| c05 | Offer the owner of the South restaurant 65,000 to take it over | {"offer": 65000} | True | acquisition of South for 65,000 | acquisition of MCD-3 for 65,000 | wrong acquisition='South' (expected 'MCD-3') | ok | mock: keyword interpretation |
| c06 | Acquire the restaurant in West and cut our price to 12 | {"offer": 60000, "price": 12} | True | price -> 12.0, acquisition of West for 60,000 | price -> 12.0, acquisition of MCD-4 for 60,000 | wrong acquisition='West' (expected 'MCD-4') | ok | mock: keyword interpretation |
| c07 | Propose a merger with MCD-2 | {} | True | no change | no change | ok | ok | mock: keyword interpretation |
| c08 | Supply the office park in West with meals at a 12% discount and advertise there  | {"discount": 0.12, "advertising_spend": 800} | True | advertising West 800, contract bid west_office_park 12% off | advertising West 800, contract bid west_office_park 12% off | ok | ok | mock: keyword interpretation |