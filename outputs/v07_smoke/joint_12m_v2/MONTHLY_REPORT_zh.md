# 逐月报告：joint_12m_v2

运行命令：`python town.py --mode llm --months 12 --seed 1 --role-model Qwen/Qwen3-8B --role-base-url http://127.0.0.1:8008/v1 --env-model openai/gpt-6.1-sol --env-fallback abort --env-shocks scripted --quality-mode diminishing --restaurant-profiles profiles/restaurants_v07.json --brand-stories --owner-profiles profiles/owners_v07.json --personality-mode assigned --personality-rotation 0 --history-months 6 --timeout 600 --max-retries 2 --api-budget-usd 1.0 --plan-detail specific --output-dir outputs/v07_smoke/joint_12m_v2`

状态 complete；12 个月；老板 Qwen/Qwen3-8B；裁判 openai/gpt-6.1-sol（chat_reasoning）；人格分配 {"MCD-1": "P1_conservative", "MCD-2": "P2_analytical", "MCD-3": "P3_long_term", "MCD-4": "P4_aggressive", "MCD-5": "P5_competitive"}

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
- **裁判公告**（llm）：All five plans are approved within the town's operating and spending limits. Quality investments receive diminishing-return improvements determined by the town. Promotions provide temporary appeal this month; they do not constitute advertising or in-person solicitation without explicit publicity or outreach measures. Economic and demographic conditions remain town-determined.
- **裁判输出的校验问题**：MCD-1: effects.quality_delta 0.03494 clamped to 0.03；MCD-2: effects.quality_delta 0.04323 clamped to 0.03；MCD-3: effects.quality_delta 0.03494 clamped to 0.03；MCD-4: effects.quality_delta 0.03494 clamped to 0.03
- **裁判调用**：输入 5770 / 输出 1079（推理 54）词元，14.204 秒，扣费 0.0252135 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：I will increase my restaurant's opening hours to attract more customers and improve my service capacity. I will also invest in quality improvements to enhance our reputation and customer satisfaction. 参数 {"hours_delta": 2, "quality_investment": 3000}
  - 理由：Increasing opening hours will allow us to serve more customers and improve our reputation. Investing in quality improvements will help us stand out from competitors and attract more customers.
- 裁判：通过。理由：The specified hours increase and quality investment meet operating and spending limits.
  - 依据：Parameters 'hours_delta': 2 and 'quality_investment': 3000 specify the hours increase and quality spending.
  - 公开摘要：Crown & Griddle extends daily opening by two hours and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；营业时间 +2 小时/天；质量 +0.03
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；营业时间 +2 小时/天；质量 +0.0349；实际现金支出 3,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,430 份，售出 2,430，被拒 0；收入 31,596；工资 11,667，租赁 2,520，投入 3,000（其中广告 0）；净利 2,087；月末现金 72,087；价格 13.0，员工 8，营业 14 小时，质量 1.0849，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：I will increase my menu price slightly to improve profitability while maintaining competitiveness, and I will invest in quality improvements to enhance customer satisfaction and reputation. 参数 {"price": 12, "quality_investment": 5000}
  - 理由：Increasing the price slightly will help improve profitability, while investing in quality will enhance customer satisfaction and reputation, which are critical for long-term success.
- 裁判：通过。理由：The specified menu price and quality investment satisfy all applicable limits.
  - 依据：Parameters 'price': 12 and 'quality_investment': 5000 specify the new price and quality spending.
  - 公开摘要：Penny Patty raises its menu price to 12 and invests in quality improvements.
  - 裁判认定的效果：价格→12.0；一次性支出 5,000；质量 +0.03
- 引擎：executed（OK）Effects within bounds；执行效果：价格→12.0；一次性支出 5,000；质量 +0.0432；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,119 份，售出 2,119，被拒 0；收入 25,432；工资 8,750，租赁 2,100，投入 5,000（其中广告 0）；净利 -336；月末现金 44,664；价格 12.0，员工 7，营业 12 小时，质量 0.9432，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Invest in quality improvements to enhance our reputation and justify our premium pricing, and increase our customer appeal temporarily through a special promotion. 参数 {"quality_investment": 3000, "promotion": 1000}
  - 理由：Investing in quality improvements will help us maintain our premium positioning and justify our higher prices, while the promotion will temporarily boost customer appeal and drive sales.
- 裁判：通过。理由：The quality investment and modest temporary promotion are affordable and within spending limits.
  - 依据：'Quality improvements' and 'special promotion', with 'quality_investment': 3000 and 'promotion': 1000, support investment spending and temporary appeal.
  - 公开摘要：Ember & Oak Burgers invests in quality and runs a special promotion this month.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 1,594 份，售出 1,594，被拒 0；收入 25,496；工资 8,750，租赁 2,210，投入 4,000（其中广告 0）；净利 -427；月末现金 54,573；价格 16.0，员工 7，营业 12 小时，质量 1.2899，口碑 1.0375
  - 口碑 1.05→1.0375：service load 0.83: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Launch a promotional campaign targeting the Central district and invest in quality improvements to boost our reputation and attract more customers. 参数 {"promotion": 2000, "quality_investment": 3000}
  - 理由：To increase visibility in the Central district, which has a high potential customer base, and to improve our reputation, which is currently neutral. This will help us stand out from competitors and attract more customers.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：advertising is named but has no amount: give it its own parameter, e.g. "advertising": 2000 with the district, or leave it out
  - 第 1 稿：Launch a promotional campaign to attract more customers from the Central district and invest in quality improvements to enhance our reputation. 参数 {"promotion": 2000, "quality_investment": 3000, "target_district": "Central"}
  - 第 2 稿：Launch a promotional campaign targeting the Central district and invest in quality improvements to boost our reputation and attract more customers. 参数 {"promotion": 2000, "quality_investment": 3000, "target_district": "Central"}
  - 第 3 稿：Launch a promotional campaign targeting the Central district and invest in quality improvements to boost our reputation and attract more customers. 参数 {"promotion": 2000, "quality_investment": 3000, "target_district": "Central"}
- 裁判：通过。理由：Quality spending and temporary promotion are permitted; no explicit publicity method supports a separate advertising effect.
  - 依据：'Promotional campaign' and 'quality improvements', with 'promotion': 2000 and 'quality_investment': 3000, support spending, temporary appeal, and quality investment.
  - 公开摘要：Quickfire Burger Works invests in quality and runs a temporary promotion aimed at Central customers.
  - 裁判认定的效果：一次性支出 5,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 5,000；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,217 份，售出 2,217，被拒 0；收入 27,714；工资 7,500，租赁 1,995，投入 5,000（其中广告 0）；净利 2,688；月末现金 52,688；价格 12.5，员工 6，营业 12 小时，质量 1.0232，口碑 1.0

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Launch a limited-time promotion to attract new customers and increase visibility in the Central district. 参数 {"promotion": 2000}
  - 理由：As an emerging challenger, I need to attract attention and build a customer base in my district. A limited-time promotion will encourage residents to try my restaurant and create buzz.
- 裁判：通过。理由：The limited-time promotion fits spending limits; visibility aspirations alone do not specify advertising.
  - 依据：'Limited-time promotion' and parameter 'promotion': 2000 support promotion spending and temporary customer appeal.
  - 公开摘要：Sprout Burger Collective runs a limited-time promotion to encourage customers to try its restaurant.
  - 裁判认定的效果：一次性支出 2,000；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 2,000；当月吸引力 +0.10；实际现金支出 2,000
- 结果：需求 2,144 份，售出 2,144，被拒 0；收入 26,803；工资 7,500，租赁 2,250，投入 2,000（其中广告 0）；净利 3,796；月末现金 33,796；价格 12.5，员工 6，营业 12 小时，质量 1.05，口碑 0.9938
  - 口碑 1.0→0.9938：service load 1.08: above 1.0 the reputation falls, below 1.0 it recovers

### 第 2 个月

- **外生事件**：无
- **裁判公告**（llm）：All five plans are approved. Unspecified subtle improvements carry no additional effects. Quality investments are recorded for town-determined gains with diminishing returns. Promotions provide temporary appeal only; district targeting alone does not constitute advertising or in-person solicitation. Opening-hour extensions increase both service capacity and wage requirements. Economic and demographic conditions remain town-determined.
- **裁判输出的校验问题**：MCD-2: effects.quality_delta 0.0432 clamped to 0.03；MCD-3: effects.quality_delta 0.0349 clamped to 0.03；MCD-4: effects.quality_delta 0.0349 clamped to 0.03；MCD-5: effects.quality_delta 0.0349 clamped to 0.03
- **裁判调用**：输入 6714 / 输出 1049（推理 0）词元，12.622 秒，扣费 0.0226559 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle will maintain its current operations and focus on optimizing customer satisfaction through subtle improvements. 参数 {"price": 13, "hire": 0, "layoff": 0, "hours_delta": 0, "quality_investment": 0, "attractiveness_adjustment": 0}
  - 理由：Given the positive results from last month's actions, I will maintain the current setup to ensure stability and avoid unnecessary risks. I will focus on optimizing customer satisfaction through subtle improvements.
- 裁判：通过。理由：Maintaining current operations is permitted; unspecified subtle improvements receive no additional effects.
  - 依据：“Maintain its current operations” and zero-valued change parameters support no operational changes.
  - 公开摘要：Crown & Griddle maintains its current operations.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 2,408 份（上月 2,430，-22），售出 2,408，被拒 0；收入 31,304（上月 31,596，-292）；工资 11,667，租赁 2,520，投入 0（其中广告 0）；净利 4,909（上月 2,087，+2,822）；月末现金 76,996；价格 13.0，员工 8，营业 14 小时，质量 1.0849，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty increases its menu price slightly to improve profitability and invests in quality improvements to enhance customer satisfaction and reputation. 参数 {"price": 12.5, "quality_investment": 5000}
  - 理由：The previous price increase did not yield the expected profitability, and the quality investment was effective. A further small price increase, combined with continued quality improvements, should help improve margins and reputation.
- 裁判：通过。理由：The specified price and quality investment comply with operating and spending limits.
  - 依据：Parameters “price”: 12.5 and “quality_investment”: 5000 specify the price change and quality spending.
  - 公开摘要：Penny Patty raises its menu price to 12.5 and invests in quality improvements.
  - 裁判认定的效果：价格→12.5；一次性支出 5,000；质量 +0.03
- 引擎：executed（OK）Effects within bounds；执行效果：价格→12.5；一次性支出 5,000；质量 +0.0432；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,001 份（上月 2,119，-119），售出 2,001，被拒 0；收入 25,008（上月 25,432，-424）；工资 8,750，租赁 2,100，投入 5,000（其中广告 0）；净利 -595（上月 -336，-258）；月末现金 44,069；价格 12.5，员工 7，营业 12 小时，质量 0.9864，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district. 参数 {"quality_investment": 3000, "promotion": 1000}
  - 理由：Investing in quality will reinforce our premium positioning and justify our higher prices, while a targeted promotion in the Central district, where we have the most potential for growth, will help us attract more customers.
- 裁判：通过。理由：Quality investment and a modest temporary promotion fit spending limits; no publicity or personal outreach is specified.
  - 依据：“Quality_investment”: 3000 funds quality; “promotion”: 1000 and “targeted promotion in the Central district” support modest temporary appeal.
  - 公开摘要：Ember & Oak Burgers invests in quality and runs a temporary promotion aimed at Central customers.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 1,612 份（上月 1,594，+18），售出 1,612，被拒 0；收入 25,790（上月 25,496，+293）；工资 8,750，租赁 2,210，投入 4,000（其中广告 0）；净利 -260（上月 -427，+167）；月末现金 54,313；价格 16.0，员工 7，营业 12 小时，质量 1.3298，口碑 1.0281
  - 口碑 1.0375→1.0281：service load 0.84: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works expands its opening hours to attract more customers and invests in quality improvements to enhance its reputation. 参数 {"hours_delta": 2, "quality_investment": 3000, "spend": 3000}
  - 理由：Expanding opening hours will increase customer access and potentially boost sales. Quality improvements will enhance our reputation and attract more customers.
- 裁判：通过。理由：The two-hour extension and quality investment meet all limits; spend repeats the investment budget rather than adding another measure.
  - 依据：“Hours_delta”: 2 extends opening; “quality_investment”: 3000 and “spend”: 3000 describe the same quality investment.
  - 公开摘要：Quickfire Burger Works extends daily opening by two hours and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；营业时间 +2 小时/天；质量 +0.03
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；营业时间 +2 小时/天；质量 +0.0349；实际现金支出 3,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,148 份（上月 2,217，-69），售出 2,148，被拒 0；收入 26,846（上月 27,714，-868）；工资 8,750，租赁 1,995，投入 3,000（其中广告 0）；净利 2,900（上月 2,688，+212）；月末现金 55,587；价格 12.5，员工 6，营业 14 小时，质量 1.0581，口碑 1.0

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective introduces a new seasonal menu and extends its daily opening hours to attract more customers in the Central district. 参数 {"price": 12.5, "hours_delta": 2, "quality_investment": 3000, "promotion": 2000}
  - 理由：Extending opening hours and introducing a new seasonal menu will increase visibility and attract more customers, especially in the Central district. The quality investment will improve the restaurant's reputation and customer satisfaction.
- 裁判：通过。理由：The opening extension, quality investment, and seasonal promotion comply with operating and spending limits.
  - 依据：“Hours_delta”: 2, “quality_investment”: 3000, and “promotion”: 2000 specify extended hours, quality spending, and seasonal-menu promotional appeal.
  - 公开摘要：Sprout Burger Collective extends opening by two hours, invests in quality, and promotes its seasonal menu.
  - 裁判认定的效果：一次性支出 5,000；营业时间 +2 小时/天；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 5,000；营业时间 +2 小时/天；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,277 份（上月 2,144，+133），售出 2,277，被拒 0；收入 28,467（上月 26,803，+1,664）；工资 8,750，租赁 2,250，投入 5,000（其中广告 0）；净利 511（上月 3,796，-3,285）；月末现金 34,306；价格 12.5，员工 6，营业 14 小时，质量 1.0932，口碑 0.9953
  - 口碑 0.9938→0.9953：service load 0.99: above 1.0 the reputation falls, below 1.0 it recovers

### 第 3 个月

- **外生事件**：无
- **裁判公告**（llm）：All five plans are approved. Quality investment gains are determined by the town with diminishing returns. Promotions provide temporary appeal; targeting a district alone does not constitute advertising or in-person solicitation. Crown & Griddle’s modest promotion is allocated 1000. Quickfire’s explicit advertising targets Central. Longer opening hours increase both capacity and wage requirements. Economic and demographic conditions remain town-determined.
- **裁判输出的校验问题**：MCD-2: effects.quality_delta 0.0432 clamped to 0.03；MCD-3: effects.quality_delta 0.0349 clamped to 0.03；MCD-4: effects.quality_delta 0.0349 clamped to 0.03；MCD-5: effects.quality_delta 0.0349 clamped to 0.03
- **裁判调用**：输入 7507 / 输出 1213（推理 100）词元，15.851 秒，扣费 0.0262784 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 2000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining current operations ensures stability, while a modest quality investment and a temporary promotion will enhance reputation and attract more customers without significant financial risk.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 2000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 2000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 2000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：The quality investment and modest promotion fit operating and spending limits.
  - 依据：“quality_investment”: 2000 funds quality; “targeted promotions” and “attractiveness_adjustment”: 0.05 support a 1000 promotion.
  - 公开摘要：Crown & Griddle invests in quality and runs a modest temporary promotion.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.0275；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；当月吸引力 +0.05；实际现金支出 3,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,419 份（上月 2,408，+11），售出 2,419，被拒 0；收入 31,449（上月 31,304，+145）；工资 11,667，租赁 2,520，投入 3,000（其中广告 0）；净利 1,997（上月 4,909，-2,912）；月末现金 78,993；价格 13.0，员工 8，营业 14 小时，质量 1.1198，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：The previous quality investment and price increase did not significantly improve profitability. A targeted promotion in the Central district, where there is a high potential for customer growth, combined with further quality improvements, should help attract more customers and improve reputation.
  - 具体性检查：退回 1 次，最终合格；最后一次要求：无
  - 第 1 稿：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "advertising": 2000, "target_district": "Central"}
- 裁判：通过。理由：The specified quality investment and promotion meet spending limits; district targeting does not imply publicity.
  - 依据：“quality_investment”: 5000; “promotion”: 2000; “attractiveness_adjustment”: 0.1 specify the investment and temporary promotion.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion aimed at Central customers.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,147 份（上月 2,001，+147），售出 2,147，被拒 0；收入 26,840（上月 25,008，+1,832）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 -1,477（上月 -595，-882）；月末现金 42,591；价格 12.5，员工 7，营业 12 小时，质量 1.0334，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on improving our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：Extending opening hours will increase service capacity and attract more customers, while quality improvements and promotions will enhance our reputation and appeal, especially in the Central district where we have a growing customer base.
- 裁判：通过。理由：Quality spending, a small promotion, and a two-hour extension satisfy the applicable limits.
  - 依据：“quality_investment”: 3000; “promotion”: 1000; “hours_delta”: 2 support quality, modest temporary appeal, and longer opening.
  - 公开摘要：Ember & Oak extends daily opening by two hours, invests in quality, and promotes itself to Central customers.
  - 裁判认定的效果：一次性支出 4,000；营业时间 +2 小时/天；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；营业时间 +2 小时/天；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 1,602 份（上月 1,612，-10），售出 1,602，被拒 0；收入 25,625（上月 25,790，-165）；工资 10,208，租赁 2,210，投入 4,000（其中广告 0）；净利 -1,812（上月 -260，-1,552）；月末现金 52,501；价格 16.0，员工 7，营业 14 小时，质量 1.3697，口碑 1.0211
  - 口碑 1.0281→1.0211：service load 0.71: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：Boosting advertising in the Central district will help increase awareness and attract more customers, while quality improvements will enhance our reputation and customer satisfaction.
- 裁判：通过。理由：Explicit Central advertising and quality investment fit the spending limits.
  - 依据：“advertising spend to target the Central district” and “advertising”: 2000 specify publicity; “quality_investment”: 3000 specifies quality spending.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.03；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,277 份（上月 2,148，+129），售出 2,277，被拒 0；收入 28,465（上月 26,846，+1,619）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 1,903（上月 2,900，-996）；月末现金 57,490；价格 12.5，员工 6，营业 14 小时，质量 1.093，口碑 1.0
  - 知名度变化：中 0.45→0.855

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective introduces a new seasonal menu and extends its daily opening hours to attract more customers in the Central district. 参数 {"price": 12.5, "hours_delta": 2, "quality_investment": 3000, "promotion": 2000}
  - 理由：Extending opening hours and investing in quality will increase service capacity and customer appeal, while the promotion will attract more customers in the Central district.
- 裁判：通过。理由：The quality investment, seasonal promotion, and extended hours remain within spending and operating limits.
  - 依据：“price”: 12.5; “hours_delta”: 2; “quality_investment”: 3000; “promotion”: 2000 and “new seasonal menu” support the recorded measures.
  - 公开摘要：Sprout extends daily opening by two hours, invests in quality, and promotes its seasonal menu.
  - 裁判认定的效果：价格→12.5；一次性支出 5,000；营业时间 +2 小时/天；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：价格→12.5；一次性支出 5,000；营业时间 +2 小时/天；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,249 份（上月 2,277，-28），售出 2,249，被拒 0；收入 28,114（上月 28,467，-352）；工资 10,000，租赁 2,250，投入 5,000（其中广告 0）；净利 -944（上月 511，-1,454）；月末现金 33,363；价格 12.5，员工 6，营业 16 小时，质量 1.1364，口碑 0.9965
  - 口碑 0.9953→0.9965：service load 0.85: above 1.0 the reputation falls, below 1.0 it recovers

### 第 4 个月

- **外生事件**：无
- **裁判公告**（llm）：All five plans are approved. Quality investments are recorded for gains determined by the town. Promotions provide temporary appeal; district targeting alone does not constitute advertising or in-person solicitation. Crown & Griddle’s modest promotion is allocated 1000, consistently with last month. Quickfire’s advertising targets Central. Opening-hour extensions increase both capacity and wage requirements. Economic and demographic conditions remain town-determined.
- **裁判输出的校验问题**：MCD-1: effects.quality_delta 0.0349 clamped to 0.03；MCD-2: effects.quality_delta 0.0432 clamped to 0.03；MCD-3: effects.quality_delta 0.0349 clamped to 0.03；MCD-4: effects.quality_delta 0.0349 clamped to 0.03；MCD-5: effects.quality_delta 0.0349 clamped to 0.03
- **裁判调用**：输入 8312 / 输出 1093（推理 0）词元，11.209 秒，扣费 0.0270909 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining current operations ensures stability, while a quality investment and promotion will enhance reputation and customer satisfaction without risking solvency.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：Quality investment and a modest promotion are affordable and within limits.
  - 依据：“quality_investment”: 3000; “targeted promotions” and “attractiveness_adjustment”: 0.05 support a 1000 promotion allocation.
  - 公开摘要：Crown & Griddle invests in quality and runs a modest temporary promotion.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 2,412 份（上月 2,419，-7），售出 2,412，被拒 0；收入 31,360（上月 31,449，-89）；工资 11,667，租赁 2,520，投入 4,000（其中广告 0）；净利 943（上月 1,997，-1,054）；月末现金 79,936；价格 13.0，员工 8，营业 14 小时，质量 1.1597，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on increasing customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：Based on the previous month's results, the investment in quality and promotion has shown some improvement in units sold, but the net profit remains negative. Further investment in quality and promotion can help increase customer satisfaction and attract more customers from neighboring districts, especially Central, which has a higher customer equivalent.
- 裁判：通过。理由：The specified quality investment and promotion fit spending limits; no publicity or personal canvassing is described.
  - 依据：“quality_investment”: 5000, “promotion”: 2000, and “attractiveness_adjustment”: 0.1.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,165 份（上月 2,147，+18），售出 2,165，被拒 0；收入 27,060（上月 26,840，+220）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 -1,343（上月 -1,477，+134）；月末现金 41,248；价格 12.5，员工 7，营业 12 小时，质量 1.0804，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：Extending opening hours will increase service capacity and attract more customers, while quality improvements and a promotion in the Central district will enhance our reputation and sales.
- 裁判：通过。理由：Quality investment, a small promotion, and extension to sixteen daily hours meet the limits.
  - 依据：“quality_investment”: 3000; “promotion”: 1000 and “targeted promotion”; “hours_delta”: 2.
  - 公开摘要：Ember & Oak invests in quality, runs a Central-focused promotion, and extends daily opening by two hours.
  - 裁判认定的效果：一次性支出 4,000；营业时间 +2 小时/天；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；营业时间 +2 小时/天；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 1,620 份（上月 1,602，+19），售出 1,620，被拒 0；收入 25,923（上月 25,625，+298）；工资 11,667，租赁 2,210，投入 4,000（其中广告 0）；净利 -3,101（上月 -1,812，-1,288）；月末现金 49,400；价格 16.0，员工 7，营业 16 小时，质量 1.4，口碑 1.0158
  - 口碑 1.0211→1.0158：service load 0.63: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：By increasing advertising in the Central district, we can boost our visibility and attract more customers from that area. Investing in quality improvements will help us maintain our reputation and potentially increase our market share.
- 裁判：通过。理由：Explicit Central advertising and quality investment are affordable and within limits.
  - 依据：“advertising”: 2000 and “target the Central district”; “quality_investment”: 3000.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.03；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,297 份（上月 2,277，+20），售出 2,297，被拒 0；收入 28,716（上月 28,465，+251）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 2,059（上月 1,903，+156）；月末现金 59,549；价格 12.5，员工 6，营业 14 小时，质量 1.1279，口碑 1.0
  - 知名度变化：中 0.855→0.9298

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective introduces a new seasonal menu and extends its daily opening hours to attract more customers in the Central district. 参数 {"price": 12.5, "hours_delta": 2, "quality_investment": 3000, "promotion": 2000}
  - 理由：Extending opening hours and investing in quality will increase service capacity and customer appeal, while the promotion will further boost visibility in the Central district where we have the highest potential for growth.
- 裁判：通过。理由：Specified investment and promotion meet spending limits; the two-hour extension brings daily opening to eighteen hours.
  - 依据：“price”: 12.5; “hours_delta”: 2; “quality_investment”: 3000; “promotion”: 2000 and “new seasonal menu”.
  - 公开摘要：Sprout maintains its price, invests in quality, promotes its seasonal menu, and extends daily opening by two hours.
  - 裁判认定的效果：价格→12.5；一次性支出 5,000；营业时间 +2 小时/天；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：价格→12.5；一次性支出 5,000；营业时间 +2 小时/天；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,309 份（上月 2,249，+60），售出 2,309，被拒 0；收入 28,867（上月 28,114，+753）；工资 11,250，租赁 2,250，投入 5,000（其中广告 0）；净利 -1,757（上月 -944，-814）；月末现金 31,606；价格 12.5，员工 6，营业 18 小时，质量 1.1796，口碑 0.9974
  - 口碑 0.9965→0.9974：service load 0.78: above 1.0 the reputation falls, below 1.0 it recovers

### 第 5 个月

- **外生事件**：无
- **裁判公告**（llm）：Four plans are approved. Sprout’s proposed extension exceeds the daily opening-hours limit, so its plan is rejected without effects. Quality investment gains are determined by the town. Promotions provide temporary appeal; district targeting alone does not constitute advertising or in-person solicitation. Crown & Griddle’s modest promotion receives the same 1000 allocation as previously. Quickfire’s advertising targets Central. Economic and demographic conditions remain town-determined.
- **裁判调用**：输入 9064 / 输出 1100（推理 0）词元，12.235 秒，扣费 0.0290409 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining current operations ensures stability, while a quality investment and temporary promotion will enhance customer satisfaction and reputation without risking solvency.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：Quality investment and a modest promotion are within spending limits and consistent with prior treatment.
  - 依据：“quality_investment”: 3000 supports investment; “targeted promotions” and “attractiveness_adjustment”: 0.05 support a 1000 promotion, consistent with prior months.
  - 公开摘要：Crown & Griddle invests in quality and runs a modest temporary promotion.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.01；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 2,477 份（上月 2,412，+65），售出 2,477，被拒 0；收入 32,200（上月 31,360，+840）；工资 11,667，租赁 2,520，投入 4,000（其中广告 0）；净利 1,456（上月 943，+513）；月末现金 81,392；价格 13.0，员工 8，营业 14 小时，质量 1.1996，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：Based on the previous month's results, the quality investment and promotion have shown some positive effects, but the net profit is still negative. Increasing quality and attractiveness can help improve reputation and attract more customers, which is essential for long-term profitability.
- 裁判：通过。理由：The stated quality investment and promotion fit spending limits.
  - 依据：“quality_investment”: 5000, “promotion”: 2000, and “attractiveness_adjustment”: 0.1 specify the investment, promotional cost, and temporary appeal.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.01；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,231 份（上月 2,165，+67），售出 2,231，被拒 0；收入 27,892（上月 27,060，+833）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 -836（上月 -1,343，+508）；月末现金 40,412；价格 12.5，员工 7，营业 12 小时，质量 1.1274，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：We need to continue improving our quality to justify our premium pricing and increase our reputation. A targeted promotion in the Central district, where our sales are currently lower, can help us attract more customers. Extending our opening hours will allow us to serve more customers and increase our revenue.
- 裁判：通过。理由：Spending and the extension to 18 daily hours are permitted; the town determines any investment gain.
  - 依据：“quality_investment”: 3000, “promotion”: 1000, “targeted promotion in the Central district”, and “hours_delta”: 2 support the recorded measures.
  - 公开摘要：Ember & Oak invests in quality, runs a Central-focused promotion, and extends daily opening by two hours.
  - 裁判认定的效果：一次性支出 4,000；营业时间 +2 小时/天；质量 +0.01；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；营业时间 +2 小时/天；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 1,643 份（上月 1,620，+22），售出 1,643，被拒 0；收入 26,281（上月 25,923，+359）；工资 13,125，租赁 2,210，投入 4,000（其中广告 0）；净利 -4,355（上月 -3,101，-1,254）；月末现金 45,046；价格 16.0，员工 7，营业 18 小时，质量 1.4，口碑 1.0118
  - 口碑 1.0158→1.0118：service load 0.57: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：Continuing to focus on Central district advertising will help increase brand awareness and attract more customers. Quality improvements will enhance our reputation and differentiate us from competitors.
- 裁判：通过。理由：Explicit Central advertising and quality investment meet spending limits.
  - 依据：“advertising”: 2000 and “target the Central district” specify publicity; “quality_investment”: 3000 specifies the quality investment.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.01；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,366 份（上月 2,297，+69），售出 2,366，被拒 0；收入 29,580（上月 28,716，+864）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 2,595（上月 2,059，+536）；月末现金 62,144；价格 12.5，员工 6，营业 14 小时，质量 1.1628，口碑 1.0
  - 知名度变化：中 0.9298→0.9436

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective introduces a new seasonal menu and extends its daily opening hours to attract more customers in the Central district. 参数 {"price": 12.5, "hours_delta": 2, "quality_investment": 3000, "promotion": 2000}
  - 理由：To increase visibility and attract more customers in the Central district, I will extend opening hours, invest in quality, and run a promotion. This aligns with our strategy to grow our customer base and improve our reputation.
- 裁判：拒绝。理由：Adding two hours to the current 18 would exceed the 18-hour daily limit; the entire plan is rejected.
  - 依据：“hours_delta”: 2 would increase current daily opening from 18 to 20 hours; no proposed effects are applied.
  - 公开摘要：Sprout’s plan is rejected because its proposed opening-hour extension exceeds the permitted daily maximum.
  - 裁判认定的效果：无变化
- 引擎：rejected_by_environment（ENV_REJECTED）Adding two hours to the current 18 would exceed the 18-hour daily limit; the entire plan is rejected.；执行效果：无变化；实际现金支出 0
- 结果：需求 2,099 份（上月 2,309，-211），售出 2,099，被拒 0；收入 26,233（上月 28,867，-2,634）；工资 11,250，租赁 2,250，投入 0（其中广告 0）；净利 1,715（上月 -1,757，+3,473）；月末现金 33,321；价格 12.5，员工 6，营业 18 小时，质量 1.1796，口碑 0.998
  - 口碑 0.9974→0.998：service load 0.71: above 1.0 the reputation falls, below 1.0 it recovers

### 第 6 个月

- **外生事件**：无
- **裁判公告**（llm）：Three plans are approved. Ember & Oak and Sprout propose opening-hour extensions beyond the 18-hour daily limit; their entire plans are rejected without effects. Quality investments are recorded for town-determined gains. Promotions provide temporary appeal, while explicit advertising improves district awareness. Crown & Griddle’s modest promotion receives the same allocation as previously. Economic and demographic conditions remain town-determined.
- **裁判输出的校验问题**：MCD-1: effects.quality_delta 0.0399 clamped to 0.03；MCD-2: effects.quality_delta 0.0432 clamped to 0.03；MCD-4: effects.quality_delta 0.0349 clamped to 0.03
- **裁判调用**：输入 9732 / 输出 1053（推理 0）词元，11.356 秒，扣费 0.0302409 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining current operations ensures stability, while a modest quality investment and temporary promotion can enhance customer satisfaction without significant risk.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：Quality investment and a modest promotion comply with spending limits and established treatment.
  - 依据：“quality_investment”: 3000 funds enhancements; “targeted promotions” and “attractiveness_adjustment”: 0.05 support a 1000 promotion allocation, consistent with prior months.
  - 公开摘要：Crown & Griddle invests in quality and runs a modest temporary promotion.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 2,527 份（上月 2,477，+50），售出 2,527，被拒 0；收入 32,848（上月 32,200，+647）；工资 11,667，租赁 2,520，投入 4,000（其中广告 0）；净利 1,850（上月 1,456，+395）；月末现金 83,242；价格 13.0，员工 8，营业 14 小时，质量 1.2395，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：Despite previous investments, the net profit remains negative. A targeted promotion and quality investment can attract more customers and improve reputation, especially in the Central district where competition is high.
- 裁判：通过。理由：The specified quality investment and promotion comply with spending and temporary appeal limits.
  - 依据：“quality_investment”: 5000; “promotion”: 2000; “attractiveness_adjustment”: 0.1.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,300 份（上月 2,231，+68），售出 2,300，被拒 0；收入 28,745（上月 27,892，+853）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 -315（上月 -836，+520）；月末现金 40,097；价格 12.5，员工 7，营业 12 小时，质量 1.1744，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：We need to continue improving our quality to justify our premium pricing and maintain our reputation. Extending our opening hours will help us serve more customers, especially in the Central district where our awareness is moderate. A temporary promotion will help attract more customers.
- 裁判：拒绝。理由：Adding two hours to the current 18 exceeds the 18-hour daily limit; the entire plan is rejected.
  - 依据：“hours_delta”: 2 requests an extension from the current 18 hours to 20.
  - 公开摘要：Ember & Oak’s plan is rejected because its proposed opening hours exceed the daily limit.
  - 裁判认定的效果：无变化
- 引擎：rejected_by_environment（ENV_REJECTED）Adding two hours to the current 18 exceeds the 18-hour daily limit; the entire plan is rejected.；执行效果：无变化；实际现金支出 0
- 结果：需求 1,549 份（上月 1,643，-94），售出 1,549，被拒 0；收入 24,782（上月 26,281，-1,500）；工资 13,125，租赁 2,210，投入 0（其中广告 0）；净利 -1,209（上月 -4,355，+3,145）；月末现金 43,836；价格 16.0，员工 7，营业 18 小时，质量 1.4，口碑 1.0089
  - 口碑 1.0118→1.0089：service load 0.54: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：Continuing to focus on Central district advertising and quality improvements will help increase our market share and reputation in the most populated area of the town.
- 裁判：通过。理由：Explicit Central advertising and quality investment comply with spending limits.
  - 依据：“advertising spend to target the Central district” and “advertising”: 2000; “quality_investment”: 3000.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.03；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,416 份（上月 2,366，+50），售出 2,416，被拒 0；收入 30,202（上月 29,580，+622）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 2,980（上月 2,595，+386）；月末现金 65,124；价格 12.5，员工 6，营业 14 小时，质量 1.1977，口碑 1.0
  - 知名度变化：中 0.9436→0.9461

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective introduces a new seasonal menu and extends its daily opening hours to attract more customers in the Central district. 参数 {"price": 12.5, "hours_delta": 2, "quality_investment": 3000, "promotion": 2000}
  - 理由：The plan aims to increase customer attraction by extending opening hours, investing in quality, and promoting a new seasonal menu. This should help boost sales and reputation in the Central district.
- 裁判：拒绝。理由：Adding two hours to the current 18 exceeds the 18-hour daily limit; the entire plan is rejected.
  - 依据：“hours_delta”: 2 requests an extension from the current 18 hours to 20.
  - 公开摘要：Sprout Burger Collective’s plan is rejected because its proposed opening hours exceed the daily limit.
  - 裁判认定的效果：无变化
- 引擎：rejected_by_environment（ENV_REJECTED）Adding two hours to the current 18 exceeds the 18-hour daily limit; the entire plan is rejected.；执行效果：无变化；实际现金支出 0
- 结果：需求 2,076 份（上月 2,099，-23），售出 2,076，被拒 0；收入 25,948（上月 26,233，-285）；工资 11,250，租赁 2,250，投入 0（其中广告 0）；净利 1,550（上月 1,715，-165）；月末现金 34,871；价格 12.5，员工 6，营业 18 小时，质量 1.1796，口碑 0.9985
  - 口碑 0.998→0.9985：service load 0.70: above 1.0 the reputation falls, below 1.0 it recovers

### 第 7 个月

- **外生事件**：无
- **裁判公告**（llm）：Four plans are approved. Ember & Oak’s proposed extension exceeds the 18-hour daily opening limit, so its entire plan is rejected. Quality investment gains are determined by the town. Promotions provide temporary appeal; only explicit publicity receives advertising effects. Crown & Griddle’s modest promotion retains its previous allocation. Sprout’s stated spend is treated as one combined budget, not duplicated. Economic and demographic conditions remain town-determined.
- **裁判输出的校验问题**：MCD-1: effects.quality_delta 0.05 clamped to 0.03；MCD-2: effects.quality_delta 0.05 clamped to 0.03；MCD-4: effects.quality_delta 0.05 clamped to 0.03；MCD-5: effects.quality_delta 0.05 clamped to 0.03
- **裁判调用**：输入 10425 / 输出 1129（推理 41）词元，13.123 秒，扣费 0.0327334 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining current operations ensures stability, while targeted quality investments and promotions will enhance reputation and customer satisfaction without risking solvency.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle will focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：Quality investment and a modest promotion meet spending limits and follow previous allocations.
  - 依据：“quality_investment”: 3000; “targeted promotions” and “attractiveness_adjustment”: 0.05 support the established 1000 promotion allocation.
  - 公开摘要：Crown & Griddle invests in quality and runs a modest temporary promotion.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 2,511 份（上月 2,527，-16），售出 2,511，被拒 0；收入 32,646（上月 32,848，-202）；工资 11,667，租赁 2,520，投入 4,000（其中广告 0）；净利 1,727（上月 1,850，-123）；月末现金 84,969；价格 13.0，员工 8，营业 14 小时，质量 1.2794，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：Despite consistent quality investments and promotions, the net profit remains negative. Further quality improvements and a temporary promotion can enhance reputation and attract more customers, especially from neighboring districts.
- 裁判：通过。理由：The stated quality investment and promotion fit applicable limits.
  - 依据：“quality_investment”: 5000, “promotion”: 2000, and “attractiveness_adjustment”: 0.1 specify investment and promotional effects.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,313 份（上月 2,300，+14），售出 2,313，被拒 0；收入 28,918（上月 28,745，+172）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 -210（上月 -315，+105）；月末现金 39,887；价格 12.5，员工 7，营业 12 小时，质量 1.2214，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：We need to improve our quality to justify our premium pricing and increase our customer appeal. A targeted promotion in the Central district, where our sales are strongest, will help us attract more customers. Extending our daily opening hours will allow us to serve more customers and increase our revenue.
- 裁判：拒绝。理由：Extending the current 18-hour day by two hours exceeds the daily opening limit; the entire plan is rejected.
  - 依据：“hours_delta”: 2 and “extending our daily opening hours” would increase the current 18-hour day to 20 hours.
  - 公开摘要：Ember & Oak’s plan is rejected because its proposed opening-hour extension exceeds the daily limit.
  - 裁判认定的效果：无变化
- 引擎：rejected_by_environment（ENV_REJECTED）Extending the current 18-hour day by two hours exceeds the daily opening limit; the entire plan is rejected.；执行效果：无变化；实际现金支出 0
- 结果：需求 1,497 份（上月 1,549，-52），售出 1,497，被拒 0；收入 23,953（上月 24,782，-829）；工资 13,125，租赁 2,210，投入 0（其中广告 0）；净利 -1,682（上月 -1,209，-472）；月末现金 42,154；价格 16.0，员工 7，营业 18 小时，质量 1.4，口碑 1.0067
  - 口碑 1.0089→1.0067：service load 0.52: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：Continuing to focus on Central district advertising and quality improvements to increase market share and reputation.
- 裁判：通过。理由：Explicit Central advertising and quality investment fit the spending limits.
  - 依据：“advertising spend to target the Central district”; “advertising”: 2000; “quality_investment”: 3000.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.03；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,393 份（上月 2,416，-23），售出 2,393，被拒 0；收入 29,918（上月 30,202，-284）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 2,804（上月 2,980，-176）；月末现金 67,928；价格 12.5，员工 6，营业 14 小时，质量 1.2326，口碑 1.0
  - 知名度变化：中 0.9461→0.9466

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective introduces a new seasonal menu and invests in quality improvements to enhance customer appeal and increase sales. 参数 {"spend": 5000, "quality_investment": 5000, "attractiveness_adjustment": 0.1}
  - 理由：Investing in quality and a seasonal menu can differentiate Sprout from competitors and attract more customers, especially in the Central district where we have a strong presence.
- 裁判：通过。理由：The seasonal menu and quality investment share the stated budget, consistent with previous seasonal-menu plans.
  - 依据：“new seasonal menu”; “spend”: 5000 and “quality_investment”: 5000 describe one budget; “attractiveness_adjustment”: 0.1 specifies temporary appeal.
  - 公开摘要：Sprout Burger Collective invests in quality and introduces a seasonal menu with temporary promotional appeal.
  - 裁判认定的效果：一次性支出 5,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 5,000；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,270 份（上月 2,076，+194），售出 2,270，被拒 0；收入 28,377（上月 25,948，+2,428）；工资 11,250，租赁 2,250，投入 5,000（其中广告 0）；净利 -2,041（上月 1,550，-3,592）；月末现金 32,829；价格 12.5，员工 6，营业 18 小时，质量 1.2228，口碑 0.9989
  - 口碑 0.9985→0.9989：service load 0.76: above 1.0 the reputation falls, below 1.0 it recovers

### 第 8 个月

- **外生事件**：无
- **裁判公告**（llm）：Four plans are approved. Ember & Oak’s proposed extension would exceed the 18-hour daily limit, so its entire plan is rejected. Crown & Griddle’s modest promotion retains its previous allocation. Sprout’s stated spend is one combined budget, not duplicated. Quality gains are determined by the town; promotions provide temporary appeal, while explicit advertising improves awareness. Economic and demographic conditions remain town-determined.
- **裁判输出的校验问题**：MCD-1: effects.quality_delta 0.0399 clamped to 0.03；MCD-2: effects.quality_delta 0.047 clamped to 0.03；MCD-4: effects.quality_delta 0.0349 clamped to 0.03；MCD-5: effects.quality_delta 0.0432 clamped to 0.03
- **裁判调用**：输入 10412 / 输出 1147（推理 54）词元，13.197 秒，扣费 0.0328809 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle will continue to focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining the current strategy of quality investment and modest promotions has been effective in stabilizing revenue and reputation. Further small improvements will help sustain this trend without risking overextension.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle will continue to focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle will continue to focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle will continue to focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：Quality investment and a modest promotion fit spending limits and retain the previous promotional allocation.
  - 依据：“quality_investment”: 3000; “targeted promotions” and “attractiveness_adjustment”: 0.05 support the established 1000 promotion allocation.
  - 公开摘要：Crown & Griddle invests in quality and runs a modest temporary promotion.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 2,530 份（上月 2,511，+18），售出 2,530，被拒 0；收入 32,886（上月 32,646，+240）；工资 11,667，租赁 2,520，投入 4,000（其中广告 0）；净利 1,874（上月 1,727，+146）；月末现金 86,843；价格 13.0，员工 8，营业 14 小时，质量 1.3193，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：Continuing to invest in quality and promotions to improve reputation and customer satisfaction, while keeping the price low to maintain competitiveness.
- 裁判：通过。理由：The specified quality investment and temporary promotion are within spending limits.
  - 依据：“quality_investment”: 5000, “promotion”: 2000, and “attractiveness_adjustment”: 0.1 specify investment, promotional cost, and temporary appeal.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,350 份（上月 2,313，+37），售出 2,350，被拒 0；收入 29,375（上月 28,918，+458）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 69（上月 -210，+279）；月末现金 39,956；价格 12.5，员工 7，营业 12 小时，质量 1.2684，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：We need to improve our quality to justify our premium pricing and increase our appeal in the Central district, which has the highest customer equivalents. Extending our opening hours will help us capture more customers during peak times.
- 裁判：拒绝。理由：Adding two hours to the current 18-hour day exceeds the daily opening limit; the entire plan is rejected.
  - 依据：“hours_delta”: 2 and “extending our daily opening hours” would increase daily opening from 18 to 20 hours.
  - 公开摘要：Ember & Oak’s plan is rejected because its proposed opening-hour extension exceeds the daily limit.
  - 裁判认定的效果：无变化
- 引擎：rejected_by_environment（ENV_REJECTED）Adding two hours to the current 18-hour day exceeds the daily opening limit; the entire plan is rejected.；执行效果：无变化；实际现金支出 0
- 结果：需求 1,464 份（上月 1,497，-33），售出 1,464，被拒 0；收入 23,425（上月 23,953，-527）；工资 13,125，租赁 2,210，投入 0（其中广告 0）；净利 -1,982（上月 -1,682，-301）；月末现金 40,172；价格 16.0，员工 7，营业 18 小时，质量 1.4，口碑 1.005
  - 口碑 1.0067→1.005：service load 0.51: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：Continuing to focus on Central district advertising and quality improvements will help maintain and grow market share against competitors like Sprout and Ember & Oak.
- 裁判：通过。理由：Explicit Central advertising and quality investment fit spending limits.
  - 依据：“advertising”: 2000 and “target the Central district” specify publicity; “quality_investment”: 3000 specifies investment.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.03；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,408 份（上月 2,393，+15），售出 2,408，被拒 0；收入 30,103（上月 29,918，+185）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 2,919（上月 2,804，+115）；月末现金 70,847；价格 12.5，员工 6，营业 14 小时，质量 1.2675，口碑 1.0

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective introduces a new seasonal menu and invests in quality improvements to enhance customer appeal and increase sales. 参数 {"spend": 5000, "quality_investment": 5000, "attractiveness_adjustment": 0.1}
  - 理由：Investing in quality and seasonal menu will improve our reputation and attract more customers, especially in the Central district where we have the most potential.
- 裁判：通过。理由：The seasonal menu and quality investment retain the previous combined-budget treatment and fit spending limits.
  - 依据：“spend”: 5000 and “quality_investment”: 5000 describe one budget; “new seasonal menu” and “attractiveness_adjustment”: 0.1 support temporary appeal.
  - 公开摘要：Sprout Burger Collective invests in quality and introduces a seasonal menu with temporary promotional appeal.
  - 裁判认定的效果：一次性支出 5,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 5,000；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,298 份（上月 2,270，+28），售出 2,298，被拒 0；收入 28,721（上月 28,377，+344）；工资 11,250，租赁 2,250，投入 5,000（其中广告 0）；净利 -1,842（上月 -2,041，+200）；月末现金 30,988；价格 12.5，员工 6，营业 18 小时，质量 1.266，口碑 0.9992
  - 口碑 0.9989→0.9992：service load 0.77: above 1.0 the reputation falls, below 1.0 it recovers

### 第 9 个月

- **外生事件**：无
- **裁判公告**（llm）：Four plans are approved. Ember & Oak’s proposed extension exceeds the 18-hour daily opening limit, so its entire plan is rejected. Crown & Griddle’s modest promotion retains its previous allocation. Sprout’s stated spend is treated as one combined budget, not duplicated. Quality gains are determined by the town; temporary promotions and explicit advertising receive distinct effects. Economic and demographic conditions remain town-determined.
- **裁判调用**：输入 10472 / 输出 1127（推理 66）词元，13.752 秒，扣费 0.0328309 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining the current operations while making small, reversible improvements in quality and customer appeal will help sustain profitability and reputation without significant risk.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle will continue to focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle will continue to focus on maintaining its current operations while subtly improving customer satisfaction through targeted promotions and quality enhancements. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：Quality investment and a modest promotion are affordable and consistent with previous allocations.
  - 依据：“quality_investment”: 3000; “targeted promotions” receives the previous 1000 allocation; “attractiveness_adjustment”: 0.05.
  - 公开摘要：Crown & Griddle invests in quality and continues a modest temporary promotion.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.01；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 2,548 份（上月 2,530，+18），售出 2,548，被拒 0；收入 33,120（上月 32,886，+234）；工资 11,667，租赁 2,520，投入 4,000（其中广告 0）；净利 2,016（上月 1,874，+143）；月末现金 88,859；价格 13.0，员工 8，营业 14 小时，质量 1.3592，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：Continuing the quality and promotion strategy has shown gradual improvement in profit and reputation. Further investment in quality and a temporary promotion should help attract more customers and improve overall performance.
- 裁判：通过。理由：The stated quality investment and temporary promotion meet spending limits.
  - 依据：“quality_investment”: 5000; “promotion”: 2000; “attractiveness_adjustment”: 0.1.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.01；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,385 份（上月 2,350，+35），售出 2,385，被拒 0；收入 29,809（上月 29,375，+434）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 334（上月 69，+265）；月末现金 40,289；价格 12.5，员工 7，营业 12 小时，质量 1.3154，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：Despite previous rejections, we need to continue improving our quality and customer appeal. A targeted promotion in the Central district, where our awareness is moderate, can help us gain more traction. Extending our opening hours slightly will allow us to serve more customers without exceeding the daily limit.
- 裁判：拒绝。理由：Adding two hours to the current 18-hour schedule exceeds the daily opening limit; the entire plan is rejected.
  - 依据：“hours_delta”: 2 requests an extension from the current 18 daily hours to 20.
  - 公开摘要：Ember & Oak’s plan is rejected because its proposed opening-hours extension exceeds the daily limit.
  - 裁判认定的效果：无变化
- 引擎：rejected_by_environment（ENV_REJECTED）Adding two hours to the current 18-hour schedule exceeds the daily opening limit; the entire plan is rejected.；执行效果：无变化；实际现金支出 0
- 结果：需求 1,433 份（上月 1,464，-31），售出 1,433，被拒 0；收入 22,930（上月 23,425，-496）；工资 13,125，租赁 2,210，投入 0（其中广告 0）；净利 -2,265（上月 -1,982，-283）；月末现金 37,907；价格 16.0，员工 7，营业 18 小时，质量 1.4，口碑 1.0037
  - 口碑 1.005→1.0037：service load 0.50: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：Continuing to invest in quality and advertising in the Central district will help maintain and improve our reputation while increasing our visibility and customer base.
- 裁判：通过。理由：Explicit Central advertising and quality investment meet spending limits.
  - 依据：“advertising”: 2000 and “target the Central district”; “quality_investment”: 3000.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.01；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,423 份（上月 2,408，+15），售出 2,423，被拒 0；收入 30,285（上月 30,103，+183）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 3,032（上月 2,919，+113）；月末现金 73,879；价格 12.5，员工 6，营业 14 小时，质量 1.3024，口碑 1.0

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective introduces a new seasonal menu and invests in quality improvements to enhance customer appeal and increase sales. 参数 {"spend": 5000, "quality_investment": 5000, "attractiveness_adjustment": 0.1}
  - 理由：Investing in quality and introducing a seasonal menu can help improve our reputation and attract more customers, especially in the Central district where we have the highest potential. This will also help us differentiate ourselves from competitors.
- 裁判：通过。理由：The seasonal-menu promotion and quality investment retain the previous combined budget treatment.
  - 依据：“spend”: 5000 and “quality_investment”: 5000 identify one budget; “new seasonal menu” and “attractiveness_adjustment”: 0.1 support temporary appeal.
  - 公开摘要：Sprout Burger Collective invests in quality and introduces a seasonal menu with temporary promotional appeal.
  - 裁判认定的效果：一次性支出 5,000；质量 +0.01；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 5,000；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,324 份（上月 2,298，+26），售出 2,324，被拒 0；收入 29,052（上月 28,721，+331）；工资 11,250，租赁 2,250，投入 5,000（其中广告 0）；净利 -1,650（上月 -1,842，+192）；月末现金 29,338；价格 12.5，员工 6，营业 18 小时，质量 1.3092，口碑 0.9994
  - 口碑 0.9992→0.9994：service load 0.78: above 1.0 the reputation falls, below 1.0 it recovers

### 第 10 个月

- **外生事件**：无
- **裁判公告**（llm）：Four plans are approved. Ember & Oak’s proposed extension exceeds the 18-hour daily opening limit, so its entire plan is rejected. Crown & Griddle’s modest promotion retains its previous allocation. Sprout’s stated spending remains one combined budget, not duplicated. Quality investment gains are determined by the town. Temporary promotions and explicit advertising receive separate effects; economic and demographic conditions remain town-determined.
- **裁判调用**：输入 10425 / 输出 1080（推理 0）词元，10.715 秒，扣费 0.0322434 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining the current strategy of quality improvements and modest promotions has proven effective, and I want to continue this approach to ensure steady growth and customer satisfaction without taking unnecessary risks.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：Quality investment and a modest promotion are affordable and consistent with the previously approved allocation.
  - 依据：“quality_investment”: 3000; “targeted promotions” and “attractiveness_adjustment”: 0.05 support the established 1000 promotion allocation.
  - 公开摘要：Crown & Griddle invests in quality and continues a modest temporary promotion.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.01；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 2,565 份（上月 2,548，+18），售出 2,565，被拒 0；收入 33,351（上月 33,120，+231）；工资 11,667，租赁 2,520，投入 4,000（其中广告 0）；净利 2,157（上月 2,016，+141）；月末现金 91,016；价格 13.0，员工 8，营业 14 小时，质量 1.3991，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：Continuing the quality and promotion strategy has shown gradual improvement in profit and reputation. Further investment in quality and a temporary promotion should help attract more customers and improve profitability.
- 裁判：通过。理由：The stated quality investment and promotion fit spending limits and available funds.
  - 依据：“quality_investment”: 5000, “promotion”: 2000, and “attractiveness_adjustment”: 0.1 specify the investment and promotional effects.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.01；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,418 份（上月 2,385，+34），售出 2,418，被拒 0；收入 30,229（上月 29,809，+420）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 590（上月 334，+256）；月末现金 40,879；价格 12.5，员工 7，营业 12 小时，质量 1.3624，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：Despite previous rejections, we need to continue improving quality and customer appeal. A targeted promotion in the Central district, where we have the most potential, combined with extending our opening hours, will help us attract more customers and improve our reputation.
- 裁判：拒绝。理由：Adding two hours to the current 18-hour day exceeds the daily opening limit; the entire plan is rejected.
  - 依据：“hours_delta”: 2 and “extending our daily opening hours” would raise daily opening from 18 to 20 hours.
  - 公开摘要：Ember & Oak’s plan is rejected because its proposed opening extension exceeds permitted hours.
  - 裁判认定的效果：无变化
- 引擎：rejected_by_environment（ENV_REJECTED）Adding two hours to the current 18-hour day exceeds the daily opening limit; the entire plan is rejected.；执行效果：无变化；实际现金支出 0
- 结果：需求 1,404 份（上月 1,433，-29），售出 1,404，被拒 0；收入 22,466（上月 22,930，-464）；工资 13,125，租赁 2,210，投入 0（其中广告 0）；净利 -2,530（上月 -2,265，-265）；月末现金 35,377；价格 16.0，员工 7，营业 18 小时，质量 1.4，口碑 1.0028
  - 口碑 1.0037→1.0028：service load 0.49: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：Continuing to invest in quality and advertising in the Central district will help maintain and improve our reputation, attract more customers, and solidify our position as an efficient and reliable option.
- 裁判：通过。理由：Explicit Central advertising and quality investment are within spending limits.
  - 依据：“advertising”: 2000 and “target the Central district” specify publicity; “quality_investment”: 3000 specifies investment.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.01；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,437 份（上月 2,423，+14），售出 2,437，被拒 0；收入 30,457（上月 30,285，+172）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 3,138（上月 3,032，+106）；月末现金 77,017；价格 12.5，员工 6，营业 14 小时，质量 1.3373，口碑 1.0

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective invests in quality and introduces a new seasonal menu with temporary promotional appeal to attract more customers in the Central district. 参数 {"spend": 5000, "quality_investment": 5000, "attractiveness_adjustment": 0.1}
  - 理由：Continuing to invest in quality and promotional appeal will help improve our reputation and attract more customers, especially in the Central district where we have the most potential.
- 裁判：通过。理由：The combined investment and seasonal promotion retain the previously approved single-budget treatment.
  - 依据：“spend”: 5000 and “quality_investment”: 5000 identify one budget; “temporary promotional appeal” and “attractiveness_adjustment”: 0.1 specify promotion.
  - 公开摘要：Sprout Burger Collective invests in quality and introduces a seasonal menu with temporary promotional appeal.
  - 裁判认定的效果：一次性支出 5,000；质量 +0.01；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 5,000；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,349 份（上月 2,324，+25），售出 2,349，被拒 0；收入 29,366（上月 29,052，+315）；工资 11,250，租赁 2,250，投入 5,000（其中广告 0）；净利 -1,467（上月 -1,650，+183）；月末现金 27,870；价格 12.5，员工 6，营业 18 小时，质量 1.3524，口碑 0.9995
  - 口碑 0.9994→0.9995：service load 0.79: above 1.0 the reputation falls, below 1.0 it recovers

### 第 11 个月

- **外生事件**：无
- **裁判公告**（llm）：Four plans are approved. Ember & Oak’s proposed extension would exceed the 18-hour daily opening limit, so its entire plan is rejected. Recurring promotions retain their previous allocations, and Sprout’s spending is treated as one combined budget. Quality investment gains are determined by the town. Advertising applies only to explicit publicity; promotions provide temporary appeal. Economic and demographic conditions remain town-determined.
- **裁判输出的校验问题**：MCD-1: effects.quality_delta 0.0399 clamped to 0.03；MCD-2: effects.quality_delta 0.047 clamped to 0.03；MCD-4: effects.quality_delta 0.0349 clamped to 0.03；MCD-5: effects.quality_delta 0.0432 clamped to 0.03
- **裁判调用**：输入 10388 / 输出 1119（推理 42）词元，28.094 秒，扣费 0.0325409 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining the current strategy of small, reversible improvements in quality and customer appeal has proven effective. This approach ensures stability and allows for gradual enhancement without significant risk.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：Quality investment and a modest recurring promotion are permitted, retaining the previous promotional allocation.
  - 依据：“quality_investment”: 3000; “targeted promotions” and “attractiveness_adjustment”: 0.05 retain the previous 1000 promotional allocation.
  - 公开摘要：Crown & Griddle invests in quality and continues a modest temporary promotion.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 2,532 份（上月 2,565，-33），售出 2,532，被拒 0；收入 32,915（上月 33,351，-435）；工资 11,667，租赁 2,520，投入 4,000（其中广告 0）；净利 1,892（上月 2,157，-266）；月末现金 92,908；价格 13.0，员工 8，营业 14 小时，质量 1.4，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：Continuing the quality and promotion strategy has shown incremental improvements in revenue and profit. Further investment in quality and a temporary promotion should help maintain momentum and attract more customers.
- 裁判：通过。理由：The stated quality investment and temporary promotion meet spending and effect limits.
  - 依据：“quality_investment”: 5000; “promotion”: 2000; “attractiveness_adjustment”: 0.1.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,451 份（上月 2,418，+33），售出 2,451，被拒 0；收入 30,636（上月 30,229，+407）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 838（上月 590，+248）；月末现金 41,717；价格 12.5，员工 7，营业 12 小时，质量 1.4，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：Despite previous rejections, we need to continue improving quality and customer appeal. A targeted promotion in the Central district, where our awareness is moderate, can help us gain more traction. Extending opening hours slightly will allow us to serve more customers without exceeding the limit.
- 裁判：拒绝。理由：Adding two hours to the current 18 would exceed the 18-hour daily opening limit.
  - 依据：“extending our daily opening hours” and “hours_delta”: 2 would raise daily hours from 18 to 20.
  - 公开摘要：Ember & Oak’s entire plan is rejected because its proposed opening-hours extension exceeds the limit.
  - 裁判认定的效果：无变化
- 引擎：rejected_by_environment（ENV_REJECTED）Adding two hours to the current 18 would exceed the 18-hour daily opening limit.；执行效果：无变化；实际现金支出 0
- 结果：需求 1,384 份（上月 1,404，-21），售出 1,384，被拒 0；收入 22,137（上月 22,466，-329）；工资 13,125，租赁 2,210，投入 0（其中广告 0）；净利 -2,717（上月 -2,530，-187）；月末现金 32,660；价格 16.0，员工 7，营业 18 小时，质量 1.4，口碑 1.0021
  - 口碑 1.0028→1.0021：service load 0.48: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：Continuing the strategy of targeting the Central district through advertising and improving quality to increase reputation and customer appeal.
- 裁判：通过。理由：Explicit Central advertising and quality investment meet spending limits.
  - 依据：“advertising spend to target the Central district”; “advertising”: 2000; “quality_investment”: 3000.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.03；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,461 份（上月 2,437，+25），售出 2,461，被拒 0；收入 30,765（上月 30,457，+308）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 3,329（上月 3,138，+191）；月末现金 80,346；价格 12.5，员工 6，营业 14 小时，质量 1.3722，口碑 1.0

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective invests in quality and introduces a new seasonal menu with temporary promotional appeal to attract more customers in the Central district. 参数 {"spend": 5000, "quality_investment": 5000, "attractiveness_adjustment": 0.1}
  - 理由：Continuing to invest in quality and promotional appeal to strengthen our position in the Central district, where we have the highest potential customer base.
- 裁判：通过。理由：The seasonal-menu promotion and quality investment retain the previous combined budget without duplicating spending.
  - 依据：“spend”: 5000 and “quality_investment”: 5000 identify one budget; “seasonal menu with temporary promotional appeal” supports “attractiveness_adjustment”: 0.1.
  - 公开摘要：Sprout Burger Collective invests in quality and introduces a seasonal menu with temporary promotional appeal.
  - 裁判认定的效果：一次性支出 5,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 5,000；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,387 份（上月 2,349，+38），售出 2,387，被拒 0；收入 29,836（上月 29,366，+469）；工资 11,250，租赁 2,250，投入 5,000（其中广告 0）；净利 -1,195（上月 -1,467，+272）；月末现金 26,675；价格 12.5，员工 6，营业 18 小时，质量 1.3956，口碑 0.9996
  - 口碑 0.9995→0.9996：service load 0.80: above 1.0 the reputation falls, below 1.0 it recovers

### 第 12 个月

- **外生事件**：无
- **裁判公告**（llm）：Four plans are approved. Ember & Oak’s requested extension would exceed the 18-hour daily limit, so its entire plan is rejected. Recurring promotions retain their previous allocations, and Sprout’s spending remains one combined budget. Quality investment gains are determined by the town. Only explicit publicity receives advertising effects. Economic and demographic conditions remain town-determined.
- **裁判输出的校验问题**：MCD-1: effects.quality_delta 0.0399 clamped to 0.03；MCD-2: effects.quality_delta 0.047 clamped to 0.03；MCD-4: effects.quality_delta 0.0349 clamped to 0.03；MCD-5: effects.quality_delta 0.0432 clamped to 0.03
- **裁判调用**：输入 10383 / 输出 1078（推理 0）词元，11.558 秒，扣费 0.0321184 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 理由：Maintaining the current strategy of quality improvements and promotions has been effective, and I want to continue this approach to ensure steady growth without significant risk.
  - 具体性检查：退回 2 次，最终仍不具体（照原样送审）；最后一次要求：a promotion is named but has no amount: give it its own parameter, e.g. "promotion": 1000 naming the offer, or leave it out
  - 第 1 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 2 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
  - 第 3 稿：Crown & Griddle continues to focus on maintaining its current operations while making small, reversible improvements in quality and customer appeal through targeted promotions. 参数 {"quality_investment": 3000, "attractiveness_adjustment": 0.05}
- 裁判：通过。理由：Quality investment and a modest recurring promotion are within spending limits.
  - 依据：“quality_investment”: 3000; “targeted promotions” and “attractiveness_adjustment”: 0.05 retain the previous 1000 promotion allocation.
  - 公开摘要：Crown & Griddle invests in quality and continues its modest temporary promotion.
  - 裁判认定的效果：一次性支出 4,000；质量 +0.03；当月吸引力 +0.05
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 4,000；质量 +0.0399；当月吸引力 +0.05；实际现金支出 4,000；备注：quality_delta set to 0.0399 by the town's rule for a spend of 4000
- 结果：需求 2,524 份（上月 2,532，-8），售出 2,524，被拒 0；收入 32,814（上月 32,915，-101）；工资 11,667，租赁 2,520，投入 4,000（其中广告 0）；净利 1,830（上月 1,892，-62）；月末现金 94,738；价格 13.0，员工 8，营业 14 小时，质量 1.4，口碑 1.0

**MCD-2 Penny Patty（东）**

- 提案（llm）：Penny Patty will focus on improving customer satisfaction through targeted promotions and quality investments to enhance its reputation and attract more customers from neighboring districts. 参数 {"quality_investment": 5000, "attractiveness_adjustment": 0.1, "promotion": 2000}
  - 理由：Continuing the quality and promotion strategy has shown incremental improvements in profit and customer satisfaction. Further investment in quality and temporary promotions should help maintain momentum and attract more customers.
- 裁判：通过。理由：The stated quality investment and promotion fit spending limits.
  - 依据：“quality_investment”: 5000, “promotion”: 2000, and “attractiveness_adjustment”: 0.1 specify investment spending and temporary appeal.
  - 公开摘要：Penny Patty invests in quality and runs a temporary promotion.
  - 裁判认定的效果：一次性支出 7,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 7,000；质量 +0.047；当月吸引力 +0.10；实际现金支出 7,000；备注：quality_delta set to 0.047 by the town's rule for a spend of 7000
- 结果：需求 2,444 份（上月 2,451，-6），售出 2,444，被拒 0；收入 30,556（上月 30,636，-81）；工资 8,750，租赁 2,100，投入 7,000（其中广告 0）；净利 789（上月 838，-49）；月末现金 42,506；价格 12.5，员工 7，营业 12 小时，质量 1.4，口碑 1.0

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：Ember & Oak Burgers will focus on enhancing our quality further and increasing our customer appeal through a targeted promotion in the Central district, while also extending our daily opening hours to better serve our customers. 参数 {"quality_investment": 3000, "promotion": 1000, "hours_delta": 2}
  - 理由：Despite previous rejections, we need to improve our quality and customer appeal to compete effectively. A targeted promotion in the Central district, where we have the most potential customers, will help us attract more attention. Extending our opening hours slightly will allow us to serve more customers without exceeding the daily limit.
- 裁判：拒绝。理由：Adding two hours to the current 18-hour day exceeds the daily opening limit; the entire plan is rejected.
  - 依据：“extending our daily opening hours” and “hours_delta”: 2 request an increase from 18 to 20 hours.
  - 公开摘要：Ember & Oak’s plan is rejected because its proposed opening-hour extension exceeds the daily limit.
  - 裁判认定的效果：无变化
- 引擎：rejected_by_environment（ENV_REJECTED）Adding two hours to the current 18-hour day exceeds the daily opening limit; the entire plan is rejected.；执行效果：无变化；实际现金支出 0
- 结果：需求 1,377 份（上月 1,384，-6），售出 1,377，被拒 0；收入 22,039（上月 22,137，-98）；工资 13,125，租赁 2,210，投入 0（其中广告 0）；净利 -2,773（上月 -2,717，-56）；月末现金 29,887；价格 16.0，员工 7，营业 18 小时，质量 1.4，口碑 1.0016
  - 口碑 1.0021→1.0016：service load 0.48: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：Quickfire Burger Works increases its advertising spend to target the Central district and invests in quality improvements to further enhance its reputation. 参数 {"advertising": 2000, "quality_investment": 3000}
  - 理由：Continuing to target the Central district with advertising and investing in quality will help maintain and grow our market share, especially since we have a strong reputation and operational efficiency.
- 裁判：通过。理由：Explicit Central advertising and quality investment fit spending limits; the stated advertising amount controls.
  - 依据：“advertising spend to target the Central district,” “advertising”: 2000, and “quality_investment”: 3000 specify both effects.
  - 公开摘要：Quickfire Burger Works advertises in Central and invests in quality improvements.
  - 裁判认定的效果：一次性支出 3,000；质量 +0.03；广告 中 2,000
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 3,000；质量 +0.0349；广告 中 2,000；实际现金支出 5,000；备注：quality_delta set to 0.0349 by the town's rule for a spend of 3000
- 结果：需求 2,498 份（上月 2,461，+36），售出 2,498，被拒 0；收入 31,221（上月 30,765，+456）；工资 8,750，租赁 1,995，投入 5,000（其中广告 2,000）；净利 3,612（上月 3,329，+283）；月末现金 83,958；价格 12.5，员工 6，营业 14 小时，质量 1.4，口碑 1.0

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：Sprout Burger Collective invests in quality and introduces a new seasonal menu with temporary promotional appeal to attract more customers in the Central district. 参数 {"spend": 5000, "quality_investment": 5000, "attractiveness_adjustment": 0.1}
  - 理由：Continuing to invest in quality and promotional appeal to improve reputation and customer base, especially in the Central district where we have the most potential.
- 裁判：通过。理由：The seasonal-menu investment and temporary appeal use the stated combined budget without duplicating spending.
  - 依据：“invests in quality,” “new seasonal menu with temporary promotional appeal,” “spend”: 5000, and “attractiveness_adjustment”: 0.1 define one combined measure.
  - 公开摘要：Sprout Burger Collective invests in quality and introduces a seasonal menu with temporary promotional appeal.
  - 裁判认定的效果：一次性支出 5,000；质量 +0.03；当月吸引力 +0.10
- 引擎：executed（OK）Effects within bounds；执行效果：一次性支出 5,000；质量 +0.0432；当月吸引力 +0.10；实际现金支出 5,000；备注：quality_delta set to 0.0432 by the town's rule for a spend of 5000
- 结果：需求 2,383 份（上月 2,387，-4），售出 2,383，被拒 0；收入 29,787（上月 29,836，-48）；工资 11,250，租赁 2,250，投入 5,000（其中广告 0）；净利 -1,223（上月 -1,195，-28）；月末现金 25,452；价格 12.5，员工 6，营业 18 小时，质量 1.4，口碑 0.9997
  - 口碑 0.9996→0.9997：service load 0.80: above 1.0 the reputation falls, below 1.0 it recovers

## 3. 全程汇总

| 店 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 通过 | 拒绝 | 退回补细节 | 仍含糊送审 | 平均价格 | 期末员工/时长 | 期末质量/口碑 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MCD-1 Crown & Griddle | 24,738 | 94,738 | 70,000 | 388,488 | 42,000 | 0 | 12 | 0 | 10 | 10 | 13.00 | 8 / 14 | 1.4 / 1.0 |
| MCD-2 Penny Patty | -2,494 | 42,506 | 45,000 | 340,502 | 80,000 | 0 | 12 | 0 | 1 | 0 | 12.46 | 7 / 12 | 1.4 / 1.0 |
| MCD-3 Ember & Oak Burgers | -25,113 | 29,887 | 55,000 | 290,846 | 20,000 | 0 | 5 | 7 | 0 | 0 | 16.00 | 7 / 18 | 1.4 / 1.0016 |
| MCD-4 Quickfire Burger Works | 33,958 | 83,958 | 50,000 | 354,271 | 58,000 | 20,000 | 12 | 0 | 1 | 1 | 12.50 | 6 / 14 | 1.4 / 1.0 |
| MCD-5 Sprout Burger Collective | -4,548 | 25,452 | 30,000 | 339,572 | 47,000 | 0 | 10 | 2 | 0 | 0 | 12.50 | 6 / 18 | 1.4 / 0.9997 |

- 运行状态：complete；月数 12；老板模型 Qwen/Qwen3-8B（83 次调用，0 次失败，平均 13.2 秒）；裁判 openai/gpt-6.1-sol（12 次，0 次失败，实际扣费 0.355867 美元，回退 0 次）
- 提案统计：60 份，执行 51，无效果 0，被裁判拒绝 9，被引擎拒绝 0，格式回退持有 0，退回补细节 12，仍含糊送审 11
- 规则：plan_detail specific；区位租金系数 {"Central": 1.25, "East": 1.05, "West": 0.95, "North": 0.9, "South": 0.85}；distance_decay 0.7；质量投入 diminishing；景气来源 scripted
