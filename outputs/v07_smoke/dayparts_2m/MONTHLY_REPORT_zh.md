# 逐月报告：dayparts_2m

运行命令：`python town.py --mode llm --months 2 --seed 1 --role-model Qwen/Qwen3-8B --role-base-url http://127.0.0.1:8008/v1 --env-model openai/gpt-6.1-sol --env-fallback abort --env-shocks scripted --quality-mode diminishing --restaurant-profiles profiles/restaurants_v07.json --brand-stories --owner-profiles profiles/owners_v07.json --personality-mode assigned --personality-rotation 0 --history-months 6 --timeout 600 --max-retries 2 --api-budget-usd 0.3 --plan-detail specific --hours-model dayparts --output-dir outputs/v07_smoke/dayparts_2m`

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
- **裁判公告**（llm）：All five restaurants submitted hold plans and will continue unchanged this month. No new spending, staffing changes, promotions or other measures are authorized. Town conditions remain as reported.
- **裁判调用**：输入 5997 / 输出 901（推理 0）词元，10.29 秒，扣费 0.024001 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.051}"]
- 裁判：通过。理由：The hold plan requests no changes.
  - 依据：The plan states 'hold' with empty parameters; no effects requested.
  - 公开摘要：Crown & Griddle continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 2,367 份，售出 2,361，被拒 6；收入 30,688；工资 10,000，租赁 2,520，投入 0（其中广告 0）；净利 4,999；月末现金 74,999；价格 13.0，员工 8，营业 12 小时（10:00-22:00，排班 75.89 人时/天，水电 1,200），质量 1.05，口碑 1.0
  - 每小时客流（份/天，开门时段）：10:4 11:8 12:14(拒0) 13:12 14:5 15:4 16:4 17:7 18:13 19:12 20:8 21:4

**MCD-2 Penny Patty（东）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.035}"]
- 裁判：通过。理由：The hold plan requests no changes.
  - 依据：The plan states 'hold' with empty parameters; no effects requested.
  - 公开摘要：Penny Patty continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 2,573 份，售出 2,494，被拒 79；收入 27,431；工资 8,750，租赁 2,100，投入 0（其中广告 0）；净利 4,983；月末现金 49,983；价格 11.0，员工 7，营业 12 小时（10:00-22:00，排班 66.4 人时/天，水电 900），质量 0.9，口碑 0.999
  - 每小时客流（份/天，开门时段）：10:4 11:9 12:13(拒2) 13:13 14:5 15:4 16:4 17:8 18:13(拒1) 19:13(拒0) 20:8 21:5
  - 口碑 1.0→0.999：service load 1.01: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.043}"]
- 裁判：通过。理由：The hold plan requests no changes.
  - 依据：The plan states 'hold' with empty parameters; no effects requested.
  - 公开摘要：Ember & Oak Burgers continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 1,541 份，售出 1,541，被拒 0；收入 24,649；工资 8,750，租赁 2,210，投入 0（其中广告 0）；净利 2,040；月末现金 57,040；价格 16.0，员工 7，营业 12 小时（10:00-22:00，排班 66.4 人时/天，水电 1,050），质量 1.25，口碑 1.0375
  - 每小时客流（份/天，开门时段）：10:3 11:5 12:9 13:7 14:3 15:2 16:3 17:5 18:9 19:8 20:5 21:3
  - 口碑 1.05→1.0375：service load 0.80: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.04}"]
- 裁判：通过。理由：The hold plan requests no changes.
  - 依据：The plan states 'hold' with empty parameters; no effects requested.
  - 公开摘要：Quickfire Burger Works continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 2,042 份，售出 2,042，被拒 0；收入 25,530；工资 7,500，租赁 1,995，投入 0（其中广告 0）；净利 5,583；月末现金 55,583；价格 12.5，员工 6，营业 12 小时（10:00-22:00，排班 56.92 人时/天，水电 750），质量 0.98，口碑 1.0
  - 每小时客流（份/天，开门时段）：10:3 11:7 12:12 13:10 14:4 15:3 16:3 17:6 18:11 19:11 20:6 21:4

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.047}"]
- 裁判：通过。理由：The hold plan requests no changes.
  - 依据：The plan states 'hold' with empty parameters; no effects requested.
  - 公开摘要：Sprout Burger Collective continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 2,058 份，售出 1,975，被拒 83；收入 24,690；工资 7,500，租赁 2,250，投入 0（其中广告 0）；净利 3,820；月末现金 33,820；价格 12.5，员工 6，营业 12 小时（10:00-22:00，排班 56.92 人时/天，水电 750），质量 1.05，口碑 0.997
  - 每小时客流（份/天，开门时段）：10:3 11:7 12:10(拒2) 13:10 14:4 15:3 16:3 17:6 18:10(拒1) 19:10(拒0) 20:7 21:4
  - 口碑 1.0→0.997：service load 1.04: above 1.0 the reputation falls, below 1.0 it recovers

### 第 2 个月

- **外生事件**：无
- **裁判公告**（llm）：All five restaurants submitted hold plans and will continue unchanged this month. No new spending, staffing changes, promotions or other measures are authorized. Town conditions remain as reported.
- **裁判调用**：输入 6776 / 输出 876（推理 0）词元，8.079 秒，扣费 0.0207833 美元

**MCD-1 Crown & Griddle（北）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.025}"]
- 裁判：通过。理由：Hold plan requests no changes.
  - 依据：The plan states 'hold' with no parameters.
  - 公开摘要：Crown & Griddle continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 2,371 份（上月 2,367，+4），售出 2,364，被拒 7；收入 30,737（上月 30,688，+49）；工资 10,000，租赁 2,520，投入 0（其中广告 0）；净利 5,029（上月 4,999，+30）；月末现金 80,029；价格 13.0，员工 8，营业 12 小时（10:00-22:00，排班 75.89 人时/天，水电 1,200），质量 1.05，口碑 1.0
  - 每小时客流（份/天，开门时段）：10:4 11:8 12:14(拒0) 13:12 14:5 15:4 16:4 17:7 18:13 19:12 20:8 21:4

**MCD-2 Penny Patty（东）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.033}"]
- 裁判：通过。理由：Hold plan requests no changes.
  - 依据：The plan states 'hold' with no parameters.
  - 公开摘要：Penny Patty continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 2,576 份（上月 2,573，+3），售出 2,496，被拒 80；收入 27,452（上月 27,431，+21）；工资 8,750，租赁 2,100，投入 0（其中广告 0）；净利 4,996（上月 4,983，+13）；月末现金 54,979；价格 11.0，员工 7，营业 12 小时（10:00-22:00，排班 66.4 人时/天，水电 900），质量 0.9，口碑 0.9981
  - 每小时客流（份/天，开门时段）：10:4 11:9 12:13(拒2) 13:13 14:5 15:4 16:4 17:8 18:13(拒1) 19:13(拒0) 20:8 21:5
  - 口碑 0.999→0.9981：service load 1.02: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-3 Ember & Oak Burgers（南）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.049}"]
- 裁判：通过。理由：Hold plan requests no changes.
  - 依据：The plan states 'hold' with no parameters.
  - 公开摘要：Ember & Oak Burgers continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 1,526 份（上月 1,541，-14），售出 1,526，被拒 0；收入 24,423（上月 24,649，-226）；工资 8,750，租赁 2,210，投入 0（其中广告 0）；净利 1,911（上月 2,040，-129）；月末现金 58,951；价格 16.0，员工 7，营业 12 小时（10:00-22:00，排班 66.4 人时/天，水电 1,050），质量 1.25，口碑 1.0281
  - 每小时客流（份/天，开门时段）：10:3 11:5 12:9 13:7 14:3 15:2 16:3 17:5 18:9 19:8 20:5 21:3
  - 口碑 1.0375→1.0281：service load 0.79: above 1.0 the reputation falls, below 1.0 it recovers

**MCD-4 Quickfire Burger Works（西）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.044}"]
- 裁判：通过。理由：Hold plan requests no changes.
  - 依据：The plan states 'hold' with no parameters.
  - 公开摘要：Quickfire Burger Works continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 2,047 份（上月 2,042，+5），售出 2,047，被拒 0；收入 25,589（上月 25,530，+59）；工资 7,500，租赁 1,995，投入 0（其中广告 0）；净利 5,620（上月 5,583，+36）；月末现金 61,203；价格 12.5，员工 6，营业 12 小时（10:00-22:00，排班 56.92 人时/天，水电 750），质量 0.98，口碑 1.0
  - 每小时客流（份/天，开门时段）：10:3 11:7 12:12 13:10 14:4 15:3 16:3 17:6 18:11 19:11 20:7 21:4

**MCD-5 Sprout Burger Collective（中）**

- 提案（llm）：hold 参数 {}
  - 理由：fallback: LLM call failed
  - 格式无效，按持有处理：["LLM call failed after 3 attempts: {'attempt': 3, 'status': 'network_or_timeout', 'error': 'URLError: <urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>', 'latency_s': 2.035}"]
- 裁判：通过。理由：Hold plan requests no changes.
  - 依据：The plan states 'hold' with no parameters.
  - 公开摘要：Sprout Burger Collective continues unchanged this month.
  - 裁判认定的效果：无变化
- 引擎：executed（OK）Effects within bounds；执行效果：无变化；实际现金支出 0
- 结果：需求 2,056 份（上月 2,058，-2），售出 1,974，被拒 82；收入 24,675（上月 24,690，-15）；工资 7,500，租赁 2,250，投入 0（其中广告 0）；净利 3,812（上月 3,820，-9）；月末现金 37,632；价格 12.5，员工 6，营业 12 小时（10:00-22:00，排班 56.92 人时/天，水电 750），质量 1.05，口碑 0.9949
  - 每小时客流（份/天，开门时段）：10:3 11:7 12:10(拒2) 13:10 14:4 15:3 16:3 17:6 18:10(拒1) 19:10(拒0) 20:7 21:4
  - 口碑 0.997→0.9949：service load 1.04: above 1.0 the reputation falls, below 1.0 it recovers

## 3. 全程汇总

| 店 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 通过 | 拒绝 | 退回补细节 | 仍含糊送审 | 平均价格 | 期末员工/时长 | 期末质量/口碑 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MCD-1 Crown & Griddle | 10,029 | 80,029 | 70,000 | 61,424 | 0 | 0 | 2 | 0 | 0 | 0 | 13.00 | 8 / 12 | 1.05 / 1.0 |
| MCD-2 Penny Patty | 9,979 | 54,979 | 45,000 | 54,883 | 0 | 0 | 2 | 0 | 0 | 0 | 11.00 | 7 / 12 | 0.9 / 0.9981 |
| MCD-3 Ember & Oak Burgers | 3,951 | 58,951 | 55,000 | 49,072 | 0 | 0 | 2 | 0 | 0 | 0 | 16.00 | 7 / 12 | 1.25 / 1.0281 |
| MCD-4 Quickfire Burger Works | 11,203 | 61,203 | 50,000 | 51,118 | 0 | 0 | 2 | 0 | 0 | 0 | 12.50 | 6 / 12 | 0.98 / 1.0 |
| MCD-5 Sprout Burger Collective | 7,632 | 37,632 | 30,000 | 49,365 | 0 | 0 | 2 | 0 | 0 | 0 | 12.50 | 6 / 12 | 1.05 / 0.9949 |

- 运行状态：complete；月数 2；老板模型 Qwen/Qwen3-8B（10 次调用，10 次失败，平均 6.1 秒）；裁判 openai/gpt-6.1-sol（2 次，0 次失败，实际扣费 0.044784 美元，回退 0 次）
- 提案统计：10 份，执行 10，无效果 0，被裁判拒绝 0，被引擎拒绝 0，格式回退持有 10，退回补细节 0，仍含糊送审 0
- 规则：plan_detail specific；营业时间模型 dayparts；区位租金系数 {"Central": 1.25, "East": 1.05, "West": 0.95, "North": 0.9, "South": 0.85}；distance_decay 0.7；质量投入 diminishing；景气来源 scripted
