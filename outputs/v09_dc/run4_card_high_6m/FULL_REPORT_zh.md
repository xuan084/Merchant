# 华盛顿特区 Foggy Bottom 至 Dupont Circle 片区 五家真实快餐店 6 个月运行完整报告（run4_card_high_6m）

**地点**：华盛顿特区 Foggy Bottom 至 Dupont Circle 片区，英文 central Washington, DC, between the George Washington University campus and Dupont Circle。真实地点，五个片区：杜邦环岛（Dupont Circle）、金三角（Golden Triangle）、雾谷（GWU）（Foggy Bottom）、西端（West End）、法拉格特广场（Farragut Square）。
**模拟时段**：2025-01 至 2025-06（第 1 月 = January 2025，第 6 月 = June 2025；每月简报给的是该月的真实数据）。
**五家店（真实门店）**：麦当劳 M 街店 McDonald's (1916 M St NW)，1916 M Street NW, Washington, DC 20036 (19th and M, Golden Triangle)；Chipotle 2000 Penn 店 Chipotle Mexican Grill (2000 Pennsylvania Ave NW)，2000 Pennsylvania Avenue NW, Lobby 15, Washington, DC 20006 (The Shops at 2000 Penn / Western Market, at the George Washington University campus)；Shake Shack 杜邦环岛店 Shake Shack (Dupont Circle)，1216 18th Street NW, Washington, DC 20036 (18th Street and Jefferson Place, just south of Dupont Circle)；CAVA 康涅狄格大道店 CAVA (1222 Connecticut Ave NW)，1222 Connecticut Avenue NW, Washington, DC 20036 (Connecticut Avenue between M and N Street, south of Dupont Circle)；达美乐 K 街店 Domino's Pizza (2029 K St NW)，2029 K Street NW, Suite 2, Washington, DC 20006 (K Street between 20th and 21st, at the edge of the West End and the Golden Triangle)。


程序版本 0.9.1；输出目录 `outputs/v09_dc/run4_card_high_6m`。数据来自 `events.jsonl`、`financial_ledger.csv`、`initial_world.json`。老板的提案和裁判理由原文是英文，本文给中文译文（未翻译的保留英文并在文末列出），原文见同目录 `MONTHLY_REPORT_zh.md`。

**怎么读数字**：客流 = 当月卖出的份数（一份约等于一位顾客的一餐，真实世界里即一笔交易，价格 = 客单价）；收入 = 客流 × 价格；工资 = 按在岗人时付，在岗人数随各小时客流排班（不少于 3 人、不多于员工数）；水电 = 每开门小时的费率 × 开门小时 × 营业日；租金 = 站点费 × 区位系数；变动成本 = 食材 + 包装 + 其他经营成本（按收入的固定比例）；投入 = 当月一次性支出（质量投入 + 促销 + 广告，广告另列）；当月净利 = 收入 − 工资 − 租金− 水电 − 变动成本 − 投入；月末现金 = 月初现金 + 当月净利。质量上限 1.4；知名度是 0 到 1 的指数，按区记录。 营业窗口用 24 小时制，24:00 = 午夜，00:00-24:00 = 全天。 金额为美元；"成本指数"是裁判按当月真实数据设定的食材包装与工资水平（相对年初 = 1.0），账本按该水平计成本。

## 一、五家店的背景

### 1.1 品牌故事与经营理念

**麦当劳 M 街店 McDonald's (1916 M St NW)（MCD-1，金三角）**  
公开事实：address: 1916 M Street NW, Washington, DC 20036 (19th and M, Golden Triangle)；format: McDonald's franchised restaurant, dining room with booths, counter, kiosks and mobile pick-up; no drive-thru; delivery through third-party apps；opening_hours_2025: listed as open 24 hours a day; late-night service not confirmed；building: ground floor of a 9,400 square-foot building on a 0.07-acre corner lot；ratings_early_2025: about 3.7 of 5 across review sites from about 1,400 reviews; 4.7 on delivery apps; reviewers praise speed and complain about cleanliness and safety late at night  
经营理念：Volume, speed and consistency: the same menu and the same service in every restaurant, low everyday prices and value bundles that keep lower-income customers coming, and digital ordering, loyalty rewards and delivery to grow visits. Franchisees run the restaurant to the system's standards and compete on execution, hours and local marketing.。  
品牌故事：McDonald's has operated in downtown Washington for decades; the 1916 M Street restaurant is one of about 13,500 McDonald's in the United States, 95% of which are run by independent franchisees who pay the company a royalty and rent on sales. In 2024 the average traditional franchised McDonald's in the United States sold about 3.97 million dollars; sales in the company's own US restaurants were flat in 2024, with more spent per visit but fewer visits, and the company ended the year pushing value: a 5-dollar meal deal, a 'McValue' menu and 'buy one, add one for a dollar'.  

**Chipotle 2000 Penn 店 Chipotle Mexican Grill (2000 Pennsylvania Ave NW)（MCD-2，雾谷（GWU））**  
公开事实：address: 2000 Pennsylvania Avenue NW, Lobby 15, Washington, DC 20006 (The Shops at 2000 Penn / Western Market, at the George Washington University campus)；format: Chipotle company-operated restaurant, assembly line counter, 33 seats, in-store pick-up shelves and delivery; no drive-thru lane；opened: October 2013；opening_hours_2025: 10:45 to 23:00 every day；ratings_early_2025: about 3.4 of 5 on map and review sites from about 500 reviews; 4.5 on delivery apps; reviewers complain about dirty tables, items running out and slow lines at lunch  
经营理念：'Food with integrity': a short menu of responsibly sourced ingredients prepared in the restaurant, generous portions, throughput on the line as the main operating metric, digital ordering and a loyalty programme to grow visits, and only modest menu price increases so that a burrito stays an everyday purchase.。  
品牌故事：Chipotle opened at 2000 Pennsylvania Avenue in October 2013 as its thirteenth restaurant in the District, in a 1982 building owned by the university and redeveloped as the Western Market food hall in 2021. Chipotle operates all of its 3,700 restaurants itself; in 2024 the average restaurant sold 3.21 million dollars, comparable sales rose 7.4% with 5.3% more transactions, 35% of sales came through digital orders and the company ran a restaurant-level margin of 26.7%.  

**Shake Shack 杜邦环岛店 Shake Shack (Dupont Circle)（MCD-3，杜邦环岛）**  
公开事实：address: 1216 18th Street NW, Washington, DC 20036 (18th Street and Jefferson Place, just south of Dupont Circle)；format: Shake Shack company-operated restaurant, counter service with kiosks, dining room and outdoor tables; delivery and app pick-up; no drive-thru；opened: May 2011, Shake Shack's first restaurant in Washington, DC；opening_hours_2025: 10:00 to midnight Sunday to Thursday, 10:00 to 2:00 Friday and Saturday；ratings_early_2025: about 4.2 of 5 on map sites from about 3,000 reviews, 3.4 on Yelp, 4.4 on travel sites; reviewers praise the staff and the burgers and complain about prices and lunch waits  
经营理念：'Stand for something good': premium ingredients and hospitality at a price above fast food, culinary innovation with limited-time menu items, and growth of restaurant-level margins through kiosks, labour scheduling and price increases taken a few percent at a time. Hospitality (the 'Shack team') is treated as the brand's edge.。  
品牌故事：Shake Shack opened at 1216 18th Street in May 2011 in a former Fuddruckers; it now operates 329 company restaurants, seven of them in the District. In 2024 the average Shack sold 76,000 dollars a week (3.9 million a year); same-Shack sales rose 3.6% on price and mix while traffic fell 0.7%; the company's restaurant-level margin was 21.4% and more than a third of sales came through its app, kiosks and delivery partners. The restaurant extended its hours to midnight and to 2 a.m. at weekends.  

**CAVA 康涅狄格大道店 CAVA (1222 Connecticut Ave NW)（MCD-4，杜邦环岛）**  
公开事实：address: 1222 Connecticut Avenue NW, Washington, DC 20036 (Connecticut Avenue between M and N Street, south of Dupont Circle)；format: CAVA company-operated restaurant, assembly line counter with an open kitchen, a digital pick-up area and about 40 seats; delivery through third-party apps；opened: April 2016; used since 2019 as the brand's test kitchen for new menu items；opening_hours_2025: 10:30 or 10:45 to 22:00 every day (listings differ)；ratings_early_2025: about 4.4 of 5 on map sites from about 700 reviews, 4.0 on Yelp, 4.5 on delivery apps; reviewers praise the food and complain about lunch queues and prices  
经营理念：Grow guest traffic rather than the check: keep prices nearly flat, invest in portions, staff wages and new dishes, use the loyalty app and the digital pick-up shelf to add visits, and treat each restaurant's throughput at the lunch peak as the number that matters.。  
品牌故事：CAVA started in the Washington suburbs in 2011 and keeps its headquarters in the District; the Connecticut Avenue restaurant opened in April 2016 and became the brand's test kitchen in 2019. CAVA operates all of its 367 restaurants itself; in 2024 the average restaurant sold 2.87 million dollars, same-restaurant sales rose 13.4% with 8.7% more guests, 36% of sales were digital and the restaurant-level margin was 25.0%. The company raised menu prices about 1.7% in January 2025 and said it would hold prices for the rest of the year.  

**达美乐 K 街店 Domino's Pizza (2029 K St NW)（MCD-5，西端）**  
公开事实：address: 2029 K Street NW, Suite 2, Washington, DC 20006 (K Street between 20th and 21st, at the edge of the West End and the Golden Triangle)；format: Domino's franchised delivery and carry-out store with a few seats; orders mostly online and by phone, delivered by drivers and bicycle couriers；opened: before 2016 (exact year not published)；opening_hours_2025: 10:00 to midnight Sunday to Thursday, 10:00 to 1:00 Friday and Saturday；ratings_early_2025: about 1.8-2 of 5 on Yelp and local review sites from about 150 reviews, 4.0 on delivery apps; reviewers praise delivery speed and complain about cold pizza, service and prices  
经营理念：Be the cheapest and fastest way to feed a group: national deals, a rewards programme, a 'fortressing' strategy of many small stores close together so that delivery is fast and cheap, and careful cost control in the store. Price increases are taken in small steps and deals are used to drive order counts.。  
品牌故事：Domino's has run its downtown Washington stores through a local franchisee since the 1980s; 2029 K Street is one of nine Domino's in the District. More than 85% of Domino's US sales come through its app and website. In 2024 the average franchised Domino's in the United States sold 26,500 dollars a week (about 1.38 million a year), US same-store sales rose 3.2% with carry-out up 6.2% and delivery up 1.1%, and a franchised store in this sales band earned about 12% of sales before the owner's own costs.  

### 1.2 开局条件（引擎读取的值）

| 店 | 区 | 现金 | 价格 | 员工 | 营业小时（窗口） | 质量 | 口碑 | 知名度 本区 / 其他区 | 站点费 × 区系数 = 月租 | 水电/开门小时 | 固定成本/月 | 变动成本率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 金三角（系数 1.0） | 500,000 | 11 | 18 | 24（00:00-00:00） | 1.00 | 1.00 | 0.97 / 0.95–0.97 | 33,050 × 1.0 = 33,050 | 13.75（9,900/月） | 111,260 | 44% |
| Chipotle 2000 Penn 店 | 雾谷（GWU）（系数 1.0） | 400,000 | 17 | 18 | 12（11:00-23:00） | 1.08 | 1.00 | 0.97 / 0.85–0.90 | 13,388 × 1.0 = 13,388 | 18.6（6,696/月） | 88,394 | 41% |
| Shake Shack 杜邦环岛店 | 杜邦环岛（系数 1.0） | 495,000 | 19 | 23 | 14（10:00-00:00） | 1.25 | 1.00 | 0.95 / 0.85–0.90 | 25,359 × 1.0 = 25,359 | 19.6（8,232/月） | 120,876 | 40% |
| CAVA 康涅狄格大道店 | 杜邦环岛（系数 1.0） | 360,000 | 15.5 | 17 | 11（11:00-22:00） | 1.18 | 1.00 | 0.95 / 0.85–0.90 | 17,429 × 1.0 = 17,429 | 18.1（5,973/月） | 87,917 | 39% |
| 达美乐 K 街店 | 西端（系数 1.0） | 172,000 | 27 | 9 | 14（10:00-00:00） | 0.95 | 1.00 | 0.92 / 0.85–0.90 | 6,881 × 1.0 = 6,881 | 5.46（2,293/月） | 43,329 | 47% |


### 1.3 营业时间规则（本轮世界实际使用的参数）

1. **一天 24 小时，各时段客流份额**：夜间 0–5 点 3.9%，早餐 6–9 点 19.2%，上午 10–11 点 9.3%，午餐 12–14 点 23.7%，下午 15–17 点 11.3%，晚餐 18–21 点 29.2%，深夜 22–23 点 3.4%。最忙的一小时是 12 点（11.0%）。
2. **店自己选窗口**：参数写 `open_from` 和 `open_to`（24 小时制，4 到 24 小时，24 = 全天，`open_to` 24 = 午夜），也可以用 `hours_delta` 在关门时间上加减（每月最多 ±4）。旧的 12 小时对应 10:00–22:00，旧规则的 18 小时上限取消。
3. **顾客按小时选店**：每个小时居民只在当时开门的店和"别处吃"之间按相对吸引力选择，没开门的店一分客流也拿不到；居民预算覆盖全天，默认窗口只占其中约 73%，其余是早餐、深夜和夜间的客流。
4. **排班跟客流**：某小时在岗人数 = 员工数 × 该小时客流 / 参考客流（参考客流 = 默认窗口的平均小时客流），不少于 3 人、不多于员工数；午晚高峰全员在岗，下午和夜里只留最少人手。工资按在岗人时付，默认窗口加全员时的工资与旧规则分文不差。
5. **水电按开门小时算**：每家店自己的费率（每开门小时、每营业日）：麦当劳 M 街店 13.75、Chipotle 2000 Penn 店 18.6、Shake Shack 杜邦环岛店 19.6、CAVA 康涅狄格大道店 18.1、达美乐 K 街店 5.46；月水电 = 费率 × 每天开门小时 × 30 个营业日。
6. **每小时产能** = 在岗人数 × 每人时出餐；每小时最多服务该小时产能的 1.25 倍，超出的顾客被拒、钱留在居民手里，所以午餐 12 点、晚餐 18 点先满；被拒的顾客按小时记在"每小时客流"一行的括号里。

### 1.4 环境 LLM（裁判）每月看到什么、能动什么

每月一次调用：一条系统提示（约 11,704 字符）加一个 JSON 包（第 1 月约 31,581 字符，12,412 个输入 token）。JSON 包有 4 个顶层部分：`snapshot`, `proposals`, `env_kind`, `briefing`。原文逐月保存在 `prompts.jsonl`。

| 部分 | 字段 | 内容 |
|---|---|---|
| `snapshot` 月初区情报告 | `month`, `phase`, `economic_index`, `districts`, `total_population`, `stores`, `announcements`, `public_history`, `exogenous_events`, `world_limits`, `units`, `exogenous_events_note`, `demographics`, `briefing`, `catalogue` | 五个片区的人口与景气指数；五家店的公开状态（`id`, `name`, `district`, `owner`, `opened_month`, `status`, `price`, `employees`, `opening_hours`, `open_from`, `cash`, `quality`, `reputation`, `last_revenue`, `last_units`, `last_profit`, `cumulative_profit`, `brand`, `facts`, `capabilities`），不含成本结构、私人账本和月报；过去 0 个月每家店的价格、员工、收入、客流、净利、现金、质量、口碑、动作与裁决；裁判自己上月的公告；各片区按年龄段的人数和月预算；规则与限额；裁判上月定的成本指数；当月简报 |
| `proposals` 五家店当月计划 | `agent_id`, `month`, `action`, `parameters`, `reasoning`, `expected_effect`, `action_type` | 老板写的正文、参数、理由和预期效果，整份原样送达；提示词要求裁判只按正文和参数翻译效果 |
| `briefing` 当月真实数据简报 | `month`, `period`, `title`, `text`, `data` | 当月已发布的物价与食材价格、就业与工资、消费者信心、餐饮零售额、连锁同店客流、地铁客流、学期日历、天气、事件、施工、行业动作；一段文字加 23 个数值字段；未发布的项写 null 并说明 |
| `env_kind` | | `hybrid_env`，审核者角色 |

裁判能动的量和边界（引擎只卡边界，判断由裁判做；每条判断附理由，见第二部分每月的"环境调控"栏）：

1. 全区需求乘数 0.8–1.2，相对上月：依据消费者信心、就业、旅游、天气、假日、全市活动。
2. 片区需求乘数 0.9–1.1，相对上月：依据办公出勤、学期日历、施工、关店、街头活动。
3. 人口迁移，每片区每月不超过 ±2%："人口"指在此吃饭的人，含居民、上班族和学生；临时休假、访客不算。
4. 成本指数：食材包装 0.85–1.25、工资 0.9–1.2，是相对年初的水平而不是变化量；未给新值沿用上月；账本按该水平计食材包装成本和工资。

乘数逐月累乘，持续的状况设一次后回到 1.0，结束时反向设回。裁判不写收入、利润、现金数字，那些由引擎按效果结算。

**简报里的真实数据是什么、从哪里来**（裁判每月据此设定上面四个量；字段按出现顺序）：

| 字段 | 含义 | 来源 | 口径 / 缺口 | 1 月值 | 10 月值 |
|---|---|---|---|---|---|
| `cpi_all_yoy` | 美国 CPI-U 全项目同比 % | BLS 序列 CUUR0000SA0（api.bls.gov） | 月度，全美；2025 年 10 月因拨款中断未发布 | 3.0 |  |
| `cpi_food_away_yoy` | 外出就餐（food away from home）CPI 同比 % | BLS CUUR0000SEFV | 月度，全美；10 月未发布 | 3.4 |  |
| `cpi_food_away_mom` | 外出就餐 CPI 环比 % | BLS CUUR0000SEFV，按公布指数计算 | 月度，全美 | 0.2 |  |
| `cpi_limited_service_yoy` | 限服务餐饮（快餐）CPI 同比 % | BLS CUUR0000SEFV02 | 月度，全美 | 3.3 |  |
| `cpi_dc_area_yoy` | 华盛顿都会区 CPI-U 同比 % | BLS CUURS35ASA0 | 单月发布（1、3、5、7、9、11 月） | 2.7 |  |
| `ground_beef_usd_lb` | 碎牛肉零售均价，美元/磅（括号同比） | BLS 平均价格 APU0000703112 | 月度，全美城市平均；10 月未发布 | 5.545 |  |
| `eggs_usd_doz` | A 级大号鸡蛋零售均价，美元/打 | BLS APU0000708111 | 月度，全美；10 月未发布 | 4.953 |  |
| `chicken_breast_usd_lb` | 去骨鸡胸零售均价，美元/磅 | BLS APU0000FF1101 | 月度，全美；10 月未发布 | 3.969 |  |
| `coffee_usd_lb` | 100% 研磨咖啡零售均价，美元/磅 | BLS APU0000717311 | 月度，全美；10 月未发布 | 7.019 |  |
| `dc_min_wage` | DC 法定最低工资，美元/小时 | DC 就业服务局 DOES 2025 年最低工资通告（2025-07-01 起 17.95） | 法规 | 17.5 |  |
| `dc_unemployment_pct` | DC 失业率，季调 % | BLS LAUS LASST110000000000003 | 月度，DC；10 月未发布 | 5.7 |  |
| `dc_nonfarm_k` | DC 非农就业人数，千人，季调 | BLS 州级 CES SMS11000000000000001 | 月度，DC（工作地） | 765.5 |  |
| `dc_federal_k` | DC 联邦政府就业人数，千人，季调 | BLS CES SMS11000009091000001 | 月度，DC（工作地） | 192.2 |  |
| `us_lh_hourly_earnings` | 美国休闲与酒店业平均时薪，美元（括号同比） | BLS CES7000000003 | 月度，全美 | 22.5 |  |
| `umich_sentiment` | 密歇根大学消费者信心指数，终值 | sca.isr.umich.edu tbmics.csv（FRED UMCSENT 一致） | 月度，全美 | 71.7 |  |
| `us_restaurant_sales_yoy` | 美国餐饮业（NAICS 722）零售额同比 %，季调 | Census 月度零售额，经 FRED RSFSDP（修订后值，非当月初值） | 月度，全美 | 3.9 |  |
| `chain_same_store_traffic_yoy` | 连锁餐厅同店客流同比 % | Black Box Intelligence 月度行业回顾 | 月度，全美连锁；2 月只公布方向 | -1.3 |  |
| `metrorail_weekday_avg` | WMATA 地铁平均工作日客流，全系统 | WMATA 月度 Ridership Snapshot PDF（wmata.com/initiatives/ridership-portal） | 月度，DC 都会区；无分站月度数 | 368000 |  |
| `metrorail_weekday_yoy_pct` | 地铁工作日客流同比 % | 同上 | 月度 | 7 |  |
| `temp_mean_f` | 月平均气温 °F，里根机场站 | NWS/NOAA ACIS DCAthr | 月度 | 34.2 |  |
| `temp_departure_f` | 气温距 1991–2020 常年值 °F | 同上 | 月度 | -3.3 |  |
| `snow_in` | 月降雪，英寸 | 同上 | 月度 | 8.3 |  |
| `campus` | GWU 学年日历：开学、春假、期末、毕业、暑期、感恩节、寒假 | GWU 研究生手册 2024–25、2025–26 的校历；GW Commencement 页 | 学期 | spring semester from Jan 13 |  |
| `us_restaurant_sales_mom` | 同上，环比 % | 同上 | 月度，全美 |  |  |
| `federal_return_to_office` | 联邦雇员返岗要求与各机构到岗日期 | Axios 2025-01-23；buildremote 机构追踪表 | 日期 |  |  |
| `tariffs` | 影响食材与包装的关税行动 | C.H. Robinson 关税时间线、Fortune、Packaging Gateway、Thompson Hine | 日期与税率 |  |  |
| `events` | 当月事件：暴雪、就职典礼、樱花、WorldPride、阅兵、联邦接管警务、停摆、集会、马拉松、街景施工、关店、行业促销 | 本地与全国媒体及官方公告：WTOP、Axios、Washingtonian、PoPville、DDOT 工程通告、WMATA、Ballotpedia、Fortune、Restaurant Dive 等 | 事件日期 |  |  |
| `precip_in` | 月降水，英寸 | 同上 | 月度 |  |  |

文字部分另含的事实与来源：文字部分还含有数值字段未单列的事实：停摆天数与全国休假人数（Ballotpedia、国会预算办公室、两党政策中心）、DC 约 19.1 万联邦岗位（DC 首席财务官）、停摆期间 DC 餐厅营业额最多 −60%（WUSA9、WTOP、Washingtonian）、国务院 7 月裁员 1,300+（News4）、GWU 招聘冻结与裁员（Higher Ed Dive）、Dupont deckover 与 Penn Ave West 施工（DDOT 通告、WTOP）、Roasting Plant 与 Dupont 三家餐厅关店（PoPville、WJLA）、年末 92 家关店统计（餐饮协会 RAMW 经 NRN）、麦当劳 McValue 与 Extra Value Meals、Shake Shack 两次提价、CAVA 冻价、达美乐促销（公司公告与行业媒体）。

完整数值表与来源链接：各序列 2025 年 1–12 月的完整数值与来源 URL：data/real_place_dc_2025/macro_2025_monthly.md；门店事实与片区时间线：data/real_place_dc_2025/stores_and_zone_2025.md。

**简报原文示例（第 1 月，January 2025）**：

> Prices: consumer prices are 3.0% above a year ago; restaurant meals 3.4% (limited-service meals 3.3%), up 0.2% on the month; the Washington-area index is 2.7% above a year ago. Input costs: ground beef 5.55 a pound (+10% on the year), eggs 4.95 a dozen (+96%, bird flu), chicken breast 3.97 (-3%), coffee 7.02 a pound (+15%). Labour: the DC minimum wage is 17.50 an hour (tipped cash wage 10.00); DC unemployment 5.7%; DC employment 765,500 (-1,700 on the month), of which federal 192,200; US leisure-and-hospitality hourly earnings 22.50 (+3.8% on the year). Demand: consumer sentiment 71.7; US restaurant sales +3.9% on the year; chain restaurants report same-store traffic down 1.3% on the year. Local: a snowstorm on January 6-8 dropped 6.5-7 inches and disrupted travel; the presidential inauguration on January 20 was moved indoors by severe cold, five downtown Metro stations were closed January 19-21 and the usual crowds stayed away; a 'People's March' of about 50,000 on January 18. The university's spring semester began January 13. On January 20 a presidential memorandum ordered federal employees back to the office full-time, with agencies given about 30 days to comply. Metrorail weekday ridership 368,000, 7% above last January. Industry: McDonald's launched its McValue menu on January 7 (5-dollar meal deal extended through the summer, buy one add one for 1 dollar); CAVA raised prices about 1.7%. Weather: the coldest January in years, mean 34 F (3 below normal), 8.3 inches of snow.

各月简报的关键数值（完整文字和全部字段见 `events.jsonl` 每月的 `briefing`）：

| 月 | 简报 | 外出就餐 CPI 同比 | DC 联邦就业（千人） | 消费者信心 | 地铁工作日平均（同比） | 校园 | 事件 |
|---|---|---|---|---|---|---|---|
| 1 | January 2025 | 3.4% | 192.2 | 71.7 | 368000（7%） | spring semester from Jan 13 | - |
| 2 | February 2025 | 3.7% | 191.7 | 64.7 | 424000（10%） | - | - |
| 3 | March 2025 | 3.8% | 192.4 | 57.0 | 508000（19%） | spring break Mar 10-15 | cherry blossom peak Mar 28 |
| 4 | April 2025 | 3.9% | 191.4 | 52.2 | 527000（24%） | last classes Apr 28 | Hands Off rally Apr 5; blossom parade Apr 12-13 |
| 5 | May 2025 | 3.8% | 191.0 | 52.2 | 505000（21%） | finals May 3-9; commencement May 18; summer session from May 19 | WorldPride May 17-Jun 8 |
| 6 | June 2025 | 3.8% | 190.5 | 60.7 | 512000（22%） | summer session | WorldPride Jun 7-8; Army parade Jun 14; heat wave Jun 22-26; Dupont deckover works mobilise Jun 23 |

### 1.5 起点数字的来源：财报披露值、门店页、估算、标定

四类来源。**财报** = 各连锁 2024 财年 10-K（直营店口径）或 2025 年 FDD 第 19 项（加盟店 2024 日历年），都是连锁的**单店平均值**，不是这家门店自己的账，门店级经营数据不公开；**门店页** = 官方门店页与本地媒体；**估算** = 公开资料没有、按说明推算；**标定** = 用 `calibrate_real.py` 调整，使第 1 个月五家店全部不动时的收入正好等于财报月收入。

| 店 | 月收入目标（财报） | 食材+包装率（财报） | 其他经营率（财报拆出） | 占用/月（财报占比×收入） | 人工占比（财报） | 员工 FTE（标定） | 每 FTE 月成本（最低工资推算） | 水电/开门小时/天（估算拆出） | 客单价（估算） | 营业窗口（门店页） | 初始现金（假设） | 品牌拉力（标定） |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 330,500 | 30.6% | 13.0% | 33,050（10.0%） | 30.0% | 18 | 3,795 | 13.75 | 11 | 全天 | 500,000 | 0.9125 |
| Chipotle 2000 Penn 店 | 267,750 | 29.8% | 11.4% | 13,388（5.0%） | 24.7% | 18 | 3,795 | 18.6 | 17 | 11:00-23:00 | 400,000 | 1.1621 |
| Shake Shack 杜邦环岛店 | 329,333 | 28.2% | 12.3% | 25,359（7.7%） | 28.1% | 23 | 3,795 | 19.6 | 19 | 10:00-00:00 | 495,000 | 1.3963 |
| CAVA 康涅狄格大道店 | 238,750 | 29.3% | 10.0% | 17,429（7.3%） | 25.9% | 17 | 3,795 | 18.1 | 15.5 | 11:00-22:00 | 360,000 | 1.1852 |
| 达美乐 K 街店 | 114,690 | 32.0% | 15.0% | 6,881（6.0%） | 31.0% | 9 | 3,795 | 5.46 | 27 | 10:00-00:00 | 172,000 | 0.5698 |

- **麦当劳 M 街店**：年销售额 3,966,000 取 2025 年 FDD 第 19 项美国传统加盟店 2024 日历年均值（二手转载）；食材包装 30.6%、人工 30.2% 取 FY2024 10-K 全球直营店口径；其他经营 13% = 广告基金 4% + 特许费 4% + 耗材、刷卡、维修 5%；占用 10% 是付给麦当劳的市中心店租（FDD 租金区间 0–33%）；水电按销售 3% 摊到 24 小时；客单价 11（公司称 5 美元套餐客单 "north of 10"）与现金 1.5 个月收入为估算；员工数不披露，由人工占比反推。
- **Chipotle 2000 Penn 店**：年销售额 3,213,000 取 FY2024 10-K 平均单店销售额；食材饮料包装 29.8%、人工 24.7%、占用 5.0%、其他经营 13.9% 取 10-K，其他经营拆为水电 2.5% 与刷卡、配送佣金、营销、维修 11.4%；客单价 17 据 BTIG 2025 调查主菜 10.31 加配料饮料估算；现金 1.5 个月收入为估算；10-K 披露每店约 34.6 人（含兼职），引擎用的是全职当量。
- **Shake Shack 杜邦环岛店**：周销 76,000 取 FY2024 10-K 公司店平均周销，×52÷12；食材包装 28.2%、人工 28.1%、占用 7.7%、其他经营 14.8% 取 10-K，拆出水电 2.5%；客单价 19 据本店外卖菜单（ShackBurger 9.99、薯条 6.29、奶昔 8.19，外卖价高 10–20%）估算；现金为估算；用工作日窗口 10–24，周末到凌晨 2 点未建模；10-K 披露每店约 37.9 人（含兼职）。
- **CAVA 康涅狄格大道店**：年销售额 2,865,000 取 FY2024 10-K 平均单店销售额；食材饮料包装 29.3%、人工 25.9%、占用 7.3%、其他经营 12.5% 取 10-K，拆出水电 2.5%；客单价 15.5 据 BTIG 2025 主菜均价 13.47 加饮料估算；现金为估算；窗口取 11–22；10-K 披露每店约 28.1 人（含兼职）。
- **达美乐 K 街店**：周销 26,467 取 2025 年 FDD 第 19 项美国加盟传统店 2024 日历年均值（二手转载），×52÷12；食材 28% + 包装 4%（奶酪占食材篓四分之一）、人工 31%（含配送员）、其他经营 15% = 特许费 5.5% + 广告基金 6% + 刷卡技术费 3.5%、占用 6%、水电 2%，按 FDD 加盟店变动成本约 77%、固定约 13.5% 的结构分配；客单价 27 据配送占 57% 销售、46% 订单推算；现金为估算；10-K 推算每店不超过 22 人。

其余参数：质量先验（麦当劳 1.00、Chipotle 1.08、Shake Shack 1.25、CAVA 1.18、达美乐 0.95）和知名度先验是按业态定位给的估算，口碑一律从 1.0 起；每 FTE 每日出餐数由标定决定使起始产能利用率为 85%；全区"在此吃饭的人口"= 居民 + 工作日在场上班族与学生的一半（假设），每人每月快餐预算由标定决定使五店合计收入等于财报合计。

## 二、逐月记录

每月两张表。第一张是提案与裁判：老板提了什么、参数是什么、具体性检查器有没有退回、环境 LLM（裁判）怎么判、引擎最终执行了什么。第二张是经营数字，每项一列。"知名度变化"只在有变化时填写。每小时客流一行给开门时段每小时的份数/天（括号内为被拒份数）。

### 第 1 月

**环境调控**（裁判依据当月简报设定）

- 简报：January 2025（2025-01）
- 全区景气乘数 0.96（景气指数 1.0 → 0.96）：严寒、降雪和出行受阻压低了一月的客流；连锁餐饮客流疲软和本地就业下降，尽管有游行相关活动，仍进一步强化了谨慎态度。
- 金三角：需求乘数 0.98，人口变化 +0：市中心通行受阻适度减少了办公人群的到店。月末的联邦出勤命令尚未带来全面返岗。
- 雾谷（GWU）：需求乘数 0.96，人口变化 +0：1月13日复课，学生生意只有部分月份。医院活动提供稳定性；校园季节性变化不是永久性迁移。
- 西端：需求乘数 0.99，人口变化 +0：低调的就职典礼削减了酒店相关需求，部分由公寓居民缓冲。未确认任何持久的人口流动。
- 法拉格特广场：需求乘数 0.96，人口变化 +0：市中心车站关闭和就职典礼通行限制尤其影响这一依赖公共交通的办公核心区；联邦出勤增长仍属预期。
- 成本指数：食材包装 1.0，工资 1.0（environment_model）：一月确立起始成本水平。年度大宗商品和收入对比不构成相对该基准的上涨；未报告新的最低工资上调。
- 裁判公告：一月的严寒、降雪和出行受阻使全区域需求下降4%。市中心的通行限制进一步削弱了办公核心区，而低调的就职典礼减少了West End的酒店生意。Foggy Bottom的校园只有部分时间在学；Dupont的本地需求乘数保持不变。联邦政府的重返办公室命令尚未被视为已完成的出勤增长。不假设任何人口流动。食品和工资指数采用一月的起始基准：年度通胀不作为月度增长重复计入。全部五项计划均可受理。明确的营业时段决定排班变动，符合条件的投入提升持久品质，广告支出与投入支出分开记录。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 每日06:00至24:00营业，停止通宵服务。客单价维持在$11，保留全部18名员工，不招聘也不裁员。一次性投入$20,000进行餐厅台面翻新，将磨损的柜台和桌面更换为耐用、易清洁的饰面。安装工作在营业时间之外完成。 | 价格 11，招人 0，开门 06:00，关门 24:00，质量投入 20,000 | - | 通过 | 审核：所有措施均可受理：$11客单价、18名员工不变，以及在24小时业态之内的明确06:00-24:00营业时段。明确的营业时段不受四小时hours_delta限制的约束。$20,000的台面翻新满足投入和支出要求，负担得起，且可在营业时间之外进行。 理由：明确的营业时段允许缩减六小时；负担得起的台面翻新符合持久品质投入的条件。 | 执行：价格 11，支出 20,000，时间 -6 小时，营业窗口 06:00-00:00，质量 +0.0243 |
| Chipotle 2000 Penn 店 | 客单价维持在$17，保留现有18名员工，不招聘也不裁员。每日10:00至23:00营业，增加一个上午后段营业小时，但不引入早餐。投入$30,000用于员工培训，重点为高峰时段出餐速度、食材补货计划、食品安全和持续的桌面清洁。投入$8,000用于仅面向Foggy Bottom的数字广告，宣传 | 价格 17，招人 0，开门 10:00，关门 23:00，质量投入 30,000，广告 8,000 | - | 通过 | 审核：所有措施均可受理：$17客单价、18名员工不变，以及10:00-23:00营业共13小时，在18小时业态之内。新增小时服务上午后段，而非早餐。培训符合投入的条件；Foggy Bottom数字广告符合宣传的条件。合并支出$38,000在现金和月度限额之内。 理由：受支持的上午后段营业小时、定向宣传和符合条件的培训均符合业态和合并支出限额。 | 执行：价格 17，支出 30,000，时间 +1 小时，营业窗口 10:00-23:00，质量 +0.0316，广告 8,000 投雾谷（GWU） |
| Shake Shack 杜邦环岛店 | 客单价维持在$19，保留全部23名员工，不招聘也不裁员，每日10:00至24:00继续营业。投入$20,000升级出餐口设备，包括温控保温设备和有序的订单交接货架，以改善食物温度和订单准确率。投入$5,000用于面向Dupont Circle居民和酒店客人的数字广告， | 价格 19，招人 0，开门 10:00，关门 24:00，质量投入 20,000，广告 5,000 | - | 通过 | 审核：所有措施均可受理：$19客单价、23名员工和10:00-24:00营业均不变。14小时的营业时段符合20小时业态和所服务的时段。保温设备和交接货架符合投入的条件，且不改变业态。Dupont Circle数字广告受支持；合并支出$25,000负担得起且在限额之内。 理由：设备直接解决温度和准确率问题；本地广告和不变的经营设置满足所有限额。 | 执行：价格 19，支出 20,000，质量 +0.0243，广告 5,000 投杜邦环岛 |
| CAVA 康涅狄格大道店 | 客单价设为$15.75。招聘1名全职等效员工（FTE），使员工人数达到18人。每日10:00至23:00营业，供应现有菜单。投入$30,000更换装配线的温控食材保温设备，以提升食物新鲜度和一致性。投入$8,000开展Golden Triangle广告活动，突出我们现有的碗装餐、皮塔饼和提前点餐 | 价格 15.75，招人 1，开门 10:00，关门 23:00，质量投入 30,000，广告 8,000 | - | 通过 | 审核：所有措施均可受理：$15.75客单价；招聘一名员工使员工人数增至18人，现金高于招聘门槛。10:00-23:00的营业时段共13小时，在16小时业态之内，服务现有时段。设备投入和Golden Triangle广告合计$38,000，在现金和支出限额之内。 理由：适度的提价、符合条件的招聘、受支持的营业小时、设备投入和社区广告均符合规定。 | 执行：价格 15.75，支出 30,000，时间 +2 小时，营业窗口 10:00-23:00，员工 +1，质量 +0.0316，广告 8,000 投金三角 |
| 达美乐 K 街店 | 客单价维持在$27，每日10:00至24:00营业。招聘1名经披萨制作和外送调度交叉培训的全职等效员工（FTE），使员工人数达到10名FTE。投入$5,000购置外送保温设备套装，包括加热出餐架和保温外送箱。投入$2,000用于面向West End公寓居民和酒店客人的数字广告，突出 | 价格 27，招人 1，开门 10:00，关门 24:00，质量投入 5,000，广告 2,000 | - | 通过 | 审核：所有措施均可受理：$27客单价和10:00-24:00营业不变，在18小时业态之内。招聘一名员工使员工人数增至10人，现金高于招聘门槛。$5,000的保温设备投入达到最低要求；$2,000的West End数字广告使合并支出达到负担得起的$7,000。 理由：符合条件的招聘增加了服务产能；符合条件的保温设备和适度的本地广告均在所有支出限额之内。 | 执行：价格 27，支出 5,000，员工 +1，质量 +0.0077，广告 2,000 投西端 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 26,893 | 295,818 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 128,976 | 20,000 | 0 | +12,347 | 512,347 | 11 | 18 | 18 | 1.02 | 1.000 | - |
| Chipotle 2000 Penn 店 | 15,611 | 265,395 | 70,733 | 13,388 | 7,254 | 10:00-23:00 | 176.8 | 109,343 | 38,000 | 8,000 | +26,677 | 426,677 | 17 | 18 | 13 | 1.11 | 1.000 | 雾谷（GWU） 0.97→0.98 |
| Shake Shack 杜邦环岛店 | 16,275 | 309,231 | 92,445 | 25,359 | 8,232 | 10:00-00:00 | 231.1 | 125,238 | 25,000 | 5,000 | +32,957 | 527,957 | 19 | 23 | 14 | 1.27 | 1.000 | 杜邦环岛 0.95→0.96 |
| CAVA 康涅狄格大道店 | 15,318 | 241,260 | 70,733 | 17,429 | 7,059 | 10:00-23:00 | 176.8 | 94,815 | 38,000 | 8,000 | +13,224 | 373,224 | 15.75 | 18 | 13 | 1.21 | 1.000 | 金三角 0.90→0.94 |
| 达美乐 K 街店 | 3,946 | 106,535 | 40,496 | 6,881 | 2,293 | 10:00-00:00 | 101.2 | 50,071 | 7,000 | 2,000 | -207 | 171,793 | 27 | 10 | 14 | 0.96 | 1.000 | 西端 0.92→0.93 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 30，07时 78，08时 86，09时 47，10时 26，11时 52，12时 93，13时 76，14时 32，15时 23，16时 26，17时 47，18时 87，19时 82，20时 49，21时 29，22时 17，23时 14
- Chipotle 2000 Penn 店：10时 21，11时 43，12时 76，13时 61，14时 26，15时 19，16时 21，17时 38，18时 71，19时 66，20时 40，21时 24，22时 14
- Shake Shack 杜邦环岛店：10时 22，11时 43，12时 77，13时 63，14时 27，15时 19，16时 22，17时 39，18时 72，19时 68，20时 41，21时 24，22时 14，23时 12
- CAVA 康涅狄格大道店：10时 21，11时 42，12时 74，13时 60，14时 26，15时 19，16时 21，17时 37，18时 70，19时 65，20时 39，21时 23，22时 14
- 达美乐 K 街店：10时 5，11时 11，12时 19，13时 15，14时 6，15时 5，16时 5，17时 9，18时 18，19时 16，20时 10，21时 6，22时 4，23时 3

全镇本月：五店客流合计 78,043 份，收入合计 1,218,238，净利合计 +84,998；居民预算 3,676,985，花在别处 2,458,747。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：维持 $11 客单价/18 名员工，将营业时段缩短至 06:00–24:00，并在店内表面翻新上支出 $20,000。与 M00 估算相比，餐数下降 10.5% 至 26,893，销售额由 $330,488 降至 $295,818；工资减少 $7,212，水电费减少 $2,475。营业利润为 $32,347（对比 $42,214）；净利润 $12,347。品质升至 1.0243；声誉维持 1.0；无顾客被拒（负荷率 82%）。估算的 M00 通宵时段边际贡献为 -$99，暂时支持关闭通宵营业。在报告所述的需求冲击下，销售下滑与翻新投入回收均无法被单独分离出来。
  改写栏目 market_and_rivals：M01 公开报告/当前对手简报：五家店均继续营业。Chipotle：10:00–23:00，$17，18 名员工；增加一小时营业，$30k 服务培训及 $8k Foggy Bottom 广告。Shake Shack：10:00–24:00，$19，23 名员工；$20k 出餐交接设备及 $5k Dupont 广告。CAVA：10:00–23:00，$15.75，18 名员工；提价，增加一名员工/两小时营业，$30k 设备及 $8k Golden Triangle 广告。达美乐：10:00–24:00，$27，10 名员工；增加一名员工，$5k 外送升级及 $2k West End 广告。我们仍保持最低客单价，且是唯一在 10:00 前开门的店；CAVA 瞄准我们所在区域。M01 公开报告：尽管人口稳定，经济指数由 1.00 降至 0.96，使比较受到干扰。
  改写栏目 tested_facts：M01 账簿（已在教训中总结）：维持 $11 客单价/18 名员工，将 24 小时营业缩减至 06:00–24:00，在店内表面翻新上支出 $20,000。与 M00 估算相比，餐数下降 10.5% 至 26,893；销售额 $330,488→$295,818。工资减少 $7,212，水电费减少 $2,475，但营业利润由 $42,214 降至 $32,347；扣除翻新支出后净利润为 $12,347。负荷率 82%，无顾客被拒。品质升至 1.0243；声誉维持 1.0。M00 通宵时段边际贡献估算为 -$99（M01 教训），对关闭通宵营业的支持较弱，并非受控测试。M01 公开报告记录经济指数降至 0.96；销售损失与翻新投入回收均无法与该冲击及对手变化分离开来。
  改写栏目 standing_decisions_and_open_questions：仅为 M02 意向；执行需通过月度计划：暂时维持 $11、18 名员工及 06:00–24:00。M01 账簿显示负荷率 82%/无拒客，因此增加产能尚无依据；M00 通宵时段 -$99 的估算对关闭通宵营业的支持较弱。M02 官方状态：营业中，现金 $512,347.37；勿据此认定进一步翻新值得。下一步，建立可比的翻新后基线并跟踪早间/晚间边际贡献；每次只测试一项价格或本地广告变动。待解问题：翻新投入回收、通宵需求是否可盈利，以及 M01 下滑有多少源于营业时段而非经济冲击或对手，尤其是 CAVA 的 Golden Triangle 广告（M01 公开报告/简报）。
- **Chipotle 2000 Penn 店** 教训：维持 $17 客单价/18 名员工，营业 10–23，在培训上支出 $30k，在 Foggy Bottom 广告上支出 $8k。售出 15,611 份餐；销售额 $265,395（较估算基线 -0.9%）。扣除工资 $70,733、食材/其他 $109,343、水电费 $7,254 及租金 $13,388 后，营业利润 $64,677，净利润 $26,677（基线估算 $70,262）。品质由 1.08 升至 1.1116；声誉维持 1.0。负荷率 79.92%，无拒客；Foggy Bottom 销售额 $118,720，知名度 .97→.9824。闲置产能不支持现在招聘；新增营业小时与广告的回报仍未被单独分离。
  改写栏目 market_and_rivals：M1 公开报告；M2 简报中的当前营业时段/行动：麦当劳，Golden Triangle：06–00，$11，18 名员工；停止通宵营业，$20k 翻新。Shake Shack，Dupont：10–00，$19，23 名员工；$20k 出餐交接升级 + $5k Dupont 广告。CAVA，Dupont：10–23，$15.75，18 名员工；提价，增加一名员工/两小时营业，$30k 设备 + $8k Golden Triangle 广告。达美乐，West End：10–00，$27，10 名员工；增加一名员工，$5k 保温升级 + $2k West End 广告。五家店均继续营业。解读：麦当劳拥有早餐/平价客群的覆盖；CAVA 以低于我们 $17 的价格并以更高的报告品质（1.21 对 1.11）形成竞争。M1 公开报告：尽管人口稳定，经济指数由 1.00 降至 0.96；需求增长并无保证。
  改写栏目 tested_facts：M1 账簿：维持 $17 客单价及 18 名员工；营业时长由 12 小时延长至 13 小时，现为 10–23。售出 15,611 份餐；销售额 $265,395，低于估算基线 0.9%。工资 $70,733；食材/其他 $109,343；水电费 $7,254；租金 $13,388。营业利润 $64,677；扣除 $30k 培训 + $8k Foggy Bottom 广告后，净利润 $26,677，对比估算基线 $70,262（并非实测对照）。品质 1.08→1.1116；声誉维持 1.0。负荷率 79.92%，无拒客：没有证明需要招聘。Foggy Bottom 销售额 $118,720；知名度 .97→.9824。培训、营业时段与广告同时变动，导致无法分离各自回报。M2 官方状态简报确认 $17、18 名员工、10–23、品质 1.1116、声誉 1.0 及现金 $426,677.49。
  改写栏目 standing_decisions_and_open_questions：M2 意向，而非已执行的行动：保留 $17 及 18 名员工；暂时维持 10–23。M1 账簿显示负荷率 79.92% 且无拒客，因此推迟招聘。不要自动重复 $38k 的培训/广告组合：M1 品质与知名度上升，但销售额未达估算基线，净利润仅 $26,677。下一项测试：在固定价格、员工、营业时段和培训支出的前提下，单独改变 Foggy Bottom 广告支出；跟踪本地销售额、知名度和净利润。之后利用逐小时销售额和增量成本来分离新增营业小时的效果。待解问题：培训的持续回报、广告增量效果、价格敏感度及对手影响；M1 公开报告的经济指数降至 .96。这些仅为工作卡意向；执行需通过月度计划。
- **Shake Shack 杜邦环岛店** 教训：维持 $19、23 名员工及 10:00–24:00；在出餐交接设备上支出 $20,000，在 Dupont 广告上支出 $5,000。餐数/销售额较估算参考值下降 6.1%，至 16,275/$309,231。变动成本 $125,238；工资、租金和水电费保持 $126,036。营业利润 $57,957；净利润 $32,957，对比参考值 $69,927。品质由 1.25 升至 1.2743，声誉维持 1.0，Dupont 知名度由 .95 升至 .9642。负荷率 79.81%；无人被拒。暂时维持营业时段：22:00–24:00 在扣除租金/一次性支出前贡献 $2,554。广告/设备的销售回收尚未证实。
  改写栏目 tested_facts：M1 账簿：维持 $19、23 名员工及 10:00–24:00。供应 16,275 份餐；销售额 $309,231，两者较估算参考值均下降 6.1%。变动成本 $125,238；工资/租金/水电费 $126,036。营业利润 $57,957；扣除 $20,000 出餐交接设备及 $5,000 Dupont 广告后净利润 $32,957，对比估算参考净利润 $69,927。品质由 1.25 升至 1.2743；声誉维持 1.0；Dupont 知名度 .95→.9642。负荷率 79.81%；无人被拒。22:00–24:00 在扣除租金/一次性支出前贡献 $2,554。设备/广告的销售回收尚未证实；与参考值的比较无法分离其效果。
  改写栏目 standing_decisions_and_open_questions：M2 意向：暂时保留 $19、23 名员工及 10:00–24:00；监测晚间时段边际贡献与闲置产能（M1 账簿）。推迟重复设备/广告支出，直至可以测试增量回报；每次只改变一个杠杆。M1 公开报告：经济由 1.0 降至 .96，人口不变，五家餐厅均继续营业。对手客单价：麦当劳 $11，Chipotle $17，CAVA $15.75，达美乐 $27。M1 简报：Chipotle/CAVA 于 23:00 关门；麦当劳/达美乐于午夜关门，因此我们的晚间营业并非独家。待解问题：价格测试能否改善利润？不增员能否扩大需求？需将市场疲软与干预效果分开；仅凭 M1 无法做到。意向需通过月度计划；本工作卡不执行任何操作。
- **CAVA 康涅狄格大道店** 教训：客单价提高至 $15.75，员工增至 18 名，营业时段调整为 10-23；在设备上支出 $30k，在广告上支出 $8k。与 M00 估算相比，餐数下降 0.6% 至 15,318；销售额上升 1.0% 至 $241,260。营业成本 $190,036，其中工资 $70,733；营业利润 $51,224，净利润由 $60,447 降至 $13,224。品质升至 1.2116；声誉维持 1.0。负荷率 73%，无人被拒。Golden Triangle 知名度由 .90 升至 .9413。晚间后段在扣除租金前贡献 $1,028。产能充裕；广告回收与新增的早间营业小时仍未证实。
  改写栏目 market_and_rivals：M01 公开报告/简报：MCD-1：06-00，$11，18 名员工；停止通宵营业，支出 $20k 翻新。MCD-2：10-23，$17，18 名员工；增加早间一小时，$30k 培训加 $8k Foggy Bottom 广告。MCD-3：10-00，$19，23 名员工；$20k 出餐交接设备加 $5k Dupont 广告。MCD-5：10-00，$27，10 名员工（+1）；$5k 外送改进加 $2k West End 广告。五家店均继续营业。公开报告：人口不变；经济指数 1.00->0.96。解读：我们的客单价低于 Chipotle/Shack，高于麦当劳；对手在争夺早间和晚间生意，但他们更长的营业时段并不能证明对我们而言有利可图。本地广告面临竞争性宣传活动。
  改写栏目 tested_facts：M01 账簿，与 M00 估算相比：客单价 $15.50->$15.75；餐数 -0.6% 至 15,318；销售额 +1.0% 至 $241,260。员工 17->18；营业时长 11->13 小时/天，现为 10-23。营业成本 $190,036，其中工资 $70,733；营业利润 $51,224。扣除设备 $30k 加广告 $8k 后净利润 $13,224，对比 M00 估算 $60,447。品质 1.18->1.2116；声誉维持 1.0。负荷率 73%，无人被拒：产能充裕。广告后 Golden Triangle 知名度 .90->.9413，但增量销售/回收尚未证实。晚间后段在扣除租金前贡献 $1,028；新增早间营业小时的价值仍未证实。捆绑变动无法分离价格、人员、营业时段或广告的效果。
  改写栏目 standing_decisions_and_open_questions：M02 意向，基于 M01 账簿及 M02 官方状态简报：暂时保留 $15.75 客单价、18 名员工及 10-23，同时测量边际回报；本工作卡不执行变动。鉴于 M01 负荷率仅 73% 且无拒客，避免进一步产能投资。利用销售额、食材、人工和水电成本测试新增的早间营业小时；单独评估晚间后段，因为 M01 的 $1,028 贡献是扣除租金前的数字。重复 $8k Golden Triangle 广告投放前需要增量贡献证据；仅有知名度不足以说明问题。今后的测试应分开进行，而不是同时改变价格、员工、营业时段和支出。M02 简报现金为 $373,223.97：流动性允许测试，而非自动支出。任何行动都必须纳入月度计划。
- **达美乐 K 街店** 教训：维持 $27 及 10:00–24:00，招聘至 10 名全职等效员工（FTE），在保温上支出 $5,000，在 West End 广告上支出 $2,000。售出 3,945.73 份餐，销售额 $106,534.65；工资 $40,496.20，营业利润 $6,792.96，扣除支出后净亏损 $207.04。品质由 .95 升至 .9577；声誉维持 1.0；West End 知名度由 .92 升至 .93。全部需求均得到满足，产能负荷率 71.29%。晚间后段边际贡献为 -$138.87。产能闲置：扩张前先审视人员配置和晚间营业时段；广告的增量销售仍未证实。
  改写栏目 market_and_rivals：M1 公开报告/简报：麦当劳 $11，06:00–00:00，18 名员工；停止通宵营业，$20k 店内表面翻新。Chipotle $17，10:00–23:00，18 名员工；提前 1 小时开门，$30k 培训 + $8k Foggy Bottom 广告。Shake Shack $19，10:00–00:00，23 名员工；$20k 出餐交接升级 + $5k Dupont 广告。CAVA $15.75（原 $15.50），10:00–23:00，18 名员工（+1）；增加 2 小时营业，$30k 保温设备升级 + $8k Golden Triangle 广告。五家店均继续营业。对手品质为 1.02/1.11/1.27/1.21，而我们为 .9577（M1 账簿）；我们的 $27 为最高。M1 公开报告：经济 1.00→.96；人口不变。推断：性价比压力值得关注；对手的广告回报未知。
  改写栏目 tested_facts：M1 账簿：维持 $27 及 10:00–24:00；员工由 9 名增至 10 名全职等效员工（FTE）。售出 3,945.73 份餐，销售额 $106,534.65；工资 $40,496.20；营业利润 $6,792.96，扣除 $5,000 保温及 $2,000 West End 广告后净亏损 $207.04。品质 .95→.9577；声誉维持 1.0；West End 知名度 .92→.93。全部需求均得到满足，产能负荷率 71.29%；晚间后段边际贡献 -$138.87。产能闲置；这些结果无法分离招聘、设备或广告对销售的影响。M2 官方状态：营业中，$27，10 名全职等效员工（FTE），10:00–00:00，现金 $171,792.96。
  改写栏目 standing_decisions_and_open_questions：M2 意向：在价格测试前以 $27 作为基线；不扩大产能。先审视人员配置和晚间营业时段（M1 账簿：10 名全职等效员工（FTE），负荷率 71.29%，晚间后段边际贡献 -$138.87）。分别测试各项变动，跟踪流失销售额、工资、边际贡献和品质；仅凭总体负荷率无法确定可安全削减的人员。保留品质保障措施。重复 West End 广告前需要增量利润证据（M1 账簿：支出 $2k，知名度 .92→.93；增量销售未证实）。定价仍未解决：我们的 $27 高于对手的 $11–19，而经济降至 .96（M1 公开报告）；降价尚未被证明可盈利。这些仅为工作意向；变动需通过月度计划。

### 第 2 月

**环境调控**（裁判依据当月简报设定）

- 简报：February 2025（2025-02）
- 全区景气乘数 0.99（景气指数 0.96 → 0.9504）：由于较弱的消费信心和就业限制了恢复，净需求较一月下降1%；持续降雪不会再次触发与一月同等规模的完整扣减。
- 金三角：需求乘数 1.04，人口变化 +0：扭转一月临时性的通行不利因素，并增加月末办公出勤的适度增长；空置和裁员制约了恢复。
- 雾谷（GWU）：需求乘数 1.035，人口变化 +0：更完整的校园在学月份扭转了一月大部分校历不利因素，部分被2月17日的停课和2月15–17日的铁路中断所抵消。
- 西端：需求乘数 1.01，人口变化 +0：大致扭转一月临时性的酒店生意不利因素；不假设额外的旅游激增或人口流动。
- 法拉格特广场：需求乘数 1.06，人口变化 +0：扭转一月较大的通行不利因素，并增加分阶段重返办公室带来的小幅出勤增长，集中在二月下旬。
- 成本指数：食材包装 1.0，工资 1.0（environment_model）：保留以一月为基准的水平：年度投入通胀和菜单提价不构成月度采购成本变化；未报告新的最低工资上调。
- 裁判公告：二月较弱的消费信心和就业状况，需要全区域需求较一月适度下降1%；持续降雪限制了恢复。本地调整扭转了一月临时性的通行和校历不利因素：办公区还因月末重返办公室出勤而适度受益，而Foggy Bottom更完整的校园在学月份则部分被大学假期和铁路中断所抵消。West End一月的酒店不利因素结束。不假设任何人口流动。由于未提供可比的月度投入成本变化和新的工资上调，食品和工资指数保持在一月水平。所有计划均可受理，包括Shake Shack的跨夜延长。未批准新的可自主支配支出。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 维持现状：客单价维持在$11，保留全部18名员工、零招聘，继续每日06:00至24:00营业。 | 价格 11，招人 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：$11客单价、零招聘并保留18名员工，每日06:00–24:00营业。18小时的营业时段符合其业态和所服务的时段。 理由：该计划保留了可受理的定价、人员配置和营业时长，没有新的支出。 | 执行：价格 11 |
| Chipotle 2000 Penn 店 | 客单价维持在$17，保留全部18名员工、零招聘，继续每日10:00至23:00营业。其余维持现状；本月不批准任何新的一次性支出。 | 价格 17，招人 0，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：$17客单价、零招聘并保留18名员工，每日10:00–23:00营业。13小时的营业时段符合其18小时业态；未申请支出。 理由：维持现有经营是可受理的；未申请新的投入或促销效果。 | 执行：价格 17 |
| Shake Shack 杜邦环岛店 | 测试增加一个营业小时：每日10:00营业至次日01:00，营业时长15小时，使用现有的深夜菜单和自取/外送渠道。客单价维持在$19，保留全部23名员工，招聘0人。单独记录新增的午夜至01:00时段的销售额、排班工资和水电费，以评估其边际贡献。 | 价格 19，招人 0，开门 10:00，关门 01:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：$19客单价、零招聘并保留23名员工，10:00营业至次日01:00。这一15小时的跨夜营业时段符合其20小时业态和夜间菜单。内部跟踪没有单独的建模效果。 理由：明确的跨夜营业时段增加了一个受支持的深夜小时，而不改变人员配置、菜单或外送能力。 | 执行：价格 19，时间 +1 小时，营业窗口 10:00-01:00 |
| CAVA 康涅狄格大道店 | 维持现状 | 无 | - | 通过 | 审核：可受理的维持现状：所述$15.75客单价、18名员工和10:00–23:00营业时段均在限额之内。13小时的营业日符合其16小时业态；未申请支出。 理由：维持现状保留了可受理的当前设置，且不重复先前的投入或广告。 | 执行：无效果（持有） |
| 达美乐 K 街店 | 将客单价从$27降至$26，使用现有菜单进行为期一个月的价格测试。保留10名FTE，招聘0人，继续每日10:00至24:00营业。 | 价格 26，招人 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：将客单价降至$26，保留10名员工、零招聘，每日维持10:00–24:00营业。14小时的营业时段符合其18小时业态。单纯的价格测试不获得额外的促销调整。 理由：适度的降价在限额之内；不变的人员配置和营业时长仍可受理。 | 执行：价格 26 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 27,551 | 303,056 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 132,133 | 0 | 0 | +36,430 | 548,777 | 11 | 18 | 18 | 1.02 | 1.000 | - |
| Chipotle 2000 Penn 店 | 15,957 | 271,267 | 70,733 | 13,388 | 7,254 | 10:00-23:00 | 176.8 | 111,762 | 0 | 0 | +68,130 | 494,808 | 17 | 18 | 13 | 1.11 | 1.000 | 雾谷（GWU） 0.98→0.98 |
| Shake Shack 杜邦环岛店 | 16,912 | 321,331 | 93,993 | 25,359 | 8,820 | 10:00-01:00 | 234.9 | 130,139 | 0 | 0 | +63,020 | 590,977 | 19 | 23 | 15 | 1.27 | 1.000 | 杜邦环岛 0.96→0.96 |
| CAVA 康涅狄格大道店 | 15,597 | 245,655 | 70,733 | 17,429 | 7,059 | 10:00-23:00 | 176.8 | 96,542 | 0 | 0 | +53,892 | 427,116 | 15.75 | 18 | 13 | 1.21 | 1.000 | 金三角 0.94→0.93 |
| 达美乐 K 街店 | 4,383 | 113,959 | 40,496 | 6,881 | 2,293 | 10:00-00:00 | 101.2 | 53,561 | 0 | 0 | +10,728 | 182,521 | 26 | 10 | 14 | 0.96 | 1.000 | 西端 0.93→0.93 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 31，07时 80，08时 89，09时 49，10时 27，11时 54，12时 95，13时 78，14时 33，15时 24，16时 27，17时 48，18时 89，19时 83，20时 51，21时 30，22时 18，23时 15
- Chipotle 2000 Penn 店：10时 22，11时 44，12时 77，13时 63，14时 27，15时 19，16时 22，17时 39，18时 73，19时 68，20时 41，21时 24，22时 15
- Shake Shack 杜邦环岛店：00时 10，10时 22，11时 44，12时 79，13时 64，14时 27，15时 20，16时 22，17时 39，18时 74，19时 69，20时 42，21时 25，22时 15，23时 12
- CAVA 康涅狄格大道店：10时 21，11时 43，12时 76，13时 61，14时 26，15时 19，16时 21，17时 38，18时 71，19时 66，20时 40，21时 24，22时 14
- 达美乐 K 街店：10时 6，11时 12，12时 21，13时 17，14时 7，15时 5，16时 6，17时 10，18时 19，19时 18，20时 11，21时 6，22时 4，23时 3

全镇本月：五店客流合计 80,400 份，收入合计 1,255,269，净利合计 +232,200；居民预算 3,762,056，花在别处 2,506,788。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：维持 $11、18 名员工及 06:00–24:00，无新增支出。餐数上升 2.4% 至 27,551；销售额由 $295,818 增至 $303,056。成本 $266,626，其中工资 $94,019；营业/净利润 $36,430，对比 M01 营业利润 $32,347。声誉维持 1.0；负荷率 83.9%，无拒客。早餐时段在扣除租金前贡献 $22,822，22:00–24:00 贡献 $1,169。暂时维持人员配置/营业时段：各营业时段贡献均为正，但已关闭的深夜需求和翻新投入回收仍未证实。增长不能归因于我们未变的策略。
  改写栏目 market_and_rivals：M02 公开报告/简报：五家店均营业。Chipotle 维持 $17/18 名员工/10:00–23:00；CAVA 维持 $15.75/18/10:00–23:00；两者均无新增支出。Shake Shack 维持 $19/23 名员工，但将关门时间由 24:00 延至 01:00，10:00 开门。达美乐降价 $27→$26，保留 10 名员工/10:00–24:00。我们仍是最便宜且唯一在 10:00 前开门的店。Shack 的延时是对手的夜间测试，并非我们需求的证明。M01 简报：CAVA 的 $8k Golden Triangle 广告瞄准我们所在区域；M02 简报报告无新增支出。M02 公开报告：经济指数 0.96→0.9504；人口/顾客当量不变；食材/包装及工资投入价格维持在起始水平。市场与对手变动使比较受到干扰。
  改写栏目 tested_facts：M01 账簿：将 24 小时营业缩减至 06:00–24:00；在店内表面翻新上支出 $20,000。餐数下降 10.5% 至 26,893；营业/净利润 $32,347/$12,347。M02 账簿/教训：维持 $11、18 名员工及上述营业时段；无新增支出。餐数上升 2.4% 至 27,551；销售额 $295,818→$303,056。成本 $266,626，其中工资 $94,019；营业/净利润 $36,430。负荷率 82%→83.9%，两个月均无拒客（M01–02 账簿）。声誉维持 1.0（M02 教训）；品质 1.0243（M03 期初官方状态）。M02 账簿：早餐时段贡献 $22,822；22:00–24:00 贡献 $1,169，均为扣除租金前。各营业时段为正并不能证明已关闭的深夜存在需求。策略未变情况下的增长不能归因于该策略；翻新投入回收仍未证实（M02 教训）。
  改写栏目 standing_decisions_and_open_questions：仅为 M03 意向；执行需通过月度计划：暂时保留 $11、18 名员工、06:00–24:00，且无新增可自由支配支出。M02 账簿：各营业时段贡献为正、负荷率 83.9% 且无拒客，支持维持现状而非增加产能。M03 期初官方状态：营业中，现金 $548,777.41；仅凭现金不足以作为翻新的理由。跟踪可比的客流量、利润率和时段边际贡献；每次只测试一项价格或本地广告变动。待解问题：翻新投入回收以及 00:00–06:00 需求是否可盈利；M00 通宵时段 -$99 的估算证据较弱（M01 教训）。尽可能将我们的结果与经济/对手变动分开；关注 Shack 延至 01:00 的做法，但不要假定它验证了我们的情况（M02 公开报告/简报）。
- **Chipotle 2000 Penn 店** 教训：维持 $17、18 名员工及 10–23；无新增支出。餐数达 15,956.9（+2.2%）；销售额 $271,267（较 M1 +2.2%）。扣除食材/其他 $111,762、工资 $70,733、水电费 $7,254 及租金 $13,388 后，营业/净利润 $68,130（M1 为 $64,677/$26,677）。现金 $494,808；品质 1.1116 与声誉 1.0 不变。负荷率 81.69%，零拒客：没有招聘理由。Foggy Bottom 销售额由 $118,720 升至 $121,171，尽管知名度 .9824→.9787；广告回报仍未被单独分离。晚间后段边际贡献 $1,369 支持暂时维持营业时段。
  改写栏目 market_and_rivals：M2 公开报告/M3 简报：五家店均继续营业。麦当劳，Golden Triangle：06–00，$11，18 名员工，无变化；早餐/平价对手。Shake Shack，Dupont：由 10–00 延长至 10–01；$19，23 名员工。CAVA，Dupont：维持 10–23，$15.75，18 名员工，无新增支出；以低于我们 $17 的价格及 1.21 对 1.11 的品质形成竞争。达美乐，West End：由 $27 降至 $26；维持 10–00，10 名员工。简报中未报告新的促销。Shack 更晚的关门时间值得关注，但不应自动模仿。M2 公开报告：经济指数 .96→.9504；人口与顾客当量不变。我们 M2 的增长并不能证明市场需求在扩大。
  改写栏目 tested_facts：M2 账簿（与 M1 账簿比较）：维持 $17、18 名员工、10–23；无新增支出。餐数 15,956.9（+2.2%）；销售额 $271,267（+2.2%）。食材/其他 $111,762；工资 $70,733；水电费 $7,254；租金 $13,388。营业/净利润 $68,130（M1 为 $64,677/$26,677，后者为扣除 $38k 培训/广告后）。负荷率 81.69% 对比 79.92%，零拒客：没有招聘理由。Foggy Bottom 销售额 $118,720→$121,171，而知名度 .9824→.9787；广告回报仍未被单独分离。M2 晚间后段边际贡献 $1,369 支持暂时维持营业时段。M3 官方状态简报确认 $17、18 名员工、10–23、品质 1.1116、声誉 1.0 及现金 $494,807.84。M1 账簿：培训、广告与营业时段同时变动，导致无法分离回报。
  改写栏目 standing_decisions_and_open_questions：M3 意向：暂时保留 $17、18 名员工及 10–23。M2 账簿显示负荷率 81.69%、无拒客且晚间后段边际贡献 $1,369：推迟招聘并保留最后一小时营业。不要自动重复 M1 的 $38k 培训/广告组合；M2 利润在无新增支出的情况下上升。下一候选测试：在固定价格、员工、营业时段和培训支出的前提下，单独投放设上限的 Foggy Bottom 广告；跟踪本地销售额、知名度和净利润。M1–M2 账簿无法分离广告或培训的回报。继续测量晚间后段边际贡献。待解问题：培训的持久回报、广告增量效果、价格敏感度及对手影响，背景是 M2 公开报告经济指数 .9504。工作卡意向不改变任何事情；执行需通过月度计划。
- **Shake Shack 杜邦环岛店** 教训：以 $19 客单价、23 名员工将营业时段延长至 10:00–01:00。餐数上升 3.9% 至 16,912；销售额达 $321,331（+$12,100）。成本：食材/其他 $130,139，工资 $93,993，水电费 $8,820，租金 $25,359。营业/净利润 $63,020：营业利润 +$5,063，净利润 +$30,063（因无上月 $25,000 的支出）。声誉维持 1.0；负荷率 81.57%，无人被拒。午夜–01:00 供应 313 份餐，在扣除租金前贡献 $1,401。暂时保留这一额外小时；其正向贡献并不能说明它带来了多少总销售额增长。
  改写栏目 goals_and_constraints：M3 目标：在保护服务与声誉的同时提升经常性营业利润。M2 账簿基线：营业利润 $63,020，声誉 1.0，负荷率 81.57% 且无拒客；闲置产能尚不支持增加员工。M3 官方状态（简报）：营业中，现金 $590,977.02，客单价 $19，23 名员工，10:00–01:00，品质 1.2743。M3 现金政策：保持流动性；重复可自由支配的设备或广告支出前需要可测量的增量回报依据。M1 账簿显示在这些项目上支出 $25,000，回收未获证实。本工作卡仅设定意向；执行需通过月度计划。
  改写栏目 market_and_rivals：M2 简报：麦当劳 $11，18 名员工，06:00–24:00；Chipotle $17，18 名员工，10:00–23:00；CAVA $15.75，18 名员工，10:00–23:00；达美乐 $26，10 名员工，10:00–24:00。Chipotle/CAVA 报告无新增可自由支配支出。M2 公开报告：达美乐降价 $27→$26；其他三家无变化；五家餐厅均继续营业，声誉均为 1.0。我们的午夜–01:00 营业时段在这五家中是独有的，但在更广泛的餐饮市场中并非如此（M2 简报）。我们的 $19 客单价仍高于麦当劳、Chipotle 和 CAVA，低于达美乐。M2 公开报告：经济 .96→.9504；人口与顾客当量不变。需求状况依然疲软；对手的价格竞争也发生了变化。
  改写栏目 tested_facts：M1 账簿：$19，23 名员工，10:00–24:00；16,275 份餐，销售额 $309,231，营业利润 $57,957/扣除 $25,000 设备/广告后净利润 $32,957；负荷率 79.81%，无拒客。M2 账簿：价格/员工不变，10:00–01:00；16,912 份餐（+3.9%），销售额 $321,331（+$12,100）。食材/其他 $130,139，工资 $93,993，水电费 $8,820，租金 $25,359；营业/净利润 $63,020（营业利润 +$5,063；净利润 +$30,063，因无上月支出）。负荷率 81.57%，无拒客；声誉 1.0。午夜–01:00 供应 313 份餐，在扣除租金前贡献 $1,401。M1 账簿：22:00–24:00 在扣除租金/一次性支出前贡献 $2,554。M2 教训：额外小时的正向贡献并不能说明其在总销售额增长中所占的份额；设备/广告回收仍未证实。
  改写栏目 standing_decisions_and_open_questions：M3 意向：暂时保留 $19、23 名员工及 10:00–01:00；M2 账簿凭借该小时扣除租金前 $1,401 的贡献支持保留这一额外小时，但不主张它带来了全部销售额增长。跟踪该小时的餐数与增量成本、总营业利润、负荷率和拒客情况。在取得增量回报证据前推迟重复设备/广告支出（M1 账簿）。下一步考虑受控价格测试，每次只改变一个杠杆；此处不承诺任何价格变动。待解问题：晚间生意中有多少是增量而非转移？价格或需求能否利用现有产能改善利润？M2 公开报告中更疲软的经济及达美乐的降价使归因更加复杂。只有月度计划才执行决策。
- **CAVA 康涅狄格大道店** 教训：维持 $15.75、18 名员工及 10-23；无新增可自由支配支出。餐数和销售额较 M01 上升 1.8%，分别至 15,597 和 $245,655。营业成本上升 0.9% 至 $191,763，其中工资 $70,733。营业/净利润 $53,892，对比 $51,224/$13,224。声誉维持 1.0；负荷率 74.33%，无拒客。晚间后段在扣除租金前贡献 $1,101；10-11 时段的 $6,379 无法分离新增早间营业小时的效果。暂时保留各项设置；闲置产能不支持扩张。广告回收仍未证实，Golden Triangle 知名度由 .9413 回落至 .9289。
  改写栏目 market_and_rivals：M02 公开报告/M03 简报：五家店均继续营业。MCD-1：06-00，$11，18 名员工，无变化。MCD-2：10-23，$17，18 名员工，无新增可自由支配支出。MCD-3：10-01，$19，23 名员工；关门时间延后一小时。MCD-5：10-00，$26（由 $27 下调），10 名员工。未报告对手新的广告投放。我们的 $15.75 客单价仍高于麦当劳、低于其他三家。Shack 在测试更晚的营业，达美乐在测试更低的客单价；两者都不能为我们确立一个有利可图的应对方案。M02 公开报告：人口/顾客当量不变；经济指数 .96->.9504。更疲软的环境更适合审慎测试，而非自动跟随对手。
  改写栏目 tested_facts：M02 账簿对比 M01：维持 $15.75、18 名员工及 10-23；无新增可自由支配支出。餐数 15,318->15,597（+1.8%）；销售额 $241,260->$245,655（+1.8%）。营业成本 $190,036->$191,763（+0.9%）；工资不变，为 $70,733。营业利润 $51,224->$53,892；净利润 $13,224->$53,892（M01 的 $30k 设备/$8k 广告未再发生）。声誉维持 1.0；负荷率 73%->74.33%，无拒客：仍有闲置产能。Golden Triangle 知名度 .9413->.9289；广告回收仍未证实。晚间后段在扣除租金前贡献 $1,101，对比 $1,028；10-11 时段的 $6,379 无法分离新增早间营业小时的效果。M03 简报：品质维持 1.2116。
  改写栏目 standing_decisions_and_open_questions：M03 意向，基于 M02 账簿/M03 简报：暂时保留 $15.75、18 名员工及 10-23；在没有边际回报证据的情况下避免扩大产能和新增可自由支配支出。下一步分离新增早间营业小时在扣除食材、人工和水电后的边际贡献；单独评估晚间后段，而非将其视为完全分摊后的利润。重复 Golden Triangle 广告前需要增量贡献证据：M02 知名度在餐数增加的情况下反而下降，因此两者都不能证明广告回收。今后的测试应分开进行；M01 的捆绑变动未能识别各项效果（M01 账簿）。M03 简报现金 $427,115.84 允许测试，而非自动支出。这些仅为工作意向；任何行动都必须纳入月度计划。
- **达美乐 K 街店** 教训：测试 $26 对比 $27；保留 10 名全职等效员工（FTE）及 10:00–24:00。餐数上升 11.1% 至 4,383.02；销售额上升 7.0% 至 $113,958.53。工资维持 $40,496.20；变动成本 $53,560.51，租金 $6,881，水电费 $2,293.20。营业利润由 $6,792.96 升至 $10,727.62；因无新增支出，净利润与之相同。声誉维持 1.0；全部需求均得到满足，负荷率 79.2%。晚间后段边际贡献仅 $51。价格测试前景可期，但公开报告的本地复苏使收益无法仅归因于价格。保持产能不变；定价与晚间营业时段需要审视。
  改写栏目 goals_and_constraints：M3 工作目标：提升可持续的净利润，维护服务品质与声誉，仅在有可信的增量利润依据时才进行可自由支配支出。现金政策：保留正的营运储备；所提供的简报中未设定数值下限。M3 官方状态（简报）：营业中，现金 $182,520.58，客单价 $26，10 名全职等效员工（FTE），10:00–00:00，品质 .9577，声誉 1.0。M2 账簿：全部需求均得到满足，负荷率 79.2%，因此目前不支持扩大产能。工作卡条目仅为意向；实施需通过月度计划。
  改写栏目 market_and_rivals：M2 公开报告/M3 对手简报：五家店均继续营业。麦当劳：$11，06:00–00:00，18 名员工，品质 1.02；无变化。Chipotle：$17，10:00–23:00，18 名员工，品质 1.11；无新增支出。Shake Shack：$19，10:00–01:00，23 名员工，品质 1.27；关门时间延后 1 小时。CAVA：$15.75，10:00–23:00，18 名员工，品质 1.21；无新增支出。我们的 $26 仍为最高，而 .9577 的品质为最低（M3 官方状态）。M2 公开报告：人口/顾客当量不变；经济 .96→.9504，投入价格不变。与 M2 教训中的复苏说法相反，公开报告显示经济进一步下滑。对手的广告回报仍未知。
  改写栏目 tested_facts：M1→M2 账簿/教训：价格 $27→$26；10 名全职等效员工（FTE）及 10:00–24:00 不变。餐数 3,945.73→4,383.02（+11.1%）；销售额 $106,534.65→$113,958.53（+7.0%）。M2 工资 $40,496.20；变动成本 $53,560.51；租金 $6,881；水电费 $2,293.20。营业利润 $6,792.96→$10,727.62；M2 因无新增支出，净利润与营业利润相同，对比 M1 扣除 $7,000 可自由支配支出后净利润 -$207.04。全部需求均得到满足；负荷率 71.29%→79.2%；晚间后段边际贡献 -$138.87→约 $51。声誉维持 1.0。M3 官方状态（简报）：品质 .9577。先后对比的价格测试前景可期，但无法将价格效果与市场或对手变化分开。
  改写栏目 standing_decisions_and_open_questions：M3 工作意向：鉴于 M2 账簿利润更高且负荷率 79.2%，以 $26 作为临时基线并保持产能不变。进一步的价格变动需要增量利润证据；M2 的比较并非受控测试。先审视晚间营业时段：M2 账簿显示晚间后段边际贡献仅约 $51。单独测试提前关门，测量流失销售额及可避免的工资/水电费；仅凭总体负荷率无法确定可安全削减的人员。保留品质保障措施。重复广告或设备支出前需要增量利润证据；M1 账簿未能分离其回报。本工作卡不产生任何变动；所有行动需通过月度计划。

### 第 3 月

**环境调控**（裁判依据当月简报设定）

- 简报：March 2025（2025-03）
- 全区景气乘数 1.04（景气指数 0.9504 → 0.9884）：冬季干扰的结束和异常温暖的天气支持从二月恢复。疲软的消费信心和较弱的连锁餐饮客流抑制了增幅；年度统计数据不被视为月度变化。
- 杜邦环岛：需求乘数 1.01，人口变化 +0：三月下旬小幅的游客外溢支持社区休闲餐饮。一般性的天气恢复已计入全区域；没有记录在案的持久人口流动。
- 金三角：需求乘数 1.02，人口变化 +0：三月更充分的办公出勤在二月月末改善的基础上进一步支持平日用餐。年度地铁客运量增长不作为月度增长重复计入。
- 雾谷（GWU）：需求乘数 0.97，人口变化 +0：春假和校园新开的Panda Express削弱了受评餐厅可获得的需求；国务院出勤和通行改善部分抵消了这一影响。
- 西端：需求乘数 1.02，人口变化 +0：第一个主要赏花周末适度惠及密集的酒店和游客餐饮。临时游客不被视为永久性人口流入。
- 法拉格特广场：需求乘数 1.03，人口变化 +0：随着附近联邦机构重返办公室要求更充分地生效，密集的办公核心区获得适度的额外平日需求增长。
- 成本指数：食材包装 1.01，工资 1.0（environment_model）：由于三月新的投入成本和金属包装压力，食品和包装成本估计高于起始基准1%。广泛的食品豁免限制了关税影响。年度通胀不重复计入；没有记录在案的新工资上调。
- 裁判公告：三月带来适度恢复：冬季干扰结束，异常温暖的天气鼓励外出就餐，赏花游客在月末到来。疲软的消费信心将全区域需求增长限制在4%。办公区因重返办公室出勤更充分而获得额外的适度增长；Foggy Bottom面临春假和新的校园竞争。Dupont和West End获得与游客相关的小幅调整。这些是相对二月的变化，而非年度客运量增长的重复计入。不假设任何人口流动。食品和包装成本上升至高于起始基准1%，反映适度的新投入成本和关税压力；工资保持在基准水平，没有记录在案的新工资上调。全部五项计划均可受理。Chipotle和CAVA可测试午夜闭店；其他餐厅保留其排班。未提议任何可自主支配支出或增加人员。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 测试将客单价从$11上调至$11.50。保留全部18名员工、零招聘，继续每日06:00至24:00营业。不做其他变动。 | 价格 11.5，招人 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：$11.50的客单价在$5–$60范围内；保留18名员工可受理。06:00–24:00的营业时段共18小时，在其24小时业态和所服务的时段之内。未提议任何支出。 理由：价格测试和保留的经营设置满足所有限额；不推断任何额外措施。 | 执行：价格 11.5 |
| Chipotle 2000 Penn 店 | 客单价维持在$17，保留全部18名员工、零招聘。将每日营业时段从10:00–23:00延长至10:00–24:00，以现有菜单和员工测试增加一个晚间后段营业小时。在决定下月是否保留之前，评估新增小时的销售额、排班工时成本和边际贡献。 | 价格 17，招人 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：保留的$17客单价和18名员工可受理。提议的10:00–24:00营业时段共14小时，低于其18小时上限，并服务现有菜单的时段。未提议任何支出。 理由：新增的晚间后段小时符合现有业态；其需求和人员成本遵循按小时计算的规则。 | 执行：价格 17，时间 +1 小时，营业窗口 10:00-00:00 |
| Shake Shack 杜邦环岛店 | 本月测试$18.50的客单价，以吸引注重性价比的午餐和晚餐顾客。保留全部23名员工，招聘0人，继续每日10:00营业至次日01:00。本月不进行任何一次性支出。跟踪供餐数量、经营边际贡献和高峰时段服务负荷率，以评估此次价格测试。 | 价格 18.5，招人 0，开门 10:00，关门 01:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：$18.50的客单价在限额之内；保留23名员工可受理。跨夜的10:00–01:00营业时段共15小时，低于其20小时上限，且时段均有服务。零支出可受理。 理由：更低的客单价是价格测试，而非单独出资的促销；人员配置和可受理的跨夜营业时段保持不变。 | 执行：价格 18.5 |
| CAVA 康涅狄格大道店 | 通过每日10:00至24:00营业，测试增加一个晚间后段营业小时，以柜台服务、自取和外送供应现有菜单。保留$15.75的客单价和18名员工；招聘0人。 | 价格 15.75，招人 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），改了参数后送审 | 通过 | 审核：保留的$15.75客单价和18名员工可受理。10:00–24:00的营业时段共14小时，低于其16小时上限。现有的柜台、自取和外送服务无需改变业态。 理由：午夜闭店符合允许的晚间后段业态；人员配置不变并不免除延长营业所产生的按小时计算的人工和水电费成本。 | 执行：价格 15.75，时间 +1 小时，营业窗口 10:00-00:00 |
| 达美乐 K 街店 | 将客单价从$26降至$25.50，使用现有菜单进行为期一个月的价格测试。保留10名FTE，招聘0人，继续每日10:00至24:00营业。 | 价格 25.5，招人 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：$25.50的客单价在限额之内；保留10名员工可受理。10:00–24:00的营业时段共14小时，低于其18小时上限，且时段均有服务。未提议任何支出或菜单变动。 理由：价格测试和保留的设置可受理；未增加促销、设备采购或全国性新菜单上市。 | 执行：价格 25.5 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 26,105 | 300,210 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 131,810 | 0 | 0 | +33,906 | 582,684 | 11.5 | 18 | 18 | 1.02 | 1.000 | - |
| Chipotle 2000 Penn 店 | 16,869 | 286,766 | 72,348 | 13,388 | 7,812 | 10:00-00:00 | 180.8 | 119,002 | 0 | 0 | +74,216 | 569,024 | 17 | 18 | 14 | 1.11 | 1.000 | 雾谷（GWU） 0.98→0.98 |
| Shake Shack 杜邦环岛店 | 18,767（拒 110） | 347,188 | 93,993 | 25,359 | 8,820 | 10:00-01:00 | 234.9 | 141,590 | 0 | 0 | +77,426 | 668,403 | 18.5 | 23 | 15 | 1.27 | 1.000 | 杜邦环岛 0.96→0.96 |
| CAVA 康涅狄格大道店 | 16,693 | 262,913 | 72,348 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 104,095 | 0 | 0 | +61,439 | 488,554 | 15.75 | 18 | 14 | 1.21 | 1.000 | 金三角 0.93→0.92 |
| 达美乐 K 街店 | 4,793（拒 2） | 122,221 | 40,496 | 6,881 | 2,293 | 10:00-00:00 | 101.2 | 57,835 | 0 | 0 | +14,716 | 197,236 | 25.5 | 10 | 14 | 0.96 | 1.000 | 西端 0.93→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 30，07时 76，08时 85，09时 46，10时 25，11时 51，12时 90，13时 74，14时 31，15时 23，16时 25，17时 45，18时 85，19时 79，20时 48，21时 28，22时 17，23时 11
- Chipotle 2000 Penn 店：10时 23，11时 45，12时 80，13时 65，14时 28，15时 20，16时 23，17时 40，18时 75，19时 70，20时 43，21时 25，22时 15，23时 10
- Shake Shack 杜邦环岛店：00时 12，10时 25，11时 50，12时 85(4)，13时 72，14时 30，15时 22，16时 25，17时 44，18时 83，19时 77，20时 47，21时 28，22时 17，23时 11
- CAVA 康涅狄格大道店：10时 22，11时 45，12时 79，13时 65，14时 27，15时 20，16时 22，17时 40，18时 75，19时 70，20时 42，21时 25，22时 15，23时 10
- 达美乐 K 街店：10时 6，11时 13，12时 23(0)，13时 19，14时 8，15时 6，16时 6，17时 11，18时 21，19时 20，20时 12，21时 7，22时 4，23时 3

全镇本月：五店客流合计 83,227 份，收入合计 1,319,298，净利合计 +261,703；居民预算 3,948,906，花在别处 2,629,608。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：客单价由 $11 提高至 $11.50；保留 18 名员工及 06:00–24:00，无新增投资。与 M02 相比，餐数下降 5.2% 至 26,105；销售额 $303,056→$300,210；成本约 $266,626→$266,304，其中工资 $94,019；营业/净利润 $36,430→$33,906。声誉维持 1.0；负荷率 79.5%，无拒客。早餐时段/22:00–24:00 在扣除租金前分别贡献 $22,490/$610。维持营业时段；翻新投入回收仍未证实。更高的客单价未改善观察到的利润，但公开报告的市场/对手变化使归因受到干扰。
  台账 D01-1：keep（M03 的 06:00–24:00 营业安排取得扣除租金前边际贡献 $66,956 及营业利润 $33,906。每个营业时段贡献均为正，包括早餐时段 $22,490 和 22:00–24:00 的 $610。负荷率 79.52%，零拒客。保留该营业安排；已关闭的 00:00–06:00 无法观察到所放弃的）
  台账 D01-2：need_more_data（M01 的 $20,000 投资将品质从 1.0 提升至 1.0243，并保持至 M03，但声誉仍为 1.0。M03 餐数由 M02 的 27,551 降至 26,105，营业利润由 $36,430 降至 $33,906，同时价格也发生了变化。这些账簿无法分离翻新带来的增量收益，也无法证明）
  改写栏目 market_and_rivals：M03 公开报告/对手简报：五家店均营业。Chipotle（$17/18 名员工）与 CAVA（$15.75/18）将 10:00–23:00 延长至 10:00–24:00。Shack 降价 $19→$18.50，保留 23 名员工/10:00–01:00；约 110 份餐被拒。达美乐降价 $26→$25.50，保留 10 名员工/10:00–24:00；约 2 份被拒。我们仍是最便宜且唯一在 10:00 前开门的店；对手的晚间营业并不能证明我们的通宵需求。M03 公开报告：经济指数 0.9504→0.9884；人口/顾客当量不变；食材/包装投入价格为起始水平的 101%，工资为 100%。这些变化使价格比较受到干扰。M03 简报未提供新的促销细节；支出未知。
  改写栏目 tested_facts：M03 账簿/教训：客单价由 $11 提高至 $11.50；维持 18 名员工、06:00–24:00，无新增投资。与 M02 相比，餐数 27,551→26,105（-5.2%）；销售额 $303,056→$300,210；成本约 $266,626→$266,304，其中工资 $94,019；营业/净利润 $36,430→$33,906。负荷率 83.9%→79.5%，无拒客（M02–03 账簿）。M03 账簿：早餐时段/22:00–24:00 在扣除租金前贡献 $22,490/$610；所有营业时段均为正。M03 教训：更高的客单价未改善观察到的利润；市场/对手变化使归因受到干扰。M01 账簿/M03 台账：$20,000 店内表面翻新投资将品质由 1.0 提升至 1.0243，并保持至 M03；声誉仍为 1.0。翻新的增量收益/回收仍未证实。
  改写栏目 standing_decisions_and_open_questions：仅为 M04 意向；执行需通过月度计划：暂时保留 $11.50、18 名员工、06:00–24:00，且无新增可自由支配投资。M03 账簿/台账：负荷率 79.5%、零拒客及各营业时段为正，支持维持营业时段/产能而非扩张。价格再维持一个观察期；M03 的利润下滑无法分离出价格效应（M03 教训/公开报告）。跟踪餐数、利润和时段边际贡献；每次只测试一项价格或本地广告变动。待解问题：翻新投入回收以及 00:00–06:00 需求是否可盈利，而关闭的时段无法揭示这一点（M03 台账）。M04 期初官方状态：营业中；现金 $582,683.68，品质 1.0243，声誉 1.0。仅凭现金不构成投资理由。
- **Chipotle 2000 Penn 店** 教训：维持 $17 客单价/18 名员工；关门时间由 23:00 延至午夜，无新增支出。餐数 16,868.6；销售额 $286,766（+5.7%）。食材/其他 $119,002，工资 $72,348（+$1,615），水电费 $7,812（+$558），租金 $13,388。营业/净利润 $74,216（+8.9%）；现金 $569,024。声誉维持 1.0，品质 1.1116；负荷率 84.43%，零拒客。22–24 合计边际贡献 $2,336，对比 M2 时 22–23 的 $1,369：令人鼓舞，但并非单独分离出的新增小时回报。暂时保留午夜关门；没有招聘理由。
  台账 D01-1：keep（保留 10:00 开门：两小时的上午后段时段在扣除食材/其他、排班工资和水电费后的边际贡献，由 M1 的 $7,200.46 升至 M2 的 $7,624.19 和 M3 的 $8,270.18。M3 该时段供应 2,033.3 份餐。这些合并结果支持保留，但无法分离新增的 10:00 这一小时）
  台账 D01-2：need_more_data（M1 的 $30,000 培训投资将品质由 1.08 提升至 1.1116，在没有进一步支出的情况下保持至 M3；声誉仍为 1.0。M1–M3 的营业利润分别为 $64,677.49、$68,130.35 和 $74,215.93，但同时进行的广告、营业时段变动及需求变化使得无法归因出足够）
  台账 D01-3：need_more_data（M1 的 $8,000 Foggy Bottom 广告活动将知名度由 .9700 提升至 .9824；在没有后续广告的情况下，M2 回落至 .9787，M3 回落至 .9761。本地销售额却由 $118,719.57 升至 $121,171.22，再升至 $124,246.90。知名度提升有记录，但可归因于广告的增量销售与利润）
  改写栏目 market_and_rivals：M3 公开报告/M4 简报：五家店均营业。麦当劳（Golden Triangle）提价 $11→$11.50；06–00，18 名员工。Shake Shack（Dupont）降价 $19→$18.50；10–01，23 名员工；约 110 份餐被拒。CAVA（Dupont）将 10–23 延长至 10–00；$15.75，18 名员工；品质 1.21 对比我们的 1.11。达美乐（West End）降价 $26→$25.50；10–00，10 名员工；约 2 份餐被拒。M4 简报中未报告新的促销。CAVA 现在与我们同样营业至午夜，且价格低于我们；在零拒客的情况下，对手的产能压力不足以作为我们招聘的理由。M3 公开报告：经济指数 .9504→.9884；人口/顾客当量不变。复苏与对手动作使我们的营业时段测试受到干扰；不自动跟随对手的价格或营业时段。
  改写栏目 tested_facts：M3 账簿：维持 $17 客单价/18 名员工，将 10–23 延长至 10–00，无新增支出。餐数 16,868.6（+5.7%）；销售额 $286,766（+5.7%）。食材/其他 $119,002；工资 $72,348（+$1,615）；水电费 $7,812（+$558）；租金 $13,388。营业/净利润 $74,216（+8.9%）。负荷率 84.43% 对比 M2 的 81.69%，零拒客。M3 22–24 边际贡献 $2,336 对比 M2 22–23 的 $1,369：为合并时段，而非单独分离出的新增小时回报。M3 台账：M1/M2/M3 上午后段边际贡献 $7,200/$7,624/$8,270 支持保留 10:00 开门，但不能说明其单独的回报。M4 官方简报确认现金 $569,023.77、品质 1.1116、声誉 1.0 及 $17/18 名员工/10–00。M1 培训、广告与营业时段同时变动，导致无法分离支出回报。
  改写栏目 standing_decisions_and_open_questions：M4 意向，基于 M3 账簿/台账及 M4 简报：暂时保留 $17、18 名员工、10:00 开门及午夜关门；在负荷率 84.43%/零拒客的情况下不招聘。单独测量 23–24 的边际贡献。不要自动重复 M1 的 $30k 培训/$8k 广告：品质得以持续，但利润归因仍未解决。M3 台账（M1/M2/M3）：Foggy Bottom 知名度 .9824/.9787/.9761，而本地销售额 $118,720/$121,171/$124,247；没有单独分离出的广告回报。下一候选：在固定价格、员工、营业时段和培训的前提下，单独投放设上限的 Foggy Bottom 广告；跟踪本地销售额、知名度和净利润。待解问题：培训/广告的增量回报、价格敏感度、对手影响及 M3 的经济复苏。工作卡意向不改变任何事情；执行需通过月度计划。
- **Shake Shack 杜邦环岛店** 教训：测试 $18.50（原 $19），保留 23 名员工及 10:00–01:00；无一次性支出。餐数上升 11.0% 至 18,767；销售额 $347,188（+8.0%）。变动成本 $141,590（+$11,451）；工资 $93,993、水电费 $8,820 及租金 $25,359 不变。营业/净利润 $77,426（+$14,406）；声誉维持 1.0。负荷率达 91.04%；110 份餐被拒。暂时保留价格/营业时段：午夜–01:00 在扣除租金前贡献 $1,683。调查高峰瓶颈；公开报告中 4% 的需求复苏及对手变化使价格归因受到干扰。
  台账 D01-1：need_more_data（$20,000 的投资在 M1 将品质由 1.25 提升至 1.2743；M3 仍为 1.2743。声誉仍为 1.0。营业利润由 M1 的 $57,956.57 升至 M2 的 $63,020.45 和 M3 的 $77,426.08，但营业时段和价格也发生了变化。品质改善得以持续，但这些账簿无法分离）
  台账 D01-2：need_more_data（M1 的 $5,000 广告活动将 Dupont 知名度由 0.9500 提升至 0.9642。在没有后续广告的情况下，知名度在 M2 回落至 0.9599，M3 回落至 0.9569。Dupont 收入由 M2 的 $53,179.29 升至 M3 的 $57,081.16，但客单价也由 $19 降至 $18.50。剩余的知名度提升可以测量；广告）
  改写栏目 goals_and_constraints：M4 目标：在保护服务与声誉的同时提升经常性营业利润。M3 账簿：营业/净利润 $77,426，声誉 1.0，负荷率 91.04% 且 110 份拒客；M2 以闲置产能反对增员的论点需要重新审视。M4 官方状态（简报）：营业中，现金 $668,403.10，客单价 $18.50，23 名员工，10:00–01:00，品质 1.2743。保持流动性；额外人工、设备或广告需要可测量的增量回报。M1 账簿：$20,000 设备及 $5,000 广告；M3 台账（简报）：品质提升持续，知名度在回落，两者的回收均未被单独分离。工作卡意向需通过月度计划。
  改写栏目 market_and_rivals：M3 简报/公开报告：麦当劳提价 $11→$11.50，18 名员工，06:00–24:00；Chipotle 维持 $17/18 名员工，并将关门时间由 23:00 延至 24:00；CAVA 维持 $15.75/18 名员工，同样延时；两者均于 10:00 开门。达美乐降价 $26→$25.50，10 名员工，10:00–24:00。五家店均继续营业，声誉均为 1.0（M3 公开报告）。我们的 $18.50 高于前三家，低于达美乐；00:00–01:00 仅在这五家中保持独有（M3 简报）。M3 公开报告：经济 .9504→.9884（约 4% 复苏），人口/顾客当量不变；食材/包装为起始水平的 101%，工资为 100%。复苏与对手的价格/营业时段变化使我们的价格测试受到干扰。
  改写栏目 tested_facts：M2 账簿：$19，23 名员工，10:00–01:00；16,912 份餐，销售额 $321,331，营业/净利润 $63,020，负荷率 81.57%，无拒客；午夜–01:00 在扣除租金前贡献 $1,401。M3 账簿：$18.50，员工/营业时段不变，无一次性支出；18,767 份餐（+11.0%），销售额 $347,188（+8.0%），变动成本 $141,590（+$11,451）。工资 $93,993、水电费 $8,820 及租金 $25,359 不变；营业/净利润 $77,426（+$14,406），声誉 1.0，负荷率 91.04%，110 份餐被拒。午夜–01:00 在扣除租金前贡献 $1,683。M3 教训（简报）：需求复苏与对手变化导致无法分离降价的效果。
  改写栏目 standing_decisions_and_open_questions：M4 意向：暂时保留 $18.50、23 名员工及 10:00–01:00。M3 账簿凭借扣除租金前 $1,683 的贡献支持保留这一额外小时，但不将全部增长归因于价格/营业时段。在测试人员配置或排班之前先调查高峰瓶颈：负荷率 91.04% 及 110 份拒客值得审视（M3 账簿）。跟踪逐小时需求、流失餐数、服务/声誉及增量人工回报；每次只改变一个杠杆。在取得单独分离的回报前推迟重复设备/广告支出（M3 台账、简报）。待解问题：晚间生意中有多少是增量而非转移？哪种产能变动能够收回其成本？M3 公开报告的复苏及对手变化使归因更加复杂。只有月度计划才执行决策。
- **CAVA 康涅狄格大道店** 教训：以 $15.75 客单价、18 名员工将 10-23 延长至 10-24，无新增支出。餐数/销售额上升 7.0% 至 16,693/$262,913；营业成本上升 5.1% 至 $201,474，其中工资 $72,348。营业/净利润上升 14.0% 至 $61,439。声誉维持 1.0；负荷率 77.77%，无拒客。晚间后段扣除租金前的边际贡献由 $1,101 升至 $1,966，但其两小时时段无法分离额外一小时的回报。公开简报也报告了需求复苏。保留价格，避免扩大产能，并在取得边际小时证据前将午夜关门保持为临时安排。
  台账 D01-1：keep（在 $15.75 的客单价下，餐数从 M01 的 15,318 份增至 M02 的 15,597 份和 M03 的 16,693 份；M03 销售额为 $262,912.63，营业/净利润为 $61,438.60。声誉保持 1.0，没有需求被拒。这些结果支持保留该客单价，尽管捆绑变动和不断变化的市场状况阻碍……）
  台账 D01-2：need_more_data（在 18 名员工的配置下，M01-M03 的负荷率分别为 73.00%、74.33% 和 77.77%，无拒客。M03 产能为 21,463.63 份餐，实际售出 16,692.87 份。尽管人数不变，但因营业时长增加，工资从 $70,732.82 升至 $72,348.03。总体闲置产能不支持继续招聘，但也不能证明……）
  台账 D01-3：need_more_data（最初新增的 22:00-23:00 这一小时在 M01 和 M02 的租金前边际贡献分别为 $1,028.17 和 $1,100.92。M03 扩展后的 22:00-24:00 时段边际贡献为 $1,966.07。然而，10:00-12:00 时段 $7,221.85 的边际贡献无法单独分离出新增的 10:00-11:00 这一小时。保留整个原有延长时段仍然……）
  台账 D01-4：need_more_data（M01 的 $30,000 设备投资将品质从 1.18 提升至 1.2116，并一直维持到 M03；声誉保持 1.0。M01-M03 的营业利润分别为 $51,223.97、$53,891.87 和 $61,438.60，但同期的价格、人员、营业时长和市场变化使得无法识别该设备投资的增量……）
  台账 D01-5：drop（$8,000 的广告活动将 Golden Triangle 的知名度从 .9000 提升至 .9413；在没有重复投入的情况下，M02 回落至 .9289，M03 回落至 .9202。尽管如此，该区收入从 $67,061.92 升至 M03 的 $72,081.37。无论收入还是知名度都无法识别可归因于广告的贡献。我不……）
  改写栏目 market_and_rivals：M03 公开报告/M04 简报：五家全部营业。MCD-1：06-24，$11->$11.50，18 名员工；MCD-2：10-24（新增一小时），$17，18 人；MCD-3：10-01，$19->$18.50，23 人；MCD-5：10-24，$26->$25.50，10 人。未报告竞争对手有新促销。我们的 $15.75 仍高于麦当劳、低于其他三家。M03 公开报告：Shake Shack 拒客约 110 份餐，达美乐约 2 份；两者都不能证明我们需要扩大产能。人口/顾客等效数不变；经济指数 .9504->.9884 显示复苏，这使我们的增长难以归因于营业至午夜。竞争对手的价格/营业时长测试并不能证明我们采取相应举措会有利可图。
  改写栏目 tested_facts：M03 账簿对比 M02：维持 $15.75/18 名员工；营业时段由 10-23 延长至 10-24，无新增支出。餐数 15,597->16,693（+7.0%）；销售额 $245,655->$262,913。成本 $191,763->$201,474（+5.1%）；工资 $70,733->$72,348。营业/净利润 $53,892->$61,439（+14.0%）。声誉 1.0；负荷率 74.33%->77.77%，无拒客；产能 21,464 份餐。晚间后段租金前边际贡献 $1,101->$1,966，现在覆盖的是 22-24，而不只是新增的 23-24；10-12 的 $7,222 同样无法单独分离 10-11。M03 账簿/M04 简报：品质保持 1.2116；设备的增量回报仍未识别。M03 账簿：Golden Triangle 知名度 .9289->.9202，而收入 $67,062->$72,081；两者都不能证明广告回本。
  改写栏目 standing_decisions_and_open_questions：基于 M03 账簿/台账的 M04 意向：保留 $15.75 和 18 名员工；营业至午夜暂定保留，在缺乏边际回报证据的情况下不扩大产能、不新增可自由支配支出。单独分离 23-24 在扣除食材、人工和水电后的边际贡献，并考虑被转移的销售；同时在宣称原有延长时段已被证实之前，先弄清 10-11 的经济效益。M01-M03 账簿/M03 公开报告：捆绑变动和需求复苏混淆了各项单独回报。M03 台账：不要将 M01 的广告购买作为常设政策延续；任何新的广告活动都需要可归因的增量贡献。M04 简报：现金 $488,554.44 允许进行测试，而非自动支出。这些仅为工作意向；行动需通过月度计划执行。
- **达美乐 K 街店** 教训：客单价由 $26 降至 $25.50；维持 10 名全职等效员工（FTE）和 10:00–24:00 的营业时段。餐数 +9.4% 至 4,792.99 份；销售额 +7.3% 至 $122,221.19。变动成本 +8.0% 至 $57,835.07；工资不变，为 $40,496.20。营业/净利润 +$3,988.10 至 $14,715.72；现金 $197,236.30。品质 .9577 和声誉 1.0 保持不变；负荷率 86.63%，拒客 1.50 份餐。维持人员配置；考虑到公开报告的复苏和竞争对手变动，利润增长不能完全归因于价格。晚间后段边际贡献 $51→$1.48，值得进行提前闭店测试。
  台账 D01-1：keep（在 10 名员工的配置下，负荷率从 M1 的 71.29% 升至 M2 的 79.20% 和 M3 的 86.63%。M3 售出 4,792.99 份餐，但尽管总体仍有闲置产能，仍拒客 1.50 份。工资保持 $40,496.20，净利润达到 $14,715.72。保留 10 人；仅凭平均负荷率不能证明减员是安全的。）
  台账 D01-2：need_more_data（$5,000 的投资在 M1 将品质从 .95 提升至 .9577；在没有进一步支出的情况下，.9577 一直维持到 M3，声誉保持 1.0。净利润从 M1 的 -$207.04 变为 M2 的 $10,727.62 和 M3 的 $14,715.72，但同期的定价和需求变化使得无法分离该升级的增……）
  台账 D01-3：drop（$2,000 的广告活动在 M1 将 West End 的知名度从 .92 提升至 .93；现已回落至 .9249。在没有重复投放广告的情况下，West End 收入从 M1 的 $36,963.55 升至 M2 的 $38,667.39 和 M3 的 $41,818.79，但这些总额无法分离广告的贡献，也不能证明回本。我不再……）
  改写栏目 goals_and_constraints：M4 目标：在保持服务品质和声誉的前提下提升可持续净利润；只有在具备可信的增量利润理由时才进行可自由支配支出。现金政策：保留正的营运储备；简报中未设定数值下限。M4 官方状态（简报）：营业中，现金 $197,236.30，客单价 $25.50，10 名全职等效员工（FTE），10:00–24:00，品质 .9577，声誉 1.0。M3 账簿：负荷率达 86.63%，拒客 1.50 份餐；总体闲置产能不能证明减员是安全的。卡片条目仅为意向；实施需通过月度计划。
  改写栏目 market_and_rivals：M3 公开报告/M4 竞争对手简报：五家全部营业。麦当劳 $11→$11.50，06:00–24:00，18 名员工，品质 1.02；Chipotle $17，10:00–24:00（+1小时），18 名员工，品质 1.11；Shake Shack $19→$18.50，10:00–01:00，23 名员工，品质 1.27，拒客约 110 份餐；CAVA $15.75，10:00–24:00（+1小时），18 名员工，品质 1.21。我们的 $25.50 仍为最高，.9577 的品质仍为最低（M4 官方简报）。M3 公开报告：经济指数 .9504→.9884，呈复苏态势；人口/顾客等效数不变；食材/包装成本为起始水平的 101%，工资为 100%。复苏和竞争对手的价格/营业时长变化使我们的收益难以仅归因于价格。
  改写栏目 tested_facts：M2→M3 账簿：客单价 $26→$25.50；10 名全职等效员工（FTE）和 10:00–24:00 不变。餐数 4,383.02→4,792.99（+9.4%）；销售额 $113,958.53→$122,221.19（+7.3%）；变动成本 $53,560.51→$57,835.07（+8.0%）。工资保持 $40,496.20。营业/净利润 $10,727.62→$14,715.72（+$3,988.10）；M3 现金 $197,236.30。负荷率 79.20%→86.63%；M3 拒客 1.50 份餐，因此并非所有需求都得到满足。晚间后段边际贡献约 $51→$1.48。M3 经验/M4 官方简报：品质 .9577 和声誉 1.0 保持不变。前后相继的结果无法将价格效应与 M3 公开报告中记录的复苏和竞争对手举动区分开。
  改写栏目 standing_decisions_and_open_questions：基于 M3 账簿的 M4 意向：维持 $25.50 和 10 名全职等效员工（FTE）；在再次调价之前，单独测试提前闭店。鉴于 M3 晚间后段边际贡献仅 $1.48，需衡量损失的销售、可避免的工资/水电以及对服务的影响；不要假设减员是安全的。M3 台账（简报）：放弃对广告回本的假定；M1 的 $2,000 广告活动没有可分离的回报，且知名度到 M3 已回落至 .9249。M1 的 $5,000 升级将品质提升至 .9577 并维持到 M3，但其增量回报仍未解决。在重复投放广告或设备支出之前，需要增量利润证据。保持品质保障措施。本卡片不产生任何变更；实施需通过 M4 月度计划。

### 第 4 月

**环境调控**（裁判依据当月简报设定）

- 简报：April 2025（2025-04）
- 全区景气乘数 0.99（景气指数 0.9884 → 0.9785）：相对三月，较弱的消费信心和联邦就业的不确定性略微超过了温和干燥的天气和市中心活动人流的正面影响。
- 雾谷（GWU）：需求乘数 1.02，人口变化 +0：春假结束，校园活动恢复；4月28日课程结束和预算不确定性抑制了恢复。现有的校园竞争持续。
- 法拉格特广场：需求乘数 1.01，人口变化 +0：一项小幅的额外邻近性调整反映了四月集会和节庆活动的外溢；先前的办公出勤增长不重复计入。
- 成本指数：食材包装 1.02，工资 1.0（environment_model）：由于适度的额外关税压力，食品和包装指数从1.01升至1.02。年度大宗商品涨幅不是月度变化；没有新的工资上调。
- 裁判公告：四月较弱的消费信心和联邦岗位的不确定性，需要全区域需求较三月下降1%，部分由温和干燥的天气和市中心人流所缓冲。Foggy Bottom随着春假结束增长2%，但受4月28日课程结束所抑制；校园竞争持续。Farragut Square因附近额外的活动外溢增长1%。其他社区保留三月的本地需求水平：现有的办公出勤和游客增长不再重复计入。客运量的年度增长不被视为月度增长。不假设任何人口流动。由于新的关税压力，食品和包装成本升至高于起始基准2%；工资保持在基准水平。所有计划均可受理。麦当劳缩减人员，Chipotle、Shake Shack和CAVA降价，Shake Shack将闭店时间延长至02:00，达美乐在23:00闭店。未提议任何可自主支配支出。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 裁减2名全职等效员工（FTE），将员工人数从18人减至16人。保留$11.50的客单价和每日06:00–24:00的营业时段。本月不进行任何可自主支配的支出。 | 价格 11.5，裁员 2，开门 06:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：裁员两人在月度限额之内，剩余16名员工；$11.50是允许的；06:00–24:00是18小时的营业时段，在24小时业态上限之内。无可自主支配支出。 理由：人员缩减满足所有限额，但员工减少会收窄高峰时段的服务产能。 | 执行：价格 11.5，员工 -2 |
| Chipotle 2000 Penn 店 | 测试更低的$16.50客单价，以鼓励学生重复到店并争夺办公室午餐客源。保留全部18名员工、零招聘，每日营业时段维持10:00–24:00。其余维持现状。将售出餐数、营收、经营利润和每小时服务负荷率与三月对比，并考虑四月的需求状况。在更改午夜闭店安排之前，继续监测晚间后段的边际贡献 | 价格 16.5，招人 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$16.50在价格限额之内；保留18名员工无需招聘；10:00–24:00共14小时，在18小时业态上限之内。监测不产生单独的效果。 理由：允许的降价在保留人员配置和现有服务时段的同时测试性价比。 | 执行：价格 16.5 |
| Shake Shack 杜邦环岛店 | 测试$18.00的客单价，并将每日营业时段延长为从10:00营业至次日02:00，使用现有的深夜菜单、自取和外送渠道。保留全部23名员工，招聘0人。本月不进行任何一次性支出。跟踪新增的01:00–02:00时段在扣除工资和水电费后的边际贡献，同时关注高峰时段流失顾客数和总经营利润。 | 价格 18，招人 0，开门 10:00，关门 02:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$18在价格限额之内；10:00至次日02:00共16小时，在20小时业态上限之内。现有菜单服务夜间生意；人员配置和服务渠道保持不变。 理由：更低的客单价和一小时的跨夜延长符合现有业态，无需新的支出或招聘。 | 执行：价格 18，时间 +1 小时，营业窗口 10:00-02:00 |
| CAVA 康涅狄格大道店 | 四月在现有菜单上测试$15.25的客单价。保留18名员工，招聘0人，每日营业时段维持10:00–24:00，继续现有的柜台、自取和外送服务。 | 价格 15.25，招人 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$15.25在价格限额之内；保留18名员工是允许的；10:00–24:00共14小时，在16小时业态上限之内。现有菜单和服务渠道保持不变。 理由：仅调整价格的性价比测试可受理；未提议促销、投入或服务业态变动。 | 执行：价格 15.25 |
| 达美乐 K 街店 | 客单价维持在$25.50，保留10名FTE，招聘0人。测试每日10:00至23:00营业，比午夜提前一小时闭店。在该时段内继续现有的外送和外带服务，保留22:00–23:00的生意。 | 价格 25.5，招人 0，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$25.50在价格限额之内；保留10名员工是允许的；10:00–23:00共13小时，在18小时业态上限之内。现有的外送和外带保持不变。 理由：提前一小时闭店是允许的；人员配置和定价保持不变，财务结果没有保证。 | 执行：价格 25.5，时间 -1 小时，营业窗口 10:00-23:00 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 25,799 | 296,686 | 83,572 | 33,050 | 7,425 | 06:00-00:00 | 208.9 | 131,171 | 0 | 0 | +41,468 | 624,151 | 11.5 | 16 | 18 | 1.02 | 1.000 | - |
| Chipotle 2000 Penn 店 | 17,828（拒 69） | 294,157 | 72,348 | 13,388 | 7,812 | 10:00-00:00 | 180.8 | 122,946 | 0 | 0 | +77,663 | 646,687 | 16.5 | 18 | 14 | 1.11 | 1.000 | 雾谷（GWU） 0.98→0.97 |
| Shake Shack 杜邦环岛店 | 19,758（拒 306） | 355,653 | 95,193 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 146,045 | 0 | 0 | +79,648 | 748,051 | 18 | 23 | 16 | 1.27 | 1.000 | 杜邦环岛 0.96→0.95 |
| CAVA 康涅狄格大道店 | 17,709 | 270,068 | 72,348 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 107,719 | 0 | 0 | +64,969 | 553,524 | 15.25 | 18 | 14 | 1.21 | 1.000 | 金三角 0.92→0.91 |
| 达美乐 K 街店 | 4,636 | 118,208 | 39,296 | 6,881 | 2,129 | 10:00-23:00 | 98.2 | 56,314 | 0 | 0 | +13,587 | 210,824 | 25.5 | 10 | 13 | 0.96 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 29，07时 76，08时 84，09时 46，10时 25，11时 50，12时 89，13时 72，14时 31，15时 22，16时 25，17时 45，18时 84，19时 78，20时 47，21时 28，22时 17，23时 12
- Chipotle 2000 Penn 店：10时 24，11时 48，12时 83(2)，13时 69，14时 29，15时 21，16时 24，17时 43，18时 80，19时 75，20时 45，21时 27，22时 16，23时 11
- Shake Shack 杜邦环岛店：00时 12，01时 8，10时 26，11时 52，12时 85(8)，13时 75，14时 32，15时 23，16时 26，17时 46，18时 85(2)，19时 81，20时 49，21时 29，22时 17，23时 12
- CAVA 康涅狄格大道店：10时 24，11时 47，12时 84，13时 68，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 16，23时 11
- 达美乐 K 街店：10时 6，11时 13，12时 22，13时 18，14时 8，15时 6，16时 6，17时 11，18时 21，19时 20，20时 12，21时 7，22时 4

全镇本月：五店客流合计 85,730 份，收入合计 1,334,771，净利合计 +277,335；居民预算 3,936,570，花在别处 2,601,799。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：员工由 18 人减至 16 人；维持 $11.50 和 06:00–24:00，无可自由支配支出。与 M03 相比，餐数下降 1.2% 至 25,799 份，销售额 $300,210→$296,686。成本由约 $266,304 降至 $255,218，其中工资约 $94,019→$83,572；营业/净利润由 $33,906 升至 $41,468。声誉保持 1.0；负荷率由 79.5% 升至 88.4%，无拒客。暂定保留 16 名员工：观察到的需求以更低成本得到了满足。公开报告的需求疲软和竞争对手降价混淆了销售归因。
  台账 D01-2：need_more_data（M01 的 $20,000 投资将品质从 1.0 提升至 1.0243，并维持到 M04；声誉保持 1.0。M04 销售额从约 $300,210 降至 $296,686，而营业利润从约 $33,906 升至 $41,468，裁员后工资从约 $94,019 降至 $83,572。这些结果无法分……）
  改写栏目 market_and_rivals：M04 公开报告/简报：5 家全部营业。Chipotle $17→$16.50，18 名员工，10:00–24:00（拒客约 69 份餐）；Shake Shack $18.50→$18，23 名员工，10:00–02:00（原为 01:00；拒客约 306 份）；CAVA $15.75→$15.25，18 名员工，10:00–24:00；达美乐 $25.50，10 名员工，10:00–23:00（原为 24:00）。我们仍是最便宜的，也是唯一在 10:00 前开门的店；竞争对手的深夜营业时段并不能证明我们存在夜间需求。促销支出未披露（M04 简报）。M04 公开报告：经济指数 0.9884→0.9785；人口/顾客等效数不变；食材/包装为起始水平的 102%，工资为 100%。需求疲软、投入品涨价和竞争对手降价混淆了销售归因。
  改写栏目 tested_facts：M04 账簿/经验：员工 18→16；维持 $11.50、06:00–24:00，无可自由支配支出。M03→M04：餐数 26,105→25,799（-1.2%）；销售额 $300,210→$296,686；成本约 $266,304→$255,218，工资约 $94,019→$83,572；营业/净利润 $33,906→$41,468。负荷率 79.5%→88.4%，零拒客；声誉 1.0。较低的人员配置以更低成本满足了观察到的需求。M03 账簿/经验：$11→$11.50 与餐数 -5.2% 及利润 $36,430→$33,906 同时发生；没有可分离的价格效应。M03 账簿：早餐/22:00–24:00 租金前边际贡献 $22,490/$610；属历史数据，而非 M04 证据。M01 账簿/M04 台账：$20,000 翻新将品质从 1 提升至 1.0243，并维持到 M04；增量收益/回本未经证实。
  改写栏目 standing_decisions_and_open_questions：M05 仅为意向——需通过月度计划执行：暂定保留 16 名员工、$11.50、06:00–24:00，不新增可自由支配支出。M04 账簿/经验：88.4% 的负荷率和零拒客支持维持而非扩张；若需求反弹则关注产能。跟踪餐数、利润、拒客数和各时段边际贡献；在调整营业时长之前重新核查深夜时段利润。观察期间维持价格；之后任何价格或本地广告测试都应一次只改一个杠杆（M04 经验）。待解问题：翻新回本（M04 台账）、16 人配置在更高需求下的表现，以及 00:00–06:00 是否存在可盈利需求（闭店期间无法观察，M04 账簿）。M05 期初官方状态：营业中，现金 $624,151.42，品质 1.0243，声誉 1.0。仅有现金并不构成投资理由。
- **Chipotle 2000 Penn 店** 教训：客单价由 $17 降至 $16.50；维持 18 名员工和 10–24 的营业时段，无新增支出。餐数 17,828 份（+5.7%）；销售额 $294,157（+2.6%）；营业/净利润 $77,663（+4.6%）。食材/其他 $122,946（+3.3%）；工资 $72,348、水电 $7,812 和租金 $13,388 不变。品质 1.1116/声誉 1.0 保持不变。负荷率 89.58%；拒客 69 份餐。暂定保留该价格；在招聘之前先监测高峰瓶颈。22–24 边际贡献 $2,645 支持营业至午夜，但不能说明 23–24 的单独回报。报告中的需求变化和竞争对手降价混淆了价格归因。
  台账 D01-2：need_more_data（M1 的 $30,000 培训将品质从 1.08 提升至 1.1116，在没有进一步投资的情况下维持到 M4；声誉保持 1.0。M4 营业/净利润达 $77,662.89，而 M3 为 $74,215.93，但客单价同时也从 $17 降至 $16.50。持续的品质改善已得到证实；培训的增量……）
  台账 D01-3：need_more_data（M1 的 $8,000 Foggy Bottom 广告活动之后，在没有进一步投放广告的情况下，知名度从 .9824 依次降至 .9787、.9761 和 .9743。尽管如此，本地销售额从 $118,719.57 依次升至 $121,171.22、$124,246.90 和 $128,439.35。M4 更低的客单价进一步混淆了比较：这些账簿既不能证明增量……）
  改写栏目 market_and_rivals：M4 公开报告/M5 简报：五家全部营业。麦当劳（Golden Triangle）$11.50，06–00，员工 18→16。Shake Shack（Dupont）$18.50→$18，10–01→10–02，23 名员工；拒客约 306 份餐，品质 1.27。CAVA（Dupont）$15.75→$15.25，10–00，18 名员工，品质 1.21。达美乐（West End）$25.50，10–00→10–23，10 名员工。M5 简报未报告新促销。CAVA 定价低于我们的 $16.50，且同样营业至午夜；Shake Shack 更长的夜间营业不足以成为我们跟进的理由。M4 报告：经济指数 .9884→.9785；人口/顾客等效数不变；食材/包装为初始水平的 102%，工资为 100%。竞争对手降价、营业时长和需求变化混淆了我们的价格测试；不自动跟进。
  改写栏目 tested_facts：M4 账簿：客单价由 $17 降至 $16.50；维持 18 名员工、10–00，无新增支出。餐数 17,828 份（+5.7%）；销售额 $294,157（+2.6%）；营业/净利润 $77,662.89（+4.6%）。食材/其他 $122,946（+3.3%）；工资 $72,348、水电 $7,812、租金 $13,388 不变。M3→M4 账簿/报告：负荷率 84.43%→89.58%，拒客 0→约 69 份餐。M4 账簿：22–24 边际贡献 $2,645，对比 M3 的 $2,336，支持营业至午夜，但不能说明 23–24 的单独回报。M1/M2/M3 台账：上午后段边际贡献 $7,200/$7,624/$8,270 支持 10:00 开门，但不能说明其单独回报。M5 官方简报：$16.50/18 名员工/10–00，现金 $646,686.66，品质 1.1116，声誉 1.0。
  改写栏目 standing_decisions_and_open_questions：基于 M4 账簿/报告的 M5 意向：暂定保留 $16.50、18 名员工和 10–00；无新增支出。在 89.58% 负荷率/约 69 份流失餐数的情况下，招聘前先检查高峰瓶颈；单独衡量 23–24 的边际贡献。M4 台账：M1 的 $30k 培训将品质从 1.08 提升至 1.1116 并维持到 M4；增量利润回报未解决。M4 台账：M1 的 $8k Foggy Bottom 广告之后，M1→M4 知名度 .9824→.9743，而本地销售额 $118,720→$128,439；没有可分离的广告收益。两者都不自动重复。产能审查后的下一个候选方案：仅投放有上限的本地广告，保持价格/人员/营业时长/培训不变；跟踪本地销售额、知名度和净利润。价格敏感度及竞争对手/需求效应仍未解决。执行需通过月度计划；卡片本身不改变任何事。
- **Shake Shack 杜邦环岛店** 教训：客单价由 $18.50 降至 $18，营业时段延长至 10:00–02:00；保持 23 名员工，无一次性支出。餐数上升 5.3% 至 19,758 份；销售额 +2.4% 至 $355,653。变动成本 $146,045，工资 $95,193，水电 $9,408，租金 $25,359；营业/净利润 $79,648（+$2,222）。声誉保持 1.0；负荷率 95.55%，拒客 306 份，此前为 110 份。午夜–02:00 的租金前边际贡献为 $2,579，但新增的那一小时未被单独分离。保留午夜–01:00；在进一步打折之前先调查高峰产能。同时进行的价格/营业时长变动以及公开报告的市场变化混淆了归因。
  台账 D01-1：need_more_data（$20,000 的投资将品质从 1.25 提升至 1.2743；M4 品质保持 1.2743，声誉 1.0。营业利润从 M3 的 $77,426.08 增至 $79,647.75，但价格和营业时长也同时发生了变化。品质改善持续存在；其增量收益和投资回本仍未分……）
  台账 D01-2：drop（$5,000 的广告活动最初将 Dupont 的知名度从 0.9500 提升至 0.9642；在没有重复投入的情况下已回落至 0.9548，低于 M3 的 0.9569。Dupont 收入从 $57,081.16 升至 $57,927.17，但价格和营业时长也同时发生了变化。在没有证明增量回本、且已有 305.72 份餐……）
  台账 D02-1：keep（午夜–01:00 在扣除食材/其他成本、工资和水电后的租金前边际贡献，M2 为 $1,401，M3 为 $1,683。M4 合并的午夜–02:00 时段售出 613 份餐，在 $11,033.82 的收入上贡献了 $2,578.79。此前单独小时的结果支持保留午夜–01:00；M4 并未单独……）
  改写栏目 goals_and_constraints：M5 目标：在保护服务/声誉的前提下提升经常性营业利润；保持流动性，并要求可衡量的增量回报。M4 账簿：营业/净利润 $79,647.75（+$2,221.67），声誉 1.0，负荷率 95.55%，拒客 306 份；在进一步打折之前先审查产能。M5 官方状态（简报）：营业中，现金 $748,050.85，客单价 $18，23 名员工，10:00–02:00，品质 1.2743。M4 台账（简报）：M1 的 $20,000 设备带来的品质提升持续存在，但回本仍未分离；放弃将 M1 的 $5,000 广告活动作为常设政策，知名度已回落至 .9548，且没有证明增量回本。没有证据不重复设备/广告支出。只有月度计划才能执行决策。
  改写栏目 market_and_rivals：M4 公开报告/简报：五家全部营业，声誉 1.0。麦当劳 $11.50，16 名员工（原为 18），06:00–24:00；Chipotle $16.50（原为 $17），18 名员工，10:00–24:00，拒客 69 份；CAVA $15.25（原为 $15.75），18 名员工，10:00–24:00；达美乐 $25.50，10 名员工，10:00–23:00（提前一小时闭店）。我们的 $18 高于前三家、低于达美乐；00:00–02:00 在这五家中为我们独有。M4 公开报告：经济指数 .9884→.9785（下降约 1%），人口/顾客等效数不变；食材/包装为起始水平的 102%，工资为 100%。竞争对手降价、人员/营业时长变动和经济走弱混淆了我们的价格/营业时长测试。
  改写栏目 tested_facts：M3 账簿：$18.50，23 名员工，10:00–01:00；18,767 份餐，销售额 $347,188，营业/净利润 $77,426，负荷率 91.04%，拒客 110 份。M4 账簿/经验（简报）：降价至 $18，延长至 02:00，保持 23 名员工，无一次性支出；19,758 份餐（+5.3%），销售额 $355,653（+2.4%）；变动成本 $146,045，工资 $95,193，水电 $9,408，租金 $25,359。营业/净利润 $79,648（+$2,222），声誉 1.0，负荷率 95.55%，拒客 306 份。M4 台账（简报）：午夜–02:00 售出 613 份餐，销售额 $11,033.82，租金前边际贡献 $2,578.79；新增的 01:00–02:00 未被单独分离。M2/M3 账簿：午夜–01:00 租金前边际贡献 $1,401/$1,683。
  改写栏目 standing_decisions_and_open_questions：M5 意向：暂定维持 $18 和 23 名员工；在审查高峰产能之前不再进一步打折（M4 账簿：负荷率 95.55%，拒客 306 份）。基于 M2/M3 账簿的正边际贡献保留午夜–01:00；当前 02:00 闭店尚未得到单独验证（M4 台账，简报）。下一步：识别形成约束的时段/任务，并将有针对性的排班/人员成本与可挽回的边际贡献进行比较，同时跟踪流失餐数和服务/声誉。一次只改一个杠杆。待解问题：01:00–02:00 是增加利润还是只是转移了生意，以及哪种产能调整划得来？M4 经验/公开报告：自身价格/营业时长的同步变动和市场变化使得无法进行因果归因。任何价格、人员或营业时长的变更只能通过月度计划执行。
- **CAVA 康涅狄格大道店** 教训：客单价 $15.75->$15.25；维持 18 名员工和 10-24，无新增支出。餐数上升 6.1% 至 17,709 份；销售额上升 2.7% 至 $270,068。成本上升 1.8% 至 $205,098；工资保持 $72,348。营业/净利润上升 5.7% 至 $64,969；现金达到 $553,524。声誉保持 1.0；负荷率 77.77%->82.51%，无拒客。暂定保留较低价格，不扩大产能。公开报告中的需求和竞争对手变化使得我们的利润增长无法仅归因于价格。
  台账 D01-2：need_more_data（在 18 名员工和营业时长不变的情况下，M04 工资保持 $72,348.03，而餐数从 16,692.87 份增至 17,709.36 份。负荷率从 77.77% 升至 82.51%；产能为 21,463.63 份餐，零拒客。人员配置容纳了增长，但总体闲置产能不能证明第十八名员工……）
  台账 D01-3：need_more_data（M04 租金前边际贡献：10-12 为 $7,633.48，22-24 为 $2,233.99，而 M03 分别为 $7,221.85 和 $1,966.07。M02 最初的 22-23 这一小时贡献了 $1,100.92。晚间证据依然有利，但当前的两小时时段无法单独分离 10-11，也无法将最初的晚间延长与……）
  台账 D01-4：need_more_data（M01 的 $30,000 投资将品质从 1.18 提升至 1.2116；M04 品质保持 1.2116，声誉 1.0，无新投资。本月营业利润从 $61,438.60 升至 $64,969.46，同时价格发生了变化，餐数增加 6.1%。品质提升持续存在，但账簿仍然无法……）
  改写栏目 market_and_rivals：M04 公开报告/M05 简报：五家全部营业；未报告竞争对手有新促销。麦当劳：06-24，$11.50，员工 18->16；Chipotle：10-24，$17->$16.50，18 人；Shake Shack：10-02（原为 01），$18.50->$18，23 人；达美乐：10-23（原为 24），$25.50，10 人。我们的 $15.25 仍高于麦当劳、低于其他三家。M04 公开报告：Chipotle 拒客约 69 份餐，Shake Shack 约 306 份；这不足以成为我们扩张的理由。人口/顾客等效数不变；经济指数 .9884->.9785；食材/包装成本为起始水平的 102%，工资为 100%。需求状况和竞争对手变化使得我们的利润增长无法仅归因于价格。
  改写栏目 tested_facts：M04 账簿对比 M03：客单价 $15.75->$15.25；维持 18 名员工和 10-24，无新增支出。餐数 16,693->17,709（+6.1%）；销售额 $262,913->$270,068（+2.7%）；成本 $201,474->$205,098（+1.8%）；工资不变，为 $72,348。营业/净利润 $61,439->$64,969（+5.7%）；现金 $553,524。声誉 1.0；负荷率 77.77%->82.51%，产能 21,464 份餐，无拒客。M04 账簿/台账：租金前边际贡献 10-12 $7,222->$7,633；22-24 $1,966->$2,234。这些时段无法单独分离 10-11 或 23-24。M04 台账：M01 的 $30,000 设备投资将品质从 1.18 提升至 1.2116；M04 品质保持，但增量回报仍未识别。
  改写栏目 standing_decisions_and_open_questions：基于 M04 账簿/台账的 M05 意向：暂定保留 $15.25、18 名员工和 10-24；没有边际回报证据则不扩大产能、不新增可自由支配支出。M05 简报：现金 $553,523.90 允许进行测试，而非自动支出。M04 台账：闲置产能不能证明第 18 名员工的边际价值；单独分离 10-11 和 23-24 在扣除食材、人工、水电及被转移销售后的边际贡献。在剔除需求/竞争对手效应后评估降价后的利润（M04 公开报告）；设备回本仍未解决（M04 台账）。M03 台账：M01 的广告不是常设政策；新的广告活动需要可归因的增量贡献。这些仅为工作意向；行动需通过月度计划执行。
- **达美乐 K 街店** 教训：维持 $25.50 和 10 名全职等效员工（FTE）；23:00 闭店，而非午夜。餐数 -3.3% 至 4,635.61 份；销售额 $122,221.19→$118,208.16。变动成本下降 $1,520.71 至 $56,314.36；工资节省 $1,200.19，水电节省 $163.80。营业/净利润下降 $1,128.33 至 $13,587.39；现金 $210,823.69。品质 .9577/声誉 1.0 保持不变；负荷率 86.32%，零拒客。保留下来的 22:00–23:00 边际贡献为 $178.26，而 M3 的两小时时段为 $1.48。继续测试 23:00 闭店：晚间后段边际贡献有所改善，但公开报告的需求/竞争对手变化混淆了总利润的归因。
  台账 D01-2：need_more_data（$5,000 的升级在 M1 将品质从 .95 提升至 .9577；在没有进一步投资的情况下，.9577 一直维持到 M4，声誉保持 1.0。M4 净利润为 $13,587.39，但定价和营业时长也发生了变化。持久性已得到证明；增量收益和这 $5,000 的回收仍未……）
  台账 D02-1：keep（保留最初降至 $27 以下的降价；M3 进一步降至 $25.50 是另一回事。M1→M2，在 $27→$26 且 10 名全职等效员工（FTE）和 14 小时营业不变的情况下，餐数 3,945.73→4,383.02（+11.1%），收入 $106,534.65→$113,958.53，营业利润 $6,792.96→$10,727.62。工资保持 $40,496.20，而 M2 ……）
  改写栏目 goals_and_constraints：M5 目标：在保持服务品质/声誉的前提下提升可持续净利润；可自由支配支出需要可信的增量利润证据。保留正的营运储备；简报中未设定数值下限。M5 官方简报：营业中；现金 $210,823.69；客单价 $25.50；10 名全职等效员工（FTE）；10:00–23:00；品质 .9577；声誉 1.0。M4 账簿：86.32% 的负荷率和零拒客不能证明减员是安全的。卡片条目不实施变更；请使用 M5 月度计划。
  改写栏目 market_and_rivals：M4 公开报告/M5 竞争对手简报：五家全部营业。麦当劳 $11.50，06:00–24:00，16 名员工（-2），品质 1.02；Chipotle $16.50（-$.50），10:00–24:00，18 名员工，品质 1.11，拒客约 69 份餐；Shake Shack $18（-$.50），10:00–02:00（+1小时），23 名员工，品质 1.27，拒客约 306 份；CAVA $15.25（-$.50），10:00–24:00，18 名员工，品质 1.21。我们的 $25.50 客单价最高，.9577 的品质最低（M5 简报）。M4 公开报告：经济指数 .9884→.9785；人口/顾客等效数不变；食材/包装为起始成本的 102%，工资为 100%。经济状况走弱以及竞争对手的价格/营业时长/人员变化混淆了我们的闭店时间测试。
  改写栏目 tested_facts：M3→M4 账簿：维持 $25.50 和 10 名全职等效员工（FTE）；营业时段 10:00–24:00→10:00–23:00。餐数 4,792.99→4,635.61（-3.3%）；销售额 $122,221.19→$118,208.16；变动成本 $57,835.07→$56,314.36（-$1,520.71）。工资节省 $1,200.19，水电节省 $163.80；营业/净利润 $14,715.72→$13,587.39（-$1,128.33）。负荷率 86.63%→86.32%；拒客 1.50→0。M4 经验/账簿：保留下来的 22:00–23:00 边际贡献 $178.26，而 M3 的 22:00–24:00 为 $1.48；两者时段不同，并非提前闭店效应的因果估计。品质 .9577/声誉 1.0 保持不变（M4 经验/M5 简报）。
  改写栏目 standing_decisions_and_open_questions：M5 意向：维持 $25.50、10 名全职等效员工（FTE）和 10:00–23:00；在再次调价之前继续测试 23:00 闭店。跟踪损失的销售、可避免的工资/水电、利润和服务；M4 的利润下降无法分离营业时长效应（M4 账簿/公开报告）。M4 台账支持保留最初降至 $27 以下的降价，这与 M3 降至 $25.50 的举措是分开的。M1 的 $5,000 升级将品质提升至 .9577 并持续到 M4；增量收益/回本仍未解决（M4 台账）。M1 的 $2,000 广告没有可分离的回报；M3 的知名度为 .9249（M3 台账/简报）。在增加广告/设备支出之前需要增量利润证据；保持品质。仅通过 M5 计划实施。

### 第 5 月

**环境调控**（裁判依据当月简报设定）

- 简报：May 2025（2025-05）
- 全区景气乘数 0.98（景气指数 0.9785 → 0.9589）：相对四月，暴雨、疲软的消费信心和较弱的就业状况降低了全区域需求；年度公共交通客运量增长不重复计入。
- 杜邦环岛：需求乘数 1.04，人口变化 +0：WorldPride五月开幕增加了本地晚间和游客需求；季节性游客不计为人口迁移。
- 雾谷（GWU）：需求乘数 0.94，人口变化 +0：考试后的离校和规模较小的暑期学期超过了毕业典礼访客的影响；季节性变化通过需求体现，而非额外的人口流动。
- 西端：需求乘数 1.01，人口变化 +0：毕业典礼家庭和WorldPride游客在四月基础上适度支持酒店区域需求；不假设人口迁移。
- 法拉格特广场：需求乘数 0.99，人口变化 +0：大致扭转四月额外1%的活动外溢；已确立的办公出勤状况在其他方面持续。
- 成本指数：食材包装 1.02，工资 1.0（environment_model）：保留四月的水平：年度大宗商品通胀不构成进一步的月度投入成本上涨，关税缓和，且没有记录在案的新工资上调。
- 裁判公告：由于暴雨、疲软的消费信心和较弱的就业状况，五月全区域需求设定为较四月低2%。WorldPride开幕为Dupont Circle周边带来4%的本地增长，而毕业典礼和节庆游客支持West End增长1%。随着考试结束、校园人口转为规模较小的暑期人群，Foggy Bottom的本地需求下降6%，部分由毕业典礼访客抵消。Golden Triangle不变；Farragut Square因四月额外的活动外溢结束而下降1%。现有的办公出勤增长不再重复计入，年度地铁客运量增长也不被视为月度增长。季节性的出勤变化通过需求反映，不假设额外的人口流动。食品和包装成本保持高于起始基准2%：仅凭年度大宗商品涨幅不足以构成又一次月度上涨，尤其是在关税缓和的情况下。工资保持在基准水平。所有计划均可受理：三家餐厅降价，Shake Shack将闭店时间延长至03:00，达美乐维持其设置。没有餐厅改变人员配置或进行可自主支配支出。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 五月测试将客单价从$11.50降至$11.00。保留全部16名员工，不招聘也不裁员，继续每日06:00至24:00营业。本月不进行任何可自主支配的支出。 | 价格 11，招人 0，开门 06:00，关门 24:00 | - | 通过 | 审核：可受理：$11客单价在$5–$60范围内；16名员工不变在限额之内；06:00–24:00共18小时，在24小时业态上限和受支持的时段之内。无可自主支配支出。 理由：更低的客单价以及保留的人员配置和营业时长满足所有适用限额。 | 执行：价格 11 |
| Chipotle 2000 Penn 店 | 五月测试更低的$16.00客单价，以在校园进入暑期之际鼓励重复到店。保留全部18名员工，不招聘也不裁员，每日营业时段维持10:00至24:00。不进行新的可自主支配支出。将利润、售出餐数和高峰时段流失顾客数与四月对比，并考虑校园人员离校、天气和游客需求。 | 价格 16，招人 0，开门 10:00，关门 24:00 | - | 通过 | 审核：可受理：$16客单价在$5–$60范围内；18名员工不变在限额之内；10:00–24:00共14小时，在18小时业态上限和受支持的时段之内。无可自主支配支出；监测没有建模效果。 理由：降价和不变的经营可受理；绩效监测不增加单独的建模效果。 | 执行：价格 16 |
| Shake Shack 杜邦环岛店 | 测试增加一个深夜营业小时：每日10:00营业至次日03:00，使用现有菜单、自取和外送渠道。客单价维持在$18.00，保留全部23名员工，招聘0人。不进行任何一次性支出。单独记录02:00–03:00的销售额、排班工资和水电费，同时监测午餐和晚餐的流失顾客数。 | 价格 18，招人 0，开门 10:00，关门 03:00 | - | 通过 | 审核：可受理：不变的$18客单价和23名员工在限额之内；10:00–03:00跨越午夜，共17小时，在20小时业态上限之内。菜单可服务新增的夜间小时。现有的自取和外送保持不变。无可自主支配支出；监测没有建模效果。 理由：新增的夜间小时符合业态和菜单；人员配置、价格和现有服务渠道保持不变。 | 执行：价格 18，时间 +1 小时，营业窗口 10:00-03:00 |
| CAVA 康涅狄格大道店 | 在现有菜单上测试$14.75的客单价。保留18名员工，招聘0人，每日营业时段维持10:00–24:00。继续现有的柜台、自取和外送服务。本月不进行新的可自主支配支出。 | 价格 14.75，招人 0，开门 10:00，关门 24:00 | - | 通过 | 审核：可受理：$14.75客单价在$5–$60范围内；18名员工不变在限额之内；10:00–24:00共14小时，在16小时业态上限和受支持的时段之内。现有菜单、柜台、自取和外送保持不变。无可自主支配支出。 理由：更低的客单价是允许的，人员配置、营业时长或业态均无变化。 | 执行：价格 14.75 |
| 达美乐 K 街店 | 客单价维持在$25.50，保留10名FTE，招聘0人。继续每日10:00至23:00提供外送和外带服务。本月不进行新的可自主支配支出。 | 价格 25.5，招人 0，开门 10:00，关门 23:00 | - | 通过 | 审核：可受理：不变的$25.50客单价和10名员工在限额之内；10:00–23:00共13小时，在18小时业态上限和受支持的时段之内。现有的外送和外带保持不变。无可自主支配支出。 理由：保留当前的定价、人员配置、营业时长和服务渠道满足所有适用限额。 | 执行：价格 25.5 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 27,467（拒 53） | 302,142 | 83,572 | 33,050 | 7,425 | 06:00-00:00 | 208.9 | 133,583 | 0 | 0 | +44,512 | 668,663 | 11 | 16 | 18 | 1.02 | 1.000 | - |
| Chipotle 2000 Penn 店 | 18,036（拒 104） | 288,582 | 72,348 | 13,388 | 7,812 | 10:00-00:00 | 180.8 | 120,616 | 0 | 0 | +74,418 | 721,105 | 16 | 18 | 14 | 1.11 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 19,404（拒 140） | 349,275 | 96,393 | 25,359 | 9,996 | 10:00-03:00 | 240.9 | 143,426 | 0 | 0 | +74,101 | 822,151 | 18 | 23 | 17 | 1.27 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 18,455 | 272,208 | 72,348 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 108,573 | 0 | 0 | +66,256 | 619,780 | 14.75 | 18 | 14 | 1.21 | 1.000 | 金三角 0.91→0.91 |
| 达美乐 K 街店 | 4,444 | 113,323 | 39,296 | 6,881 | 2,129 | 10:00-23:00 | 98.2 | 53,987 | 0 | 0 | +11,030 | 221,853 | 25.5 | 10 | 13 | 0.96 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 32，07时 81，08时 90，09时 50，10时 27，11时 53，12时 93(2)，13时 77，14时 33，15时 24，16时 27，17时 47，18时 89，19时 83，20时 50，21时 30，22时 18，23时 12
- Chipotle 2000 Penn 店：10时 24，11时 49，12时 83(3)，13时 70，14时 30，15时 22，16时 24，17时 43，18时 81，19时 76，20时 46，21时 27，22时 16，23时 11
- Shake Shack 杜邦环岛店：00时 12，01时 8，02时 6，10时 25，11时 50，12时 85(5)，13时 73，14时 31，15时 22，16时 25，17时 45，18时 84，19时 78，20时 47，21时 28，22时 17，23时 12
- CAVA 康涅狄格大道店：10时 25，11时 49，12时 88，13时 71，14时 30，15时 22，16时 25，17时 44，18时 82，19时 77，20时 47，21时 27，22时 16，23时 11
- 达美乐 K 街店：10时 6，11时 12，12时 22，13时 18，14时 7，15时 5，16时 6，17时 11，18时 20，19时 19，20时 11，21时 7，22时 4

全镇本月：五店客流合计 87,807 份，收入合计 1,325,529，净利合计 +270,316；居民预算 3,818,416，花在别处 2,492,887。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：客单价由 $11.50 降至 $11；保持 16 名员工、06:00–24:00，无可自由支配支出。与 M04 相比，餐数 25,799→27,467（+6.5%）；销售额 $296,686→$302,142；成本约 $255,218→$257,630（工资 $83,572 不变）；营业/净利润 $41,468→$44,512。声誉保持 1.0；负荷率由 88.4% 升至 94.3%，拒客 53 份餐。暂定倾向于 $11 并监测产能；公开报告的需求变化和竞争对手降价混淆了价格归因。早餐/22:00–24:00 的租金前边际贡献为 $25,579/$1,134。
  台账 D01-2：need_more_data（M01 的 $20,000 翻新将品质从 1.0 提升至 1.0243，M05 仍然维持；声誉保持 1.0。M05 营业/净利润为 $44,511.53，但价格发生了变化，餐数增至 27,467.42 份。这些账簿无法分离翻新的增量收益，也不能证明其回本。）
  台账 D03-1：drop（最初的 $11→$11.50 测试与 M02→M03 利润由 $36,430 降至 $33,906 同时发生。M05 回调至 $11，人员和营业时长与 M04 保持一致，同时餐数由 25,799 升至 27,467，收入 $296,686→$302,142，利润 $41,468→$44,512。公开报告的市场和竞争对手变化限制了……）
  改写栏目 market_and_rivals：M05 公开报告/简报：5 家全部营业。Chipotle $16.50→$16，18 名员工，10:00–24:00（拒客约 104 份餐）；Shake Shack $18，23 名员工，10:00–03:00（原为 02:00；拒客约 140 份）；CAVA $15.25→$14.75，18 名员工，10:00–24:00；达美乐 $25.50，10 名员工，10:00–23:00，不变。我们仍是最便宜的，也是唯一在 10:00 前开门的店；Shake Shack 更晚的闭店时间不能证明我们存在夜间需求。M05 简报未报告促销。M05 公开报告：经济指数 0.9785→0.9589；人口/顾客等效数不变；食材/包装为起始水平的 102%，工资为 100%。需求变化和竞争对手降价混淆了我们的价格归因。
  改写栏目 tested_facts：M05 账簿/经验：降价 $11.50→$11；维持 16 名员工、06:00–24:00，无可自由支配支出。M04→M05 餐数 25,799→27,467（+6.5%）；销售额 $296,686→$302,142；成本约 $255,218→$257,630；工资 $83,572 不变；营业/净利润 $41,468→$44,512。负荷率 88.4%→94.3%，拒客 0→约 53 份，声誉 1.0。M05 早餐/22:00–24:00 租金前边际贡献 $25,579/$1,134。M04 账簿：员工 18→16 与利润 $33,906→$41,468 及无拒客同时发生。M03 账簿/M05 台账：提价 $11→$11.50 与利润 $36,430→$33,906 同时发生；更高价格的理由缺乏支持。两次价格事件都无法分离因果关系（M05 公开报告/经验）。
  改写栏目 standing_decisions_and_open_questions：M06 仅为意向——需通过月度计划执行：暂定保留 $11、16 名员工、06:00–24:00，无可自由支配支出。M05 账簿/经验：94.3% 的负荷率和约 53 份拒客需要监测产能，而非自动扩张；跟踪利润、拒客数和各时段利润。若约束持续存在，则评估单杠杆人员测试与新增工资成本的权衡；夜间需求在闭店期间仍无法观察。M05 台账：M01 的 $20,000 翻新将品质从 1 提升至 1.0243，并维持到 M05；增量收益/回本未经证实。M06 期初官方状态：营业中，现金 $668,662.95，品质 1.0243，声誉 1.0。仅有现金不足以成为投资理由。
- **Chipotle 2000 Penn 店** 教训：客单价由 $16.50 降至 $16；维持 18 名员工/10–24，无新增支出。餐数 18,036 份（+1.2%），销售额 $288,582（-1.9%）；食材/其他 $120,616，此前为 $122,946，工资 $72,348、水电 $7,812 和租金 $13,388 不变。营业/净利润 $74,418（-4.2%）；声誉 1.0 和品质 1.1116 不变。负荷率 90.8%；总拒客 104 份，此前为 69 份。额外的销量未能保住利润；报告中的需求和竞争对手变化混淆了价格归因。基于 22–24 合并 $2,510 的边际贡献保留营业至午夜，但这并不能证明新增那一小时的回报。
  台账 D01-2：need_more_data（M1 的 $30,000 培训将品质从 1.08 提升至 1.1116，在没有进一步投资的情况下维持到 M5；声誉保持 1.0。M5 营业/净利润为 $74,418.34，而 M4 为 $77,662.89，期间又有一次降价。持久的品质改善已得到证实，但培训的增量利润和回本仍……）
  台账 D01-3：need_more_data（M1 的 $8,000 广告活动之后，Foggy Bottom 的知名度从 .9824 回落至 .9730；本月在没有新广告的情况下从 .9743 下降。本地销售额由 $128,439.35 降至 $121,321.50，同时我们的客单价由 $16.50 降至 $16。这些观察无法分离广告的增量销售或利润；不自动……）
  台账 D03-1：keep（M5 合并的 22–24 时段售出 823 份餐：$13,168 收入减去 $5,503.70 食材/其他、$4,038.03 工资和 $1,116 水电后，剩余边际贡献 $2,510.27，而 M4 约为 $2,645，M3 为 $2,336。这支持保留营业至午夜，尽管账簿仍无法分离 23–24 的盈利能力或被转移……）
  改写栏目 market_and_rivals：M5 公开报告/M6 简报：5 家全部营业。Golden Triangle 的麦当劳 $11.50→$11，06–00，16 名员工；拒客约 53 份。Dupont 的 Shake Shack $18，10–02→10–03，23 名员工；拒客约 140 份，品质 1.27。Dupont 的 CAVA $15.25→$14.75，10–00，18 名员工，品质 1.21。West End 的达美乐 $25.50，10–23，10 名员工，不变。M6 简报未列出新促销。CAVA 定价低于我们的 $16，且同样营业至午夜；Shake Shack 更晚的闭店时间不足以成为我们跟进的理由。M5 报告：经济指数 .9785→.9589；人口/顾客等效数不变；食材/包装为起始水平的 102%，工资为 100%。竞争对手降价、营业时长和需求变化混淆了我们的价格测试；不自动跟进。
  改写栏目 tested_facts：M5 账簿对比 M4：客单价 $16.50→$16；维持 18 名员工、10–00，无新增支出。餐数 17,828→18,036（+1.2%）；销售额 $294,157→$288,582（-1.9%）；食材/其他 $122,946→$120,616；工资 $72,348、水电 $7,812、租金 $13,388 不变。营业/净利润 $77,662.89→$74,418.34（-4.2%）。M5 经验/报告：负荷率 89.58%→90.8%，拒客 69→104。M5 账簿/M6 简报：品质 1.1116、声誉 1.0 不变。M5 台账：22–24 售出 823 份；边际贡献 $2,510.27，对比 M4 约 $2,645/M3 约 $2,336，支持营业至午夜，但不能说明 23–24 的单独回报。额外的销量未能保住利润；价格因果关系仍未解决。M6 官方简报：$16，18 名员工，10–00，现金 $721,105。
  改写栏目 standing_decisions_and_open_questions：基于 M5 账簿/台账的 M6 意向：暂定保留 $16、18 名员工、10–00；无新增支出，不自动跟进。在 90.8% 负荷率/104 份拒客的情况下（M5 经验/报告），招聘/投放广告前先检查高峰瓶颈；单独分离 23–24 的边际贡献。M5 台账：M1 的 $30k 培训将品质从 1.08 提升至 1.1116 并维持到 M5；增量利润/回本未解决。M1 的 $8k 广告之后，知名度 .9824→.9730；M4→M5 本地销售额 $128,439→$121,322，期间伴随降价。没有可分离的广告收益；两者都不自动重复。产能审查后的下一个候选方案：仅投放有上限的本地广告，保持价格/人员/营业时长/培训不变；跟踪知名度、本地销售额、净利润。价格敏感度及竞争对手/需求效应仍未解决。只有月度计划才能执行；卡片本身不改变任何事。
- **Shake Shack 杜邦环岛店** 教训：将闭店时间延长至03:00，客单价$18，23名员工，无额外支出。餐数下降1.8%至19,404份；销售额减少$6,378至$349,275。食材/其他成本$143,426，工资$96,393（+$1,200），水电$9,996（+$588），租金$25,359。营业/净利润下降$5,547至$74,101。声誉保持1.0；负荷率为91.92%，拒客量140份（上月306份）。午夜至03:00时段扣除租金前的边际贡献为$2,658，但02:00–03:00未被单独分离。新增的一小时仍未得到验证；公开报告中的需求变化与对手调整也干扰了月度对比。
  台账 D01-1：need_more_data（$20,000的投入将品质从1.25提升至1.2743；M5品质保持1.2743，声誉1.0。营业利润M3为$77,426.08，M4为$79,647.75，M5为$74,100.55，这几个月间价格或营业时长均有变动。品质提升得以持续，但账簿仍无法分离出增……）
  台账 D03-1：need_more_data（在员工与营业时长不变的情况下，M2→M3的$19→$18.50试价恰逢餐数从16,912份增至18,767份、销售额从$321,331增至$347,188、营业利润从$63,020增至$77,426。这支持该试价，但无法分离出其价格效应。M4与M5改用$18；M5售出19,404份餐……）
  改写栏目 goals_and_constraints：M6目标：在保护服务/声誉的前提下提升经常性营业利润；保持流动性，并要求可衡量的增量回报。M5账簿：营业/净利润$74,100.55，减少$5,547.20；声誉1.0，负荷率91.92%，拒客量140份。M6官方状态（简报）：营业中，现金$822,151.40，客单价$18，23名员工，10:00–03:00，品质1.2743。M5台账（简报）：M1的$20,000设备投入带来的品质提升得以持续，但增量回收期仍未被分离。M4简报：M1的$5,000广告活动未能证明增量回收；它不是常设政策。无证据不重复设备/广告投入。只有月度计划才能执行决策。
  改写栏目 market_and_rivals：M5公开报告/简报：五家均营业，声誉1.0。麦当劳$11（原$11.50），16名员工，06:00–24:00；Chipotle $16（原$16.50），18名员工，10:00–24:00；CAVA $14.75（原$15.25），18名员工，10:00–24:00；达美乐维持$25.50，10名员工，10:00–23:00。我们的$18高于前三家；我们的00:00–03:00营业时段在五家中独有。M5公开报告：麦当劳/Chipotle分别拒客约53/104份；经济指数.9785→.9589（约下降2%），人口/顾客当量不变；食材/包装为起始水平的102%，工资为100%。对手降价与经济下行干扰了我们的营业时长测试。
  改写栏目 tested_facts：M5账簿/台账（简报）：$18，23名员工，10:00–03:00，无额外支出；餐数19,404份（-1.8%），销售额$349,275（-$6,378），食材/其他$143,426，工资$96,393（+$1,200），水电$9,996（+$588），租金$25,359。营业/净利润$74,100.55（-$5,547.20）；声誉1.0，负荷率91.92%，拒客量140份。M4账簿：02:00闭店，19,758份餐，利润$79,647.75，负荷率95.55%，拒客量306份。M5经验：午夜至03:00扣除租金前的边际贡献为$2,658；02:00–03:00未被单独分离。M4台账（简报）：午夜至02:00扣除租金前的边际贡献为$2,578.79；M2/M3账簿：午夜至01:00分别为$1,401/$1,683。整个时段的边际贡献为正，并不能证明新增小时本身盈利。
  改写栏目 standing_decisions_and_open_questions：M6意向，非执行：暂维持$18/23名员工；不再延长营业时长，也不全面扩充产能。M5账簿显示负荷率由M4的95.55%降至91.92%，拒客量由306份降至140份；扩张前先审视高峰瓶颈。M2/M3账簿支持午夜至01:00时段；M4/M5账簿与经验均未能分离出更晚的任一小时。下一步测试：在固定价格/员工的条件下比较02:00与03:00闭店；跟踪每小时销售额、增量食材/人工/水电、被转移的生意、拒客量与声誉。需考虑对手降价与经济下行（M5公开报告）；不要把月度利润下降仅归因于营业时长。待解问题：每新增一小时能否覆盖其成本，以及哪种高峰产能方案能够回本？只通过月度计划执行变更。
- **CAVA 康涅狄格大道店** 教训：客单价由$15.25下调至$14.75；保持18名员工、10-24营业，无新增可自由支配支出。餐数增长4.2%至18,455份；销售额增长0.8%至$272,208；成本增长0.4%至$205,952；营业/净利润增长2.0%至$66,256。现金达$619,780。声誉保持1.0；负荷率达85.98%，无拒客。暂保留该价格且不扩充产能；公开报告中的需求/对手变化干扰了价格效应。两小时区段仍无法分离出新增小时的回报。
  台账 D01-2：need_more_data（在18名员工与10-24营业时长不变的情况下，餐数从17,709.36份增至18,454.75份，工资保持$72,348.03。负荷率由82.51%升至85.98%，产能为21,463.63份，拒客为零。现有人员配置承接了增长，但这些总量无法分离出第十八名员工的贡……）
  台账 D01-3：need_more_data（M05扣除食材、人工与水电后、扣除租金前的边际贡献：10-12时段为$7,788.66，22-24时段为$2,290.84，高于M04的$7,633.48与$2,233.99。M02最初新增的22-23小时贡献了$1,100.92。晚间证据依然有利，但当前区段无法分离出10-11或最初的晚间……）
  台账 D01-4：need_more_data（M01的$30,000投入将品质从1.18提升至1.2116；M05品质保持1.2116，声誉1.0，无新增投入。营业利润从$64,969.46升至$66,255.79，同时价格下降、餐数增长4.2%。品质改善得以持续，但其增量利润与回收……）
  台账 D03-1：need_more_data（22-24合并时段共售出836.2份餐，扣除租金前边际贡献为$2,290.84，M04为$2,233.99。新增的23-24小时与被转移的销售均未被单独计量，因此无法证实预期的250-350份增量餐数与$400-$1,000的月度边际贡献。）
  改写栏目 market_and_rivals：M05公开报告/M06简报：五家均营业；未报告对手新促销。麦当劳：06-24，$11.50->$11，16名员工；Chipotle：10-24，$16.50->$16，18名；Shack：10-03（原至02），$18，23名；达美乐：10-23，$25.50，10名。我们的$14.75高于麦当劳，低于其他三家。M05公开报告：麦当劳/Chipotle/Shack分别拒客约53/约104/约140份；我们无拒客，因此仅凭对手排队不足以支持扩张。人口/顾客当量不变；经济指数.9785->.9589；食材/包装为起始水平的102%，工资为100%。需求状况与对手变化干扰了我们降价的效应。
  改写栏目 tested_facts：M05账簿对比M04：客单价$15.25->$14.75；保持18名员工、10-24，无新增可自由支配支出。餐数17,709->18,455份（+4.2%）；销售额$270,068->$272,208（+0.8%）；成本$205,098->$205,952（+0.4%）；工资$72,348不变。营业/净利润$64,969->$66,256（+2.0%）；现金$619,779.69。声誉1.0；负荷率82.51%->85.98%，产能21,464份，无拒客。M05台账对比M04：扣除食材/人工/水电后、扣除租金前的边际贡献：10-12 $7,633->$7,789；22-24 $2,234->$2,291（836份）。各区段无法分离出新增小时/转移效应。M05台账：M01的$30,000投入将品质由1.18提升至1.2116；品质得以持续，增量回报/回收期未经证实。
  改写栏目 standing_decisions_and_open_questions：M06意向（M05账簿；M06简报）：暂保留$14.75、18名员工与10-24；在缺乏边际回报证据的情况下不扩充产能、不新增可自由支配支出。M06简报：现金$619,779.69允许开展测试，而非自动支出。M05台账：闲置产能无法说明第18名员工的价值；需分离出10-11与23-24在扣除食材、人工、水电与被转移销售后的边际贡献。M05公开报告：评估低价下的利润时需扣除需求/对手变化的影响。M05台账：设备的增量利润/回收期尚未解决。M03台账：M01的广告不是常设政策；任何新活动都需要可归因的边际贡献。仅为工作意向；行动需通过月度计划。
- **达美乐 K 街店** 教训：维持$25.50、10名全职等效员工（FTE）与10:00–23:00；无新增支出。餐数下降4.1%至4,444.04份；销售额$118,208.16→$113,323.13。变动成本减少$2,327.22至$53,987.14；工资$39,296.01、租金$6,881与水电$2,129.40保持不变。营业/净利润减少$2,557.81至$11,029.58；现金达$221,853.27。品质.9577/声誉1.0保持；负荷率82.75%，拒客为零。保留$25.50作为可行价格，但未证明为最优。公开报告中的需求疲软与对手变化干扰了归因；22:00–23:00仍贡献了$108.43。
  台账 D01-2：need_more_data（$5,000的升级在M1将品质由.95提升至.9577；M5品质在无进一步投入的情况下保持.9577，声誉保持1.0。M5营业/净利润为$11,029.58，负荷率82.75%，拒客为零。持久性已得到证明，但这些账簿无法分离出增量收益，也无法确……）
  台账 D03-1：keep（在员工与营业时长不变的情况下，M2→M3的$26→$25.50降价恰逢餐数4,383.02→4,792.99份、收入$113,958.53→$122,221.19、营业/净利润$10,727.62→$14,715.72。M5保留$25.50并取得$11,029.58利润，在82.75%负荷率下满足了全部4,444.04份需求。保留这一可行的价……）
  改写栏目 goals_and_constraints：M6目标：在保持品质/声誉的前提下提升可持续净利润；可自由支配支出需有可信的增量利润证据。保持正的运营储备；简报中未设定数值下限。M6官方简报：营业中；现金$221,853.27；客单价$25.50；10名全职等效员工（FTE）；10:00–23:00；品质.9577；声誉1.0。M5账簿：82.75%的负荷率与零拒客并不能证明裁员是安全的。卡片条目本身不执行任何事项；变更需通过M6月度计划。
  改写栏目 market_and_rivals：M5公开报告/M6对手简报：五家均营业。麦当劳$11（-$.50），06:00–24:00，16名员工，品质1.02，拒客约53份；Chipotle $16（-$.50），10:00–24:00，18名员工，品质1.11，拒客约104份；Shake Shack $18，10:00–03:00（+1小时），23名员工，品质1.27，拒客约140份；CAVA $14.75（-$.50），10:00–24:00，18名员工，品质1.21。我们的$25.50最高，.9577的品质最低（M6简报）。M5公开报告：经济指数.9785→.9589；人口/顾客当量不变；食材/包装为起始成本的102%，工资为100%。需求疲软与对手变化干扰了我们的结果；对手的拒客并不能证明我们能承接那部分需求。
  改写栏目 tested_facts：M4→M5账簿：维持$25.50、10名全职等效员工（FTE）与10:00–23:00；无新增支出。餐数4,635.61→4,444.04份（-4.1%）；销售额$118,208.16→$113,323.13；变动成本$56,314.36→$53,987.14（-$2,327.22）。工资$39,296.01、租金$6,881与水电$2,129.40保持不变。营业/净利润$13,587.39→$11,029.58（-$2,557.81）；现金$221,853.27。负荷率86.32%→82.75%，拒客为零；品质.9577/声誉1.0保持。M5经验/账簿：22:00–23:00的边际贡献保持为正，为$108.43，M4为$178.26。M3→M4账簿：闭店时间24:00→23:00恰逢利润$14,715.72→$13,587.39；两项对比均无法分离出营业时长的效应。
  改写栏目 standing_decisions_and_open_questions：M6意向：保留$25.50、10名全职等效员工（FTE）与10:00–23:00；无增量利润证据不新增可自由支配支出。价格可行，但未证明为最优（M5经验/台账）。M2→M3账簿/M5台账：在固定营业时长/员工下$26→$25.50恰逢餐数4,383.02→4,792.99份、利润$10,727.62→$14,715.72；不构成因果证明。下一步，在每次只测试一项变更之前，先监测需求、边际贡献与服务；M5末段小时的正边际贡献不支持未经测试的进一步缩减。M5台账：M1的$5,000升级使.9577的品质持续至M5；增量收益/回收期尚未解决。M3台账：M1的$2,000广告没有可分离的回报。只通过M6计划实施。

### 第 6 月

**环境调控**（裁判依据当月简报设定）

- 简报：June 2025（2025-06）
- 全区景气乘数 1.01（景气指数 0.9589 → 0.9685）：相对五月的适度恢复反映了消费信心改善和全国餐饮支出回升，但被就业不确定性、潮湿天气和六月下旬的热浪所抵消。
- 杜邦环岛：需求乘数 1.02，人口变化 +0：在五月WorldPride开幕基础上的增量提升反映了六月的高峰活动，但受低于预测的到场人数、短暂的安全干扰和月末施工动员所缓和。
- 雾谷（GWU）：需求乘数 0.99，人口变化 +0：毕业典礼访客离开，带来小幅进一步下降。五月的暑期校园减量不重复计入；已宣布的夏末餐厅重开对六月没有影响。
- 法拉格特广场：需求乘数 1.01，人口变化 +0：适度的临时增长反映了附近WorldPride和6月14日示威活动的外溢，不假设大规模的陆军阅兵人流或办公出勤的再次增长。
- 成本指数：食材包装 1.03，工资 1.0（environment_model）：由于金属关税导致的包装压力再起，食品和包装成本指数从1.02升至1.03；年度大宗商品涨幅不重复计入。未确认新的工资上调，且小费工资上调的暂停不是减薪。
- 裁判公告：随着消费信心恢复，六月全区域需求较五月上升1%，但受潮湿天气、极端高温和就业不确定性所抑制。Dupont在五月节庆开幕的基础上再增长2%：WorldPride高峰人流超过了月末有限的施工干扰，但到场人数低于预期。Farragut因市中心活动增长1%；Golden Triangle不变。Foggy Bottom因毕业典礼结束下降1%，不重复五月的暑期校园减量。West End的节庆游客抵消了离开的毕业典礼宾客。不假设任何人口流动。年度地铁客运量增长不是月度增长。由于关税压力再起，食品和包装成本达到高于基准3%；工资保持不变。所有计划均可受理：麦当劳提前开门，Shake Shack和达美乐降低常规客单价，人员配置和可自主支配支出保持不变。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 测试提前一小时开门：每日05:00至24:00营业，仅增加05:00–06:00这一小时。保留$11的客单价和全部16名员工，不招聘也不裁员。本月不进行任何可自主支配的支出。 | 价格 11，招人 0，开门 05:00，关门 24:00 | -；读取记录 books/M00 | 通过 | 审核：所有措施均可受理。$11客单价在范围之内；05:00–24:00共19小时，在24小时业态限制之内。新增小时供应其夜间菜单。保留16名员工和零可自主支配支出可受理。 理由：提前开门符合业态，并服务一个现有的深夜时段；人员配置和可自主支配支出保持不变。 | 执行：价格 11，时间 +1 小时，营业窗口 05:00-00:00 |
| Chipotle 2000 Penn 店 | 维持现状：保留$16的客单价、全部18名员工（不招聘也不裁员）以及每日10:00–24:00的营业时段。本月不进行任何可自主支配的支出。继续当前的价格试验，在进一步变动前监测经营利润、每小时流失顾客数和晚间后段的边际贡献。 | 价格 16，招人 0，开门 10:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理。$16客单价在范围之内；10:00–24:00共14小时，在18小时业态限制和所服务的时段之内。保留18名员工和零可自主支配支出可受理。监测没有单独的建模效果。 理由：维持当前价格、人员配置和14小时排班是可受理的；未申请新的支出或不受支持的措施。 | 执行：价格 16 |
| Shake Shack 杜邦环岛店 | 将常规客单价设为每位顾客$17.50。保留全部23名员工，招聘0人。继续每日10:00营业至次日03:00。不进行任何一次性支出。监测供餐数量、高峰时段流失顾客数、口碑和经营利润。 | 价格 17.5，招人 0，开门 10:00，关门 03:00 | 退回 2 次（促销有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理。$17.50的常规客单价在范围之内；10:00–03:00共17小时，在20小时业态限制之内，并包含受支持的夜间服务。保留23名员工和零支出可受理。监测没有单独的建模效果。 理由：降价在范围之内，保留的跨夜营业时段仍在20小时业态限制之内。 | 执行：价格 17.5 |
| CAVA 康涅狄格大道店 | 客单价维持在$14.75，保留18名员工，招聘0人，继续每日10:00至24:00营业。维持现有的柜台、自取和外送服务。本月不进行新的可自主支配支出。 | 价格 14.75，招人 0，开门 10:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理。$14.75客单价在范围之内；10:00–24:00共14小时，在16小时业态限制和所服务的时段之内。保留18名员工、现有的柜台/自取/外送服务和零可自主支配支出不涉及业态变动。 理由：不变的14小时营业时段符合16小时业态限制；现有的自取和外送无需新渠道。 | 执行：价格 14.75 |
| 达美乐 K 街店 | 本月使用现有菜单测试更低的$25.00客单价。保留10名FTE，招聘0人，继续每日10:00至23:00提供外送和外带服务。不进行新的可自主支配支出。仅改变价格，以便下次复盘能评估销量、边际贡献和高峰服务的影响。 | 价格 25，招人 0，开门 10:00，关门 23:00 | - | 通过 | 审核：所有措施均可受理。$25的常规客单价在范围之内且使用现有菜单；10:00–23:00共13小时，在18小时业态限制和所服务的时段之内。保留10名员工、现有的外送/外带和零可自主支配支出可受理。 理由：更低的常规客单价在范围之内；保留现有人员配置和13小时服务时段无需可自主支配支出。 | 执行：价格 25 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 28,015（拒 74） | 308,169 | 84,772 | 33,050 | 7,838 | 05:00-00:00 | 211.9 | 137,191 | 0 | 0 | +45,318 | 713,981 | 11 | 16 | 19 | 1.02 | 1.000 | - |
| Chipotle 2000 Penn 店 | 18,092（拒 113） | 289,472 | 72,348 | 13,388 | 7,812 | 10:00-00:00 | 180.8 | 121,850 | 0 | 0 | +74,074 | 795,179 | 16 | 18 | 14 | 1.11 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 20,546（拒 517） | 359,562 | 96,393 | 25,359 | 9,996 | 10:00-03:00 | 240.9 | 148,664 | 0 | 0 | +79,149 | 901,301 | 17.5 | 23 | 17 | 1.27 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 18,607 | 274,455 | 72,348 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 110,273 | 0 | 0 | +66,803 | 686,582 | 14.75 | 18 | 14 | 1.21 | 1.000 | 金三角 0.91→0.91 |
| 达美乐 K 街店 | 4,681 | 117,023 | 39,296 | 6,881 | 2,129 | 10:00-23:00 | 98.2 | 56,124 | 0 | 0 | +12,593 | 234,446 | 25 | 10 | 13 | 0.96 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：05时 11，06时 32，07时 82，08时 91，09时 50，10时 27，11时 54，12时 93(2)，13时 78，14时 33，15时 24，16时 27，17时 48，18时 90，19时 84，20时 51，21时 30，22时 18，23时 12
- Chipotle 2000 Penn 店：10时 24，11时 49，12时 83(4)，13时 70，14时 30，15时 22，16时 24，17时 43，18时 81，19时 76，20时 46，21时 27，22时 16，23时 11
- Shake Shack 杜邦环岛店：00时 13，01时 9，02时 7，10时 27，11时 54，12时 85(12)，13时 78，14时 33，15时 24，16时 27，17时 48，18时 85(6)，19时 84，20时 51，21时 30，22时 18，23时 13
- CAVA 康涅狄格大道店：10时 25，11时 50，12时 89，13时 72，14时 30，15时 22，16时 25，17时 44，18时 83，19时 77，20时 47，21时 28，22时 17，23时 12
- 达美乐 K 街店：10时 6，11时 13，12时 23，13时 18，14时 8，15时 6，16时 6，17时 11，18时 21，19时 20，20时 12，21时 7，22时 4

全镇本月：五店客流合计 89,942 份，收入合计 1,348,681，净利合计 +277,936；居民预算 3,866,243，花在别处 2,517,562。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：营业时段改为05:00–24:00（+1小时），维持$11/16名员工，无可自由支配支出。相比M05，餐数增长2.0%至28,015份；销售额$302,142→$308,169；成本$257,630→$262,850（工资$83,572→$84,772）；营业/净利润$44,512→$45,318。声誉保持1.0；负荷率94.3%→94.9%，拒客量约53→74份。新增的05:00–06:00小时售出329份餐，扣除租金前边际贡献$394：暂予保留并监测产能。公开报告中的需求回暖与对手降价干扰了归因。
  台账 D01-2：need_more_data（$20,000翻新带来的品质提升至1.0243得以持续；声誉保持1.0。M06营业/净利润为$45,318.19，M05为$44,511.53，但营业时长也从18小时增至19小时。这些账簿无法分离出翻新的收益，也无法确定回收期。）
  台账 D04-1：keep（M04的裁员使工资从约$94,019降至$83,572，利润则从$33,906升至$41,468。M06以16名员工实现营业/净利润$45,318.19，声誉保持1.0。在28,089.13份需求中我们供应了28,015.33份；73.8份被拒（0.26%）。保留16名员工，同时……）
  改写栏目 market_and_rivals：M06公开报告/简报：5家均营业。Chipotle $16，18名员工，10:00–24:00（拒客约113份）；Shack $18→$17.50，23名员工，10:00–03:00（拒客约517份）；CAVA $14.75，18名员工，10:00–24:00；达美乐$25.50→$25，10名员工，10:00–23:00。未报告促销。我们仍是最便宜且唯一在10:00前开门的店；Shack的深夜闭店并不能证明我们存在夜间需求。M06公开报告：经济指数0.9589→0.9685；人口/顾客当量不变；食材/包装为起始水平的103%，工资为100%。M06经验：经济回暖与对手降价干扰了将我们的增长归因于新增小时。
  改写栏目 tested_facts：M06账簿/经验：营业时段由06:00–24:00延长至05:00–24:00；维持$11、16名员工，无可自由支配支出。M05→M06：餐数27,467→28,015份（+2.0%）；销售额$302,142→$308,169；成本$257,630→$262,850，其中工资$83,572→$84,772；营业/净利润$44,512→$45,318。负荷率94.3%→94.9%，拒客量约53→74份；声誉保持1.0。M06账簿/经验：05:00–06:00售出329份餐，扣除租金前边际贡献$394；经济回暖/对手降价使得无法做出干净的因果判断。M04账簿/M06台账：员工18→16名使工资由约$94,019降至$83,572，同时利润由$33,906升至$41,468。M03–M05账簿/台账：没有干净的证据支持$11.50优于$11；各次价格变动均未能分离出因果关系。
  改写栏目 standing_decisions_and_open_questions：M07仅为意向——需通过月度计划：暂保留$11、16名员工、05:00–24:00，无可自由支配支出（M06账簿/经验；台账支持16名员工）。M06账簿/台账：负荷率94.9%，拒客73.8份（占28,089份需求的0.26%）；监测利润、各小时毛利与未满足需求，而非自动扩张。若约束持续存在，评估一项单一杠杆的人员配置测试并与工资成本相权衡。闭店期间午夜后的需求仍未被观察到（M06账簿/经验）。M01账簿/M06台账：$20,000翻新带来的品质提升至1.0243得以持续；增量收益/回收期未经证实。M07期初官方状态：营业中，现金$713,981.14，品质1.0243，声誉1.0。仅凭现金并不能为投资提供依据。
- **Chipotle 2000 Penn 店** 教训：维持$16、18名员工与10–24；无可自由支配支出。餐数18,092份（+0.3%），销售额$289,472（+0.3%）；食材/其他$121,850（+1.0%），工资$72,348、水电$7,812与租金$13,388不变。营业/净利润$74,074（-0.5%）；现金$795,179。品质1.1116/声誉1.0保持；负荷率91.12%，拒客量113份（上月104份）。22–24合并时段的边际贡献为$2,501，并非单独分离的最后一小时回报。额外的销量再次未能保住利润；在招聘或进一步降价之前先检查高峰约束。价格的因果关系仍未解决。
  台账 D01-2：keep（M1的$30,000培训将品质从1.08提升至1.1116；该改善在无进一步投入的情况下持续至M6。在91.12%的服务负荷率下声誉保持1.0。基于这一持久的品质证据保留培训后的标准；这些账簿无法证明增量利润，也不能为自动……）
  台账 D01-3：need_more_data（在M1的$8,000广告活动之后，Foggy Bottom的知名度已从.9824回落至.9721，其中本月在无广告的情况下由.9730→.9721。尽管维持$16客单价，本地销售额仍由$121,321.50降至$120,716.07。无论是残余的知名度提升还是这些销售额，都无法证明广告的增量……）
  台账 D04-1：need_more_data（最初的$17→$16.50降价恰逢M3→M4餐数16,868.6→17,828份、收入$286,766→$294,157、营业利润$74,215.93→$77,662.89。然而，M5以$16取代了$16.50。M6维持$16取得$74,073.64利润，M5为$74,418.34，拒客112.94份。有利的最初……）
  改写栏目 market_and_rivals：M6公开报告/M7简报：5家均营业。Golden Triangle的麦当劳$11，05–24（原06–24），16名员工，拒客约74份。Dupont的Shake Shack $18→$17.50，10–03，23名员工，拒客约517份，品质1.27。Dupont的CAVA $14.75，10–24，18名员工，品质1.21；West End的达美乐$25.50→$25，10–23，10名员工。M7简报未列出促销。M6报告：经济指数.9589→.9685；人口/顾客当量不变；食材/包装为起始成本的103%，工资为100%。CAVA在营业时长相同的情况下以低于我们$16的价格竞争；Shack的深夜闭店与拒客量并不能证明效仿它会有回报。对手降价、营业时长与需求/投入成本的变化干扰了我们的价格结果；不自动跟进。
  改写栏目 tested_facts：M6账簿对比M5：维持$16、18名员工、10–24；无可自由支配支出。餐数18,036→18,092份（+0.3%），销售额$288,582→$289,472（+0.3%）；食材/其他$120,616→$121,850（+1.0%）。工资$72,348、水电$7,812、租金$13,388不变。营业/净利润$74,418.34→$74,073.64（-0.5%）。M6经验/报告：负荷率90.8%→91.12%，拒客量104→113份。M6账簿/M7简报：品质1.1116/声誉1.0保持；现金$795,178.64；当前为$16/18名员工/10–24。M6经验：22–24合并时段边际贡献$2,501，M5台账为$2,510；并非单独分离的23–24回报。更多销量再次未能保住利润；价格因果关系未解决。
  改写栏目 standing_decisions_and_open_questions：基于M6账簿/报告的M7意向：暂保持$16、18名员工、10–24；无新增支出。在招聘、降价或投放广告前先检查高峰瓶颈；分离出23–24的边际贡献。M6台账：M1的$30k培训将品质由1.08提升至1.1116并持续至M6；保留标准，而非自动再培训；增量利润/回收期未经证实。M6台账：M1的$8k广告之后，知名度.9824→.9721（M6为.9730→.9721）；M5→M6本地销售额在$16下由$121,321.50降至$120,716.07。广告没有可分离的回报。若产能允许，可考虑在价格/员工/营业时长/培训固定的条件下单独投放有上限的本地广告；跟踪知名度、本地销售额、净利润。价格/对手/需求效应未解决。只有月度计划才能执行；工作卡本身不改变任何事项。
- **Shake Shack 杜邦环岛店** 教训：降价$18→$17.50；保持23名员工与10:00–03:00，无一次性支出。餐数增长5.9%至20,546份；销售额增长2.9%至$359,562。食材/其他成本$148,664（+$5,238）；工资$96,393、水电$9,996与租金$25,359保持不变。营业/净利润增加$5,049至$79,149；现金达$901,301。声誉保持1.0，但负荷率达99.06%，拒客量由140份升至517份。优先处理高峰瓶颈而非进一步降价；公开报告中的需求与对手变化干扰了价格归因。
  台账 D01-1：need_more_data（$20,000投入带来的品质由1.25提升至1.2743在M6得以持续；声誉保持1.0。营业利润从$74,100.55升至$79,149.41，同时价格从$18降至$17.50。这些账簿证明了持久性，但未证明该投入的增量收益或回收期。）
  台账 D03-1：need_more_data（在员工与营业时长不变的情况下，M2→M3的$19→$18.50试价伴随餐数从16,912份增至18,767份、收入从$321,331增至$347,188、营业利润从$63,020增至$77,426。这仍令人鼓舞，但M4–M5使用$18，M6使用$17.50；M6的$79,149.41利润并未提供新的直接检验……）
  台账 D04-1：need_more_data（M3→M4的$18.50→$18降价伴随餐数从18,767份增至19,758份、营业利润从$77,426.08增至$79,647.75，但闭店时间也从01:00推迟至02:00。M5以$18和03:00闭店取得$74,100.55。M6以$17.50和相同营业时长凭20,546份餐取得$79,149.41，但拒客量上升……）
  台账 D04-2：need_more_data（M4午夜至02:00合并时段扣除租金前的边际贡献为$2,578.79。M6午夜至03:00时段售出849.3份餐，扣除食材/其他成本、工资与水电后边际贡献为$3,005.20。两个时段都无法分离出01:00–02:00，且这些观察之间价格有所变动；一个盈利的合并时段并不……）
  改写栏目 goals_and_constraints：M7目标：在保护服务/声誉与流动性的前提下提升经常性营业利润；要求可衡量的增量回报。M7官方状态（简报）：营业中，现金$901,300.81，客单价$17.50，23名员工，10:00–03:00，品质1.2743，声誉1.0。M6账簿：营业/净利润$79,149.41；99.06%的负荷率与517份拒客使高峰服务成为优先事项。M6台账（简报）：M1的$20,000设备投入带来的品质提升得以持续，但增量收益/回收期仍未被分离。M4简报：M1的$5,000广告活动未能证明增量回收。无证据不重复设备/广告投入。只有月度计划才能执行决策。
  改写栏目 market_and_rivals：M6公开报告/当前对手简报：五家均营业，声誉1.0。麦当劳$11，16名员工，现为05:00–24:00（+1小时）；Chipotle $16，18名员工，10:00–24:00；CAVA $14.75，18名员工，10:00–24:00；达美乐$25（原$25.50），10名员工，10:00–23:00。我们的$17.50高于前三家；午夜至03:00在五家中仍为独有。M6公开报告：麦当劳/Chipotle分别拒客约74/113份；经济指数.9589→.9685（约回升1%），人口/顾客当量不变；食材/包装为起始水平的103%，工资为100%。经济回暖与对手变化干扰了我们的价格测试。
  改写栏目 tested_facts：M5→M6账簿：$18→$17.50；23名员工与10:00–03:00不变，无一次性支出。餐数19,404→20,546份（+5.9%）；销售额$349,275→$359,562（+2.9%）。M6食材/其他$148,664（+$5,238）；工资$96,393、水电$9,996与租金$25,359不变。营业/净利润$74,100.55→$79,149.41（+$5,048.86）；负荷率91.92%→99.06%，拒客量140→517份；声誉保持1.0。M6台账（简报）：午夜至03:00售出849.3份餐，扣除食材/其他、工资与水电后、扣除租金前边际贡献为$3,005.20。M4午夜至02:00的边际贡献为$2,578.79。这些合并时段无法分离出更晚的任一小时的增量利润。
  改写栏目 standing_decisions_and_open_questions：M7意向，非执行：暂维持$17.50/23名员工/10:00–03:00；优先处理高峰瓶颈而非进一步降价或全面扩张。M6账簿：99.06%的负荷率与517份拒客支持研究一项有针对性的高峰产能测试；衡量扣除人工/其他成本后的增量利润、每小时销售额、拒客量与声誉。M2/M3账簿支持午夜至01:00时段；M6台账（简报）未能分离出更晚的小时。保留在固定价格/员工下进行受控的02:00与03:00闭店对比测试这一选项。M6公开报告：经济回暖与对手变化使得无法做出干净的价格归因。待解问题：哪种高峰方案能够回本，以及02:00–03:00能否在不只是转移生意的前提下覆盖增量成本？只通过月度计划执行变更。
- **CAVA 康涅狄格大道店** 教训：维持$14.75、18名员工与10-24，无新增可自由支配支出。餐数增长0.8%至18,607份；销售额增长0.8%至$274,455。成本增长0.8%至$207,652，工资保持$72,348不变；营业/净利润增长0.8%至$66,803。现金达$686,582。声誉保持1.0；负荷率升至86.69%，无拒客。暂保留现有配置且不扩张：盈利增长在持续，但边际人员配置、新增小时与降价的回报仍未被分离。
  台账 D01-2：need_more_data（在18名员工下，M06餐数从18,454.75份增至18,607.12份，工资保持$72,348.03。负荷率由85.98%升至86.69%；产能保持21,463.63份，拒客为零。现有人员配置承接了增长，但这些总量无法分离出第十八名员工的贡献，也无法显示高峰小……）
  台账 D01-3：need_more_data（M06扣除食材、人工与水电后、扣除租金前的边际贡献：10-12时段为$7,854.16，22-24时段为$2,317.88，M05分别为$7,788.66与$2,290.84。两个时段均保持为正，但无法分离出最初新增的10-11与22-23小时或被转移的销售。）
  台账 D01-4：need_more_data（M01的$30,000投入带来的品质由1.18提升至1.2116持续至M06；声誉保持1.0，新增投入为$0。本月营业利润从$66,255.79升至$66,802.71，但账簿仍无法分离出设备的增量利润，也无法确定其回收期。）
  台账 D03-1：need_more_data（M06的22-24合并时段售出843.4份餐，扣除租金前边际贡献为$2,317.88，M05为836.2份与$2,290.84。账簿无法分离出23-24或被转移的销售，因此无法验证预期的250-350份额外餐数与$400-$1,000的月度增量边际贡献。）
  台账 D04-1：need_more_data（M04由$15.75降至$15.25时，餐数增长6.1%，从16,692.87份增至17,709.36份，营业利润增加$3,530.86至$64,969.46。这些观察到的增长达到了数值目标，但未能将价格效应与市场变化分离。M05-M06改用$14.75；因此M06的$66,802.71利润并……）
  改写栏目 market_and_rivals：M06公开报告/M07简报：五家均营业；未报告对手促销。麦当劳由06-24改为05-24，$11，16名员工；Chipotle 10-24，$16，18名；Shack 10-03，$18->$17.50，23名；达美乐10-23，$25.50->$25，10名。我们的$14.75高于麦当劳，低于其余各家。M06公开报告：麦当劳/Chipotle/Shack分别拒客约74/113/517份，我们无拒客；对手排队并不能证明我们扩张会有回报。人口/顾客当量不变；经济指数.9589->.9685；食材/包装为起始水平的103%，工资为100%。需求回暖与对手变化干扰了降价归因。
  改写栏目 tested_facts：M06账簿对比M05：维持$14.75、18名员工、10-24；无新增可自由支配支出。餐数18,455->18,607份（+0.8%）；销售额$272,208->$274,455；成本$205,952->$207,652；工资$72,348不变。营业/净利润$66,256->$66,803（+0.8%）；现金$686,582.40。声誉1.0；负荷率85.98%->86.69%；产能21,464份，拒客为零。M06台账对比M05：扣除食材/人工/水电后、扣除租金前的边际贡献：10-12 $7,789->$7,854；22-24 $2,291->$2,318（836->843份）。各区段无法分离出新增小时或转移效应。M06台账：M01的$30,000设备投入将品质由1.18提升至1.2116，并持续至M06；增量利润/回收期未经证实。
  改写栏目 standing_decisions_and_open_questions：M07意向（M06账簿；M07简报）：暂保留$14.75、18名员工与10-24；无边际回报证据不扩张、不新增可自由支配支出。M06账簿：现金$686,582.40允许开展测试，而非自动支出。M06台账：分离出第18名员工在高峰小时的价值，以及10-11、22-23与23-24在扣除食材、人工、水电与被转移销售后的边际贡献；宽泛的区段不够。M06账簿/公开报告：对照需求回暖、对手变化与投入成本上涨来评估降价利润；因果回报仍未被分离。M06台账：设备的增量利润/回收期尚未解决。仅为工作意向；行动需通过月度计划。
- **达美乐 K 街店** 教训：客单价由$25.50下调至$25；保持10名全职等效员工（FTE）/10:00–23:00，无新增支出。餐数+5.3%至4,680.93份；销售额+$3,700.21至$117,023.34。变动成本+$2,137.25至$56,124.39；工资$39,296.01、租金$6,881与水电$2,129.40保持不变。营业/净利润+$1,562.96至$12,592.54；现金$234,445.81。品质.9577/声誉1.0保持；负荷率87.16%，无拒客。保留23:00闭店；22:00–23:00贡献了$151.05。$25看来可行，但未证明为最优：公开报告中的需求回暖与对手变化干扰了归因。
  台账 D01-2：need_more_data（M1的$5,000升级将品质由.95提升至.9577；品质在无进一步投入的情况下保持.9577至M6，声誉1.0。M6营业/净利润为$12,592.54，M5为$11,029.58，但价格也由$25.50变为$25。持久性已得到证明；账簿仍无法分离出增量……）
  台账 D04-1：keep（保留10:00–23:00。M4提前闭店相比M3节省了$1,200.19工资与$163.80水电；M6工资保持$39,296.01，水电$2,129.40。M6在87.16%负荷率下满足了全部4,680.93份需求，品质.9577，声誉1.0。保留下来的22:00–23:00小时贡献了$151.05，对……）
  改写栏目 goals_and_constraints：M7目标：在保持品质/声誉的前提下提升可持续净利润；可自由支配支出需有可信的增量利润证据。保持正的运营储备；简报中未设定数值下限。M7官方简报：营业中；现金$234,445.81；客单价$25；10名全职等效员工（FTE）；10:00–23:00；品质.9577；声誉1.0。M6账簿：87.16%的负荷率与零拒客并不能证明裁员是安全的。卡片条目本身不执行任何事项；变更需通过M7月度计划。
  改写栏目 market_and_rivals：M6公开报告/M7对手简报：五家均营业。麦当劳$11，05:00–24:00（+1小时），16名员工，品质1.02，拒客约74份；Chipotle $16，10:00–24:00，18名员工，品质1.11，拒客约113份；Shake Shack $17.50（原$18），10:00–03:00，23名员工，品质1.27，拒客约517份；CAVA $14.75，10:00–24:00，18名员工，品质1.21。我们的$25最高，.9577的品质最低（M7简报）。M6公开报告：经济指数.9589→.9685；人口/顾客当量不变；食材/包装为起始成本的103%，工资为100%。经济回暖与对手变化干扰了我们的价格结果（M6经验）；对手的拒客并不能证明需求可以转移到我们这里。
  改写栏目 tested_facts：M5→M6账簿/经验：客单价由$25.50下调至$25；维持10名全职等效员工（FTE）、10:00–23:00；无新增支出。餐数4,444.04→4,680.93份（+5.3%）；销售额$113,323.13→$117,023.34（+$3,700.21）；变动成本$53,987.14→$56,124.39（+$2,137.25）。工资$39,296.01、租金$6,881与水电$2,129.40保持不变。营业/净利润$11,029.58→$12,592.54（+$1,562.96）；现金$234,445.81。负荷率82.75%→87.16%；拒客为零；品质.9577/声誉1.0保持。M6经验/台账：22:00–23:00贡献了$151.05，M5为$108.43。M6台账：M4的24:00→23:00闭店相比M3节省了$1,200.19工资/$163.80水电；总利润对比未能分离出营业时长的效应。
  改写栏目 standing_decisions_and_open_questions：M7意向：保留$25、10名全职等效员工（FTE）与10:00–23:00；无增量利润证据不新增可自由支配支出。M6经验：$25可行，但未证明为最优；需求回暖与对手变化干扰了归因。在每次只测试一项变更之前，先监测餐数、边际贡献、负荷率与服务。M6台账/经验支持保留23:00闭店；最后一小时的正边际贡献不支持未经测试的进一步缩减。M6台账：M1的$5,000升级将品质由.95提升至.9577，并持续至M6；增量收益/回收期仍未解决。M3台账：M1的$2,000广告没有可分离的回报。只通过M7月度计划实施。

## 三、全程结果

### 3.1 汇总

| 店 | 人格 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 总水电 | 裁判通过 | 裁判拒绝 | 检查器退回 | 仍含糊送审 | 期末价格 | 期末员工 / 小时 | 期末质量 | 持有不动能赚 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | - | +213,981 | 713,981 | 500,000 | 1,806,081 | 20,000 | 0 | 44,962 | 6 | 0 | 2 | 0 | 11 | 16 / 19 | 1.02 | 222,497 |
| Chipotle 2000 Penn 店 | - | +395,179 | 795,179 | 400,000 | 1,695,639 | 38,000 | 8,000 | 45,756 | 6 | 0 | 3 | 0 | 16 | 18 / 14 | 1.11 | 379,407 |
| Shake Shack 杜邦环岛店 | - | +406,301 | 901,301 | 495,000 | 2,042,239 | 25,000 | 5,000 | 55,272 | 6 | 0 | 4 | 0 | 17.5 | 23 / 17 | 1.27 | 389,814 |
| CAVA 康涅狄格大道店 | - | +326,582 | 686,582 | 360,000 | 1,566,558 | 38,000 | 8,000 | 44,526 | 6 | 0 | 2 | 0 | 14.75 | 18 / 14 | 1.21 | 340,669 |
| 达美乐 K 街店 | - | +62,446 | 234,446 | 172,000 | 691,269 | 7,000 | 2,000 | 13,268 | 6 | 0 | 3 | 0 | 25 | 10 / 13 | 0.96 | 78,100 |
| **全镇** |  | **+1,404,489** | 3,331,489 | 1,927,000 | 7,801,786 | 128,000 | 23,000 | 203,784 | 30 | 0 | 14 | 0 |  |  |  | 1,410,487 |

"持有不动能赚"是 --hold 文件给出的各店累计净利：同一世界、同样的月数、裁判记录的同样年景与成本指数下，五家店都按兵不动时的重放结果（`hold_same_conditions.py`）。

### 3.2 当月净利逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | +12,347 | +36,430 | +33,906 | +41,468 | +44,512 | +45,318 |
| Chipotle 2000 Penn 店 | +26,677 | +68,130 | +74,216 | +77,663 | +74,418 | +74,074 |
| Shake Shack 杜邦环岛店 | +32,957 | +63,020 | +77,426 | +79,648 | +74,101 | +79,149 |
| CAVA 康涅狄格大道店 | +13,224 | +53,892 | +61,439 | +64,969 | +66,256 | +66,803 |
| 达美乐 K 街店 | -207 | +10,728 | +14,716 | +13,587 | +11,030 | +12,593 |

### 3.3 客流（份）逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 26,893 | 27,551 | 26,105 | 25,799 | 27,467 | 28,015 |
| Chipotle 2000 Penn 店 | 15,611 | 15,957 | 16,869 | 17,828 | 18,036 | 18,092 |
| Shake Shack 杜邦环岛店 | 16,275 | 16,912 | 18,767 | 19,758 | 19,404 | 20,546 |
| CAVA 康涅狄格大道店 | 15,318 | 15,597 | 16,693 | 17,709 | 18,455 | 18,607 |
| 达美乐 K 街店 | 3,946 | 4,383 | 4,793 | 4,636 | 4,444 | 4,681 |

### 3.4 月末现金逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 512,347 | 548,777 | 582,684 | 624,151 | 668,663 | 713,981 |
| Chipotle 2000 Penn 店 | 426,677 | 494,808 | 569,024 | 646,687 | 721,105 | 795,179 |
| Shake Shack 杜邦环岛店 | 527,957 | 590,977 | 668,403 | 748,051 | 822,151 | 901,301 |
| CAVA 康涅狄格大道店 | 373,224 | 427,116 | 488,554 | 553,524 | 619,780 | 686,582 |
| 达美乐 K 街店 | 171,793 | 182,521 | 197,236 | 210,824 | 221,853 | 234,446 |

### 3.5 质量逐月（上限 1.4）

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 1.02 | 1.02 | 1.02 | 1.02 | 1.02 | 1.02 |
| Chipotle 2000 Penn 店 | 1.11 | 1.11 | 1.11 | 1.11 | 1.11 | 1.11 |
| Shake Shack 杜邦环岛店 | 1.27 | 1.27 | 1.27 | 1.27 | 1.27 | 1.27 |
| CAVA 康涅狄格大道店 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 |
| 达美乐 K 街店 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 |

### 3.6 每日营业小时逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 18 | 18 | 18 | 18 | 18 | 19 |
| Chipotle 2000 Penn 店 | 13 | 13 | 14 | 14 | 14 | 14 |
| Shake Shack 杜邦环岛店 | 14 | 15 | 15 | 16 | 17 | 17 |
| CAVA 康涅狄格大道店 | 13 | 13 | 14 | 14 | 14 | 14 |
| 达美乐 K 街店 | 14 | 14 | 14 | 13 | 13 | 13 |

### 3.7 运行配置

- 命令：`python town.py --mode llm --months 6 --seed 1 --role-model openai/gpt-6.1-sol --role-base-url https://openrouter.ai/api/v1 --role-api chat_reasoning --role-reasoning-effort high --role-max-tokens 16000 --role-budget-usd 10.0 --allow-remote-role --json-mode --env-model openai/gpt-6.1-sol --env-reasoning-effort high --env-max-output-tokens 16000 --env-fallback abort --role-fallback abort --reflection --memory-mode card --restaurant-profiles profiles/dc_foggy_dupont_2025.json --scenario scenarios/dc_2025.json --brand-stories --plan-detail specific --history-months 6 --timeout 900 --max-retries 2 --api-budget-usd 2.0 --output-dir outputs/v09_dc/run4_card_high_6m`
- 老板模型 openai/gpt-6.1-sol，113 次调用，0 次失败；裁判 openai/gpt-6.1-sol（chat_reasoning，effort high），6 次调用，0 次失败，实际扣费 0.384 美元；用时 65 分钟；状态 complete。
- 规则：plan_detail specific；营业时间模型 dayparts；质量投入 diminishing；区位租金系数 {}；景气 model。
- 真实地点：central Washington, DC, between the George Washington University campus and Dupont Circle；片区 杜邦环岛（Dupont Circle，9,000 人）, 金三角（Golden Triangle，19,000 人）, 雾谷（GWU）（Foggy Bottom，18,600 人）, 西端（West End，14,500 人）, 法拉格特广场（Farragut Square，18,000 人）；简报 6 个月；成本指数 开；合同 关，收购 关。
- 统计：{"proposals": 30, "manual_proposals": 0, "executed": 30, "no_effect": 0, "rejected_by_environment": 0, "rejected_by_engine": 0, "fallback_holds": 0, "environment_fallbacks": 0, "bankruptcies": 0, "entries": 0, "reflections": 30, "reflection_failures": 0, "card_updates": 30, "plans_returned_for_detail": 14, "vague_plans_submitted": 0, "contracts_awarded": 0}

## 四、我的总结（run4：工作卡 + 独立记录 + 按地址读取，店长与裁判均开 high 推理，华盛顿五家真实店，2025 年 1–6 月）

**这轮改了什么**：与 run3 同一个世界、同一份简报、同一个裁判提示词（逐字相同）、同一个店长模型 gpt-6.1-sol。只换三件事：（1）店长和裁判都走 OpenRouter 的推理接口，推理强度 high（run3 是 low）；（2）v0.9.1 的独立记录：每家店一个目录（档案、工作卡、各栏历史、台账、教训、分月账簿、分月计划），卡片末尾附一张程序生成的引用目录，店长在写计划或写复盘时可以填 `read` 读最多三个地址；（3）跑 6 个月而不是 3 个月。复盘两阶段收到公开状态报告和对手现状的修正（run3 后补的）这轮第一次生效。

**费用与调用**：店长 113 次调用、扣费 4.69 美元（30 份计划、15 次检查器退回后重交、1 次计划前读账、30 次复盘、7 次复盘前读账、30 次改卡），裁判 6 次 0.38 美元，本轮 5.08 美元，用时 65 分钟，零失败、零拒绝、零回退。开发阶段累计约 15.2 美元（本轮前约 10.1）。

### 4.1 结果（6 个月，对照同年景持有）

| 店 | 本轮 6 个月净利 | 同年景持有 | 差额 |
|---|---|---|---|
| 麦当劳 | +213,981 | 222,497 | −8,516 |
| Chipotle | +395,179 | 379,407 | +15,772 |
| Shake Shack | +406,301 | 389,814 | +16,486 |
| CAVA | +326,582 | 340,669 | −14,087 |
| 达美乐 | +62,446 | 78,100 | −15,654 |
| **全区** | **+1,404,489** | 1,410,487 | −5,998（−0.4%） |

逐月看，全区差额是 −124,867、+6,077、+3,736、+25,568、+40,574、+42,914：第 1 月输掉的钱在后五个月几乎全部追回，累计差额从 −59.5%（第 1 月）收窄到 −27.2%、−16.6%、−9.5%、−4.2%、−0.4%。同一时点对比 run3：run3 第 3 月末累计 −29%，本轮第 3 月末 −16.6%。两轮裁判给的年景乘数略有差别（本轮 0.96 / 0.99 / 1.04 / 0.99 / 0.98 / 1.01，run3 第 3 月是 1.03），所以跨轮比较只能看量级。

两家超过持有的店（Chipotle、Shake Shack）靠的是第 3 月起的小步动作：延长营业到午夜或更晚、客单价每月降 0.5 美元；三家低于持有的店，差额都小于第 1 月的一次性支出（麦当劳 2 万装修、CAVA 3.8 万、达美乐 0.7 万加一名新员工）。要注意：后五个月跑赢持有的部分，既有营业时段和价格动作的功劳，也有第 1 月质量投入留下的持久品质（+0.024 到 +0.032）的功劳，这轮没有做消融，分不开。

### 4.2 店长用了 `read` 吗

用了，但只读账簿。6 个月共 8 次读取、17 个地址，全部是 `books/Mxx`；没有人读台账条目、往月计划、教训或卡片栏目。

- 计划阶段只有一次：麦当劳第 6 月计划前读 `books/M00`（参考月），然后写出"M00 的整夜贡献是 −99 美元，但这不能说明 05:00 那一小时的毛利。按 5 月 06:00 的份数和小时需求权重，05:00 每月约 325 份；最低人手和水电意味着盈亏平衡约 263 份。只试一小时，不试六小时"。结果 05:00–06:00 当月卖 329 份、租金前贡献 +394。这是整个项目里第一次看到店长把"看文字下的结论"（run2 按一句"夜间生意稀薄"关到 23 点）改成按数字分小时推算。
- 复盘阶段 7 次，集中在第 3 月第一批台账到期时：Chipotle、CAVA、达美乐各读 `books/M00–M02`，Shake Shack 读 `M01–M02`，达美乐第 4 月再读 `M01–M03`；麦当劳和 Shake Shack 第 1 月复盘各读一次 `M00`。读出来的数字直接进了裁定证据，例如 Chipotle 对 10 点开门的 keep："两小时的晚上午时段扣除食材、工资、水电后的贡献，M1 7,200.46、M2 7,624.19、M3 8,270.18"。

读取只发生在"需要跨月数字"的时刻（台账到期、想重开某个时段），说明目录和地址起了作用，但也说明店长对台账和往月计划没有兴趣——这些内容已经以摘要形式印在卡片里，没必要再读。

### 4.3 high 推理和 run3 的 low 推理差在哪

- **第 1 月的"开局投入反射"没有消失**：五家一次性支出 10.5 万、广告 2.3 万、招 2 人（run3 是 9.7 万、2.1 万、招 6 人）。参考月已经显示基础盈利，它们还是先花钱。不同的是后五个月一分钱都没再花（run3 第 3 月还投了 1.5 万培训），复盘里反复写"回报未证实，不自动重复"。
- **一次只动一个杠杆，并给出盈亏平衡算术**。15 份计划里，价格试验都是 0.5 美元一步，营业时段都是一小时一步；理由里写"客单价降到 16.50 需要销量至少增加 3.03%"、"每月多卖 190 份就能覆盖那一小时的工资和水电"（Shake Shack 第 2 月）、"23 点那一小时每月约 1,170 美元贡献，对 1,364 美元的工资水电，只关这一小时"（达美乐第 4 月）。run3 的理由里几乎没有这类计算。
- **麦当劳的夜间决定**：第 1 月和 run3 一样按参考月表关掉 0–6 点、保留 23 点（理由"参考月夜间贡献 −99 美元，早餐 +23,778"）；第 4 月裁 2 人（18→16，工资 94,019→83,572，利润 33,906→41,468）；第 6 月像上面说的重开 05:00。它的卡片一直写"闭店期间观察不到夜间需求"，六个月后用一小时的试验来补这个空白。
- **台账裁定 55 条：11 keep、40 need_more_data、4 drop**，全部引用具体月份账目。4 条 drop 里 3 条是第 1 月的广告（CAVA 8 千、达美乐 2 千、Shake Shack 5 千："认知度回落到 .9548，没有可证明的增量回报"），1 条是麦当劳 11→11.5 的提价（"回到 11 美元后份数 25,799→27,467"）。11 条 keep 包括麦当劳的窗口和裁员、Chipotle 的 10 点开门、午夜闭店和培训、Shake Shack 的 00–01 点、达美乐的 10 人、降价和 23 点闭店。need_more_data 仍是多数，理由统一是"同时有市场和对手变化，无法分离效应"——和 run3 一样，台账需要配一个"持有不变"的对照估计，否则这会一直是默认答案。
- **对手栏有了内容，而且不再盲从**。run3 的漏洞修好后，五家的"市场与对手"栏每月都写对手的价格、窗口、人手、拒客数和品质。计划理由里也开始出现对手：Shake Shack 第 2 月"所有对手都在午夜前闭店，试一个独占的深夜小时"；Chipotle 第 4 月"CAVA 的 15.75 美元支持一次可逆的价值试验"。但没有一家跟进 Shake Shack 的深夜（麦当劳写"Shack 延长闭店不能证明我们的夜间需求"，Chipotle 写"不自动跟进"），和 run2 三家复制 CAVA 早开门的情形相反。
- **裁判 30 份计划全部可受理**，`check` 逐项核对价格区间、人手变动上限、窗口小时数对格式上限、支出对现金；没有触发拒绝或部分受理路径，这两条逻辑仍只在单元测试里验证过。检查器退回 14 份计划共 15 次（第 2–4 月为主），都是一次补齐。

### 4.4 逐月四项（提案 / 环境反馈 / 下月反应 / 环境变化）

| 月 | 提案 | 裁判反馈 | 下月的反应 | 环境变化 |
|---|---|---|---|---|
| 1 | 五家都投入：装修 2 万、培训 3 万、设备 2 万 ×2、保温 5 千，广告 2.3 万；麦当劳关 0–6 点；Chipotle、CAVA 早一小时到 10 点 | 全部可受理；装修、培训、设备算持久品质投入（+0.008 到 +0.032）；明确给出的窗口不受四小时限制 | 四家 hold，Shake Shack 延到 01 点，达美乐 27→26 | 严寒、暴雪、就职典礼：年景 0.96，办公区 0.98，西区 0.97；成本指数 1.00 |
| 2 | 四家 hold 或只动价格；Shake Shack 试 00–01 点 | 全部可受理，"内部跟踪没有单独的模型效果" | Chipotle、CAVA 延到 24 点；Shake Shack 18.5；麦当劳 11.5；达美乐 25.5 | 年景 0.99；办公区回补 1.04；成本不变 |
| 3 | 两家延时、三家动价 | 全部可受理；"降价是价格试验，不是单独资助的促销" | 麦当劳裁 2 人；Chipotle 16.5；Shake Shack 18 + 02 点；CAVA 15.25；达美乐关 23 点 | 回暖、樱花季：年景 1.04；食材 1.01 |
| 4 | 裁员 1 家、降价 3 家、延时 1 家、缩时 1 家 | 全部可受理；对麦当劳提醒"人手少了会压缩高峰服务能力" | 三家再降 0.5；Shake Shack 03 点；达美乐 hold | 信心转弱：年景 0.99；雾谷 +2%（春假结束）；食材 1.02 |
| 5 | 三家降价、Shake Shack 03 点、达美乐 hold | 全部可受理 | 麦当劳开 05 点；Chipotle、CAVA hold；Shake Shack 17.5；达美乐 25 | 大雨、信心弱：年景 0.98；杜邦环岛 +4%（WorldPride）；雾谷 −6%（暑期）；食材 1.02 |
| 6 | 一家早开一小时、两家降价、两家 hold | 全部可受理 | （本轮结束；卡片上的第 7 月意向：五家都写"暂时维持，不扩张"） | 年景 1.01；杜邦环岛再 +2%；食材 1.03；工资始终 1.00 |

### 4.5 暴露的问题

1. **Shake Shack 一个人的"时长竞赛"**。午夜 → 01 → 02 → 03 点，同时每月降价 0.5；第 6 月负载 99.1%、拒客 517 份。它第 5 月复盘的卡片写"暂时维持 18 美元，不再延长；先查高峰瓶颈"，第 6 月计划却又降到 17.5——卡片的意向和下一份计划之间有缝。Chipotle 做了相反的判断：第 5 月复盘"多出来的销量没有保住利润"，第 6 月 hold。
2. **卡片里的套话**。几乎每一栏都以"卡片只是意向，执行须经月度计划"结尾，800 字的栏目被这类句子占去一到两成；这是提示词里"卡片不执行任何动作"一句被店长过度照搬。
3. **need_more_data 占 73%**。诚实，但没有信息量。下一步应给到期条目附上引擎能算的"持有不变"估计。
4. **读取范围窄**。没有人读台账、计划或教训；可能是因为摘要已经够用，也可能是因为目录里这些条目的"一行概览"没有给出读它们的理由。要分辨这两种情况，需要一轮把卡片里的台账摘要去掉、只留地址的实验。
5. **第 1 月的集体投入**仍是最大的单项损失来源（−12.5 万）。在 6 个月的尺度上它接近回本，但不是出于回本的计算，而是出于"开业先投入"的习惯。
6. **台账证据被引擎截在 300 字符**（town.py 记录裁定时的上限）。high 推理下店长写的证据句更长，55 条里有相当一部分被截在半句（如"……closed 00:00–06:00 provides no observation of foregone"）。这只影响记录和报告，不影响裁定本身；建议下一版放宽到 600。
7. **计划正文被引擎截在 400 字符，而且裁判看到的就是截断后的文本**（`judge/M01.json` 里四家店的 action 正好 400 字符，结尾是半个词，如 Chipotle 的"...targeted only to Foggy Bottom, pro"）。high 推理下店长把投入、广告的描述写得更长，第 1 月有四份计划被截。本轮被截掉的都是描述性的尾句，金额和地区都在前 400 字符内，裁判的效果翻译没有缺项；但这是个真实的限制，店长的完整原文只在 prompts.jsonl 的 raw_text 里。建议下一版放宽到 1,000 并在报告里标出被截的计划。

### 4.6 下一步（待安排）

1. 12 个月 high 推理（估计 10 美元左右），看下半年是否继续跑赢持有、第 1 月的投入到年底是否净回本，以及 Shake Shack 的瓶颈会不会被处理。
2. 台账对照估计：到期条目附"持有不变的估计"。
3. "开局投入反射"消融：第 1 月禁止一次性支出，或要求计划写出投入的预期回本数字。
4. 卡片套话：在改卡提示里限制"意向声明"只写一次。
5. 只留地址的读取实验（见 4.5 第 4 条）。
