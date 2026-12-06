# card-mode run stats: outputs/v09_dc/run4_card_high_6m

- months 6, status complete, 3873.085 s; role 113 calls 4.69388 USD (effort high); judge 6 calls 0.383589 USD (effort high)
- read rounds logged: 8; plan reads by store {'MCD-1': 1}; review reads by store {'MCD-1': 1, 'MCD-3': 2, 'MCD-2': 1, 'MCD-4': 1, 'MCD-5': 2}; addresses by kind {'books': 17}
- ledger verdicts {'keep': 11, 'need_more_data': 40, 'drop': 4}; sections rewritten {'market_and_rivals': 29, 'tested_facts': 30, 'standing_decisions_and_open_questions': 30, 'goals_and_constraints': 10}
- plans approved 30, rejected 0, checks flagging something inadmissible 0, specificity returns 14

| month | store | action | status | plan reads | review reads | verdicts | sections |
|---|---|---|---|---|---|---|---|
| 1 | MCD-1 | Open daily from 06:00 to 24:00, ending overnight service. Keep the ave | executed |  | [['books/M00']] |  | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 1 | MCD-2 | Keep the average check at $17 and retain the existing 18 employees, wi | executed |  |  |  | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 1 | MCD-3 | Keep the average check at $19, retain all 23 employees with no hiring  | executed |  | [['books/M00']] |  | standing_decisions_and_open_questions, tested_facts |
| 1 | MCD-4 | Set the average check to $15.75. Hire 1 full-time-equivalent employee, | executed |  |  |  | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 1 | MCD-5 | Keep the average check at $27 and operate daily from 10:00 to 24:00. H | executed |  |  |  | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 2 | MCD-1 | Hold: keep the average check at $11, retain all 18 employees with zero | executed |  |  |  | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 2 | MCD-2 | Keep the average check at $17, retain all 18 employees with zero hires | executed |  |  |  | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 2 | MCD-3 | Test one additional trading hour: open daily from 10:00 to 01:00 the f | executed |  |  |  | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 2 | MCD-4 | hold | executed |  |  |  | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 2 | MCD-5 | Reduce the average check from $27 to $26 for a one-month price test us | executed |  |  |  | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 3 | MCD-1 | Test an average check of $11.50, up from $11. Retain all 18 employees  | executed |  |  | D01-1:keep, D01-2:need_more_data | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 3 | MCD-2 | Keep the average check at $17 and retain all 18 employees, with zero h | executed |  | [['books/M00', 'books/M01', 'books/M02']] | D01-1:keep, D01-2:need_more_data, D01-3:need_more_data | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 3 | MCD-3 | Test an average check of $18.50 this month to attract value-conscious  | executed |  | [['books/M01', 'books/M02']] | D01-1:need_more_data, D01-2:need_more_data | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 3 | MCD-4 | Test one additional late-evening hour by opening daily from 10:00 to 2 | executed |  | [['books/M00', 'books/M01', 'books/M02']] | D01-1:keep, D01-2:need_more_data, D01-3:need_more_data, D01-4:need_more_data, D01-5:drop | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 3 | MCD-5 | Lower the average check from $26 to $25.50 for a one-month price test  | executed |  | [['books/M00', 'books/M01', 'books/M02']] | D01-1:keep, D01-2:need_more_data, D01-3:drop | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 4 | MCD-1 | Reduce headcount from 18 to 16 employees by laying off 2 full-time-equ | executed |  |  | D01-2:need_more_data | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 4 | MCD-2 | Test a lower average check of $16.50 to encourage repeat student visit | executed |  |  | D01-2:need_more_data, D01-3:need_more_data | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 4 | MCD-3 | Test an $18.00 average check and extend daily service from 10:00 until | executed |  |  | D01-1:need_more_data, D01-2:drop, D02-1:keep | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 4 | MCD-4 | Test a $15.25 average check for April on the existing menu. Retain 18  | executed |  |  | D01-2:need_more_data, D01-3:need_more_data, D01-4:need_more_data | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 4 | MCD-5 | Keep the average check at $25.50 and retain 10 FTE, with 0 hires. Test | executed |  | [['books/M01', 'books/M02', 'books/M03']] | D01-2:need_more_data, D02-1:keep | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 5 | MCD-1 | Test reducing the average check from $11.50 to $11.00 for May. Retain  | executed |  |  | D01-2:need_more_data, D03-1:drop | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 5 | MCD-2 | Test a lower average check of $16.00 for May to encourage repeat visit | executed |  |  | D01-2:need_more_data, D01-3:need_more_data, D03-1:keep | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 5 | MCD-3 | Test one additional late-night hour: open daily from 10:00 until 03:00 | executed |  |  | D01-1:need_more_data, D03-1:need_more_data | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 5 | MCD-4 | Test a $14.75 average check on the existing menu. Retain 18 employees, | executed |  |  | D01-2:need_more_data, D01-3:need_more_data, D01-4:need_more_data, D03-1:need_more_data | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 5 | MCD-5 | Hold the average check at $25.50 and retain 10 FTE, hiring 0 people. C | executed |  |  | D01-2:need_more_data, D03-1:keep | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 6 | MCD-1 | Test opening one hour earlier: serve daily from 05:00 to 24:00, adding | executed | [['books/M00']] |  | D01-2:need_more_data, D04-1:keep | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 6 | MCD-2 | Hold: retain the $16 average check, all 18 employees with zero hires o | executed |  |  | D01-2:keep, D01-3:need_more_data, D04-1:need_more_data | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 6 | MCD-3 | Set the regular average check to $17.50 per customer. Retain all 23 em | executed |  |  | D01-1:need_more_data, D03-1:need_more_data, D04-1:need_more_data, D04-2:need_more_data | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 6 | MCD-4 | Hold the average check at $14.75, retain 18 employees with 0 hires, an | executed |  |  | D01-2:need_more_data, D01-3:need_more_data, D01-4:need_more_data, D03-1:need_more_data, D04-1:need_more_data | market_and_rivals, standing_decisions_and_open_questions, tested_facts |
| 6 | MCD-5 | Test a lower average check of $25.00 this month using the existing men | executed |  |  | D01-2:need_more_data, D04-1:keep | goals_and_constraints, market_and_rivals, standing_decisions_and_open_questions, tested_facts |
