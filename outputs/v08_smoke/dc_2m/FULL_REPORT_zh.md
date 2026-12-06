# central Washington, DC, between the George Washington University campus and Dupont Circle 五家真实快餐店 2 个月运行完整报告（dc_2m）

程序版本 0.8.0；输出目录 `outputs/v08_smoke/dc_2m`。数据来自 `events.jsonl`、`financial_ledger.csv`、`initial_world.json`。老板的提案和裁判理由原文是英文，本文给中文译文（未翻译的保留英文并在文末列出），原文见同目录 `MONTHLY_REPORT_zh.md`。

**怎么读数字**：客流 = 当月卖出的份数（一份约等于一位顾客的一餐，真实世界里即一笔交易，价格 = 客单价）；收入 = 客流 × 价格；工资 = 按在岗人时付，在岗人数随各小时客流排班（不少于 3 人、不多于员工数）；水电 = 每开门小时的费率 × 开门小时 × 营业日；租金 = 站点费 × 区位系数；变动成本 = 食材 + 包装 + 其他经营成本（按收入的固定比例）；投入 = 当月一次性支出（质量投入 + 促销 + 广告，广告另列）；当月净利 = 收入 − 工资 − 租金− 水电 − 变动成本 − 投入；月末现金 = 月初现金 + 当月净利。质量上限 1.4；知名度是 0 到 1 的指数，按区记录。 营业窗口用 24 小时制，24:00 = 午夜，00:00-24:00 = 全天。 金额为美元；"成本指数"是裁判按当月真实数据设定的食材包装与工资水平（相对年初 = 1.0），账本按该水平计成本。

## 一、五家店的背景

### 1.1 品牌故事与经营理念

**麦当劳 M 街店 McDonald's (1916 M St NW)（MCD-1，Golden Triangle）**  
公开事实：address: 1916 M Street NW, Washington, DC 20036 (19th and M, Golden Triangle)；format: McDonald's franchised restaurant, dining room with booths, counter, kiosks and mobile pick-up; no drive-thru; delivery through third-party apps；opening_hours_2025: listed as open 24 hours a day; late-night service not confirmed；building: ground floor of a 9,400 square-foot building on a 0.07-acre corner lot；ratings_early_2025: about 3.7 of 5 across review sites from about 1,400 reviews; 4.7 on delivery apps; reviewers praise speed and complain about cleanliness and safety late at night  
经营理念：Volume, speed and consistency: the same menu and the same service in every restaurant, low everyday prices and value bundles that keep lower-income customers coming, and digital ordering, loyalty rewards and delivery to grow visits. Franchisees run the restaurant to the system's standards and compete on execution, hours and local marketing.。  
品牌故事：McDonald's has operated in downtown Washington for decades; the 1916 M Street restaurant is one of about 13,500 McDonald's in the United States, 95% of which are run by independent franchisees who pay the company a royalty and rent on sales. In 2024 the average traditional franchised McDonald's in the United States sold about 3.97 million dollars; sales in the company's own US restaurants were flat in 2024, with more spent per visit but fewer visits, and the company ended the year pushing value: a 5-dollar meal deal, a 'McValue' menu and 'buy one, add one for a dollar'.  

**Chipotle 2000 Penn 店 Chipotle Mexican Grill (2000 Pennsylvania Ave NW)（MCD-2，Foggy Bottom）**  
公开事实：address: 2000 Pennsylvania Avenue NW, Lobby 15, Washington, DC 20006 (The Shops at 2000 Penn / Western Market, at the George Washington University campus)；format: Chipotle company-operated restaurant, assembly line counter, 33 seats, in-store pick-up shelves and delivery; no drive-thru lane；opened: October 2013；opening_hours_2025: 10:45 to 23:00 every day；ratings_early_2025: about 3.4 of 5 on map and review sites from about 500 reviews; 4.5 on delivery apps; reviewers complain about dirty tables, items running out and slow lines at lunch  
经营理念：'Food with integrity': a short menu of responsibly sourced ingredients prepared in the restaurant, generous portions, throughput on the line as the main operating metric, digital ordering and a loyalty programme to grow visits, and only modest menu price increases so that a burrito stays an everyday purchase.。  
品牌故事：Chipotle opened at 2000 Pennsylvania Avenue in October 2013 as its thirteenth restaurant in the District, in a 1982 building owned by the university and redeveloped as the Western Market food hall in 2021. Chipotle operates all of its 3,700 restaurants itself; in 2024 the average restaurant sold 3.21 million dollars, comparable sales rose 7.4% with 5.3% more transactions, 35% of sales came through digital orders and the company ran a restaurant-level margin of 26.7%.  

**Shake Shack 杜邦环岛店 Shake Shack (Dupont Circle)（MCD-3，Dupont Circle）**  
公开事实：address: 1216 18th Street NW, Washington, DC 20036 (18th Street and Jefferson Place, just south of Dupont Circle)；format: Shake Shack company-operated restaurant, counter service with kiosks, dining room and outdoor tables; delivery and app pick-up; no drive-thru；opened: May 2011, Shake Shack's first restaurant in Washington, DC；opening_hours_2025: 10:00 to midnight Sunday to Thursday, 10:00 to 2:00 Friday and Saturday；ratings_early_2025: about 4.2 of 5 on map sites from about 3,000 reviews, 3.4 on Yelp, 4.4 on travel sites; reviewers praise the staff and the burgers and complain about prices and lunch waits  
经营理念：'Stand for something good': premium ingredients and hospitality at a price above fast food, culinary innovation with limited-time menu items, and growth of restaurant-level margins through kiosks, labour scheduling and price increases taken a few percent at a time. Hospitality (the 'Shack team') is treated as the brand's edge.。  
品牌故事：Shake Shack opened at 1216 18th Street in May 2011 in a former Fuddruckers; it now operates 329 company restaurants, seven of them in the District. In 2024 the average Shack sold 76,000 dollars a week (3.9 million a year); same-Shack sales rose 3.6% on price and mix while traffic fell 0.7%; the company's restaurant-level margin was 21.4% and more than a third of sales came through its app, kiosks and delivery partners. The restaurant extended its hours to midnight and to 2 a.m. at weekends.  

**CAVA 康涅狄格大道店 CAVA (1222 Connecticut Ave NW)（MCD-4，Dupont Circle）**  
公开事实：address: 1222 Connecticut Avenue NW, Washington, DC 20036 (Connecticut Avenue between M and N Street, south of Dupont Circle)；format: CAVA company-operated restaurant, assembly line counter with an open kitchen, a digital pick-up area and about 40 seats; delivery through third-party apps；opened: April 2016; used since 2019 as the brand's test kitchen for new menu items；opening_hours_2025: 10:30 or 10:45 to 22:00 every day (listings differ)；ratings_early_2025: about 4.4 of 5 on map sites from about 700 reviews, 4.0 on Yelp, 4.5 on delivery apps; reviewers praise the food and complain about lunch queues and prices  
经营理念：Grow guest traffic rather than the check: keep prices nearly flat, invest in portions, staff wages and new dishes, use the loyalty app and the digital pick-up shelf to add visits, and treat each restaurant's throughput at the lunch peak as the number that matters.。  
品牌故事：CAVA started in the Washington suburbs in 2011 and keeps its headquarters in the District; the Connecticut Avenue restaurant opened in April 2016 and became the brand's test kitchen in 2019. CAVA operates all of its 367 restaurants itself; in 2024 the average restaurant sold 2.87 million dollars, same-restaurant sales rose 13.4% with 8.7% more guests, 36% of sales were digital and the restaurant-level margin was 25.0%. The company raised menu prices about 1.7% in January 2025 and said it would hold prices for the rest of the year.  

**达美乐 K 街店 Domino's Pizza (2029 K St NW)（MCD-5，West End）**  
公开事实：address: 2029 K Street NW, Suite 2, Washington, DC 20006 (K Street between 20th and 21st, at the edge of the West End and the Golden Triangle)；format: Domino's franchised delivery and carry-out store with a few seats; orders mostly online and by phone, delivered by drivers and bicycle couriers；opened: before 2016 (exact year not published)；opening_hours_2025: 10:00 to midnight Sunday to Thursday, 10:00 to 1:00 Friday and Saturday；ratings_early_2025: about 1.8-2 of 5 on Yelp and local review sites from about 150 reviews, 4.0 on delivery apps; reviewers praise delivery speed and complain about cold pizza, service and prices  
经营理念：Be the cheapest and fastest way to feed a group: national deals, a rewards programme, a 'fortressing' strategy of many small stores close together so that delivery is fast and cheap, and careful cost control in the store. Price increases are taken in small steps and deals are used to drive order counts.。  
品牌故事：Domino's has run its downtown Washington stores through a local franchisee since the 1980s; 2029 K Street is one of nine Domino's in the District. More than 85% of Domino's US sales come through its app and website. In 2024 the average franchised Domino's in the United States sold 26,500 dollars a week (about 1.38 million a year), US same-store sales rose 3.2% with carry-out up 6.2% and delivery up 1.1%, and a franchised store in this sales band earned about 12% of sales before the owner's own costs.  

### 1.2 开局条件（引擎读取的值）

| 店 | 区 | 现金 | 价格 | 员工 | 营业小时（窗口） | 质量 | 口碑 | 知名度 本区 / 其他区 | 站点费 × 区系数 = 月租 | 水电/开门小时 | 固定成本/月 | 变动成本率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | Golden Triangle（系数 1.0） | 500,000 | 11 | 18 | 24（00:00-00:00） | 1.00 | 1.00 | 0.97 / 0.95–0.97 | 33,050 × 1.0 = 33,050 | 13.75（9,900/月） | 111,260 | 44% |
| Chipotle 2000 Penn 店 | Foggy Bottom（系数 1.0） | 400,000 | 17 | 18 | 12（11:00-23:00） | 1.08 | 1.00 | 0.97 / 0.85–0.90 | 13,388 × 1.0 = 13,388 | 18.6（6,696/月） | 88,394 | 41% |
| Shake Shack 杜邦环岛店 | Dupont Circle（系数 1.0） | 495,000 | 19 | 23 | 14（10:00-00:00） | 1.25 | 1.00 | 0.95 / 0.85–0.90 | 25,359 × 1.0 = 25,359 | 19.6（8,232/月） | 120,876 | 40% |
| CAVA 康涅狄格大道店 | Dupont Circle（系数 1.0） | 360,000 | 15.5 | 17 | 11（11:00-22:00） | 1.18 | 1.00 | 0.95 / 0.85–0.90 | 17,429 × 1.0 = 17,429 | 18.1（5,973/月） | 87,917 | 39% |
| 达美乐 K 街店 | West End（系数 1.0） | 172,000 | 27 | 9 | 14（10:00-00:00） | 0.95 | 1.00 | 0.92 / 0.85–0.90 | 6,881 × 1.0 = 6,881 | 5.46（2,293/月） | 43,329 | 47% |


### 1.3 营业时间规则（本轮世界实际使用的参数）

1. **一天 24 小时，各时段客流份额**：夜间 0–5 点 3.9%，早餐 6–9 点 19.2%，上午 10–11 点 9.3%，午餐 12–14 点 23.7%，下午 15–17 点 11.3%，晚餐 18–21 点 29.2%，深夜 22–23 点 3.4%。最忙的一小时是 12 点（11.0%）。
2. **店自己选窗口**：参数写 `open_from` 和 `open_to`（24 小时制，4 到 24 小时，24 = 全天，`open_to` 24 = 午夜），也可以用 `hours_delta` 在关门时间上加减（每月最多 ±4）。旧的 12 小时对应 10:00–22:00，旧规则的 18 小时上限取消。
3. **顾客按小时选店**：每个小时居民只在当时开门的店和"别处吃"之间按相对吸引力选择，没开门的店一分客流也拿不到；居民预算覆盖全天，默认窗口只占其中约 73%，其余是早餐、深夜和夜间的客流。
4. **排班跟客流**：某小时在岗人数 = 员工数 × 该小时客流 / 参考客流（参考客流 = 默认窗口的平均小时客流），不少于 3 人、不多于员工数；午晚高峰全员在岗，下午和夜里只留最少人手。工资按在岗人时付，默认窗口加全员时的工资与旧规则分文不差。
5. **水电按开门小时算**：每家店自己的费率（每开门小时、每营业日）：麦当劳 M 街店 13.75、Chipotle 2000 Penn 店 18.6、Shake Shack 杜邦环岛店 19.6、CAVA 康涅狄格大道店 18.1、达美乐 K 街店 5.46；月水电 = 费率 × 每天开门小时 × 30 个营业日。
6. **每小时产能** = 在岗人数 × 每人时出餐；每小时最多服务该小时产能的 1.25 倍，超出的顾客被拒、钱留在居民手里，所以午餐 12 点、晚餐 18 点先满；被拒的顾客按小时记在"每小时客流"一行的括号里。

## 二、逐月记录

每月两张表。第一张是提案与裁判：老板提了什么、参数是什么、具体性检查器有没有退回、环境 LLM（裁判）怎么判、引擎最终执行了什么。第二张是经营数字，每项一列。"知名度变化"只在有变化时填写。每小时客流一行给开门时段每小时的份数/天（括号内为被拒份数）。

### 第 1 月

**环境调控**（裁判依据当月简报设定）

- 简报：January 2025（2025-01）
- 全区景气乘数 0.96（景气指数 1.0 → 0.96）：Severe cold, snow and subdued chain traffic outweigh the limited benefit of January events.
- Golden Triangle：需求乘数 0.99，人口变化 +0：Travel disruption modestly reduces office trade; return-to-office compliance is not yet assumed.
- Foggy Bottom：需求乘数 0.96，人口变化 +0：The university break limits campus custom before classes resume January 13.
- Farragut Square：需求乘数 0.98，人口变化 +0：Downtown station closures and curtailed inauguration crowds particularly affect the office core.
- 成本指数：食材包装 1.0，工资 1.0（environment_model）：January establishes starting cost levels; year-over-year price comparisons and the existing minimum wage are not increases since the run began.

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出新的超值套餐并延长营业时间，吸引非高峰时段顾客（窗口写的是 0–24，与现状相同） | 价格 9.99，开门 00:00，关门 24:00，spend（总额） 30,000，质量投入 20,000，促销 10,000 | - | 通过 | 超值优惠和投入在支出上限内；写明的窗口就是现有的 24 小时营业。 | 执行：价格 9.99，支出 30,000，质量 +0.0316，吸引力 +0.04（仅当月）。实扣 30,000（spend 与其他投入被视为同一笔）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| Chipotle 2000 Penn 店 | 推出限时优惠，提升午餐高峰客流和口碑（窗口写的是 11–23，与现状相同） | 价格 16，促销 15,000，开门 11:00，关门 23:00 | - | 通过 | 限时优惠可负担且允许；11–23 与现有窗口相同，并非延长。 | 执行：价格 16，支出 15,000，吸引力 +0.06（仅当月） |
| Shake Shack 杜邦环岛店 | 推出限时新品并延长晚间营业到凌晨 2 点吸引更多顾客；提价到 21；质量投入 3 万、广告 2 万、促销 2 万 | 价格 21，质量投入 30,000，开门 10:00，关门 02:00，广告 20,000，促销 20,000 | 退回 2 次（广告没写区），改了参数后送审，仍标记含糊 | 拒绝 | 质量投入、广告和促销合计 70,000，超过 60,000 的总支出上限。 | 未执行，整份计划作废，没花钱 |
| CAVA 康涅狄格大道店 | 推出午餐特惠并延长营业时间（10–23）抓住高峰客流；降价到 14.5；质量投入 2.5 万、促销 1.5 万 | 价格 14.5，开门 10:00，关门 23:00，质量投入 25,000，促销 15,000 | - | 通过 | 午餐特惠、质量投入和更长的营业窗口都在允许范围内。 | 执行：价格 14.5，支出 40,000，时间 +2 小时，营业窗口 10:00-23:00，质量 +0.0368，吸引力 +0.06（仅当月）。引擎备注：quality_delta set to 0.0368 by the town's rule for a spend of 40000 |
| 达美乐 K 街店 | 推出午餐优惠吸引上班族和学生，延长营业时间抓午餐高峰（窗口却写成 9–22，比现状少 1 小时），小额质量投入改善口碑；客单价写成 14 | 价格 14，spend（总额） 20,000，质量投入 15,000，开门 09:00，关门 22:00 | - | 通过 | 午餐优惠和投入允许；尽管文字说延长，写明的 09–22 窗口实际缩短了每日营业时间。 | 执行：价格 14，支出 20,000，时间 -1 小时，营业窗口 09:00-22:00，质量 +0.0243，吸引力 +0.02（仅当月）。实扣 20,000，比参数合计 15,000 多 5,000（裁判补的金额）。引擎备注：quality_delta set to 0.0243 by the town's rule for a spend of 20000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 34,651（拒 498） | 346,163 | 101,231 | 33,050 | 9,900 | 00:00-24:00 | 253.0 | 150,927 | 30,000 | 0 | +21,055 | 521,055 | 9.99 | 18 | 24 | 1.03 | 1.000 | - |
| Chipotle 2000 Penn 店 | 16,301 | 260,819 | 67,099 | 13,388 | 6,696 | 11:00-23:00 | 167.7 | 107,458 | 15,000 | 0 | +51,179 | 451,179 | 16 | 18 | 12 | 1.08 | 1.000 | - |
| Shake Shack 杜邦环岛店 | 14,858 | 282,303 | 92,445 | 25,359 | 8,232 | 10:00-00:00 | 231.1 | 114,333 | 0 | 0 | +41,934 | 536,934 | 19 | 23 | 14 | 1.25 | 1.000 | - |
| CAVA 康涅狄格大道店 | 18,154（拒 119） | 263,227 | 66,803 | 17,429 | 7,059 | 10:00-23:00 | 167.0 | 103,448 | 40,000 | 0 | +28,488 | 388,488 | 14.5 | 17 | 13 | 1.22 | 1.000 | - |
| 达美乐 K 街店 | 6,214（拒 11,647） | 86,997 | 36,376 | 6,881 | 2,129 | 09:00-22:00 | 90.9 | 40,889 | 20,000 | 0 | -19,278 | 152,722 | 14 | 9 | 13 | 0.97 | 0.925 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 17，01时 11，02时 9，03时 7，04时 7，05时 13，06时 39，07时 101，08时 105(7)，09时 54，10时 35，11时 64，12时 105(8)，13时 92，14时 39，15时 28，16时 32，17时 56，18时 105(1)，19时 99，20时 60，21时 35，22时 23，23时 19
- Chipotle 2000 Penn 店：11时 46，12时 82，13时 67，14时 28，15时 21，16时 23，17时 41，18时 77，19时 72，20时 44，21时 26，22时 17
- Shake Shack 杜邦环岛店：10时 22，11时 39，12时 70，13时 57，14时 24，15时 17，16时 20，17时 35，18时 65，19时 61，20时 37，21时 22，22时 14，23时 12
- CAVA 康涅狄格大道店：10时 27，11时 50，12时 84(4)，13时 72，14时 30，15时 22，16时 25，17时 44，18时 83，19时 77，20时 47，21时 28，22时 18
- 达美乐 K 街店：09时 13(27)，10时 10(16)，11时 21(26)，12时 21(62)，13时 21(47)，14时 13(16)，15时 9(11)，16时 10(13)，17时 18(23)，18时 21(57)，19时 21(52)，20时 20(24)，21时 11(14)

全镇本月：五店客流合计 90,178 份，收入合计 1,239,509，净利合计 +123,378；居民预算 3,710,103，花在别处 2,470,594。

### 第 2 月

**环境调控**（裁判依据当月简报设定）

- 简报：February 2025（2025-02）
- 全区景气乘数 1.01（景气指数 0.96 → 0.9696）：Partial recovery from January's exceptional disruption outweighs some continuing snow, weaker sentiment and employment losses.
- Golden Triangle：需求乘数 1.02，人口变化 +0：January travel disruption ends and late-month office returns modestly lift attendance; existing vacancy is not a new shock.
- Foggy Bottom：需求乘数 1.04，人口变化 +0：Fuller campus activity reverses January's break effect, partly offset by the university holiday and February 15–17 rail closure.
- Farragut Square：需求乘数 1.03，人口变化 +0：January disruption eases and phased federal office returns support a modest attendance recovery.
- 成本指数：食材包装 1.01，工资 1.0（environment_model）：Elevated beef, egg and coffee prices support a modest input-cost increase; annual inflation is not applied as a monthly change. No new wage increase.

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出新早餐菜单并"延长营业时间"抓早高峰（窗口写成 6–24，实际比全天少 6 小时） | 价格 9.99，开门 06:00，关门 24:00，spend（总额） 30,000，质量投入 20,000，促销 10,000 | - | 通过 | 支出可负担且在上限内；写明的窗口是缩短而不是延长了现有营业时间。 | 执行：价格 9.99，支出 30,000，时间 -6 小时，营业窗口 06:00-00:00，质量 +0.0316，吸引力 +0.04（仅当月）。实扣 30,000（spend 与其他投入被视为同一笔）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| Chipotle 2000 Penn 店 | 推出午餐特惠并把窗口延长到 10–23 抓白天客流；降价到 15.5；质量投入 2.5 万、促销 2.5 万 | 价格 15.5，spend（总额） 25,000，开门 10:00，关门 23:00，时间 +1，质量投入 25,000，促销 25,000 | - | 通过 | 分别写明的质量和促销投入合计 50,000，在上限内；营业时间以写明的窗口为准。 | 执行：价格 15.5，支出 50,000，时间 +1 小时，营业窗口 10:00-23:00，质量 +0.0406，吸引力 +0.08（仅当月）。实扣 50,000（spend 与其他投入被视为同一笔）。引擎备注：quality_delta set to 0.0406 by the town's rule for a spend of 50000 |
| Shake Shack 杜邦环岛店 | 推出限时新品、延长晚间营业到凌晨 2 点，并在杜邦环岛做定向广告；提价到 21；质量 3 万、广告 2 万、促销 2 万（与上月同样超支） | 价格 21，质量投入 30,000，开门 10:00，关门 02:00，广告 20,000，促销 20,000 | 退回 2 次（广告没写区），只改了措辞后送审，仍标记含糊 | 拒绝 | 质量投入、广告和促销合计 70,000，超过 60,000 的支出上限。 | 未执行，整份计划作废，没花钱 |
| CAVA 康涅狄格大道店 | 推出午餐特惠、"延长营业时间"（窗口写的 10–23 与现状相同）、投入员工培训提高服务效率；质量投入 3 万、培训 1 万 | 价格 14.5，开门 10:00，关门 23:00，质量投入 30,000，training 10,000 | 退回 2 次（促销有名无金额），原样重交，仍标记含糊 | 通过 | 质量投入、培训和一个小额午餐特惠都在上限内；写明的营业时间与现有窗口相同。 | 执行：价格 14.5，支出 45,000，质量 +0.0388，吸引力 +0.02（仅当月）。实扣 45,000，比参数合计 30,000 多 15,000（裁判补的金额）。引擎备注：quality_delta set to 0.0388 by the town's rule for a spend of 45000 |
| 达美乐 K 街店 | 推出午餐优惠吸引上班族和学生，"延长营业时间"（窗口写的 9–22 与上月相同），投入质量改善口碑；客单价仍写 14 | 价格 14，spend（总额） 20,000，质量投入 15,000，开门 09:00，关门 22:00 | - | 通过 | 总预算覆盖质量投入和一个小额午餐优惠；写明的营业时间不变。 | 执行：价格 14，支出 20,000，质量 +0.0243，吸引力 +0.02（仅当月）。实扣 20,000，比参数合计 15,000 多 5,000（裁判补的金额）。引擎备注：quality_delta set to 0.0243 by the town's rule for a spend of 20000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 33,887（拒 1,131） | 338,528 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 148,634 | 30,000 | 0 | +25,400 | 546,455 | 9.99 | 18 | 18 | 1.06 | 0.995 | - |
| Chipotle 2000 Penn 店 | 19,223（拒 654） | 297,957 | 70,733 | 13,388 | 7,254 | 10:00-23:00 | 176.8 | 123,646 | 50,000 | 0 | +32,936 | 484,115 | 15.5 | 18 | 13 | 1.12 | 0.999 | - |
| Shake Shack 杜邦环岛店 | 15,132 | 287,513 | 92,445 | 25,359 | 8,232 | 10:00-00:00 | 231.1 | 117,254 | 0 | 0 | +44,224 | 581,159 | 19 | 23 | 14 | 1.25 | 1.000 | - |
| CAVA 康涅狄格大道店 | 18,317（拒 159） | 265,591 | 66,803 | 17,429 | 7,059 | 10:00-23:00 | 167.0 | 105,155 | 45,000 | 0 | +24,144 | 412,632 | 14.5 | 17 | 13 | 1.26 | 1.000 | - |
| 达美乐 K 街店 | 6,214（拒 11,021） | 86,997 | 36,376 | 6,881 | 2,129 | 09:00-22:00 | 90.9 | 41,167 | 20,000 | 0 | -19,556 | 133,166 | 14 | 9 | 13 | 1.00 | 0.869 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 41(0)，07时 105(2)，08时 105(14)，09时 58，10时 34，11时 67，12时 105(14)，13时 97，14时 41，15时 30，16时 34，17时 60，18时 105(7)，19时 104，20时 63，21时 37，22时 24，23时 21
- Chipotle 2000 Penn 店：10时 27，11时 54，12时 83(13)，13时 78，14时 33，15时 24，16时 27，17时 48，18时 83(7)，19时 83(1)，20时 51，21时 30，22时 20
- Shake Shack 杜邦环岛店：10时 20，11时 40，12时 71，13时 58，14时 25，15时 18，16时 20，17时 36，18时 67，19时 62，20时 38，21时 22，22时 15，23时 12
- CAVA 康涅狄格大道店：10时 25，11时 50，12时 84(5)，13时 73，14时 31，15时 22，16时 25，17时 45，18时 84，19时 78，20时 47，21时 28，22时 18
- 达美乐 K 街店：09时 13(26)，10时 10(12)，11时 21(25)，12时 21(60)，13时 21(45)，14时 13(15)，15时 9(11)，16时 10(12)，17时 18(22)，18时 21(55)，19时 21(50)，20时 20(23)，21时 11(14)

全镇本月：五店客流合计 92,773 份，收入合计 1,276,587，净利合计 +107,148；居民预算 3,826,651，花在别处 2,550,064。

## 三、全程结果

### 3.1 汇总

| 店 | 人格 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 总水电 | 裁判通过 | 裁判拒绝 | 检查器退回 | 仍含糊送审 | 期末价格 | 期末员工 / 小时 | 期末质量 | 持有不动能赚 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | - | +46,455 | 546,455 | 500,000 | 684,691 | 60,000 | 0 | 17,325 | 2 | 0 | 0 | 0 | 9.99 | 18 / 18 | 1.06 | 84,428 |
| Chipotle 2000 Penn 店 | - | +84,115 | 484,115 | 400,000 | 558,776 | 65,000 | 0 | 13,950 | 2 | 0 | 0 | 0 | 15.5 | 18 / 13 | 1.12 | 140,525 |
| Shake Shack 杜邦环岛店 | - | +86,159 | 581,159 | 495,000 | 569,816 | 0 | 0 | 16,464 | 0 | 2 | 2 | 2 | 19 | 23 / 14 | 1.25 | 139,854 |
| CAVA 康涅狄格大道店 | - | +52,632 | 412,632 | 360,000 | 528,818 | 85,000 | 0 | 14,118 | 2 | 0 | 1 | 1 | 14.5 | 17 / 13 | 1.26 | 120,893 |
| 达美乐 K 街店 | - | -38,834 | 133,166 | 172,000 | 173,995 | 40,000 | 0 | 4,259 | 2 | 0 | 0 | 0 | 14 | 9 / 13 | 1.00 | 30,101 |
| **全镇** |  | **+230,526** | 2,157,526 | 1,927,000 | 2,516,096 | 250,000 | 0 | 66,116 | 8 | 2 | 3 | 3 |  |  |  | 515,801 |

"持有不动能赚"是同一世界里五家店都不采取任何行动时各自的累计净利（见 `outputs/v07_baselines_*/BASELINES.md`，注意基线是 12 个月）。

### 3.2 当月净利逐月

| 店 | 第 1 月 | 第 2 月 |
|---|---|---|
| 麦当劳 M 街店 | +21,055 | +25,400 |
| Chipotle 2000 Penn 店 | +51,179 | +32,936 |
| Shake Shack 杜邦环岛店 | +41,934 | +44,224 |
| CAVA 康涅狄格大道店 | +28,488 | +24,144 |
| 达美乐 K 街店 | -19,278 | -19,556 |

### 3.3 客流（份）逐月

| 店 | 第 1 月 | 第 2 月 |
|---|---|---|
| 麦当劳 M 街店 | 34,651 | 33,887 |
| Chipotle 2000 Penn 店 | 16,301 | 19,223 |
| Shake Shack 杜邦环岛店 | 14,858 | 15,132 |
| CAVA 康涅狄格大道店 | 18,154 | 18,317 |
| 达美乐 K 街店 | 6,214 | 6,214 |

### 3.4 月末现金逐月

| 店 | 第 1 月 | 第 2 月 |
|---|---|---|
| 麦当劳 M 街店 | 521,055 | 546,455 |
| Chipotle 2000 Penn 店 | 451,179 | 484,115 |
| Shake Shack 杜邦环岛店 | 536,934 | 581,159 |
| CAVA 康涅狄格大道店 | 388,488 | 412,632 |
| 达美乐 K 街店 | 152,722 | 133,166 |

### 3.5 质量逐月（上限 1.4）

| 店 | 第 1 月 | 第 2 月 |
|---|---|---|
| 麦当劳 M 街店 | 1.03 | 1.06 |
| Chipotle 2000 Penn 店 | 1.08 | 1.12 |
| Shake Shack 杜邦环岛店 | 1.25 | 1.25 |
| CAVA 康涅狄格大道店 | 1.22 | 1.26 |
| 达美乐 K 街店 | 0.97 | 1.00 |

### 3.6 每日营业小时逐月

| 店 | 第 1 月 | 第 2 月 |
|---|---|---|
| 麦当劳 M 街店 | 24 | 18 |
| Chipotle 2000 Penn 店 | 12 | 13 |
| Shake Shack 杜邦环岛店 | 14 | 14 |
| CAVA 康涅狄格大道店 | 13 | 13 |
| 达美乐 K 街店 | 13 | 13 |

### 3.7 运行配置

- 命令：`python town.py --mode llm --months 2 --seed 1 --role-model Qwen/Qwen3-8B --role-base-url http://127.0.0.1:8008/v1 --env-model openai/gpt-6.1-sol --env-fallback abort --role-fallback abort --restaurant-profiles profiles/dc_foggy_dupont_2025.json --scenario scenarios/dc_2025.json --brand-stories --history-months 6 --timeout 600 --max-retries 2 --api-budget-usd 0.5 --plan-detail specific --output-dir outputs/v08_smoke/dc_2m`
- 老板模型 Qwen/Qwen3-8B，16 次调用，0 次失败；裁判 openai/gpt-6.1-sol（chat_reasoning，effort low），2 次调用，0 次失败，实际扣费 0.076 美元；用时 5 分钟；状态 complete。
- 规则：plan_detail specific；营业时间模型 dayparts；质量投入 diminishing；区位租金系数 {}；景气 model。
- 真实地点：central Washington, DC, between the George Washington University campus and Dupont Circle；片区 Dupont Circle（Dupont Circle，9,000 人）, Golden Triangle（Golden Triangle，19,000 人）, Foggy Bottom（Foggy Bottom，18,600 人）, West End（West End，14,500 人）, Farragut Square（Farragut Square，18,000 人）；简报 2 个月；成本指数 开；合同 关，收购 关。
- 统计：{"proposals": 10, "manual_proposals": 0, "executed": 8, "no_effect": 0, "rejected_by_environment": 2, "rejected_by_engine": 0, "fallback_holds": 0, "environment_fallbacks": 0, "bankruptcies": 0, "entries": 0, "reflections": 0, "reflection_failures": 0, "plans_returned_for_detail": 3, "vague_plans_submitted": 3, "contracts_awarded": 0}

## 四、我的总结（2 个月冒烟运行，不是正式结果）

**这轮的目的**是验证 v0.8.0 真实地点模式的整条链路：真实片区名字进出模型、裁判读 2025 年 1–2 月简报并设定条件、成本指数进账本、五家真实店的起点数字。链路全部通过：16 次老板调用、2 次裁判调用零失败，裁判扣费 0.076 美元，守恒检查每月通过。

**裁判用简报做了什么**：1 月把全区景气设为 0.96（严寒、暴雪、就职日交通中断），雾谷 0.96（校园放假）、金三角 0.99、法拉格特 0.98，并明确说"返岗令不算立即到岗"、"年度通胀不是本轮开始以来的涨幅"，成本指数定为 1.00 作为起点；2 月全区 ×1.01（部分恢复，但信心走弱、裁员、再一场暴雪），雾谷 1.04（开学）、金三角 1.02、法拉格特 1.03，食材指数 1.01（牛肉、鸡蛋、咖啡高位），工资不变。这些判断方向合理、幅度克制，公告里把依据说清了。

**老板（Qwen3-8B）做了什么**：五家店 1 月全部主动出手，没有一家持有。四家用了"午餐特惠 / 限时优惠 + 质量投入"的同一套路。两个旧问题原样出现：炭橡时期的"正文说延长、参数写现状"（Chipotle 1 月、CAVA 两个月、达美乐两个月都写了与现状相同的窗口却说延长），和"被拒后原样重交"（Shake Shack 两个月都提 7 万总投入，两次被 6 万上限拒绝，第 2 个月只加了一句"在杜邦环岛做广告"）。新问题：麦当劳 2 月想加早餐，却把全天营业写成 6–24，实际少开 6 小时；达美乐把"午餐优惠 14 美元"写进了 price，引擎按客单价从 27 砍到 14，需求冲到产能的 3.6 倍、口碑连跌、两个月亏 3.9 万，它自己第 2 个月没有发现。

**数字**：两个月五店净利合计 +230,526，持有不动能赚 +515,801（1 月景气 0.96 的影响已含在前者里但不在后者里）。四家动了的店都低于持有：麦当劳降价到 9.99 加每月 3 万投入，两个月 +46k 对持有 +84k；Chipotle +84k 对 +141k；CAVA +53k 对 +121k；达美乐 −39k 对 +30k；唯一高于持有的是被拒两次、什么也没做成的 Shake Shack（+86k 对 +140k，差额是景气 0.96 和对手降价分流）。

**发现的工程问题**（已修 / 待修）：
1. 具体性检查器的错误提示仍写内部区位名（North、East……），而且不认"Dupont Circle"，Shake Shack 2 月的广告因此被退回两次。修法：检查器读取地理标签。本轮之后已修。
2. 价格字段在披萨店意味着"一单的客单价"，老板容易填成单品优惠价。提示词已经说了"average check per customer"，但 8B 模型没读进去；可以考虑在私有报表里标出"你上月客单价 27"。

**值得后续探索**：裁判用真实数据调控这件事看起来可行，接下来跑满 12 个月，重点看 7 月国务院裁员、8 月警务接管、10–11 月停摆三段冲击裁判怎么设、老板有没有反应，以及年底和各连锁 2025 财年真实方向（Chipotle 客流 −2.9%、Shake Shack 靠提价、CAVA 冻价、麦当劳推套餐）的对照。
