# 逐月报告：dayparts_2m_v2

运行命令：`python town.py --mode llm --months 2 --seed 1 --role-model Qwen/Qwen3-8B --role-base-url http://127.0.0.1:8008/v1 --env-model openai/gpt-6.1-sol --env-fallback abort --role-fallback abort --env-shocks scripted --quality-mode diminishing --restaurant-profiles profiles/restaurants_v07.json --brand-stories --owner-profiles profiles/owners_v07.json --personality-mode assigned --personality-rotation 0 --history-months 6 --timeout 600 --max-retries 2 --api-budget-usd 0.3 --plan-detail specific --hours-model dayparts --output-dir outputs/v07_smoke/dayparts_2m_v2`

状态 complete；2 个月；老板 Qwen/Qwen3-8B；裁判 openai/gpt-6.1-sol（chat_reasoning）；人格分配 {"MCD-1": "P1_conservative", "MCD-2": "P2_analytical", "MCD-3": "P3_long_term", "MCD-4": "P4_aggressive", "MCD-5": "P5_competitive"}

## 1. 五家店：品牌故事、经营理念、老板人格、开局条件

### MCD-1 Crown & Griddle（王冠铁板堡） — 北区，档案 leader

- **老板人格**：P1_conservative（保守型）。私下描述（只有这位老板的提示词里有）：You are a cautious owner. You judge every month first by whether the restaurant stays solvent and keeps a steady profit, and you dislike spending money whose return you cannot see in your own books. You prefer small, reversible steps, you want evidence before you commit, and you would rather earn a little less than risk a loss, though you still invest when the case is clear. You remain responsible for the restaurant's solvency and cumulative profit, and every decision is yours.
- **开局**：现金 70,000，价格 13.0，员工 8，营业 12 小时/天，质量 1.05，口碑 1.0，本区知名度 0.8；食材 0.3 / 包装 0.04 / 其他 0.05，站点费 2,800 × 区位系数 0.9 = 租赁 2,520/月，出餐 13.2 餐/人/天
- **定位**：Established market leader
- **市场位置**：The town's best-known burger restaurant: a big, reliable place with a full menu of burgers, fries, drinks and meal deals at a standard price.
- **公开描述**：Crown & Griddle has served the town for a generation from a large corner site and is the first name most residents think of when they want a burger.
- **历史**：Crown & Griddle opened twenty-two years ago as the town's first dedicated burger restaurant and has occupied the same large corner building ever since. It grew with the town, added a second kitchen line and a wide dining room, and became the default choice for families, workers on their lunch break and anyone who wants a meal without surprises.
- **经营理念**：Consistency first: the same burger, the same service and the same price every day, so that residents never have to think twice. Changes are made carefully and only when they can be delivered everywhere in the restaurant at once.
- **产品**：A full standard menu of burgers, fries and sides, drinks and meal deals at the town's reference price; generous portions, familiar flavours, no experiments.
- **目标顾客**：Families, workers on a lunch break and residents of every district who already know the name; customers who value reliability over novelty.
- **优势**：Residents in every district know the restaurant well, so it draws custom from beyond its own district；A large staff and a big site give it the highest service capacity in town；The strongest cash reserve in town, which cushions a bad month
- **弱点**：The big site carries the highest occupancy cost in town and nine salaries have to be paid every month whatever the sales；Its size makes it slow to change: a decision reaches the whole restaurant at once, so small experiments are hard
- **经营难题**：Keeping the large site full enough to cover its fixed costs；Defending its lead against cheaper, faster or more fashionable rivals
- **风险**：A fall in sales hurts more than elsewhere because so much of its cost is fixed；Taking its position for granted while rivals improve
- **过往经营**：Profitable in most years; last year's sales were steady and the restaurant finished with a healthy cash balance.

### MCD-2 Penny Patty（便士堡） — 东区，档案 value

- **老板人格**：P2_analytical（分析型）。私下描述（只有这位老板的提示词里有）：You are an analytical owner. You read your books closely: revenue, each cost line, capacity use, break-even sales and what each past measure changed. You weigh costs against benefits before you act, you try to work out what caused a result, and you change course when the figures say a measure did not pay, while accepting risk when the numbers support it. You remain responsible for the restaurant's solvency and cumulative profit, and every decision is yours.
- **开局**：现金 45,000，价格 11.0，员工 7，营业 12 小时/天，质量 0.9，口碑 1.0，本区知名度 0.6；食材 0.33 / 包装 0.03 / 其他 0.03，站点费 2,000 × 区位系数 1.05 = 租赁 2,100/月，出餐 14.5 餐/人/天
- **定位**：Value / discount chain
- **市场位置**：The cheapest burger in town: a short, standardised menu of burgers, fries and drinks sold fast and sold cheap.
- **公开描述**：Penny Patty keeps its menu short and its prices low; it is where residents go when they want a filling burger meal for the least money.
- **历史**：Penny Patty was started nine years ago by a former warehouse manager who believed that a burger restaurant could run like a production line. Every step from the grill to the counter was timed and standardised, the menu was cut to the few items that sell most, and the savings were passed on in the price.
- **经营理念**：Volume pays: keep the menu short, keep every process the same every day, buy in bulk, waste nothing, and let a low price bring in the crowd.
- **产品**：A short menu of plain and double burgers, fries and fountain drinks at the lowest price in town; meal deals built around the cheapest combinations.
- **目标顾客**：Students, shift workers, large families and anyone who counts the cost of a meal; customers who will walk a little further for a lower price.
- **优势**：The lowest menu price in town, which draws price-sensitive customers from neighbouring districts；Standardised processes give it a higher service speed per employee than the standard kitchen；Low packaging and operating costs per unit of sales
- **弱点**：Thin margin per meal: at a low price each meal contributes little after food costs, so a sales dip bites quickly；Plain food and a basic room: its quality is judged below the town's standard
- **经营难题**：Serving enough meals every month to cover fixed costs on a thin margin；Resisting the temptation to raise prices and lose the reason customers come
- **风险**：A rival matching its price would remove its main advantage；Rising food costs squeeze a margin that is already thin
- **过往经营**：Steady volumes, modest profits and a modest cash balance; it has never had a loss-making year but never a rich one either.

### MCD-3 Ember & Oak Burgers（炭橡堡） — 南区，档案 premium

- **老板人格**：P3_long_term（长期型）。私下描述（只有这位老板的提示词里有）：You are a patient owner who builds for the long run. You care about the restaurant's quality, its standing with residents and its lasting earning power, and you accept a reasonable cost today for a stronger position a year from now. You do not chase one month's result or react to every swing, but you watch your cash closely so that patience never turns into insolvency. You remain responsible for the restaurant's solvency and cumulative profit, and every decision is yours.
- **开局**：现金 55,000，价格 16.0，员工 7，营业 12 小时/天，质量 1.25，口碑 1.05，本区知名度 0.65；食材 0.33 / 包装 0.05 / 其他 0.05，站点费 2,600 × 区位系数 0.85 = 租赁 2,210/月，出餐 11.0 餐/人/天
- **定位**：Premium burger brand
- **市场位置**：Burgers made to order from fresh, better ingredients, served in a comfortable room at the highest price in town.
- **公开描述**：Ember & Oak cooks each burger to order over a charcoal grill and uses better beef, fresh buns and house-made sauces; it charges more and is known for it.
- **历史**：Ember & Oak was founded six years ago by two cooks who had worked in restaurant kitchens and wanted to show that a burger could be a proper meal. They fitted a charcoal grill, chose their suppliers for quality rather than price and built a dining room where people stay a while.
- **经营理念**：Quality is the product: better ingredients, careful cooking and a pleasant room justify a higher price, and a customer who is impressed comes back and brings others.
- **产品**：Made-to-order burgers with better beef, fresh buns and house sauces, hand-cut fries, craft drinks; meal deals are few and never cheap.
- **目标顾客**：Residents who treat a burger as a meal out rather than a quick bite, couples and friends in the evening, and customers who are willing to pay for quality.
- **优势**：The highest food quality in town, which residents recognise；A premium price that yields more revenue per meal；A good reputation among the residents who know it
- **弱点**：The highest food and packaging cost rates in town eat into the premium；Cooking to order is slow: each employee serves fewer meals a day than in a standard kitchen；A comfortable room costs more to occupy
- **经营难题**：Filling the dining room often enough at a high price；Keeping quality high while costs rise
- **风险**：In a lean month residents trade down to cheaper burgers；A slip in quality would remove the reason for the price
- **过往经营**：Grew its sales in each of its first years; profits are decent but swing with the mood of the town, and the cash balance is sound rather than large.

### MCD-4 Quickfire Burger Works（快火堡坊） — 西区，档案 efficient

- **老板人格**：P4_aggressive（激进型）。私下描述（只有这位老板的提示词里有）：You are a bold owner with a high tolerance for risk. You look for growth and act quickly when an opportunity seems worth it, accepting that some moves will not pay off. You prefer doing something to waiting, you scale a measure up when it works and drop it when it does not, and you keep just enough cash in reserve to survive a bad month. You remain responsible for the restaurant's solvency and cumulative profit, and every decision is yours.
- **开局**：现金 50,000，价格 12.5，员工 6，营业 12 小时/天，质量 0.98，口碑 1.0，本区知名度 0.55；食材 0.3 / 包装 0.04 / 其他 0.04，站点费 2,100 × 区位系数 0.95 = 租赁 1,995/月，出餐 16.0 餐/人/天
- **定位**：Operational efficiency specialist
- **市场位置**：A compact, fast burger kitchen: standard burgers, fries and drinks served quicker than anywhere else in town by a small, well-drilled team.
- **公开描述**：Quickfire runs a small site and a small team with an unusually fast kitchen; its customers come for a good standard burger with almost no waiting.
- **历史**：Quickfire Burger Works opened five years ago in a compact unit, run by an owner who had spent years designing kitchen workflows. The kitchen was laid out so that one employee can do what takes two elsewhere, and the restaurant has kept its team small and its service fast ever since.
- **经营理念**：Do more with less: a small, well-trained team, a kitchen designed for speed and no wasted motion keep costs per meal low and the queue short.
- **产品**：A standard burger menu of good quality at a price slightly below the town's reference, built around speed of service; meal deals for people in a hurry.
- **目标顾客**：Workers on short breaks, commuters and anyone who dislikes queues; customers who value speed and a fair price.
- **优势**：The highest service productivity in town: each employee serves far more meals a day than in a standard kitchen；A compact site with a low occupancy cost and a small wage bill；Standard-quality food at a price below the reference
- **弱点**：Few residents outside its own district know it, so most of its custom is local；A small team means little spare capacity when the queue grows；Nothing about the food itself sets it apart
- **经营难题**：Growing custom beyond its own district；Keeping its speed when demand rises
- **风险**：Losing even one trained employee cuts capacity sharply；Being overlooked while better-known rivals attract the town's attention
- **过往经营**：Consistently profitable on low costs with a mid-sized cash balance; sales have grown slowly.

### MCD-5 Sprout Burger Collective（新芽堡） — 中区，档案 challenger

- **老板人格**：P5_competitive（竞争型）。私下描述（只有这位老板的提示词里有）：You are a competitive owner who watches the other restaurants closely. You track their prices, staff, hours and moves in the town report, you measure yourself by your share of the town's custom, and you answer a rival's move with one of your own when that protects or wins customers, while avoiding fights that cost more than they win. You remain responsible for the restaurant's solvency and cumulative profit, and every decision is yours.
- **开局**：现金 30,000，价格 12.5，员工 6，营业 12 小时/天，质量 1.05，口碑 1.0，本区知名度 0.4；食材 0.32 / 包装 0.04 / 其他 0.06，站点费 1,800 × 区位系数 1.25 = 租赁 2,250/月，出餐 13.2 餐/人/天
- **定位**：Emerging challenger
- **市场位置**：A young, flexible burger restaurant with fresh ideas and a small following, trying to make its name against established rivals.
- **公开描述**：Sprout opened recently with a lively menu of burgers, sides and drinks and a willingness to try new things; most residents have not yet eaten there.
- **历史**：Sprout Burger Collective was opened eighteen months ago by three friends who pooled their savings. They rent a modest unit, change their specials often and listen closely to the customers they have. The restaurant is still young: its following is small but enthusiastic, and its cash is thin.
- **经营理念**：Stay light and learn fast: keep fixed costs low, try new things in small steps, keep what works and drop what does not, and turn every satisfied customer into the next one.
- **产品**：Fresh burgers with changing specials, a few inventive sides and drinks, at a price slightly below the town's reference; meal deals that change with the season.
- **目标顾客**：Younger residents, people who like to try new places and customers near the restaurant; it has yet to win over the wider town.
- **优势**：Low fixed costs: a modest unit and a small team；Fresh, well-regarded food for its price；Flexibility: a small restaurant can change course quickly
- **弱点**：Few residents know it yet, in its own district or elsewhere；The thinnest cash cushion in town: a run of bad months would threaten it；Small scale means higher food and operating costs per unit of sales than the big chains
- **经营难题**：Becoming known beyond its first customers；Growing without running out of cash
- **风险**：A few loss-making months could exhaust its cash；Established rivals can outspend it
- **过往经营**：Eighteen months of operation: sales grew month by month from a small base, the restaurant has roughly broken even, and its cash balance is the smallest in town.

## 2. 逐月记录

### 第 1 个月

- **外生事件**：无
- **裁判公告**（llm）：All five plans are approved. Quality investments are recorded for the town to calculate their gains. Limited-time promotions receive equal temporary appeal adjustments for equal spending; visibility goals alone do not constitute advertising. Ember & Oak's requested hours and additional employee are approved. Economic and demographic conditions remain determined by the town.
- **裁判调用**：输入 6500 / 输出 1213（推理 52）词元，15.611 秒，扣费 0.0234633 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：I will increase the menu price slightly to improve profitability and invest in quality improvements to enhance customer satisfaction and reputation. 参数 {"price": 14, "quality_investment": 5000}
  - 理由：Increasing the price slightly will help improve profitability, while investing in quality improvements will enhance customer satisfaction and reputation, which are crucial for long-term success.
- 裁判：通过。理由：The stated price and quality investment are within the permitted limits.
  - 依据：Parameters 'price: 14' and 'quality_investment: 5000' specify the price change and investment.
  - 公开摘要：Crown & Griddle raises its menu price to 14 and invests in quality improvements.
  - 裁判认定的效果：价格→14.0；一次性支出 5,000；质量 +0.01
- 引擎：executed（OK）Effects within bounds；执行效果：价格→14.0；一次性支出 5,000；质量 +0.0432；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,036 份，售出 2,036，被拒 0；收入 28,503；工资 10,000，租赁 2,520，投入 5,000（其中广告 0）；净利 -1,333；月末现金 68,667；价格 14.0，员工 8，营业 12 小时（10:00-22:00，排班 75.89 人时/天，水电 1,200），质量 1.0932，口碑 1.0
  - 每小时客流（份/天，开门时段）：10:3 11:7 12:12 13:10 14:4 15:3 16:3 17:6 18:11 19:11 20:6 21:4

**MCD-2 Penny Patty（东）**

- 提案（llm）：Launch a limited-time promotion to attract price-sensitive customers and increase visibility in the East district. 参数 {"price": 11, "promotion": 2000}
  - 理由：As the cheapest burger in town, I need to maintain my price advantage while increasing visibility. A limited-time promotion will attract price-sensitive customers and boost my reputation in the East district.
- 裁判：通过。理由：The limited-time promotion is affordable; no explicit publicity activity is specified.
  - 依据：'Limited-time promotion' and 'promotion: 2000' support promotional spending and temporary appeal; 'price: 11' maintains the price.
  - 公开摘要：Penny Patty maintains its price and runs a limited-time promotion aimed at East customers.
  - 裁判认定的效果：价格→11.0；一次性支出 2,000；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：价格→11.0；一次性支出 2,000；当月吸引力 +0.05；实际现金支出 2,000
- 结果：需求 2,645 份，售出 2,535，被拒 109；收入 27,890；工资 8,750，租赁 2,100，投入 2,000（其中广告 0）；净利 3,263；月末现金 48,263；价格 11.0，员工 7，营业 12 小时（10:00-22:00，排班 66.4 人时/天，水电 900），质量 0.9，口碑 0.9968
  - 每小时客流（份/天，开门时段）：10:4 11:9 12:13(拒2) 13:13 14:5 15:4 16:4 17:8 18:13(拒1) 19:13(拒0) 20:8 21:5
  - 口碑 1.0→0.9968：service load 1.04: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Enhance customer appeal and improve service capacity by extending opening hours and investing in quality improvements. 参数 {"open_from": 9, "open_to": 23, "quality_investment": 5000, "hire": 1}
  - 理由：Extending opening hours will capture more customer traffic during breakfast and late evening, while investing in quality improvements will enhance our reputation and justify our premium pricing. Hiring an additional staff member will help manage the increased workload and improve service efficiency.
- 裁判：通过。理由：The opening window, quality spending, and additional employee meet all applicable limits.
  - 依据：'open_from: 9', 'open_to: 23', 'quality_investment: 5000', and 'hire: 1' specify the opening window, investment, and hiring.
  - 公开摘要：Ember & Oak opens from 09:00 to 23:00, hires one employee, and invests in quality.
  - 裁判认定的效果：一次性支出 5,000；员工 +1；营业窗口 09:00-23:00；质量 +0.01
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 5,000；员工 +1；营业时间 +2 小时/天；营业窗口 09:00-23:00；质量 +0.0432；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 1,850 份，售出 1,828，被拒 22；收入 29,252；工资 11,005，租赁 2,210，投入 5,000（其中广告 0）；净利 -2,766；月末现金 52,234；价格 16.0，员工 8，营业 14 小时（09:00-23:00，排班 83.51 人时/天，水电 1,225），质量 1.2932，口碑 1.0375
  - 每小时客流（份/天，开门时段）：09:7(拒1) 10:3 11:5 12:9 13:8 14:3 15:2 16:3 17:5 18:9 19:8 20:5 21:3 22:4(拒0)
  - 口碑 1.05→1.0375：service load 0.76: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Launch a promotional campaign to attract more customers and increase brand visibility in the West district, while also investing in quality improvements to enhance the dining experience. 参数 {"price": 12.5, "promotion": 2000, "quality_investment": 3000, "open_from": 10, "open_to": 22}
  - 理由：By increasing brand visibility through a promotional campaign, we can attract more customers and increase our market share. Investing in quality improvements will enhance the dining experience, leading to higher customer satisfaction and potentially more repeat business.
- 裁判：通过。理由：Promotion and quality spending are within limits; the visibility goal specifies no separate publicity activity.
  - 依据：'promotion: 2000' supports temporary appeal; 'quality_investment: 3000' supports investment; 'price: 12.5', 'open_from: 10', and 'open_to: 22' retain operations.
  - 公开摘要：Quickfire maintains its price and hours while funding a promotion and quality improvements.
  - 裁判认定的效果：价格→12.5；一次性支出 5,000；营业窗口 10:00-22:00；质量 +0.01；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：价格→12.5；一次性支出 5,000；质量 +0.0432；当月吸引力 +0.05；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,175 份，售出 2,166，被拒 9；收入 27,070；工资 7,500，租赁 1,995，投入 5,000（其中广告 0）；净利 1,539；月末现金 51,539；价格 12.5，员工 6，营业 12 小时（10:00-22:00，排班 56.92 人时/天，水电 750），质量 1.0232，口碑 1.0
  - 每小时客流（份/天，开门时段）：10:4 11:7 12:13(拒0) 13:11 14:4 15:3 16:4 17:7 18:12 19:11 20:7 21:4

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Launch a limited-time promotion to attract new customers and increase visibility in the Central district 参数 {"price": 12.5, "promotion": 2000, "open_from": 10, "open_to": 22}
  - 理由：To increase visibility and attract new customers, I will launch a limited-time promotion targeting the Central district, where my restaurant is located. This will help me build a stronger customer base and improve my reputation.
- 裁判：通过。理由：The limited-time promotion is within limits; no explicit publicity activity is specified.
  - 依据：'Limited-time promotion' and 'promotion: 2000' support spending and temporary appeal; 'price: 12.5', 'open_from: 10', and 'open_to: 22' retain operations.
  - 公开摘要：Sprout maintains its price and hours and runs a limited-time promotion targeting Central customers.
  - 裁判认定的效果：价格→12.5；一次性支出 2,000；营业窗口 10:00-22:00；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：价格→12.5；一次性支出 2,000；当月吸引力 +0.05；实际现金支出 2,000
- 结果：需求 2,111 份，售出 2,006，被拒 105；收入 25,075；工资 7,500，租赁 2,250，投入 2,000（其中广告 0）；净利 2,043；月末现金 32,043；价格 12.5，员工 6，营业 12 小时（10:00-22:00，排班 56.92 人时/天，水电 750），质量 1.05，口碑 0.995
  - 每小时客流（份/天，开门时段）：10:4 11:7 12:10(拒2) 13:10 14:4 15:3 16:4 17:6 18:10(拒1) 19:10(拒1) 20:7 21:4
  - 口碑 1.0→0.995：service load 1.07: above 1.0 the reputation falls, below 1.0 it recovers

### 第 2 个月

- **外生事件**：无
- **裁判公告**（llm）：All five plans are approved. Explicit opening windows take precedence over overlapping hours changes. Promotions receive temporary appeal adjustments, not automatic reputation gains or advertising effects. Ember & Oak's separately listed training and quality budgets are combined as investment spending, with its promotion recorded separately. The town calculates investment gains and operating outcomes. Economic and demographic conditions remain determined by the town.
- **裁判调用**：输入 7524 / 输出 1215（推理 84）词元，17.383 秒，扣费 0.0260433 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle will extend its opening hours to capture more customers during lunch and dinner, and it will run a limited-time promotion to boost sales and reputation. 参数 {"hours_delta": 2, "open_from": 9, "open_to": 23, "spend": 2000, "attractiveness": 0.05}
  - 理由：Extending opening hours will allow us to serve more customers during peak times, and the promotion will attract more attention and increase sales. This is a low-risk move that can help improve our reputation and profitability.
- 裁判：通过。理由：The stated opening window and promotion meet operating and spending limits.
  - 依据：Parameters specify open_from 9, open_to 23, spend 2000, and attractiveness 0.05 for the stated limited-time promotion.
  - 公开摘要：Crown & Griddle opens from 09:00 to 23:00 and runs a limited-time promotion.
  - 裁判认定的效果：一次性支出 2,000；营业窗口 09:00-23:00；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 2,000；营业时间 +2 小时/天；营业窗口 09:00-23:00；当月吸引力 +0.05；实际现金支出 2,000
- 结果：需求 2,355 份（上月 2,036，+319），售出 2,355，被拒 0；收入 32,972（上月 28,503，+4,469）；工资 11,005，租赁 2,520，投入 2,000（其中广告 0）；净利 3,188（上月 -1,333，+4,521）；月末现金 71,855；价格 14.0，员工 8，营业 14 小时（09:00-23:00，排班 83.51 人时/天，水电 1,400），质量 1.0932，口碑 1.0
  - 每小时客流（份/天，开门时段）：09:6 10:4 11:7 12:13 13:10 14:4 15:3 16:4 17:6 18:12 19:11 20:7 21:4 22:3

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty maintains its price and runs a limited-time promotion aimed at East customers. 参数 {"price": 11, "spend": 2000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining the current price ensures we retain our competitive edge in the price-sensitive market. The limited-time promotion will increase visibility and attract more customers from the East district, where we have a strong presence.
- 裁判：通过。理由：The promotion matches last month's approved scale and stays within budget.
  - 依据：Parameters state price 11, spend 2000, and attractiveness_adjustment 0.05; action specifies a limited-time promotion.
  - 公开摘要：Penny Patty maintains its price and runs a limited-time promotion aimed at East customers.
  - 裁判认定的效果：价格→11.0；一次性支出 2,000；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：价格→11.0；一次性支出 2,000；当月吸引力 +0.05；实际现金支出 2,000
- 结果：需求 2,611 份（上月 2,645，-33），售出 2,516，被拒 95；收入 27,679（上月 27,890，-211）；工资 8,750，租赁 2,100，投入 2,000（其中广告 0）；净利 3,134（上月 3,263，-129）；月末现金 51,397；价格 11.0，员工 7，营业 12 小时（10:00-22:00，排班 66.4 人时/天，水电 900），质量 0.9，口碑 0.9954
  - 每小时客流（份/天，开门时段）：10:4 11:9 12:13(拒2) 13:13 14:5 15:4 16:4 17:8 18:13(拒1) 19:13(拒0) 20:8 21:5
  - 口碑 0.9968→0.9954：service load 1.03: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing customer experience by investing in staff training and optimizing our menu to better meet customer preferences. 参数 {"quality_investment": 3000, "promotion": 2000, "training": 3000}
  - 理由：Investing in staff training will improve service quality and customer satisfaction, while optimizing the menu will align better with customer preferences, increasing sales and reputation.
- 裁判：通过。理由：The separately specified investment, training, and promotion budgets fit spending limits; the town determines the quality gain.
  - 依据：Parameters list quality_investment 3000 and training 3000, combined as quality spending, plus promotion 2000 supporting temporary appeal.
  - 公开摘要：Ember & Oak funds quality improvements, staff training, and a promotion.
  - 裁判认定的效果：一次性支出 8,000；质量 +0.01；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 8,000；质量 +0.048；当月吸引力 +0.05；实际现金支出 8,000；备注：quality_delta set to 0.048 by the town's rule for a spend of 8000
- 结果：需求 1,827 份（上月 1,850，-23），售出 1,827，被拒 0；收入 29,236（上月 29,252，-15）；工资 11,005，租赁 2,210，投入 8,000（其中广告 0）；净利 -5,775（上月 -2,766，-3,009）；月末现金 46,458；价格 16.0，员工 8，营业 14 小时（09:00-23:00，排班 83.51 人时/天，水电 1,225），质量 1.3412，口碑 1.0281
  - 每小时客流（份/天，开门时段）：09:5 10:3 11:6 12:10 13:8 14:3 15:2 16:3 17:5 18:9 19:9 20:5 21:3 22:2
  - 口碑 1.0375→1.0281：service load 0.75: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works will expand its opening hours to capture more customers during lunch and dinner, and invest in staff training to improve service quality and customer satisfaction. 参数 {"open_from": 9, "open_to": 23, "quality_investment": 3000, "hire": 1}
  - 理由：Expanding opening hours will allow us to serve more customers during peak times, and investing in staff training will improve service quality, which can increase customer satisfaction and retention.
- 裁判：通过。理由：The requested opening window, training investment, and additional employee meet all limits.
  - 依据：Action specifies staff training; parameters specify open_from 9, open_to 23, quality_investment 3000, and hire 1.
  - 公开摘要：Quickfire opens from 09:00 to 23:00, hires one employee, and invests in staff training.
  - 裁判认定的效果：一次性支出 3,000；员工 +1；营业窗口 09:00-23:00；质量 +0.01
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；员工 +1；营业时间 +2 小时/天；营业窗口 09:00-23:00；质量 +0.0349；实际现金支出 3,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,355 份（上月 2,175，+180），售出 2,355，被拒 0；收入 29,432（上月 27,070，+2,362）；工资 9,629，租赁 1,995，投入 3,000（其中广告 0）；净利 2,749（上月 1,539，+1,210）；月末现金 54,287；价格 12.5，员工 7，营业 14 小时（09:00-23:00，排班 73.07 人时/天，水电 875），质量 1.0581，口碑 1.0
  - 每小时客流（份/天，开门时段）：09:6 10:4 11:7 12:13 13:10 14:4 15:3 16:4 17:6 18:12 19:11 20:7 21:4 22:3

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective will increase its menu price slightly to match the town's reference price, invest in quality improvements to enhance its reputation, and extend its opening hours to attract more customers during the evening. 参数 {"price": 13, "quality_investment": 5000, "hours_delta": 2}
  - 理由：By increasing the price slightly, Sprout can align with the town's reference price and potentially increase revenue. Quality improvements will help build a better reputation, and extending opening hours will capture more evening customers.
- 裁判：通过。理由：The price, investment, and two-hour closing extension meet all limits.
  - 依据：Parameters specify price 13, quality_investment 5000, and hours_delta 2; action requests quality improvements and extended evening hours.
  - 公开摘要：Sprout raises its price to 13, invests in quality improvements, and extends closing by two hours.
  - 裁判认定的效果：价格→13.0；一次性支出 5,000；营业时间 +2 小时/天；质量 +0.01
- 引擎：executed（OK）Effects within bounds；执行效果：价格→13.0；一次性支出 5,000；营业时间 +2 小时/天；营业窗口 10:00-00:00；质量 +0.0432；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,045 份（上月 2,111，-66），售出 2,017，被拒 28；收入 26,223（上月 25,075，+1,149）；工资 8,030，租赁 2,250，投入 5,000（其中广告 0）；净利 -945（上月 2,043，-2,988）；月末现金 31,098；价格 13.0，员工 6，营业 14 小时（10:00-00:00，排班 60.93 人时/天，水电 875），质量 1.0932，口碑 0.9962
  - 每小时客流（份/天，开门时段）：10:3 11:6 12:10(拒1) 13:9 14:4 15:3 16:3 17:6 18:10(拒0) 19:10 20:6 21:4 22:2 23:3
  - 口碑 0.995→0.9962：service load 0.96: above 1.0 the reputation falls, below 1.0 it recovers

## 3. 全程汇总

| 店 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 通过 | 拒绝 | 退回补细节 | 仍含糊送审 | 平均价格 | 期末员工/时长 | 期末质量/口碑 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MCD-1 Crown & Griddle | 1,855 | 71,855 | 70,000 | 61,475 | 7,000 | 0 | 2 | 0 | 0 | 0 | 14.00 | 8 / 14 | 1.0932 / 1.0 |
| MCD-2 Penny Patty | 6,397 | 51,397 | 45,000 | 55,569 | 4,000 | 0 | 2 | 0 | 0 | 0 | 11.00 | 7 / 12 | 0.9 / 0.9954 |
| MCD-3 Ember & Oak Burgers | -8,542 | 46,458 | 55,000 | 58,488 | 13,000 | 0 | 2 | 0 | 0 | 0 | 16.00 | 8 / 14 | 1.3412 / 1.0281 |
| MCD-4 Quickfire Burger Works | 4,287 | 54,287 | 50,000 | 56,503 | 8,000 | 0 | 2 | 0 | 0 | 0 | 12.50 | 7 / 14 | 1.0581 / 1.0 |
| MCD-5 Sprout Burger Collective | 1,098 | 31,098 | 30,000 | 51,298 | 7,000 | 0 | 2 | 0 | 0 | 0 | 12.75 | 6 / 14 | 1.0932 / 0.9962 |

- 运行状态：complete；月数 2；老板模型 Qwen/Qwen3-8B（10 次调用，0 次失败，平均 57.6 秒）；裁判 openai/gpt-6.1-sol（2 次，0 次失败，实际扣费 0.049506 美元，回退 0 次）
- 提案统计：10 份，执行 10，无效果 0，被裁判拒绝 0，被引擎拒绝 0，格式回退持有 0，退回补细节 0，仍含糊送审 0
- 规则：plan_detail specific；营业时间模型 dayparts；区位租金系数 {"Central": 1.25, "East": 1.05, "West": 0.95, "North": 0.9, "South": 0.85}；distance_decay 0.7；质量投入 diminishing；景气来源 scripted
