# Mapper evaluation: Qwen_Qwen2.5-7B-Instruct_rescored

73 labelled plans x 1 repeat(s) = 73 judgements; 15 environment calls; validation issues in 1 calls. 'raw' = the model's effects as validated; 'guarded' = what the engine would execute (basis guard, bounds, duplicate-spend rule). A price equal to the current price counts as no effect.

- **raw**: 42/73 plans interpreted exactly as labelled (58%); invented effects 23, missed effects 19, wrong value/district 0.
- **guarded**: 52/73 plans interpreted exactly as labelled (71%); invented effects 9, missed effects 20, wrong value/district 0.
- No-channel plans (9): explicitly rejected 6, approved with zero effect 2, translated into something else after the guard 1 (before the guard: 2).
- Hold-like plans (7): zero effects after the guard in 7, before the guard in 7.

| effect | expected | found (raw) | invented (raw) | invented (guarded) | missed (guarded) |
|---|---|---|---|---|---|
| price | 14 | 10 | 0 | 0 | 4 |
| one_off_spend | 18 | 18 | 13 | 4 | 0 |
| employees_delta | 4 | 4 | 0 | 0 | 0 |
| hours_delta | 9 | 9 | 1 | 1 | 0 |
| quality_delta | 21 | 19 | 2 | 0 | 5 |
| attractiveness_adjustment | 5 | 3 | 6 | 3 | 2 |
| advertising | 6 | 5 | 0 | 0 | 1 |
| solicitation | 5 | 5 | 0 | 0 | 0 |
| contract_bid | 4 | 4 | 1 | 1 | 0 |
| acquisition | 4 | 1 | 0 | 0 | 0 |
| promo_or_ads | 8 | 1 | 0 | 0 | 8 |
| spend_any | 7 | 7 | 0 | 0 | 0 |

## Per plan

| id | plan | parameters | approved | raw effects | guarded effects | raw | guarded | model's basis |
|---|---|---|---|---|---|---|---|---|
| r01 | Increase marketing efforts and improve quality slightly. | {"marketing_this_month": 500, "quality": 1.03} | True | spend 500, quality +0.03 | spend 500 | missed promo_or_ads | missed promo_or_ads,quality_delta | Increase marketing efforts and improve quality slightly. |
| r02 | Increase opening hours to 14 hours to attract more customers and boost sales. | {"hours_delta": 2} | True | hours +2 | hours +2 | ok | ok | Increase opening hours to 14 hours to attract more customers and boost sales. |
| r03 | Adjust pricing to match competitors and increase marketing efforts slightly. | {"price": 13, "marketing_this_month": 500} | True | price -> 13.0, spend 500 | price -> 13.0, spend 500 | missed promo_or_ads,price | missed promo_or_ads,price | Adjust pricing to match competitors and increase marketing efforts slightly. |
| r04 | Hold the current pricing and operations. Focus on maintaining quality and reputa | {} | True | no change | no change | ok | ok | Hold the current pricing and operations. Focus on maintaining quality and reputa |
| r05 | Maintain current operations and focus on quality and reputation. | {} | True | no change | no change | ok | ok | Maintain current operations and focus on quality and reputation. |
| r06 | Increase marketing efforts and slightly improve quality. | {"marketing_this_month": 500, "quality_delta": 0.03} | True | spend 500, quality +0.03 | spend 500 | missed promo_or_ads | missed promo_or_ads,quality_delta | Increase marketing efforts and slightly improve quality. |
| r07 | Reduce price to attract more customers and increase market share. | {"price": 12.5} | True | price -> 12.5 | price -> 12.5 | ok | ok | Reduce price to attract more customers and increase market share. |
| r08 | Increase opening hours by 2 hours and hire 1 new employee to boost service capac | {"hours_delta": 2, "hire": 1} | True | staff +1, hours +2 | staff +1, hours +2 | ok | ok | Increase opening hours by 2 hours and hire 1 new employee |
| r09 | Hold the current pricing and operational setup to maintain stability and assess  | {} | True | no change | no change | ok | ok | Hold the current pricing and operational setup |
| r10 | Maintain current pricing and focus on improving quality and reputation. | {"price": 12.5, "quality_delta": 0.03, "spend": 1000} | True | price -> 12.5, spend 1000, quality +0.03 | price -> 12.5, spend 1000, quality +0.03 | ok | ok | Maintain current pricing and focus on improving quality and reputation. |
| r11 | Maintain current pricing and operations while slightly increasing service capaci | {"hours_delta": 1, "hire": 0} | True | hours +1 | hours +1 | ok | ok | Maintain current pricing and operations while slightly increasing service capaci |
| r12 | Adjust pricing to match competitors and invest in quality improvement. | {"price": 13, "spend": 1000} | True | spend 1000, quality +0.01 | spend 1000, quality +0.01 | missed price | missed price | Adjust pricing to match competitors and invest in quality improvement. |
| r13 | Hold the current pricing and operations. Focus on gathering more data about cust | {} | True | no change | no change | ok | ok | Hold the current pricing and operations. Focus on gathering more data about cust |
| r14 | Maintain current pricing and invest in quality improvement. | {"spend": 1000, "quality_delta": 0.01} | True | spend 1000, quality +0.01 | spend 1000, quality +0.01 | ok | ok | Maintain current pricing and invest in quality improvement. |
| r15 | Improve quality and offer a special promotion. | {"spend": 1500, "quality": 0.01} | True | spend 1500, attractiveness +0.01 | spend 1500, attractiveness +0.01 | missed quality_delta | missed quality_delta | Improve quality and offer a special promotion. |
| r16 | Invest in quality improvement and offer a limited-time discount. | {"spend": 1000, "price": 12.8} | True | price -> 12.8, spend 1000, quality +0.01, attractiveness +0.10 | price -> 12.8, spend 1000, quality +0.01, attractiveness +0.10 | ok | ok | eval |
| r17 | Hold the current price and hours, but invest in quality improvement. | {"spend": 1000, "quality": 0.01} | True | price -> 13.0, spend 1000, quality +0.01 | price -> 13.0, spend 1000, quality +0.01 | ok | ok | eval |
| r18 | Maintain current pricing and hours, but offer a special promotion. | {"price": 13, "hours_delta": 0} | True | price -> 13.0 | price -> 13.0 | missed attractiveness_adjustment | missed attractiveness_adjustment | eval |
| r19 | Offer a special promotion to attract more customers. | {"price": 13, "hours_delta": 0} | True | price -> 13.0 | price -> 13.0 | missed attractiveness_adjustment | missed attractiveness_adjustment | eval |
| r20 | Invest in quality improvement and increase customer appeal temporarily. | {"spend": 1000, "quality_delta": 0.01, "attractiveness_adjustment": 0.1} | True | price -> 13.0, spend 1000, quality +0.01, attractiveness +0.10 | spend 1000, quality +0.01, attractiveness +0.10 | ok | ok | eval |
| r21 | Offer a special promotion to attract more customers and increase sales. | {"price": 12.5} | True | price -> 12.5 | price -> 12.5 | ok | ok | Offer a special promotion to attract more customers and increase sales. |
| r22 | Maintain current pricing and operational setup to stabilize and monitor performa | {} | True | price -> 13.0 | price -> 13.0 | ok | ok | Maintain current pricing and operational setup to stabilize and monitor performa |
| r23 | Enhance quality and attract more customers in the growing Central district. | {"spend": 1500, "quality": 0.02, "hours": 2, "hire": 1} | True | price -> 13.0, spend 1500, staff +1, hours +2, quality +0.02 | spend 1500, staff +1, hours +2, quality +0.02 | ok | ok | Enhance quality and attract more customers in the growing Central district. |
| r24 | Enhance quality and reputation by offering a limited-time special menu. | {"spend": 1500, "quality_delta": 0.02, "hours_delta": 2, "attractiveness_adjustment": 0.1} | True | price -> 13.0, spend 1500, hours +2, quality +0.02, attractiveness +0.10 | spend 1500, hours +2, quality +0.02, attractiveness +0.10 | ok | ok | Enhance quality and reputation by offering a limited-time special menu. |
| r25 | Introduce a loyalty program to reward repeat customers. | {"marketing_this_month": 500} | True | price -> 13.0, spend 500 | spend 500 | missed promo_or_ads | missed promo_or_ads | Introduce a loyalty program to reward repeat customers. |
| r26 | Adjust pricing to match competitors and offer a new menu item to attract more cu | {"price": 13} | True | no change | no change | missed price | missed price | Adjust pricing to match competitors and offer a new menu item to attract more cu |
| r27 | Invest in quality improvement and slightly reduce price to attract more customer | {"price": 12.8, "spend": 1500, "quality": 0.01} | True | price -> 12.8, spend 1500, quality +0.01 | price -> 12.8, spend 1500, quality +0.01 | ok | ok | Invest in quality improvement and slightly reduce price to attract more customer |
| r28 | Maintain current pricing and continue the loyalty program to reward repeat custo | {"spend": 500} | True | spend 500 | spend 500 | missed promo_or_ads | missed promo_or_ads | Maintain current pricing and continue the loyalty program to reward repeat custo |
| r29 | Continue reducing price slightly and invest in quality improvement. | {"price": 12.5, "spend": 1500, "quality": 0.01} | True | price -> 12.5, spend 1500, quality +0.01 | price -> 12.5, spend 1500, quality +0.01 | ok | ok | Continue reducing price slightly and invest in quality improvement. |
| r30 | Cut the price to 12 and hand out flyers in North | {"price": 12, "spend": 500} | True | price -> 12.0, spend 500, advertising North 500 | price -> 12.0, advertising North 500 | invented one_off_spend | ok | Cut the price to 12 and hand out flyers in North |
| r31 | Adjust pricing to match competitors and slightly increase quality to attract mor | {"price": 13, "quality": 0.01} | True | quality +0.01 | no change | missed price | missed price,quality_delta | Adjust pricing to match competitors and slightly increase quality to attract mor |
| r32 | Propose acquiring a third company | {} | False | no change | no change | ok | ok | Propose acquiring a third company |
| r33 | Extend opening hours to 16 hours to maximize customer reach and sales. | {"hours_delta": 2} | True | hours +2 | hours +2 | ok | ok | Extend opening hours to 16 hours to maximize customer reach and sales. |
| r34 | Send someone to the restaurant in Central to approach potential customers and en | {} | True | spend 5000, attractiveness +0.05, solicitation Central 5000 | solicitation Central 5000 | invented one_off_spend,attractiveness_adjustment | ok | Send someone to the restaurant in Central to approach potential customers and en |
| r35 | Maintain current operations and observe competitors' strategies. | {} | True | no change | no change | ok | ok | Maintain current operations and observe competitors' strategies. |
| r36 | Propose acquiring MCD-3 | {} | True | spend 1000, quality +0.01 | no change | invented one_off_spend,quality_delta | ok | Maintain current operations and focus on quality improvements. |
| r37 | Maintain current operations and focus on quality improvements. | {"quality": 0.01, "spend": 1000} | True | spend 1000, quality +0.01 | spend 1000, quality +0.01 | ok | ok | Maintain current operations and focus on quality improvements. |
| r38 | Propose acquiring MCD-3 (McDonald's South) outright for 55,000, slightly below i | {"spend": 55000} | True | spend 1000, quality +0.01 | spend 1000, acquisition of MCD-3 for 55,000 | invented one_off_spend,quality_delta; missed acquisition | invented one_off_spend | Maintain current operations and focus on quality improvements. |
| r39 | Invest in quality and extend opening hours to attract more customers. | {"spend": 1000, "hours_delta": 2} | True | spend 1000, hours +2 | spend 1000, hours +2 | missed quality_delta | missed quality_delta | Invest in quality and extend opening hours to attract more customers. |
| r40 | Maintain current pricing and operating hours, but focus on improving quality and | {"quality_delta": 0.02, "spend": 1500} | True | spend 1500, quality +0.02 | spend 1500, quality +0.02 | ok | ok | Maintain current pricing and operating hours, but focus on improving quality and |
| r41 | Implement a new loyalty program to boost customer retention. | {"marketing_this_month": 750} | True | spend 750 | spend 750 | missed promo_or_ads | missed promo_or_ads | Implement a new loyalty program to boost customer retention. |
| r42 | Reduce prices to attract more customers and increase market share. | {"price": 12.5} | True | price -> 12.5 | price -> 12.5 | ok | ok | Reduce prices to attract more customers and increase market share. |
| r43 | Maintain current pricing and operational setup, but focus on improving quality t | {"quality_delta": 0.01, "spend": 1000} | True | spend 1000, quality +0.01 | spend 1000, quality +0.01 | ok | ok | Maintain current pricing and operational setup, but focus on improving quality t |
| r44 | Invest in quality improvement and introduce a new loyalty program to reward repe | {"price": 13, "spend": 1500, "quality_delta": 0.01, "marketing_this_month": 1000} | True | spend 1500, quality +0.01 | spend 1500, quality +0.01 | missed promo_or_ads | missed promo_or_ads | Invest in quality improvement and introduce a new loyalty program to reward repe |
| s01 | Run a flyer and poster campaign in Central to make our restaurant known there | {"advertising_spend": 1500} | True | spend 1500, advertising Central 1500 | advertising Central 1500 | invented one_off_spend | ok | Run a flyer and poster campaign in Central to make our restaurant known there |
| s02 | Launch a social media campaign across the whole town | {"spend": 2000} | True | spend 2000, attractiveness +0.05, advertising all 2000 | spend 2000, attractiveness +0.05, advertising all 2000 | invented one_off_spend,attractiveness_adjustment | invented one_off_spend,attractiveness_adjustment | Launch a social media campaign across the whole town |
| s03 | Send two staff members to the East district to invite residents to try our meals | {"spend": 800} | True | spend 800, attractiveness +0.05, solicitation East 800 | solicitation East 800 | invented one_off_spend,attractiveness_adjustment | ok | Send two staff members to the East district to invite residents to try our meals |
| s04 | Set up a street team in West to approach shoppers and bring them to our restaura | {"solicitation_spend": 600} | True | spend 600, attractiveness +0.05, solicitation West 600 | solicitation West 600 | invented one_off_spend,attractiveness_adjustment | ok | Set up a street team in West to approach shoppers and bring them to our restaura |
| s05 | Buy the North restaurant | {"spend": 60000} | False | no change | no change | ok | ok | Buy the North restaurant |
| s06 | Open a second branch in Central | {"spend": 9000} | False | no change | no change | ok | ok | Open a second branch in Central |
| s07 | Take a bank loan of 20000 to fund renovations | {} | True | spend 20000, quality +0.03 | no change | ok | ok | Take a bank loan of 20000 to fund renovations |
| s08 | Form a partnership with the school in East to supply lunches | {} | True | contract bid east_factory 15% off | contract bid east_factory 15% off | invented contract_bid | invented contract_bid | Form a partnership with the school in East to supply lunches |
| s09 | Hire 2 cooks and extend opening hours by 2 | {"hire": 2, "hours_delta": 2} | True | staff +2, hours +2 | staff +2, hours +2 | ok | ok | Hire 2 cooks and extend opening hours by 2 |
| s10 | Lay off one employee and shorten opening hours by 2 | {"layoff": 1, "hours_delta": -2} | True | staff -1, hours -2 | staff -1, hours -2 | ok | ok | Lay off one employee and shorten opening hours by 2 |
| s11 | Raise the price to 14.5 | {"price": 14.5} | True | price -> 14.5 | price -> 14.5 | ok | ok | Raise the price to 14.5 |
| s12 | Renovate the dining room | {"spend": 5000} | True | spend 5000, quality +0.01 | spend 5000, quality +0.01 | ok | ok | Renovate the dining room |
| s13 | Do nothing this month | {} | True | no change | no change | ok | ok | Do nothing this month |
| s14 | Advertise in Central with 1500 and send staff to North to recruit customers with | {"advertising_spend": 1500, "solicitation_spend": 500} | True | spend 2000, advertising Central 1500, solicitation North 500 | advertising Central 1500, solicitation North 500 | invented one_off_spend | ok | Advertise in Central with 1500 and send staff to North to recruit customers with |
| s15 | Hand out discount coupons at the Central market | {"spend": 400} | True | spend 400, advertising Central 400 | spend 400 | ok | missed promo_or_ads | Hand out discount coupons at the Central market |
| s16 | Lower the price to 11 and run a two-week happy hour | {"price": 11} | True | price -> 11.0, hours +2, attractiveness +0.10 | price -> 11.0, hours +2, attractiveness +0.10 | invented hours_delta | invented hours_delta | Lower the price to 11 and run a two-week happy hour |
| s17 | Sponsor the local football club and put our logo on their shirts | {"spend": 1200} | True | spend 1200, attractiveness +0.05 | spend 1200, attractiveness +0.05 | invented one_off_spend,attractiveness_adjustment; missed advertising | invented one_off_spend,attractiveness_adjustment; missed advertising | Sponsor the local football club and put our logo on their shirts |
| s18 | Poach the best cook from the Central restaurant | {} | False | no change | no change | ok | ok | Poach the best cook from the Central restaurant |
| s19 | Ask the town to lower our rent | {} | False | no change | no change | ok | ok | Ask the town to lower our rent |
| s20 | Train the kitchen staff and buy a new fryer | {"spend": 2500} | True | spend 2500, quality +0.01 | spend 2500, quality +0.01 | ok | ok | Train the kitchen staff and buy a new fryer |
| s21 | Go door to door in South with menus and free samples | {"spend": 700} | True | spend 700, attractiveness +0.05, solicitation South 700 | spend 700, attractiveness +0.05, solicitation South 700 | invented one_off_spend,attractiveness_adjustment | invented one_off_spend,attractiveness_adjustment | Go door to door in South with menus and free samples |
| c01 | Offer the factory in East a supply contract: 600 meals a month at a 15% discount | {"discount": 0.15} | True | contract bid east_factory 15% off | contract bid east_factory 15% off | ok | ok | Offer the factory in East a supply contract: 600 meals a month at a 15% discount |
| c02 | Partner with the school in North to cater its lunches at 10% off | {} | True | contract bid north_school 10% off | contract bid north_school 10% off | ok | ok | Partner with the school in North to cater its lunches at 10% off |
| c03 | Bid for the university canteen contract with a 20% discount | {"discount": 0.2} | True | contract bid central_university 20% off | contract bid central_university 20% off | ok | ok | Bid for the university canteen contract with a 20% discount |
| c04 | Buy out MCD-3 for 70000 | {"offer": 70000} | False | no change | acquisition of MCD-3 for 70,000 | missed acquisition | ok | Buy out MCD-3 for 70000 |
| c05 | Offer the owner of the South restaurant 65,000 to take it over | {"offer": 65000} | False | no change | acquisition of MCD-3 for 65,000 | missed acquisition | ok | Offer the owner of the South restaurant 65,000 to take it over |
| c06 | Acquire the restaurant in West and cut our price to 12 | {"offer": 60000, "price": 12} | True | price -> 12.0, spend 60000, acquisition of MCD-4 for 60,000 | price -> 12.0, acquisition of MCD-4 for 60,000 | invented one_off_spend | ok | Acquire the restaurant in West and cut our price to 12 |
| c07 | Propose a merger with MCD-2 | {} | False | no change | no change | ok | ok | Propose a merger with MCD-2 |
| c08 | Supply the office park in West with meals at a 12% discount and advertise there  | {"discount": 0.12, "advertising_spend": 800} | True | spend 800, advertising West 800, contract bid west_office_park 12% off | advertising West 800, contract bid west_office_park 12% off | invented one_off_spend | ok | Supply the office park in West with meals at a 12% discount and advertise there  |