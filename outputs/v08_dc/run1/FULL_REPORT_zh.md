# 华盛顿特区 Foggy Bottom 至 Dupont Circle 片区 五家真实快餐店 12 个月运行完整报告（run1）

**地点**：华盛顿特区 Foggy Bottom 至 Dupont Circle 片区，英文 central Washington, DC, between the George Washington University campus and Dupont Circle。真实地点，五个片区：杜邦环岛（Dupont Circle）、金三角（Golden Triangle）、雾谷（GWU）（Foggy Bottom）、西端（West End）、法拉格特广场（Farragut Square）。
**模拟时段**：2025-01 至 2025-12（第 1 月 = January 2025，第 12 月 = December 2025；每月简报给的是该月的真实数据）。
**五家店（真实门店）**：麦当劳 M 街店 McDonald's (1916 M St NW)，1916 M Street NW, Washington, DC 20036 (19th and M, Golden Triangle)；Chipotle 2000 Penn 店 Chipotle Mexican Grill (2000 Pennsylvania Ave NW)，2000 Pennsylvania Avenue NW, Lobby 15, Washington, DC 20006 (The Shops at 2000 Penn / Western Market, at the George Washington University campus)；Shake Shack 杜邦环岛店 Shake Shack (Dupont Circle)，1216 18th Street NW, Washington, DC 20036 (18th Street and Jefferson Place, just south of Dupont Circle)；CAVA 康涅狄格大道店 CAVA (1222 Connecticut Ave NW)，1222 Connecticut Avenue NW, Washington, DC 20036 (Connecticut Avenue between M and N Street, south of Dupont Circle)；达美乐 K 街店 Domino's Pizza (2029 K St NW)，2029 K Street NW, Suite 2, Washington, DC 20006 (K Street between 20th and 21st, at the edge of the West End and the Golden Triangle)。


程序版本 0.8.0；输出目录 `outputs/v08_dc/run1`。数据来自 `events.jsonl`、`financial_ledger.csv`、`initial_world.json`。老板的提案和裁判理由原文是英文，本文给中文译文（未翻译的保留英文并在文末列出），原文见同目录 `MONTHLY_REPORT_zh.md`。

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

每月一次调用：一条系统提示（约 10,501 字符）加一个 JSON 包（第 1 月约 24,204 字符，10,055 个输入 token）。JSON 包有 4 个顶层部分：`snapshot`, `proposals`, `env_kind`, `briefing`。原文逐月保存在 `prompts.jsonl`。

| 部分 | 字段 | 内容 |
|---|---|---|
| `snapshot` 月初区情报告 | `month`, `phase`, `economic_index`, `districts`, `total_population`, `stores`, `announcements`, `public_history`, `exogenous_events`, `world_limits`, `units`, `exogenous_events_note`, `demographics`, `briefing` | 五个片区的人口与景气指数；五家店的公开状态（`id`, `name`, `district`, `owner`, `opened_month`, `status`, `price`, `employees`, `opening_hours`, `open_from`, `cash`, `quality`, `reputation`, `last_revenue`, `last_units`, `last_profit`, `cumulative_profit`, `brand`, `facts`），不含成本结构、私人账本和月报；过去 0 个月每家店的价格、员工、收入、客流、净利、现金、质量、口碑、动作与裁决；裁判自己上月的公告；各片区按年龄段的人数和月预算；规则与限额；裁判上月定的成本指数；当月简报 |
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
| `cpi_all_yoy` | 美国 CPI-U 全项目同比 % | BLS 序列 CUUR0000SA0（api.bls.gov） | 月度，全美；2025 年 10 月因拨款中断未发布 | 3.0 | — |
| `cpi_food_away_yoy` | 外出就餐（food away from home）CPI 同比 % | BLS CUUR0000SEFV | 月度，全美；10 月未发布 | 3.4 | — |
| `cpi_food_away_mom` | 外出就餐 CPI 环比 % | BLS CUUR0000SEFV，按公布指数计算 | 月度，全美 | 0.2 |  |
| `cpi_limited_service_yoy` | 限服务餐饮（快餐）CPI 同比 % | BLS CUUR0000SEFV02 | 月度，全美 | 3.3 |  |
| `cpi_dc_area_yoy` | 华盛顿都会区 CPI-U 同比 % | BLS CUURS35ASA0 | 单月发布（1、3、5、7、9、11 月） | 2.7 |  |
| `ground_beef_usd_lb` | 碎牛肉零售均价，美元/磅（括号同比） | BLS 平均价格 APU0000703112 | 月度，全美城市平均；10 月未发布 | 5.545 |  |
| `eggs_usd_doz` | A 级大号鸡蛋零售均价，美元/打 | BLS APU0000708111 | 月度，全美；10 月未发布 | 4.953 |  |
| `chicken_breast_usd_lb` | 去骨鸡胸零售均价，美元/磅 | BLS APU0000FF1101 | 月度，全美；10 月未发布 | 3.969 |  |
| `coffee_usd_lb` | 100% 研磨咖啡零售均价，美元/磅 | BLS APU0000717311 | 月度，全美；10 月未发布 | 7.019 |  |
| `dc_min_wage` | DC 法定最低工资，美元/小时 | DC 就业服务局 DOES 2025 年最低工资通告（2025-07-01 起 17.95） | 法规 | 17.5 | 17.95 |
| `dc_unemployment_pct` | DC 失业率，季调 % | BLS LAUS LASST110000000000003 | 月度，DC；10 月未发布 | 5.7 | — |
| `dc_nonfarm_k` | DC 非农就业人数，千人，季调 | BLS 州级 CES SMS11000000000000001 | 月度，DC（工作地） | 765.5 | 728.1 |
| `dc_federal_k` | DC 联邦政府就业人数，千人，季调 | BLS CES SMS11000009091000001 | 月度，DC（工作地） | 192.2 | 170.4 |
| `us_lh_hourly_earnings` | 美国休闲与酒店业平均时薪，美元（括号同比） | BLS CES7000000003 | 月度，全美 | 22.5 | 23.01 |
| `umich_sentiment` | 密歇根大学消费者信心指数，终值 | sca.isr.umich.edu tbmics.csv（FRED UMCSENT 一致） | 月度，全美 | 71.7 | 53.6 |
| `us_restaurant_sales_yoy` | 美国餐饮业（NAICS 722）零售额同比 %，季调 | Census 月度零售额，经 FRED RSFSDP（修订后值，非当月初值） | 月度，全美 | 3.9 | 4.1 |
| `chain_same_store_traffic_yoy` | 连锁餐厅同店客流同比 % | Black Box Intelligence 月度行业回顾 | 月度，全美连锁；2 月只公布方向 | -1.3 | -2.0 |
| `metrorail_weekday_avg` | WMATA 地铁平均工作日客流，全系统 | WMATA 月度 Ridership Snapshot PDF（wmata.com/initiatives/ridership-portal） | 月度，DC 都会区；无分站月度数 | 368000 | 468000 |
| `metrorail_weekday_yoy_pct` | 地铁工作日客流同比 % | 同上 | 月度 | 7 | 4 |
| `temp_mean_f` | 月平均气温 °F，里根机场站 | NWS/NOAA ACIS DCAthr | 月度 | 34.2 | 60.3 |
| `temp_departure_f` | 气温距 1991–2020 常年值 °F | 同上 | 月度 | -3.3 |  |
| `snow_in` | 月降雪，英寸 | 同上 | 月度 | 8.3 |  |
| `campus` | GWU 学年日历：开学、春假、期末、毕业、暑期、感恩节、寒假 | GWU 研究生手册 2024–25、2025–26 的校历；GW Commencement 页 | 学期 | spring semester from Jan 13 | fall break Oct 9-10 |
| `us_restaurant_sales_mom` | 同上，环比 % | 同上 | 月度，全美 |  | 0.0 |
| `federal_return_to_office` | 联邦雇员返岗要求与各机构到岗日期 | Axios 2025-01-23；buildremote 机构追踪表 | 日期 |  |  |
| `tariffs` | 影响食材与包装的关税行动 | C.H. Robinson 关税时间线、Fortune、Packaging Gateway、Thompson Hine | 日期与税率 |  |  |
| `events` | 当月事件：暴雪、就职典礼、樱花、WorldPride、阅兵、联邦接管警务、停摆、集会、马拉松、街景施工、关店、行业促销 | 本地与全国媒体及官方公告：WTOP、Axios、Washingtonian、PoPville、DDOT 工程通告、WMATA、Ballotpedia、Fortune、Restaurant Dive 等 | 事件日期 |  | federal shutdown Oct 1-Nov 12; No Kings rally Oct 18; Marine Corps Marathon Oct 26 |
| `precip_in` | 月降水，英寸 | 同上 | 月度 |  |  |
| `dc_min_wage_change_pct` | 7 月 1 日最低工资涨幅 % | 同上，17.50→17.95 | 法规 |  |  |
| `dc_seated_diners_yoy_pct_mid_aug` | DC 餐厅入座人数同比 %（8 月联邦接管后） | OpenTable 数据，经 NRN / Fox5 报道 | 日度抽样，二手 |  |  |
| `note` | 数据缺口说明（如 10 月物价与 DC 失业率未发布） | BLS 发布状态 | — |  | October CPI and average prices not published (lapse in appropriations); September values are the latest |
| `dc_nonfarm_change_k` | DC 非农就业环比变化，千人 | 同上，按公布值相减 | 月度 |  | -17.6 |
| `dc_federal_change_k` | DC 联邦就业环比变化，千人 | 同上 | 月度 |  | -15.3 |
| `cpi_food_away_2m_change` | 外出就餐 CPI 9 月到 11 月两月变化 %（10 月缺失） | BLS CUUR0000SEFV | 全美 |  |  |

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
| 7 | July 2025 | 3.9% | 189.4 | 61.7 | 486000（22%） | summer session to Aug 16 | State Dept layoffs Jul 11; Penn Ave West works from Jul 21; Domino's 9.99 deal Jul 7-Aug 3 |
| 8 | August 2025 | 3.9% | 186.0 | 58.2 | 453000（22%） | move-in Aug 18-24; classes from Aug 25 | federal takeover of DC police and National Guard from Aug 11 |
| 9 | September 2025 | 3.7% | 185.7 | 55.1 | 501000（18%） | fall semester | Dupont deckover main works from Sep 23; McDonald's Extra Value Meals Sep 8 |
| 10 | October 2025 | 未发布 | 170.4 | 53.6 | 468000（4%） | fall break Oct 9-10 | federal shutdown Oct 1-Nov 12; No Kings rally Oct 18; Marine Corps Marathon Oct 26 |
| 11 | November 2025 | 3.7% | 170.4 | 51.0 | 448000（12%） | Thanksgiving break Nov 24-29 | shutdown ends Nov 12; food tariff exemptions Nov 13 |
| 12 | December 2025 | 4.1% | 169.8 | 52.9 | 417000（13%） | last classes Dec 8; exams Dec 12-18; winter break from Dec 19 | coldest early December since 2005; 92 DC restaurant closures in 2025 |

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
- 全区景气乘数 0.96（景气指数 1.0 → 0.96）：严寒、暴雪交通中断和冷清的就职典礼客流，抵消了游行带来的短暂人气。
- 金三角：需求乘数 0.98，人口变化 +0：市中心交通中断让办公区生意略弱；返岗令尚未视为已经到岗。
- 雾谷（GWU）：需求乘数 1.03，人口变化 +0：春季 1 月 13 日开学，校园活动部分月份恢复，不算永久迁入。
- 西端：需求乘数 0.99，人口变化 +0：就职典礼访客减少，酒店相关需求在天气影响之外再略弱。
- 法拉格特广场：需求乘数 0.97，人口变化 +0：办公核心区还承受市中心进出受阻和就职访客减少。
- 成本指数：食材包装 1.0，工资 1.0（environment_model）：1 月是本轮的基准；已报道的同比食材通胀和现行最低工资不算基准之上的新涨幅。
- 裁判公告：1 月的严寒、暴雪中断和缩水的就职人群使全区需求减少 4%。办公区另受交通中断影响；校园因 1 月 13 日开学略有恢复。联邦返岗令不视为立即到岗。临时访客和天气不改变人口。食材和工资指数保持 1 月起点，年度通胀不再重复计入。促销只给临时吸引力，不保证口碑。描述同一优惠的 spend 和 promotion 只算一次。Chipotle 的计划因质量投入低于门槛被拒。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出超值菜单并"延长营业时间"抓深夜客流（窗口写的 0–24 与现状相同）；客单价降到 10；招 3 人；质量 3 万、促销 2 万 | 价格 10，开门 00:00，关门 24:00，招人 3，质量投入 30,000，促销 20,000 | - | 通过 | 招人、投入和促销可负担且在上限内；写明的窗口就是现有的全天营业。 | 执行：价格 10，支出 50,000，员工 +3，质量 +0.0406，吸引力 +0.08（仅当月）。引擎备注：quality_delta set to 0.0406 by the town's rule for a spend of 50000 |
| Chipotle 2000 Penn 店 | 推出限时优惠抓午餐高峰并改善口碑，同时把窗口延长到 10–23；客单价降到 15.5；总额 2 万、广告 2,000（未写片区）、质量 3,000（低于 5,000 门槛）、招 2 人 | 价格 15.5，开门 10:00，关门 23:00，spend（总额） 20,000，广告 2,000，质量投入 3,000，招人 2 | 退回 2 次（钱没写用途），改了参数后送审，仍标记含糊 | 拒绝 | 质量投入 3,000 低于 5,000 的最低门槛；整份计划不能通过。 | 未执行，整份计划作废，没花钱 |
| Shake Shack 杜邦环岛店 | 推出限时新品并把晚间营业延长到凌晨 2 点吸引冬季顾客；客单价提到 21；质量投入 3 万、促销 1 万 | 价格 21，开门 10:00，关门 02:00，质量投入 30,000，促销 10,000 | - | 通过 | 跨夜窗口、投入和限时菜单促销都在营业与支出上限内。 | 执行：价格 21，支出 40,000，时间 +2 小时，营业窗口 10:00-02:00，质量 +0.0368，吸引力 +0.04（仅当月）。引擎备注：quality_delta set to 0.0368 by the town's rule for a spend of 40000 |
| CAVA 康涅狄格大道店 | 推出限时优惠提升冬季客流和口碑；客单价降到 14.5；总额 2 万 = 促销 2 万；窗口 11–22 不变 | 价格 14.5，spend（总额） 20,000，促销 20,000，开门 11:00，关门 22:00 | - | 通过 | 限时优惠在上限内；spend 与 promotion 是同一笔预算；写明的窗口不变。 | 执行：价格 14.5，支出 20,000，吸引力 +0.08（仅当月）。实扣 20,000（spend 与其他投入被视为同一笔） |
| 达美乐 K 街店 | 推出限时优惠提升销售和口碑；客单价从 27 降到 22；促销 2 万；窗口写成 10–23（比现状少 1 小时） | 价格 22，spend（总额） 20,000，促销 20,000，开门 10:00，关门 23:00 | - | 通过 | 优惠和缩短的窗口都在上限内；spend 与 promotion 是同一笔促销预算。 | 执行：价格 22，支出 20,000，时间 -1 小时，营业窗口 10:00-23:00，吸引力 +0.08（仅当月）。实扣 20,000（spend 与其他投入被视为同一笔） |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 38,407（拒 92） | 384,068 | 117,103 | 33,050 | 9,900 | 00:00-24:00 | 292.7 | 167,454 | 50,000 | 0 | +6,562 | 506,562 | 10 | 21 | 24 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 14,536 | 247,109 | 67,099 | 13,388 | 6,696 | 11:00-23:00 | 167.7 | 101,809 | 0 | 0 | +58,117 | 458,117 | 17 | 18 | 12 | 1.08 | 1.000 | - |
| Shake Shack 杜邦环岛店 | 13,761 | 288,983 | 95,193 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 117,038 | 40,000 | 0 | +1,985 | 496,985 | 21 | 23 | 16 | 1.29 | 1.000 | - |
| CAVA 康涅狄格大道店 | 17,392（拒 310） | 252,189 | 61,083 | 17,429 | 5,973 | 11:00-22:00 | 152.7 | 99,110 | 20,000 | 0 | +48,594 | 408,594 | 14.5 | 17 | 11 | 1.18 | 1.000 | - |
| 达美乐 K 街店 | 5,615（拒 1,009） | 123,528 | 35,366 | 6,881 | 2,129 | 10:00-23:00 | 88.4 | 58,058 | 20,000 | 0 | +1,093 | 173,093 | 22 | 9 | 13 | 0.95 | 0.972 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 15，01时 10，02时 9，03时 7，04时 7，05时 14，06时 41，07时 105，08时 117，09时 64，10时 43，11时 70，12时 122(3)，13时 102，14时 43，15时 31，16时 35，17时 63，18时 117，19时 110，20时 67，21时 39，22时 26，23时 20
- Chipotle 2000 Penn 店：11时 41，12时 73，13时 60，14时 25，15时 18，16时 21，17时 37，18时 69，19时 64，20时 39，21时 23，22时 15
- Shake Shack 杜邦环岛店：00时 8，01时 5，10时 22，11时 35，12时 63，13时 51，14时 22，15时 16，16时 18，17时 31，18时 59，19时 55，20时 33，21时 20，22时 13，23时 10
- CAVA 康涅狄格大道店：11时 52，12时 84(8)，13时 75，14时 32，15时 23，16时 26，17时 46，18时 84(2)，19时 81，20时 49，21时 29
- 达美乐 K 街店：10时 10(1)，11时 18，12时 21(11)，13时 21(5)，14时 11，15时 8，16时 9，17时 16，18时 21(9)，19时 21(7)，20时 17，21时 10，22时 7

全镇本月：五店客流合计 89,711 份，收入合计 1,295,877，净利合计 +116,351；居民预算 3,749,451，花在别处 2,453,574。

### 第 2 月

**环境调控**（裁判依据当月简报设定）

- 简报：February 2025（2025-02）
- 全区景气乘数 0.99（景气指数 0.96 → 0.9504）：信心下滑、就业减少和再次降雪使需求比 1 月略弱；1 月的天气惩罚不重复计。
- 金三角：需求乘数 1.04，人口变化 +0：1 月的交通中断缓解，月末办公出勤上升；空置和裁员限制了改善幅度。
- 西端：需求乘数 1.01，人口变化 +0：1 月的本地干扰略有缓解；没有证据支持酒店或居民需求额外上升。
- 法拉格特广场：需求乘数 1.05，人口变化 +0：交通中断缓解和月末返岗提振办公核心区，裁员和空置有所抵消。
- 成本指数：食材包装 1.02，工资 1.0（environment_model）：鸡蛋、牛肉、咖啡压力下，食材包装成本估计比 1 月高 2%；年度通胀不重复计；无新的工资上涨。
- 裁判公告：2 月信心更弱、就业减少、再来一场暴雪，全区需求比 1 月减 1%。办公片区因交通恢复和月末返岗略有增长，空置和裁员限制了恢复。雾谷总体平稳，课程继续但校假和轨道施工有干扰。临时出勤变化不改变人口。食材包装成本升到 1 月的 1.02，工资保持 1.00。现有窗口不算新的延长。与已列投入或促销重复的总额只算一次。Chipotle 的质量投入仍低于门槛，再次不予通过。促销只给临时吸引力。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出新早餐菜单、"延长营业时间"（窗口 0–24 与现状相同）、投入员工培训；客单价 10；招 3 人；质量 3 万、促销 2 万 | 价格 10，开门 00:00，关门 24:00，招人 3，质量投入 30,000，促销 20,000 | - | 通过 | 培训、招人和促销在上限内；写明的窗口就是现有的 24 小时。 | 执行：价格 10，支出 50,000，员工 +3，质量 +0.0406，吸引力 +0.08（仅当月）。引擎备注：quality_delta set to 0.0406 by the town's rule for a spend of 50000 |
| Chipotle 2000 Penn 店 | 推出限时优惠抓午餐高峰并改善口碑，同时把窗口延长到 10–23；客单价降到 15.5；总额 2 万、广告 2,000（未写片区）、质量 3,000（低于 5,000 门槛）、招 2 人 | 价格 15.5，开门 10:00，关门 23:00，spend（总额） 20,000，广告 2,000，质量投入 3,000，招人 2 | 退回 2 次（name the neighbourhood the advertising i），原样重交，仍标记含糊 | 拒绝 | 质量投入 3,000 仍低于 5,000 门槛，与 1 月相同。 | 未执行，整份计划作废，没花钱 |
| Shake Shack 杜邦环岛店 | 推出限时新品并"延长晚间营业"（窗口 10–2 与上月相同）吸引冬季顾客；客单价 21；质量投入 3 万、促销 1 万 | 价格 21，开门 10:00，关门 02:00，质量投入 30,000，促销 10,000 | - | 通过 | 投入和促销在上限内；凌晨 2 点关门是 1 月的窗口，不是再延长。 | 执行：价格 21，支出 40,000，质量 +0.0368，吸引力 +0.04（仅当月）。引擎备注：quality_delta set to 0.0368 by the town's rule for a spend of 40000 |
| CAVA 康涅狄格大道店 | 推出限时超值菜单并把窗口延长 1 小时到 11–23；客单价 14.5；促销 2 万 | 价格 14.5，spend（总额） 20,000，促销 20,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 延长 1 小时和超值促销在上限内；重复写的促销金额只算一次。 | 执行：价格 14.5，支出 20,000，时间 +1 小时，营业窗口 11:00-23:00，吸引力 +0.08（仅当月）。实扣 20,000（spend 与其他投入被视为同一笔） |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 与上月相同）、投入员工培训；客单价 19（上月 22）；招 2 人；总额 5 万 = 质量 3 万 + 促销 2 万 | 价格 19，spend（总额） 30,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 通过 | 招人、培训和促销在上限内；总额与培训重复只算一次；写明的营业时间不变。 | 执行：价格 19，支出 50,000，员工 +2，质量 +0.0406，吸引力 +0.08（仅当月）。实扣 50,000（spend 与其他投入被视为同一笔）。引擎备注：quality_delta set to 0.0406 by the town's rule for a spend of 50000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 39,997 | 399,975 | 133,067 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 176,837 | 50,000 | 0 | -2,879 | 503,683 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 14,338 | 243,753 | 67,099 | 13,388 | 6,696 | 11:00-23:00 | 167.7 | 101,879 | 0 | 0 | +54,692 | 512,809 | 17 | 18 | 12 | 1.08 | 1.000 | - |
| Shake Shack 杜邦环岛店 | 14,059 | 295,234 | 95,193 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 121,235 | 40,000 | 0 | +4,039 | 501,025 | 21 | 23 | 16 | 1.32 | 1.000 | - |
| CAVA 康涅狄格大道店 | 17,859（拒 288） | 258,958 | 63,371 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 103,288 | 20,000 | 0 | +48,354 | 456,948 | 14.5 | 17 | 12 | 1.18 | 1.000 | - |
| 达美乐 K 街店 | 7,380（拒 1,968） | 140,224 | 43,226 | 6,881 | 2,129 | 10:00-23:00 | 108.0 | 66,803 | 50,000 | 0 | -28,815 | 144,278 | 19 | 11 | 13 | 0.99 | 0.935 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 16，01时 11，02时 10，03时 7，04时 7，05时 15，06时 43，07时 111，08时 123，09时 68，10时 45，11时 73，12时 130，13时 106，14时 45，15时 32，16时 37，17时 65，18时 122，19时 114，20时 69，21时 41，22时 24，23时 21
- Chipotle 2000 Penn 店：11时 41，12时 72，13时 59，14时 25，15时 18，16时 20，17时 36，18时 68，19时 63，20时 39，21时 23，22时 14
- Shake Shack 杜邦环岛店：00时 8，01时 5，10时 22，11时 36，12时 64，13时 52，14时 22，15时 16，16时 18，17时 32，18时 60，19时 56，20时 34，21时 20，22时 12，23时 11
- CAVA 康涅狄格大道店：11时 52，12时 84(8)，13时 75，14时 32，15时 23，16时 26，17时 46，18时 84(2)，19时 80，20时 49，21时 29，22时 17
- 达美乐 K 街店：10时 13(3)，11时 25(0)，12时 25(20)，13时 25(11)，14时 15，15时 11，16时 13，17时 22，18时 25(17)，19时 25(14)，20时 24，21时 14，22时 8

全镇本月：五店客流合计 93,634 份，收入合计 1,338,144，净利合计 +75,392；居民预算 3,795,666，花在别处 2,457,522。

### 第 3 月

**环境调控**（裁判依据当月简报设定）

- 简报：March 2025（2025-03）
- 全区景气乘数 1.03（景气指数 0.9504 → 0.9789）：暖和的天气、雪后恢复和樱花访客盖过了信心的疲软；地铁的同比增长不是当月增量。
- 杜邦环岛：需求乘数 1.02，人口变化 +0：步行餐饮和访客活动在全区恢复之外略有受益。
- 金三角：需求乘数 1.025，人口变化 +0：更多联邦机构返岗，工作日出勤比 2 月的部分恢复更强。
- 雾谷（GWU）：需求乘数 0.99，人口变化 +0：国务院返岗部分抵消了春假和新开 Panda Express 的竞争。
- 西端：需求乘数 1.015，人口变化 +0：酒店和周边访客活动带来小幅额外提升。
- 法拉格特广场：需求乘数 1.03，人口变化 +0：更多联邦机构返岗支撑办公核心区的工作日用餐。
- 成本指数：食材包装 1.04，工资 1.0（environment_model）：鸡蛋、牛肉、咖啡和包装压力下食材包装从 1.02 再升；年度通胀不重复；无新的本地工资上涨。
- 裁判公告：3 月异常温暖、交通恢复和月末樱花访客支撑全区需求回升 3%，信心疲软有所抵消。办公区因更多联邦人员到岗受益。雾谷的增长被春假和新竞争者抵消；杜邦环岛和西端受益于访客和户外活动。临时出勤不改变人口。食材包装成本升到 1.04，工资 1.00。麦当劳计划超支被拒。Chipotle 的质量投入达到门槛。总额不与分项重复计。写明的窗口与现状相同时，"延长"的说法不算数。促销只给临时吸引力。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出新早餐菜单、"延长营业时间"（窗口 0–24 与现状相同）、投入员工培训；客单价 10；招 3 人；质量 3 万、促销 2 万 | 价格 10，招人 3，质量投入 50,000，促销 20,000，开门 00:00，关门 24:00 | - | 拒绝 | 质量投入与促销合计 70,000，超过每月 60,000 的支出上限。 | 未执行，整份计划作废，没花钱 |
| Chipotle 2000 Penn 店 | 推出限时优惠抓午餐高峰并改善口碑，同时把窗口延长到 10–23；客单价降到 15.5；总额 2 万、广告 2,000（未写片区）、质量 3,000（低于 5,000 门槛）、招 2 人 | 价格 15.5，开门 10:00，关门 23:00，spend（总额） 20,000，广告 2,000，质量投入 5,000，招人 2 | 退回 2 次（name the neighbourhood the advertising i），原样重交，仍标记含糊 | 通过 | 改后的质量投入达到门槛，招人、营业时间和总支出都合规。 | 执行：价格 15.5，支出 20,000，时间 +1 小时，营业窗口 10:00-23:00，员工 +2，质量 +0.0243，吸引力 +0.06（仅当月），广告 2,000 投全区。实扣 22,000，比参数合计 7,000 多 15,000（裁判补的金额）。引擎备注：quality_delta set to 0.0243 by the town's rule for a spend of 20000 |
| Shake Shack 杜邦环岛店 | 推出限时新品并"延长晚间营业"（窗口 10–2 与上月相同）吸引冬季顾客；客单价 21；质量投入 3 万、促销 1 万 | 价格 21，质量投入 40,000，吸引力 0.04，开门 10:00，关门 02:00 | - | 通过 | 投入和限时菜单促销合规；写明的窗口已是现状。 | 执行：价格 21，支出 40,000，质量 +0.0368。引擎备注：attractiveness_adjustment dropped: no basis in the plan text or parameters；quality_delta set to 0.0368 by the town's rule for a spend of 40000 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，促销 20,000，质量投入 10,000，开门 11:00，关门 23:00，时间 +1，吸引力 0.08 | - | 通过 | 培训和促销在写明的总额内；写明的窗口保持现有时间，不再加 1 小时。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000（spend 与其他投入被视为同一笔）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 与上月相同）、投入员工培训；客单价 19（上月 22）；招 2 人；总额 5 万 = 质量 3 万 + 促销 2 万 | 价格 19，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 通过 | 招人与培训加促销的支出合规；写明的价格和营业时间不变。 | 执行：价格 19，支出 50,000，员工 +2，质量 +0.0406，吸引力 +0.08（仅当月）。实扣 50,000（spend 与其他投入被视为同一笔）。引擎备注：quality_delta set to 0.0406 by the town's rule for a spend of 50000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 38,495 | 384,947 | 133,067 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 172,549 | 0 | 0 | +36,382 | 540,065 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 20,342（拒 259） | 315,298 | 78,592 | 13,388 | 7,254 | 10:00-23:00 | 196.4 | 133,661 | 22,000 | 2,000 | +60,403 | 573,212 | 15.5 | 20 | 13 | 1.10 | 1.000 | 杜邦环岛 0.85→0.85；金三角 0.90→0.90；雾谷（GWU） 0.97→0.97；西端 0.90→0.90；法拉格特广场 0.88→0.88 |
| Shake Shack 杜邦环岛店 | 14,347 | 301,279 | 95,193 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 125,417 | 40,000 | 0 | +5,903 | 506,928 | 21 | 23 | 16 | 1.36 | 1.000 | - |
| CAVA 康涅狄格大道店 | 18,632（拒 665） | 270,168 | 63,371 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 109,342 | 30,000 | 0 | +43,510 | 500,458 | 14.5 | 17 | 12 | 1.21 | 0.998 | - |
| 达美乐 K 街店 | 8,105（拒 1,478） | 154,001 | 51,085 | 6,881 | 2,129 | 10:00-23:00 | 127.7 | 74,352 | 50,000 | 0 | -30,446 | 113,832 | 19 | 13 | 13 | 1.03 | 0.924 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 16，01时 11，02时 10，03时 7，04时 7，05时 14，06时 42，07时 109，08时 121，09时 66，10时 39，11时 70，12时 124，13时 101，14时 43，15时 31，16时 35，17时 62，18时 117，19时 109，20时 66，21时 39，22时 23，23时 21
- Chipotle 2000 Penn 店：10时 31，11时 56，12时 92(7)，13时 81，14时 34，15时 25，16时 28，17时 50，18时 92(1)，19时 87，20时 53，21时 31，22时 19
- Shake Shack 杜邦环岛店：00时 8，01时 6，10时 21，11时 37，12时 66，13时 53，14时 23，15时 16，16时 18，17时 33，18时 62，19时 57，20时 35，21时 21，22时 12，23时 11
- CAVA 康涅狄格大道店：11时 55，12时 84(13)，13时 79，14时 34，15时 24，16时 27，17时 49，18时 84(7)，19时 84(1)，20时 52，21时 30，22时 18
- 达美乐 K 街店：10时 14，11时 26，12时 30(17)，13时 30(8)，14时 16，15时 12，16时 13，17时 23，18时 30(14)，19时 30(11)，20时 25，21时 14，22时 9

全镇本月：五店客流合计 99,921 份，收入合计 1,425,693，净利合计 +115,751；居民预算 3,969,446，花在别处 2,543,752。

### 第 4 月

**环境调控**（裁判依据当月简报设定）

- 简报：April 2025（2025-04）
- 全区景气乘数 1.0（景气指数 0.9789 → 0.9789）：4 月的活动、干燥天气和旺盛的地铁客流抵消了信心和就业的恶化；3 月的恢复不重复计。
- 杜邦环岛：需求乘数 1.01，人口变化 +0：干燥的春季天气和 4 月访客使户外和周末生意比 3 月略强。
- 雾谷（GWU）：需求乘数 1.02，人口变化 +0：整月上课扭转了 3 月春假的拖累；4 月 28 日结课，大学预算削减压低乐观情绪。
- 西端：需求乘数 1.01，人口变化 +0：4 月的节庆访客对酒店和社区餐饮比 3 月略有支撑。
- 成本指数：食材包装 1.05，工资 1.0（environment_model）：关税以及居高的牛肉、咖啡价格带来小幅压力，鸡蛋回落有所缓和；无新的本地工资上涨。
- 裁判公告：4 月的节庆和集会人群、干燥天气和旺盛地铁客流抵消了信心疲软和联邦就业减少，全区需求与 3 月基本持平。片区调整不大：校园春假后恢复，访客支撑杜邦环岛和西端。临时人群不改变人口。关税和食材压力下食材包装成本升到 1.05，工资 1.00。麦当劳再次超支被拒。写明的窗口为准，保持现状不算延长。总额只算一次。促销只在成本可辨时给临时吸引力，Shake Shack 没有预算的吸引力参数不采用。质量投入不保证口碑。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出限时早餐菜单、"延长营业时间"（窗口却写成 6–23，比全天少 7 小时）、投入员工培训；客单价 10；招 3 人；质量 5 万 + 促销 2 万 = 7 万（超 6 万上限） | 价格 10，招人 3，开门 06:00，关门 23:00，质量投入 50,000，促销 20,000 | - | 拒绝 | 质量投入与促销合计 70,000，超过 60,000 的支出上限。 | 未执行，整份计划作废，没花钱 |
| Chipotle 2000 Penn 店 | 降低客单价（15.5 不变）、"延长营业时间"（窗口 10–23 与现状相同）、招 2 人、质量投入 5,000、广告 2,000（未写片区）、午餐促销；总额 2 万 | 价格 15.5，招人 2，开门 10:00，关门 23:00，质量投入 5,000，广告 2,000，spend（总额） 20,000 | 退回 2 次（name the neighbourhood the advertising i），原样重交，仍标记含糊 | 通过 | 总预算覆盖质量改进、广告和午餐优惠；加人可负担；写明的营业时间已是现状。 | 执行：价格 15.5，支出 18,000，员工 +2，质量 +0.0226，吸引力 +0.05（仅当月），广告 2,000 投雾谷（GWU）。实扣 20,000，比参数合计 7,000 多 13,000（裁判补的金额）。引擎备注：quality_delta set to 0.0226 by the town's rule for a spend of 18000 |
| Shake Shack 杜邦环岛店 | 推出限时新品并"延长晚间营业"（窗口 10–2 与现状相同）吸引春夏顾客；客单价 21；质量投入 4 万；另写了一个无预算的吸引力参数 0.04 | 价格 21，质量投入 40,000，开门 10:00，关门 02:00，吸引力 0.04 | - | 通过 | 质量投入有效；现有跨夜营业不变；没有单独列预算的促销，所以不给临时吸引力。 | 执行：价格 21，支出 40,000，质量 +0.0368。引擎备注：quality_delta set to 0.0368 by the town's rule for a spend of 40000 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，质量投入 10,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 预算支持培训和菜单促销；写明的关门时间已是现状。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000，比参数合计 10,000 多 20,000（裁判补的金额）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 与上月相同）、投入员工培训；客单价 19（上月 22）；招 2 人；总额 5 万 = 质量 3 万 + 促销 2 万 | 价格 19，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 通过 | 分项投入与总额一致，现金允许招人；写明的窗口不变。 | 执行：价格 19，支出 50,000，员工 +2，质量 +0.0406，吸引力 +0.08（仅当月）。实扣 50,000（spend 与其他投入被视为同一笔）。引擎备注：quality_delta set to 0.0406 by the town's rule for a spend of 50000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 38,528 | 385,276 | 133,067 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 173,875 | 0 | 0 | +35,384 | 575,449 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 20,906 | 324,043 | 86,451 | 13,388 | 7,254 | 10:00-23:00 | 216.1 | 138,334 | 20,000 | 2,000 | +58,616 | 631,828 | 15.5 | 22 | 13 | 1.13 | 1.000 | 杜邦环岛 0.85→0.85；金三角 0.90→0.90；雾谷（GWU） 0.97→0.97；西端 0.90→0.90；法拉格特广场 0.88→0.88 |
| Shake Shack 杜邦环岛店 | 14,719 | 309,104 | 95,193 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 129,546 | 40,000 | 0 | +9,599 | 516,526 | 21 | 23 | 16 | 1.40 | 1.000 | - |
| CAVA 康涅狄格大道店 | 18,883（拒 851） | 273,797 | 63,371 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 111,613 | 30,000 | 0 | +44,868 | 545,326 | 14.5 | 17 | 12 | 1.24 | 0.995 | - |
| 达美乐 K 街店 | 8,775（拒 1,067） | 166,730 | 58,944 | 6,881 | 2,129 | 10:00-23:00 | 147.3 | 81,031 | 50,000 | 0 | -32,255 | 81,577 | 19 | 15 | 13 | 1.07 | 0.926 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 16，01时 11，02时 10，03时 7，04时 7，05时 15，06时 42，07时 109，08时 121，09时 67，10时 39，11时 70，12时 124，13时 101，14时 43，15时 31，16时 35，17时 62，18时 117，19时 109，20时 66，21时 39，22时 23，23时 21
- Chipotle 2000 Penn 店：10时 31，11时 57，12时 101，13时 82，14时 35，15时 25，16时 28，17时 50，18时 95，19时 88，20时 54，21时 32，22时 19
- Shake Shack 杜邦环岛店：00时 9，01时 6，10时 21，11时 38，12时 67，13时 55，14时 23，15时 17，16时 19，17时 34，18时 63，19时 59，20时 36，21时 21，22时 13，23时 11
- CAVA 康涅狄格大道店：11时 56，12时 84(16)，13时 81，14时 34，15时 25，16时 28，17时 50，18时 84(9)，19时 84(3)，20时 53，21时 31，22时 19
- 达美乐 K 街店：10时 15，11时 27，12时 34(13)，13时 34(4)，14时 16，15时 12，16时 13，17时 24，18时 34(10)，19时 34(7)，20时 25，21时 15，22时 9

全镇本月：五店客流合计 101,811 份，收入合计 1,458,950，净利合计 +116,211；居民预算 3,999,538，花在别处 2,540,588。

### 第 5 月

**环境调控**（裁判依据当月简报设定）

- 简报：May 2025（2025-05）
- 全区景气乘数 0.99（景气指数 0.9789 → 0.9691）：暴雨、信心疲软和就业减少略盖过访客支撑；地铁的同比强势不再作为新增量。
- 杜邦环岛：需求乘数 1.02，人口变化 +0：WorldPride 开幕带来 4 月之外的额外活动，被潮湿天气削弱。
- 金三角：需求乘数 0.99，人口变化 +0：就业疲软略减办公区生意；不再加新的返岗提振。
- 雾谷（GWU）：需求乘数 0.95，人口变化 +0：期末和毕业典礼支撑月初生意，之后的暑期校园冷清使需求低于 4 月。
- 法拉格特广场：需求乘数 0.99，人口变化 +0：就业疲软略减办公需求；4 月集会的临时活动不重复。
- 成本指数：食材包装 1.05，工资 1.0（environment_model）：保持 4 月的成本水平：食材仍高，关税略有缓和；无新的本地工资上涨。
- 裁判公告：5 月需求略软：暴雨、信心疲软和就业减少盖过访客与地铁的支撑。WorldPride 支撑杜邦环岛和酒店；毕业访客部分抵消随后的校园冷清。4 月的节庆提振不重复。临时出勤不改变人口。食材包装保持 1.05，工资 1.00。麦当劳超支被拒，其余计划在预算内通过。写明的窗口保持现状而非延长。总额含分项不另加。Shake Shack 没有预算的促销不给提振。培训和设备投入提升质量，不保证口碑。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出限时早餐菜单、"延长营业时间"（窗口却写成 6–23，比全天少 7 小时）、投入员工培训；客单价 10；招 3 人；质量 5 万 + 促销 2 万 = 7 万（超 6 万上限） | 价格 10，开门 06:00，关门 23:00，招人 3，质量投入 50,000，促销 20,000 | - | 拒绝 | 质量投入与促销合计 70,000，超过 60,000 上限。 | 未执行，整份计划作废，没花钱 |
| Chipotle 2000 Penn 店 | 推出限时午餐促销、质量投入 5,000、"延长营业时间"（窗口 10–23 与现状相同）；客单价 15.5；招 2 人；总额 1.1 万至 1.8 万 | 价格 15.5，spend（总额） 18,000，招人 2，质量投入 5,000，广告 2,000，开门 10:00，关门 23:00 | 退回 2 次（name the neighbourhood the advertising i），原样重交，仍标记含糊 | 通过 | 写明的预算覆盖质量、广告和午餐优惠；招人合规；写明的营业时间已是现状。 | 执行：价格 15.5，支出 16,000，员工 +2，质量 +0.0207，吸引力 +0.04（仅当月），广告 2,000 投雾谷（GWU）。实扣 18,000，比参数合计 7,000 多 11,000（裁判补的金额）。引擎备注：quality_delta set to 0.0207 by the town's rule for a spend of 16000 |
| Shake Shack 杜邦环岛店 | 推出限时新品并"延长晚间营业"（窗口 10–2 与现状相同）吸引春夏顾客；客单价 21；质量投入 4 万；另写了一个无预算的吸引力参数 0.04 | 价格 21，质量投入 40,000，开门 10:00，关门 02:00，吸引力 0.04 | - | 通过 | 质量投入可负担；营业时间已是现状；没有单独的促销预算，不给吸引力调整。 | 执行：价格 21，支出 40,000，质量 +0.0368。引擎备注：quality_delta set to 0.0368 by the town's rule for a spend of 40000 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，质量投入 10,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 培训和促销在写明的总额内；写明的窗口保持现有时间。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000，比参数合计 10,000 多 20,000（裁判补的金额）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 与上月相同）、投入员工培训；客单价 19（上月 22）；招 2 人；总额 5 万 = 质量 3 万 + 促销 2 万 | 价格 19，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 通过 | 投入加促销在预算和现金内；招人合规；营业时间不变。 | 执行：价格 19，支出 50,000，员工 +2，质量 +0.0406，吸引力 +0.08（仅当月）。实扣 50,000（spend 与其他投入被视为同一笔）。引擎备注：quality_delta set to 0.0406 by the town's rule for a spend of 50000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 37,485 | 374,849 | 133,067 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 169,169 | 0 | 0 | +29,663 | 605,112 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 20,240 | 313,717 | 94,310 | 13,388 | 7,254 | 10:00-23:00 | 235.7 | 133,926 | 18,000 | 2,000 | +46,839 | 678,667 | 15.5 | 24 | 13 | 1.15 | 1.000 | 杜邦环岛 0.85→0.85；金三角 0.90→0.90；雾谷（GWU） 0.97→0.98；西端 0.90→0.90；法拉格特广场 0.88→0.88 |
| Shake Shack 杜邦环岛店 | 14,379 | 301,956 | 95,193 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 126,550 | 40,000 | 0 | +5,446 | 521,973 | 21 | 23 | 16 | 1.40（到顶） | 1.000 | - |
| CAVA 康涅狄格大道店 | 18,839（拒 818） | 273,164 | 63,371 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 111,355 | 30,000 | 0 | +44,493 | 589,818 | 14.5 | 17 | 12 | 1.27 | 0.993 | - |
| 达美乐 K 街店 | 9,367（拒 568） | 177,967 | 66,803 | 6,881 | 2,129 | 10:00-23:00 | 167.0 | 86,492 | 50,000 | 0 | -34,339 | 47,238 | 19 | 17 | 13 | 1.11 | 0.938 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 15，01时 10，02时 9，03时 7，04时 7，05时 14，06时 41，07时 107，08时 118，09时 65，10时 38，11时 68，12时 121，13时 98，14时 41，15时 30，16时 34，17时 60，18时 113，19时 106，20时 64，21时 38，22时 23，23时 21
- Chipotle 2000 Penn 店：10时 30，11时 55，12时 98，13时 79，14时 34，15时 24，16时 27，17时 49，18时 92，19时 86，20时 52，21时 31，22时 18
- Shake Shack 杜邦环岛店：00时 8，01时 6，10时 21，11时 37，12时 66，13时 53，14时 23，15时 16，16时 18，17时 33，18时 62，19时 58，20时 35，21时 21，22时 12，23时 11
- CAVA 康涅狄格大道店：11时 56，12时 84(15)，13时 81，14时 34，15时 25，16时 28，17时 50，18时 84(9)，19时 84(3)，20时 53，21时 31，22时 19
- 达美乐 K 街店：10时 15，11时 27，12时 39(9)，13时 39(0)，14时 16，15时 12，16时 13，17时 24，18时 39(6)，19时 39(3)，20时 25，21时 15，22时 9

全镇本月：五店客流合计 100,309 份，收入合计 1,441,653，净利合计 +92,103；居民预算 3,901,538，花在别处 2,459,884。

### 第 6 月

**环境调控**（裁判依据当月简报设定）

- 简报：June 2025（2025-06）
- 全区景气乘数 1.01（景气指数 0.9691 → 0.9788）：信心回升和 6 月访客略盖过高温、降雨和就业疲软；地铁的持续强势不整体重复计。
- 杜邦环岛：需求乘数 1.02，人口变化 +0：WorldPride 在 5 月之上的增量人群盖过了短暂的安全事件和月末施工进场。
- 雾谷（GWU）：需求乘数 0.96，人口变化 +0：完全进入暑期课程、毕业访客结束，校园需求比 5 月再降。
- 西端：需求乘数 1.01，人口变化 +0：6 月活动相关的酒店客流在 5 月之上略有支撑。
- 成本指数：食材包装 1.06，工资 1.0（environment_model）：食材和包装压力支持成本从 1.05 小幅上调；6 月没有适用的工资上涨。
- 裁判公告：6 月需求略有改善：信心回升和访客活动抵消了潮湿、高温和就业疲软。WorldPride 在 5 月之上略有支撑，尤其杜邦环岛，但出席低于预期。暑期课程使校园生意再降；月末施工略抵消杜邦的活动收益。临时访客不改变人口。食材包装升到 1.06，工资 1.00。麦当劳超支；达美乐支出超过现金且现金低于招人门槛，两份计划被拒。其余计划保持写明的窗口。Chipotle 的总预算覆盖质量、广告和促销。Shake Shack 的质量投入通过，不给无预算的促销提振。行业涨价消息不改变各店自己提交的价格。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出限时早餐菜单、"延长营业时间"（窗口却写成 6–23，比全天少 7 小时）、投入员工培训；客单价 10；招 3 人；质量 5 万 + 促销 2 万 = 7 万（超 6 万上限） | 价格 10，开门 06:00，关门 23:00，招人 3，质量投入 50,000，促销 20,000 | - | 拒绝 | 质量投入与促销合计 70,000，超过 60,000 上限。 | 未执行，整份计划作废，没花钱 |
| Chipotle 2000 Penn 店 | 推出限时午餐促销、质量投入 5,000、"延长营业时间"（窗口 10–23 与现状相同）；客单价 15.5；招 2 人；总额 1.1 万至 1.8 万 | 价格 15.5，spend（总额） 16,000，招人 2，质量投入 5,000，开门 10:00，关门 23:00 | - | 通过 | 计划可负担；总预算含质量、少量广告和促销；写明的营业时间保持现状。 | 执行：价格 15.5，支出 11,000，员工 +2，质量 +0.0153，吸引力 +0.024（仅当月）。实扣 11,000，比参数合计 5,000 多 6,000（裁判补的金额）。引擎备注：advertising dropped: no basis in the plan text or parameters；quality_delta set to 0.0153 by the town's rule for a spend of 11000 |
| Shake Shack 杜邦环岛店 | 推出限时新品并"延长晚间营业"（窗口 10–2 与现状相同）吸引春夏顾客；客单价 21；质量投入 4 万；另写了一个无预算的吸引力参数 0.04 | 价格 21，质量投入 40,000，开门 10:00，关门 02:00，吸引力 0.04 | - | 通过 | 质量支出允许；跨夜窗口不变；没有单独促销预算，不给临时调整。 | 执行：价格 21，支出 40,000，质量 +0.0368。引擎备注：quality_delta set to 0.0368 by the town's rule for a spend of 40000 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，质量投入 10,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 总预算覆盖培训和促销且在上限内；写明的营业时间保持当前窗口。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000，比参数合计 10,000 多 20,000（裁判补的金额）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 与上月相同）、投入员工培训；客单价 19（上月 22）；招 2 人；总额 5 万 = 质量 3 万 + 促销 2 万 | 价格 19，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 拒绝 | 支出超过可用现金，而且招人要求现金高于 50,000。 | 未执行，整份计划作废，没花钱 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 37,759 | 377,585 | 133,067 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 171,560 | 0 | 0 | +30,009 | 635,122 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 20,126 | 311,957 | 102,170 | 13,388 | 7,254 | 10:00-23:00 | 255.4 | 134,104 | 11,000 | 0 | +44,041 | 722,708 | 15.5 | 26 | 13 | 1.16 | 1.000 | 杜邦环岛 0.85→0.85；金三角 0.90→0.90；雾谷（GWU） 0.98→0.97；西端 0.90→0.90；法拉格特广场 0.88→0.88 |
| Shake Shack 杜邦环岛店 | 14,529 | 305,112 | 95,193 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 128,733 | 40,000 | 0 | +6,420 | 528,392 | 21 | 23 | 16 | 1.40 | 1.000 | - |
| CAVA 康涅狄格大道店 | 19,214（拒 1,097） | 278,606 | 63,371 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 114,390 | 30,000 | 0 | +46,900 | 636,719 | 14.5 | 17 | 12 | 1.31 | 0.989 | - |
| 达美乐 K 街店 | 9,057（拒 342） | 172,077 | 66,803 | 6,881 | 2,129 | 10:00-23:00 | 167.0 | 84,180 | 0 | 0 | +12,083 | 59,322 | 19 | 17 | 13 | 1.11 | 0.951 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 16，01时 10，02时 10，03时 7，04时 7，05时 14，06时 42，07时 107，08时 119，09时 66，10时 38，11时 68，12时 122，13时 99，14时 42，15时 30，16时 34，17时 61，18时 114，19时 106，20时 65，21时 38，22时 23，23时 21
- Chipotle 2000 Penn 店：10时 30，11时 55，12时 97，13时 79，14时 33，15时 24，16时 27，17时 49，18时 91，19时 85，20时 52，21时 30，22时 18
- Shake Shack 杜邦环岛店：00时 8，01时 6，10时 21，11时 37，12时 66，13时 54，14时 23，15时 17，16时 19，17时 33，18时 62，19时 58，20时 35，21时 21，22时 12，23时 11
- CAVA 康涅狄格大道店：11时 58，12时 84(19)，13时 83，14时 35，15时 26，16时 29，17时 51，18时 84(12)，19时 84(6)，20时 55，21时 32，22时 19
- 达美乐 K 街店：10时 14，11时 26，12时 39(7)，13时 37，14时 16，15时 11，16时 13，17时 23，18时 39(4)，19时 39(1)，20时 24，21时 14，22时 9

全镇本月：五店客流合计 100,685 份，收入合计 1,445,338，净利合计 +139,453；居民预算 3,919,767，花在别处 2,474,429。

### 第 7 月

**环境调控**（裁判依据当月简报设定）

- 简报：July 2025（2025-07）
- 全区景气乘数 0.99（景气指数 0.9788 → 0.969）：高温、洪水和就业疲软略盖过假日访客和地铁支撑；地铁同比增长不整体重复计。
- 杜邦环岛：需求乘数 0.94，人口变化 +0：WorldPride 的临时访客提振结束；既有施工干扰持续但不重复扣减。
- 金三角：需求乘数 0.99，人口变化 +0：7 月 21 日开工的 Pennsylvania Avenue 施工略妨碍南侧办公街区的通行。
- 雾谷（GWU）：需求乘数 0.97，人口变化 -250：国务院裁员按保守的本地份额减少用餐人口；店前新围挡和短暂的地铁中断减少通行。暑期课程继续。
- 西端：需求乘数 0.98，人口变化 +0：6 月活动带来的酒店需求退去，独立日访客部分缓冲。
- 法拉格特广场：需求乘数 0.99，人口变化 +0：独立日办公室关门略减工作日生意，假日访客部分抵消。
- 成本指数：食材包装 1.06，工资 1.026（environment_model）：保持上月的食材包装水平：同比价格不构成又一次月度上调。计入 7 月 2.6% 的最低工资上涨。
- 裁判公告：7 月需求略软：高温、洪水和就业疲软抵消假日访客和地铁支撑。6 月的 WorldPride 提振结束，杜邦环岛尤甚。雾谷面对国务院裁员和新的 Pennsylvania Avenue 施工；暑期状况持续但不再扣减。雾谷用餐人口的小幅减少反映失去的到岗人数，不是全部裁员。食材保持 1.06，工资因最低工资上调升到 1.026。麦当劳超支被拒，其余计划在预算内通过。写明的窗口保持现状。Chipotle 的预算用于质量和午餐促销，没写广告。Shake Shack 不给无预算的促销提振。达美乐现金回到招人门槛之上，可执行其措施。行业优惠不自动改变提交的价格。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出限时早餐菜单、"延长营业时间"（窗口却写成 6–23，比全天少 7 小时）、投入员工培训；客单价 10；招 3 人；质量 5 万 + 促销 2 万 = 7 万（超 6 万上限） | 价格 10，开门 06:00，关门 23:00，招人 3，质量投入 50,000，促销 20,000 | - | 拒绝 | 质量投入与促销合计超过 60,000 上限。 | 未执行，整份计划作废，没花钱 |
| Chipotle 2000 Penn 店 | 推出限时午餐促销、质量投入 5,000、"延长营业时间"（窗口 10–23 与现状相同）；客单价 15.5；招 2 人；总额 1.1 万至 1.8 万 | 价格 15.5，spend（总额） 11,000，招人 2，质量投入 5,000，开门 10:00，关门 23:00 | - | 通过 | 写明的预算覆盖质量工作和小额午餐促销；招人可负担。 | 执行：价格 15.5，支出 11,000，员工 +2，质量 +0.0153，吸引力 +0.03（仅当月）。实扣 11,000，比参数合计 5,000 多 6,000（裁判补的金额）。引擎备注：quality_delta set to 0.0153 by the town's rule for a spend of 11000 |
| Shake Shack 杜邦环岛店 | 推出限时新品并"延长晚间营业"（窗口 10–2 与现状相同）吸引春夏顾客；客单价 21；质量投入 4 万；另写了一个无预算的吸引力参数 0.04 | 价格 21，质量投入 40,000，开门 10:00，关门 02:00，吸引力 0.04 | - | 通过 | 质量支出可负担；现有跨夜窗口不变；没有单独列预算的促销。 | 执行：价格 21，支出 40,000，质量 +0.0368。引擎备注：quality_delta set to 0.0368 by the town's rule for a spend of 40000 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，质量投入 10,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 培训和促销在总预算内；写明的窗口保持现有时间。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000，比参数合计 10,000 多 20,000（裁判补的金额）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 与上月相同）、投入员工培训；客单价 19（上月 22）；招 2 人；总额 5 万 = 质量 3 万 + 促销 2 万 | 价格 18.5，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 通过 | 现金已回到招人门槛之上，并覆盖培训加促销的预算。 | 执行：价格 18.5，支出 50,000，员工 +2，质量 +0.0406，吸引力 +0.08（仅当月）。实扣 50,000（spend 与其他投入被视为同一笔）。引擎备注：quality_delta set to 0.0406 by the town's rule for a spend of 50000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 36,224 | 362,238 | 136,526 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 164,586 | 0 | 0 | +18,175 | 653,297 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 19,430 | 301,163 | 112,890 | 13,388 | 7,254 | 10:00-23:00 | 275.0 | 129,464 | 11,000 | 0 | +27,167 | 749,875 | 15.5 | 28 | 13 | 1.18 | 1.000 | 杜邦环岛 0.85→0.85；金三角 0.90→0.90；雾谷（GWU） 0.97→0.97；西端 0.90→0.90；法拉格特广场 0.88→0.88 |
| Shake Shack 杜邦环岛店 | 13,835 | 290,533 | 97,668 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 122,582 | 40,000 | 0 | -4,484 | 523,909 | 21 | 23 | 16 | 1.40 | 1.000 | - |
| CAVA 康涅狄格大道店 | 18,870（拒 841） | 273,615 | 65,019 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 112,341 | 30,000 | 0 | +42,311 | 679,029 | 14.5 | 17 | 12 | 1.34 | 0.988 | - |
| 达美乐 K 街店 | 10,297（拒 503） | 190,499 | 76,604 | 6,881 | 2,129 | 10:00-23:00 | 186.6 | 93,192 | 50,000 | 0 | -38,307 | 21,014 | 18.5 | 19 | 13 | 1.15 | 0.959 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 15，01时 10，02时 9，03时 7，04时 7，05时 14，06时 40，07时 104，08时 115，09时 63，10时 37，11时 65，12时 116，13时 94，14时 40，15时 29，16时 33，17时 58，18时 109，19时 102，20时 62，21时 36，22时 22，23时 20
- Chipotle 2000 Penn 店：10时 29，11时 53，12时 94，13时 76，14时 32，15时 23，16时 26，17时 47，18时 88，19时 82，20时 50，21时 29，22时 18
- Shake Shack 杜邦环岛店：00时 8，01时 5，10时 20，11时 36，12时 63，13时 51，14时 22，15时 16，16时 18，17时 32，18时 59，19时 55，20时 34，21时 20，22时 12，23时 11
- CAVA 康涅狄格大道店：11时 56，12时 84(16)，13时 81，14时 34，15时 25，16时 28，17时 50，18时 84(9)，19时 84(3)，20时 53，21时 31，22时 19
- 达美乐 K 街店：10时 16，11时 29，12时 43(9)，13时 42，14时 18，15时 13，16时 15，17时 26，18时 43(6)，19时 43(2)，20时 28，21时 16，22时 10

全镇本月：五店客流合计 98,656 份，收入合计 1,418,048，净利合计 +44,863；居民预算 3,783,029，花在别处 2,364,981。

### 第 8 月

**环境调控**（裁判依据当月简报设定）

- 简报：August 2025（2025-08）
- 全区景气乘数 0.98（景气指数 0.969 → 0.9496）：市中心的扰动和就业疲软盖过天气改善和地铁支撑；正餐订位的下降不等于快餐客流的降幅。
- 雾谷（GWU）：需求乘数 1.05，人口变化 +300：月末入住和开学恢复部分校园人流；校内竞争者重开削弱了需求提升。既有施工不重复扣减。
- 法拉格特广场：需求乘数 0.98，人口变化 +0：靠近白宫和市中心部署，在全区下滑之外再添小幅扰动。
- 成本指数：食材包装 1.08，工资 1.026（environment_model）：食材和新关税压力使食材包装成本小幅上调；7 月的工资上涨保持，不再加。
- 裁判公告：8 月需求略弱：市中心扰动和就业减少盖过凉爽干燥的天气和地铁支撑。正餐订位的下降不直接套用到快餐。法拉格特广场另受本地扰动；8 月末大学返校提振雾谷，校内竞争部分抵消。既有施工不重复扣减。食材包装升到 1.08，工资保持 1.026。麦当劳超支；达美乐资金不足且低于招人门槛，两份被拒。其余通过，写明的窗口保持现状，包括 Shake Shack 的跨夜窗口。质量投入不给无预算的促销提振。行业涨价消息不改变提交的价格。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出限时早餐菜单、"延长营业时间"（窗口却写成 6–23，比全天少 7 小时）、投入员工培训；客单价 10；招 3 人；质量 5 万 + 促销 2 万 = 7 万（超 6 万上限） | 价格 10，招人 3，开门 06:00，关门 23:00，质量投入 50,000，促销 20,000 | - | 拒绝 | 投入与促销合计 70,000，超过 60,000 上限。 | 未执行，整份计划作废，没花钱 |
| Chipotle 2000 Penn 店 | 推出限时午餐促销、质量投入 5,000、"延长营业时间"（窗口 10–23 与现状相同）；客单价 15.5；招 2 人；总额 1.1 万至 1.8 万 | 价格 15.5，spend（总额） 11,000，招人 2，质量投入 5,000，开门 10:00，关门 23:00 | - | 通过 | 写明的预算支持质量工作和小额午餐促销；招人合规；窗口不变。 | 执行：价格 15.5，支出 11,000，员工 +2，质量 +0.0153，吸引力 +0.03（仅当月）。实扣 11,000，比参数合计 5,000 多 6,000（裁判补的金额）。引擎备注：quality_delta set to 0.0153 by the town's rule for a spend of 11000 |
| Shake Shack 杜邦环岛店 | 推出限时新品并"延长晚间营业"（窗口 10–2 与现状相同）吸引春夏顾客；客单价 21；质量投入 4 万；另写了一个无预算的吸引力参数 0.04 | 价格 21，质量投入 40,000，开门 10:00，关门 02:00，吸引力 0.04 | - | 通过 | 质量投入有资金；跨夜窗口不变；没有单独促销资金，不给额外吸引力。 | 执行：价格 21，支出 40,000，质量 +0.0368。引擎备注：quality_delta set to 0.0368 by the town's rule for a spend of 40000 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，质量投入 10,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 预算覆盖员工培训和限时促销；写明的窗口与现状相同。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000，比参数合计 10,000 多 20,000（裁判补的金额）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 与上月相同）、投入员工培训；客单价 19（上月 22）；招 2 人；总额 5 万 = 质量 3 万 + 促销 2 万 | 价格 18.5，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 拒绝 | 支出超过可用现金，招人要求现金高于 50,000。 | 未执行，整份计划作废，没花钱 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 35,744 | 357,444 | 136,526 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 164,596 | 0 | 0 | +13,372 | 666,669 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 19,767 | 306,389 | 120,953 | 13,388 | 7,254 | 10:00-23:00 | 294.7 | 133,536 | 11,000 | 0 | +20,257 | 770,132 | 15.5 | 30 | 13 | 1.19 | 1.000 | 杜邦环岛 0.85→0.85；金三角 0.90→0.90；雾谷（GWU） 0.97→0.97；西端 0.90→0.90；法拉格特广场 0.88→0.88 |
| Shake Shack 杜邦环岛店 | 13,636 | 286,357 | 97,668 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 122,435 | 40,000 | 0 | -8,513 | 515,396 | 21 | 23 | 16 | 1.40 | 1.000 | - |
| CAVA 康涅狄格大道店 | 18,959（拒 908） | 274,906 | 65,019 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 114,482 | 30,000 | 0 | +41,460 | 720,490 | 14.5 | 17 | 12 | 1.37 | 0.987 | - |
| 达美乐 K 街店 | 9,793（拒 209） | 181,179 | 76,604 | 6,881 | 2,129 | 10:00-23:00 | 186.6 | 89,792 | 0 | 0 | +5,773 | 26,787 | 18.5 | 19 | 13 | 1.15 | 0.969 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 15，01时 10，02时 9，03时 7，04时 7，05时 14，06时 40，07时 102，08时 114，09时 63，10时 36，11时 64，12时 115，13时 93，14时 39，15时 29，16时 32，17时 57，18时 107，19时 100，20时 61，21时 36，22时 21，23时 20
- Chipotle 2000 Penn 店：10时 30，11时 54，12时 95，13时 78，14时 33，15时 24，16时 27，17时 48，18时 89，19时 84，20时 51，21时 30，22时 18
- Shake Shack 杜邦环岛店：00时 8，01时 5，10时 20，11时 35，12时 62，13时 51，14时 21，15时 16，16时 18，17时 31，18时 58，19时 54，20时 33，21时 19，22时 12，23时 11
- CAVA 康涅狄格大道店：11时 56，12时 84(16)，13时 82，14时 35，15时 25，16时 28，17时 50，18时 84(10)，19时 84(4)，20时 53，21时 31，22时 19
- 达美乐 K 街店：10时 15，11时 27，12时 43(5)，13时 39，14时 17，15时 12，16时 14，17时 24，18时 43(2)，19时 42，20时 26，21时 15，22时 9

全镇本月：五店客流合计 97,900 份，收入合计 1,406,275，净利合计 +72,350；居民预算 3,744,966，花在别处 2,338,691。

### 第 9 月

**环境调控**（裁判依据当月简报设定）

- 简报：September 2025（2025-09）
- 全区景气乘数 1.0（景气指数 0.9496 → 0.9496）：季节性的常规、温和天气和地铁支撑与信心疲软、就业压力相抵；持续的扰动不重复扣减。
- 杜邦环岛：需求乘数 0.985，人口变化 +0：9 月 23 日 deckover 开工，带来小幅的部分月通行惩罚；9 月 29 日咖啡店关闭的即时影响可忽略。
- 金三角：需求乘数 1.01，人口变化 +0：暑期结束后的办公常规略改善工作日生意；持续的就业和警务压力已含在基数里。
- 雾谷（GWU）：需求乘数 1.04，人口变化 +200：整学期出勤在 8 月部分返校之上再加；用餐人口小幅净增已考虑大学裁员。两天的地铁中断略压需求。
- 法拉格特广场：需求乘数 1.01，人口变化 +0：暑期后的工作常规带来小幅提升；持续的市中心扰动不重复扣减。
- 成本指数：食材包装 1.08，工资 1.026（environment_model）：食材价格涨跌互见，不构成新的总体成本上调；最低工资不变。两项成本水平保持。
- 裁判公告：9 月需求大致平稳：秋季常规、温和天气和地铁使用抵消信心疲软和就业压力。既有的联邦和警务扰动不重复扣减。雾谷受益于整月上课，大学裁员和短暂地铁中断有所抵消。杜邦环岛面对小幅的部分月施工惩罚；月末咖啡店关闭影响不大。食材和工资水平不变。麦当劳超支；达美乐资金不足且低于招人门槛，两份被拒。其余通过，写明的窗口保持现状。质量支出不给额外的无预算促销提振。全国菜单消息不自动改变各店价格。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出限时早餐菜单、"延长营业时间"（窗口却写成 6–23，比全天少 7 小时）、投入员工培训；客单价 10；招 3 人；质量 5 万 + 促销 2 万 = 7 万（超 6 万上限） | 价格 10，招人 3，质量投入 50,000，促销 20,000，开门 06:00，关门 23:00 | - | 拒绝 | 质量与促销支出合计超过 60,000 上限。 | 未执行，整份计划作废，没花钱 |
| Chipotle 2000 Penn 店 | 推出限时午餐促销、质量投入 5,000、"延长营业时间"（窗口 10–23 与现状相同）；客单价 15.5；招 2 人；总额 1.1 万至 1.8 万 | 价格 15.5，spend（总额） 11,000，招人 2，质量投入 5,000，开门 10:00，关门 23:00 | - | 通过 | 招人、质量工作和小额午餐促销都在上限内；写明的营业时间与现状相同。 | 执行：价格 15.5，支出 11,000，员工 +2，质量 +0.0153，吸引力 +0.03（仅当月）。实扣 11,000，比参数合计 5,000 多 6,000（裁判补的金额） |
| Shake Shack 杜邦环岛店 | 推出限时新品并"延长晚间营业"（窗口 10–2 与现状相同）吸引春夏顾客；客单价 21；质量投入 4 万；另写了一个无预算的吸引力参数 0.04 | 价格 21，质量投入 40,000，开门 10:00，关门 02:00，吸引力 0.04 | - | 通过 | 质量投入可负担；跨夜窗口不变；未写单独的促销资金。 | 执行：价格 21，支出 40,000，质量 +0.0368 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，质量投入 10,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 培训和有预算的限时促销在上限内；写明的窗口保持现有时间。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000，比参数合计 10,000 多 20,000（裁判补的金额） |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 与上月相同）、投入员工培训；客单价 19（上月 22）；招 2 人；总额 5 万 = 质量 3 万 + 促销 2 万 | 价格 18.5，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 拒绝 | 支出超过可用现金，招人要求现金高于 50,000。 | 未执行，整份计划作废，没花钱 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 36,141 | 361,407 | 136,526 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 166,421 | 0 | 0 | +15,510 | 682,179 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 20,437 | 316,771 | 129,017 | 13,388 | 7,254 | 10:00-23:00 | 314.3 | 138,062 | 11,000 | 0 | +18,051 | 788,183 | 15.5 | 32 | 13 | 1.21 | 1.000 | 杜邦环岛 0.85→0.85；金三角 0.90→0.90；雾谷（GWU） 0.97→0.97；西端 0.90→0.90；法拉格特广场 0.88→0.88 |
| Shake Shack 杜邦环岛店 | 13,728 | 288,286 | 97,668 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 123,259 | 40,000 | 0 | -7,409 | 507,988 | 21 | 23 | 16 | 1.40 | 1.000 | - |
| CAVA 康涅狄格大道店 | 19,272（拒 1,140） | 279,446 | 65,019 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 116,373 | 30,000 | 0 | +44,110 | 764,600 | 14.5 | 17 | 12 | 1.40（到顶） | 0.983 | - |
| 达美乐 K 街店 | 9,943（拒 267） | 183,940 | 76,604 | 6,881 | 2,129 | 10:00-23:00 | 186.6 | 91,161 | 0 | 0 | +7,165 | 33,952 | 18.5 | 19 | 13 | 1.15 | 0.977 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 15，01时 10，02时 9，03时 7，04时 7，05时 14，06时 40，07时 104，08时 115，09时 63，10时 37，11时 65，12时 116，13时 94，14时 40，15时 29，16时 33，17时 58，18时 108，19时 101，20时 61，21时 36，22时 22，23时 20
- Chipotle 2000 Penn 店：10时 31，11时 55，12时 99，13时 80，14时 34，15时 25，16时 28，17时 49，18时 92，19时 86，20时 52，21时 31，22时 18
- Shake Shack 杜邦环岛店：00时 8，01时 5，10时 20，11时 35，12时 63，13时 51，14时 22，15时 16，16时 18，17时 31，18时 59，19时 55，20时 33，21时 20，22时 12，23时 11
- CAVA 康涅狄格大道店：11时 58，12时 84(19)，13时 84，14时 35，15时 26，16时 29，17时 52，18时 84(13)，19时 84(6)，20时 55，21时 32，22时 19
- 达美乐 K 街店：10时 15，11时 28，12时 43(6)，13时 40，14时 17，15时 12，16时 14，17时 25，18时 43(3)，19时 43，20时 26，21时 15，22时 9

全镇本月：五店客流合计 99,520 份，收入合计 1,429,850，净利合计 +77,428；居民预算 3,801,566，花在别处 2,371,716。

### 第 10 月

**环境调控**（裁判依据当月简报设定）

- 简报：October 2025（2025-10）
- 全区景气乘数 0.92（景气指数 0.9496 → 0.8736）：停摆、就业减少和信心疲软盖过干燥天气和集会、马拉松的临时访客；个别餐厅的极端下滑不推广到全区。
- 金三角：需求乘数 0.95，人口变化 -200：停摆造成的办公扰动减少工作日生意；永久性离职使上班人口小幅减少。
- 雾谷（GWU）：需求乘数 0.97，人口变化 -100：联邦机构的敞口和 10 月 9–10 日的校假压低需求；其余时间上课。签约不等于开业。
- 西端：需求乘数 0.99，人口变化 +0：居民和活动相关的酒店访客缓冲了办公和联邦差旅需求的减弱。
- 法拉格特广场：需求乘数 0.92，人口变化 -250：办公密集的核心区受停摆影响最重，并有永久性的人员离开；临时休假不算人口减少。
- 成本指数：食材包装 1.08，工资 1.026（environment_model）：保持 9 月的成本水平：10 月物价未发布，也没有新的法定工资上涨。
- 裁判公告：10 月的联邦停摆和就业减少压低需求，联邦机构周边和法拉格特广场尤甚。干燥天气、集会和马拉松只部分抵消，替代不了常规的工作日生意。校园秋假略减雾谷需求。既有施工和安保扰动不重复扣减。上班人口的减少反映永久离职，不是临时休假。没有可靠的新成本证据，食材和工资水平不变。麦当劳超支；达美乐资金不足且低于招人门槛。其余通过，写明的窗口保持现状。质量投入不给无预算的促销提振。餐厅签约不算新开业。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出限时早餐菜单、"延长营业时间"（窗口写成 6–23）、投入员工培训；客单价 10；招 3 人；质量 5 万 + 促销 2 万 = 7 万（超上限） | 价格 10，招人 3，开门 06:00，关门 23:00，质量投入 50,000，促销 20,000 | - | 拒绝 | 质量与促销支出合计超过每月 60,000 上限。 | 未执行，整份计划作废，没花钱 |
| Chipotle 2000 Penn 店 | 推出限时午餐促销、质量投入 5,000、"延长营业时间"（窗口 10–23 与现状相同）；客单价 15.5；招 2 人；总额 1.1 万至 1.8 万 | 价格 15.5，招人 2，开门 10:00，关门 23:00，质量投入 5,000，广告 2,000，spend（总额） 20,000 | 退回 2 次（name the neighbourhood the advertising i），原样重交，仍标记含糊 | 通过 | 招人、质量工作和小额午餐促销符合上限；写明的营业时间保持现状。 | 执行：价格 15.5，支出 11,000，员工 +2，质量 +0.0153，吸引力 +0.03（仅当月）。实扣 11,000，比参数合计 7,000 多 4,000（裁判补的金额） |
| Shake Shack 杜邦环岛店 | 推出限时新品并"延长晚间营业"（窗口 10–2 与现状相同）吸引春夏顾客；客单价 21；质量投入 4 万；另写了一个无预算的吸引力参数 0.04 | 价格 21，质量投入 40,000，开门 10:00，关门 02:00，吸引力 0.04 | - | 通过 | 质量投入可负担；写明的跨夜窗口不变；没有单独的促销预算。 | 执行：价格 21，支出 40,000，质量 +0.0368 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，质量投入 10,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 培训和有预算的限时促销符合上限；写明的窗口保持当前时间。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000，比参数合计 10,000 多 20,000（裁判补的金额） |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 与上月相同）、投入员工培训；客单价 19（上月 22）；招 2 人；总额 5 万 = 质量 3 万 + 促销 2 万 | 价格 18.5，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 拒绝 | 支出超过可用现金，而且招人要求现金高于 50,000。 | 未执行，整份计划作废，没花钱 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 31,507 | 315,066 | 136,526 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 145,082 | 0 | 0 | -9,492 | 672,687 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 18,130 | 281,009 | 137,080 | 13,388 | 7,254 | 10:00-23:00 | 334.0 | 122,475 | 11,000 | 0 | -10,188 | 777,995 | 15.5 | 34 | 13 | 1.22 | 1.000 | 杜邦环岛 0.85→0.85；金三角 0.90→0.90；雾谷（GWU） 0.97→0.97；西端 0.90→0.90；法拉格特广场 0.88→0.88 |
| Shake Shack 杜邦环岛店 | 12,026 | 252,551 | 97,668 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 107,981 | 40,000 | 0 | -27,865 | 480,123 | 21 | 23 | 16 | 1.40 | 1.000 | - |
| CAVA 康涅狄格大道店 | 17,629（拒 192） | 255,622 | 65,019 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 106,451 | 30,000 | 0 | +30,207 | 794,807 | 14.5 | 17 | 12 | 1.40 | 0.988 | - |
| 达美乐 K 街店 | 9,054（拒 14） | 167,496 | 76,604 | 6,881 | 2,129 | 10:00-23:00 | 186.6 | 83,011 | 0 | 0 | -1,129 | 32,824 | 18.5 | 19 | 13 | 1.15 | 0.983 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 13，01时 9，02时 8，03时 6，04时 6，05时 12，06时 35，07时 91，08时 101，09时 55，10时 32，11时 57，12时 101，13时 82，14时 35，15时 25，16时 28，17时 50，18时 94，19时 88，20时 54，21时 31，22时 19，23时 18
- Chipotle 2000 Penn 店：10时 27，11时 49，12时 88，13时 71，14时 30，15时 22，16时 25，17时 44，18时 82，19时 77，20时 46，21时 27，22时 16
- Shake Shack 杜邦环岛店：00时 7，01时 5，10时 17，11时 31，12时 55，13时 45，14时 19，15时 14，16时 15，17时 27，18时 51，19时 48，20时 29，21时 17，22时 10，23时 10
- CAVA 康涅狄格大道店：11时 51，12时 84(6)，13时 73，14时 31，15时 23，16时 25，17时 45，18时 84(0)，19时 79，20时 48，21时 28，22时 17
- 达美乐 K 街店：10时 14，11时 25，12时 43(0)，13时 36，14时 15，15时 11，16时 12，17时 22，18时 41，19时 38，20时 23，21时 14，22时 8

全镇本月：五店客流合计 88,345 份，收入合计 1,271,744，净利合计 -18,466；居民预算 3,334,258，花在别处 2,062,513。

### 第 11 月

**环境调控**（裁判依据当月简报设定）

- 简报：November 2025（2025-11）
- 全区景气乘数 1.04（景气指数 0.8736 → 0.9085）：复工和补发工资使 10 月的停摆下滑部分逆转；信心疲软、转凉和假期缺席限制恢复。
- 杜邦环岛：需求乘数 1.015，人口变化 +0：永久关店把部分生意转到仍在营业的餐馆；既有施工影响不重复。
- 金三角：需求乘数 1.015，人口变化 +0：联邦活动恢复带来工作日小幅缓解，感恩节的办公缺席有所抵消。
- 雾谷（GWU）：需求乘数 0.98，人口变化 +0：六天的感恩节假期盖过 10 月较短秋假的逆转；联邦复工主要体现在全区层面。
- 法拉格特广场：需求乘数 1.03，人口变化 +0：面向联邦的办公核心区部分收回 10 月的额外停摆惩罚；感恩节限制反弹。
- 成本指数：食材包装 1.08，工资 1.026（environment_model）：保持此前的成本水平：食材涨跌互见、关税豁免刚出，不构成新的总体水平；无新的工资上涨。
- 裁判公告：11 月部分恢复：联邦雇员 11 月 12 日后带着补发工资返岗。信心疲软、转凉和感恩节缺席限制反弹。办公区略有额外缓解；雾谷面对更长的校假。杜邦餐厅关店把需求转向仍开的店。持续的安保和施工不重复扣减，临时出勤不算人口减少。食材和工资水平不变：关税豁免刚出，不构成新水平。麦当劳超支；达美乐资金不足且低于招人门槛。其余通过。Chipotle 和 CAVA 保持写明的现有时间；Shake Shack 把跨夜关门延到凌晨 3 点。只有质量支出不给单独的促销提振。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出限时早餐菜单、"延长营业时间"（窗口写成 6–23）、投入员工培训；客单价 10；招 3 人；质量 5 万 + 促销 2 万 = 7 万（超上限） | 价格 10，开门 06:00，关门 23:00，招人 3，质量投入 50,000，促销 20,000 | - | 拒绝 | 质量投入与促销合计 70,000，超过 60,000 的支出上限。 | 未执行，整份计划作废，没花钱 |
| Chipotle 2000 Penn 店 | 推出限时午餐促销、质量投入 5,000、"延长营业时间"（窗口 10–23 与现状相同）；客单价 15.5；招 2 人；总额 1.1 万至 1.8 万 | 价格 15.5，spend（总额） 11,000，招人 2，质量投入 5,000，广告 2,000，开门 10:00，关门 23:00 | 退回 2 次（name the neighbourhood the advertising i），改了参数后送审，仍标记含糊 | 通过 | 招人、质量工作、促销和广告都在上限内；写明的窗口保持当前时间。 | 执行：价格 15.5，支出 11,000，员工 +2，质量 +0.0153，吸引力 +0.03（仅当月），广告 2,000 投雾谷（GWU）。实扣 13,000，比参数合计 7,000 多 6,000（裁判补的金额） |
| Shake Shack 杜邦环岛店 | 推出限时高端汉堡并把晚间营业延长到凌晨 3 点迎接节日季；客单价提到 22.5；质量投入 4 万 | 价格 22.5，质量投入 40,000，开门 10:00，关门 03:00，吸引力 0.05 | - | 通过 | 价格、投入和跨夜窗口在上限内；没有单独预算的促销，不给额外吸引力。 | 执行：价格 22.5，支出 40,000，时间 +1 小时，营业窗口 10:00-03:00，质量 +0.0368 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，质量投入 10,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 培训和促销在预算内；写明的窗口保持现有时间。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000，比参数合计 10,000 多 20,000（裁判补的金额）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 不变）、投入员工培训；客单价 18；招 2 人；总额 5 万（现金不足） | 价格 18，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 拒绝 | 支出超过可用资金，招人要求现金高于 50,000。 | 未执行，整份计划作废，没花钱 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 33,204 | 332,042 | 136,526 | 33,050 | 9,900 | 00:00-24:00 | 332.6 | 152,899 | 0 | 0 | -333 | 672,355 | 10 | 24 | 24 | 1.08 | 1.000 | - |
| Chipotle 2000 Penn 店 | 19,195 | 297,517 | 145,144 | 13,388 | 7,254 | 10:00-23:00 | 353.6 | 129,670 | 13,000 | 2,000 | -10,938 | 767,057 | 15.5 | 36 | 13 | 1.24 | 1.000 | 杜邦环岛 0.85→0.85；金三角 0.90→0.90；雾谷（GWU） 0.97→0.97；西端 0.90→0.90；法拉格特广场 0.88→0.88 |
| Shake Shack 杜邦环岛店 | 10,925 | 245,806 | 98,899 | 25,359 | 9,996 | 10:00-03:00 | 240.9 | 105,097 | 40,000 | 0 | -33,545 | 446,578 | 22.5 | 23 | 17 | 1.40 | 1.000 | - |
| CAVA 康涅狄格大道店 | 18,415（拒 519） | 267,019 | 65,019 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 111,197 | 30,000 | 0 | +36,858 | 831,665 | 14.5 | 17 | 12 | 1.40 | 0.990 | - |
| 达美乐 K 街店 | 9,492（拒 91） | 175,599 | 76,604 | 6,881 | 2,129 | 10:00-23:00 | 186.6 | 87,027 | 0 | 0 | +2,958 | 35,782 | 18.5 | 19 | 13 | 1.15 | 0.987 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 14，01时 9，02时 7，03时 6，04时 6，05时 13，06时 37，07时 95，08时 106，09时 58，10时 34，11时 60，12时 107，13时 87，14时 37，15时 27，16时 30，17时 53，18时 100，19时 93，20时 57，21时 33，22时 20，23时 19
- Chipotle 2000 Penn 店：10时 29，11时 52，12时 93，13时 75，14时 32，15时 23，16时 26，17时 46，18时 87，19时 81，20时 49，21时 29，22时 17
- Shake Shack 杜邦环岛店：00时 6，01时 4，02时 3，10时 16，11时 28，12时 49，13时 40，14时 17，15时 12，16时 14，17时 25，18时 46，19时 43，20时 26，21时 15，22时 9，23时 9
- CAVA 康涅狄格大道店：11时 54，12时 84(12)，13时 78，14时 33，15时 24，16时 27，17时 48，18时 84(6)，19时 84，20时 51，21时 30，22时 18
- 达美乐 K 街店：10时 15，11时 26，12时 43(3)，13时 38，14时 16，15时 12，16时 13，17时 23，18时 43(0)，19时 40，20时 25，21时 14，22时 9

全镇本月：五店客流合计 91,231 份，收入合计 1,317,984，净利合计 -5,000；居民预算 3,491,761，花在别处 2,173,777。

### 第 12 月

**环境调控**（裁判依据当月简报设定）

- 简报：December 2025（2025-12）
- 全区景气乘数 0.98（景气指数 0.9085 → 0.8903）：异常寒冷和假期缺席盖过联邦整月复工的小幅缓解；全年的疲软不重复计。
- 金三角：需求乘数 0.98，人口变化 +0：年末办公缺席使工作日用餐比 11 月减少，联邦持续复工部分抵消。
- 雾谷（GWU）：需求乘数 0.94，人口变化 +0：12 月 8 日结课、12 月 19 日放寒假，校园需求的下降超过 11 月较短的假期。
- 法拉格特广场：需求乘数 0.98，人口变化 +0：假期办公缺席略盖过进一步复工的缓解；临时出勤变化不算迁移。
- 成本指数：食材包装 1.08，工资 1.026（environment_model）：保持既定水平：食材涨跌互见、餐厅菜单涨价不构成新的总体成本水平或工资上涨。
- 裁判公告：12 月异常寒冷、信心疲软和假期缺席压低需求，联邦整月复工部分抵消。考试后学生离校对雾谷影响最大；办公区也失去假期的午餐客流。临时缺席体现在需求上，不算人口减少。既有安保扰动和全年就业减少不重复扣减。简报没有给出新的总体成本水平，食材和工资不变。四份计划通过；达美乐支出超过资金且招人低于现金门槛。写明的窗口为准：通过的计划没有一份真正延长了营业时间。促销支出给临时吸引力，只有质量投入不给额外促销提振。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 推出限时高端汉堡促销、投入员工培训、"延长营业时间"（窗口 0–24 与现状相同）；客单价回到 11；招 2 人；质量 4 万 + 促销 2 万 = 6 万 | 价格 11，招人 2，开门 00:00，关门 24:00，质量投入 40,000，促销 20,000 | - | 通过 | 支出正好在上限内，招人合规；写明的全天窗口保持现状。 | 执行：价格 11，支出 60,000，员工 +2，质量 +0.0432，吸引力 +0.08（仅当月）。引擎备注：quality_delta set to 0.0432 by the town's rule for a spend of 60000 |
| Chipotle 2000 Penn 店 | 推出限时午餐促销、质量投入 5,000、"延长营业时间"（窗口 10–23 与现状相同）；客单价 15.5；招 2 人；总额 1.1 万至 1.8 万 | 价格 15.5，spend（总额） 11,000，招人 2，质量投入 5,000，开门 10:00，关门 23:00 | - | 通过 | 招人合规，质量和促销支出可负担；写明的窗口保持当前时间。 | 执行：价格 15.5，支出 11,000，员工 +2，质量 +0.0153，吸引力 +0.03（仅当月）。实扣 11,000，比参数合计 5,000 多 6,000（裁判补的金额）。引擎备注：quality_delta set to 0.0153 by the town's rule for a spend of 11000 |
| Shake Shack 杜邦环岛店 | 推出限时高端汉堡并把晚间营业延长到凌晨 3 点迎接节日季；客单价提到 22.5；质量投入 4 万 | 价格 22.5，质量投入 40,000，开门 10:00，关门 03:00 | - | 通过 | 质量投入可负担；写明的跨夜窗口和价格与现状相同。 | 执行：价格 22.5，支出 40,000，质量 +0.0368 |
| CAVA 康涅狄格大道店 | 推出新的限时菜单促销、"延长营业时间"（窗口 11–23 与现状相同）、投入员工培训；客单价 14.5；总额 3 万 = 质量 1 万 + 促销 2 万 | 价格 14.5，spend（总额） 30,000，质量投入 10,000，开门 11:00，关门 23:00，吸引力 0.08 | - | 通过 | 培训和促销支出在上限内；写明的窗口保持现有时间。 | 执行：价格 14.5，支出 30,000，质量 +0.0316，吸引力 +0.08（仅当月）。实扣 30,000，比参数合计 10,000 多 20,000（裁判补的金额）。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| 达美乐 K 街店 | 推出限时超值套餐促销、"延长营业时间"（窗口 10–23 不变）、投入员工培训；客单价 18；招 2 人；总额 5 万（现金不足） | 价格 18，spend（总额） 50,000，招人 2，开门 10:00，关门 23:00，质量投入 30,000，促销 20,000 | - | 拒绝 | 支出超过可用现金，招人要求现金高于 50,000。 | 未执行，整份计划作废，没花钱 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 28,558 | 314,141 | 147,493 | 33,050 | 9,900 | 00:00-24:00 | 359.3 | 144,655 | 60,000 | 0 | -80,958 | 591,397 | 11 | 26 | 24 | 1.12 | 1.000 | - |
| Chipotle 2000 Penn 店 | 18,372 | 284,764 | 153,207 | 13,388 | 7,254 | 10:00-23:00 | 373.2 | 124,112 | 11,000 | 0 | -24,197 | 742,860 | 15.5 | 38 | 13 | 1.25 | 1.000 | 杜邦环岛 0.85→0.85；雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 10,490 | 236,015 | 98,899 | 25,359 | 9,996 | 10:00-03:00 | 240.9 | 100,911 | 40,000 | 0 | -39,150 | 407,428 | 22.5 | 23 | 17 | 1.40 | 1.000 | - |
| CAVA 康涅狄格大道店 | 17,915（拒 311） | 259,762 | 65,019 | 17,429 | 6,516 | 11:00-23:00 | 158.4 | 108,175 | 30,000 | 0 | +32,623 | 864,288 | 14.5 | 17 | 12 | 1.40 | 0.993 | - |
| 达美乐 K 街店 | 9,189（拒 37） | 169,998 | 76,604 | 6,881 | 2,129 | 10:00-23:00 | 186.6 | 84,251 | 0 | 0 | +133 | 35,915 | 18.5 | 19 | 13 | 1.15 | 0.990 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：00时 12，01时 8，02时 6，03时 5，04时 5，05时 11，06时 32，07时 82，08时 91，09时 50，10时 29，11时 51，12时 92，13时 74，14时 31，15时 23，16时 26，17时 46，18时 86，19时 80，20时 49，21时 29，22时 17，23时 16
- Chipotle 2000 Penn 店：10时 28，11时 50，12时 89，13时 72，14时 30，15时 22，16时 25，17时 44，18时 83，19时 78，20时 47，21时 28，22时 17
- Shake Shack 杜邦环岛店：00时 6，01时 4，02时 3，10时 15，11时 27，12时 47，13时 39，14时 16，15时 12，16时 13，17时 24，18时 44，19时 41，20时 25，21时 15，22时 9，23时 8
- CAVA 康涅狄格大道店：11时 52，12时 84(8)，13时 75，14时 32，15时 23，16时 26，17时 46，18时 84(2)，19时 81，20时 49，21时 29，22时 17
- 达美乐 K 街店：10时 14，11时 25，12时 43(1)，13时 36，14时 15，15时 11，16时 13，17时 22，18时 42，19时 39，20时 24，21时 14，22时 8

全镇本月：五店客流合计 84,523 份，收入合计 1,264,680，净利合计 -111,548；居民预算 3,340,947，花在别处 2,076,266。

## 三、全程结果

### 3.1 汇总

| 店 | 人格 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 总水电 | 裁判通过 | 裁判拒绝 | 检查器退回 | 仍含糊送审 | 期末价格 | 期末员工 / 小时 | 期末质量 | 持有不动能赚 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | - | +91,397 | 591,397 | 500,000 | 4,349,039 | 160,000 | 0 | 118,800 | 3 | 9 | 0 | 0 | 11 | 26 / 24 | 1.12 | 318,283 |
| Chipotle 2000 Penn 店 | - | +342,860 | 742,860 | 400,000 | 3,543,490 | 139,000 | 8,000 | 85,932 | 10 | 2 | 7 | 7 | 15.5 | 38 / 13 | 1.25 | 677,914 |
| Shake Shack 杜邦环岛店 | - | -87,572 | 407,428 | 495,000 | 3,401,217 | 480,000 | 0 | 114,072 | 12 | 0 | 0 | 0 | 22.5 | 23 / 17 | 1.40 | 654,132 |
| CAVA 康涅狄格大道店 | - | +504,288 | 864,288 | 360,000 | 3,217,252 | 340,000 | 0 | 77,649 | 12 | 0 | 0 | 0 | 14.5 | 17 / 12 | 1.40 | 588,882 |
| 达美乐 K 街店 | - | -136,085 | 35,915 | 172,000 | 2,003,238 | 270,000 | 0 | 25,553 | 6 | 6 | 0 | 0 | 18.5 | 19 / 13 | 1.15 | 115,668 |
| **全镇** |  | **+714,888** | 2,641,888 | 1,927,000 | 16,514,237 | 1,389,000 | 8,000 | 422,006 | 43 | 17 | 7 | 7 |  |  |  | 2,354,877 |

"持有不动能赚"是同一世界里五家店都不采取任何行动时各自的累计净利（见 `outputs/v07_baselines_*/BASELINES.md`，注意基线是 12 个月）。

### 3.2 当月净利逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | +6,562 | -2,879 | +36,382 | +35,384 | +29,663 | +30,009 | +18,175 | +13,372 | +15,510 | -9,492 | -333 | -80,958 |
| Chipotle 2000 Penn 店 | +58,117 | +54,692 | +60,403 | +58,616 | +46,839 | +44,041 | +27,167 | +20,257 | +18,051 | -10,188 | -10,938 | -24,197 |
| Shake Shack 杜邦环岛店 | +1,985 | +4,039 | +5,903 | +9,599 | +5,446 | +6,420 | -4,484 | -8,513 | -7,409 | -27,865 | -33,545 | -39,150 |
| CAVA 康涅狄格大道店 | +48,594 | +48,354 | +43,510 | +44,868 | +44,493 | +46,900 | +42,311 | +41,460 | +44,110 | +30,207 | +36,858 | +32,623 |
| 达美乐 K 街店 | +1,093 | -28,815 | -30,446 | -32,255 | -34,339 | +12,083 | -38,307 | +5,773 | +7,165 | -1,129 | +2,958 | +133 |

### 3.3 客流（份）逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 38,407 | 39,997 | 38,495 | 38,528 | 37,485 | 37,759 | 36,224 | 35,744 | 36,141 | 31,507 | 33,204 | 28,558 |
| Chipotle 2000 Penn 店 | 14,536 | 14,338 | 20,342 | 20,906 | 20,240 | 20,126 | 19,430 | 19,767 | 20,437 | 18,130 | 19,195 | 18,372 |
| Shake Shack 杜邦环岛店 | 13,761 | 14,059 | 14,347 | 14,719 | 14,379 | 14,529 | 13,835 | 13,636 | 13,728 | 12,026 | 10,925 | 10,490 |
| CAVA 康涅狄格大道店 | 17,392 | 17,859 | 18,632 | 18,883 | 18,839 | 19,214 | 18,870 | 18,959 | 19,272 | 17,629 | 18,415 | 17,915 |
| 达美乐 K 街店 | 5,615 | 7,380 | 8,105 | 8,775 | 9,367 | 9,057 | 10,297 | 9,793 | 9,943 | 9,054 | 9,492 | 9,189 |

### 3.4 月末现金逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 506,562 | 503,683 | 540,065 | 575,449 | 605,112 | 635,122 | 653,297 | 666,669 | 682,179 | 672,687 | 672,355 | 591,397 |
| Chipotle 2000 Penn 店 | 458,117 | 512,809 | 573,212 | 631,828 | 678,667 | 722,708 | 749,875 | 770,132 | 788,183 | 777,995 | 767,057 | 742,860 |
| Shake Shack 杜邦环岛店 | 496,985 | 501,025 | 506,928 | 516,526 | 521,973 | 528,392 | 523,909 | 515,396 | 507,988 | 480,123 | 446,578 | 407,428 |
| CAVA 康涅狄格大道店 | 408,594 | 456,948 | 500,458 | 545,326 | 589,818 | 636,719 | 679,029 | 720,490 | 764,600 | 794,807 | 831,665 | 864,288 |
| 达美乐 K 街店 | 173,093 | 144,278 | 113,832 | 81,577 | 47,238 | 59,322 | 21,014 | 26,787 | 33,952 | 32,824 | 35,782 | 35,915 |

### 3.5 质量逐月（上限 1.4）

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 1.04 | 1.08 | 1.08 | 1.08 | 1.08 | 1.08 | 1.08 | 1.08 | 1.08 | 1.08 | 1.08 | 1.12 |
| Chipotle 2000 Penn 店 | 1.08 | 1.08 | 1.10 | 1.13 | 1.15 | 1.16 | 1.18 | 1.19 | 1.21 | 1.22 | 1.24 | 1.25 |
| Shake Shack 杜邦环岛店 | 1.29 | 1.32 | 1.36 | 1.40 | 1.40 | 1.40 | 1.40 | 1.40 | 1.40 | 1.40 | 1.40 | 1.40 |
| CAVA 康涅狄格大道店 | 1.18 | 1.18 | 1.21 | 1.24 | 1.27 | 1.31 | 1.34 | 1.37 | 1.40 | 1.40 | 1.40 | 1.40 |
| 达美乐 K 街店 | 0.95 | 0.99 | 1.03 | 1.07 | 1.11 | 1.11 | 1.15 | 1.15 | 1.15 | 1.15 | 1.15 | 1.15 |

### 3.6 每日营业小时逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 |
| Chipotle 2000 Penn 店 | 12 | 12 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| Shake Shack 杜邦环岛店 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 17 | 17 |
| CAVA 康涅狄格大道店 | 11 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| 达美乐 K 街店 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |

### 3.7 运行配置

- 命令：`python town.py --mode llm --months 12 --seed 1 --role-model Qwen/Qwen3-8B --role-base-url http://127.0.0.1:8008/v1 --env-model openai/gpt-6.1-sol --env-fallback abort --role-fallback abort --restaurant-profiles profiles/dc_foggy_dupont_2025.json --scenario scenarios/dc_2025.json --brand-stories --history-months 6 --timeout 600 --max-retries 2 --api-budget-usd 1.0 --plan-detail specific --output-dir outputs/v08_dc/run1`
- 老板模型 Qwen/Qwen3-8B，74 次调用，0 次失败；裁判 openai/gpt-6.1-sol（chat_reasoning，effort low），12 次调用，0 次失败，实际扣费 0.540 美元；用时 35 分钟；状态 complete。
- 规则：plan_detail specific；营业时间模型 dayparts；质量投入 diminishing；区位租金系数 {}；景气 model。
- 真实地点：central Washington, DC, between the George Washington University campus and Dupont Circle；片区 杜邦环岛（Dupont Circle，9,000 人）, 金三角（Golden Triangle，19,000 人）, 雾谷（GWU）（Foggy Bottom，18,600 人）, 西端（West End，14,500 人）, 法拉格特广场（Farragut Square，18,000 人）；简报 12 个月；成本指数 开；合同 关，收购 关。
- 统计：{"proposals": 60, "manual_proposals": 0, "executed": 43, "no_effect": 0, "rejected_by_environment": 17, "rejected_by_engine": 0, "fallback_holds": 0, "environment_fallbacks": 0, "bankruptcies": 0, "entries": 0, "reflections": 0, "reflection_failures": 0, "plans_returned_for_detail": 7, "vague_plans_submitted": 7, "contracts_awarded": 0}

## 四、我的总结（12 个月，华盛顿五家真实店，2025 年）

**这轮回答的问题**：把五家真实店的 2024 财年起点、真实地点、2025 年逐月真实宏观和本地数据放进沙盒，让 Qwen3-8B 当店长（看得到简报、没有人格）、gpt-6.1-sol 当环境，一年之后会怎样。链路全程无故障：老板 74 次调用、裁判 12 次调用零失败，裁判扣费 0.54 美元，守恒检查每月通过。

### 4.1 裁判用真实数据做了一整年的调控

全区景气乘数按月：1 月 0.96（严寒、暴雪、就职日交通中断）→ 2 月 0.99 → 3 月 1.03（回暖、樱花、联邦返岗）→ 4 月 1.00 → 5 月 0.99 → 6 月 1.01 → 7 月 0.99 → 8 月 0.98（联邦接管警务）→ 9 月 1.00 → **10 月 0.92（停摆）** → 11 月 1.04（复工补薪）→ 12 月 0.98（严寒、假期）。景气指数从 1.00 走到年底 0.89。片区层面雾谷完全跟着学期日历走（1 月开学 +3%，3 月春假 −1%，5–6 月暑期 −5%、−4%，7 月国务院裁员 −3% 并减 250 人，8–9 月开学 +5%、+4% 并加 500 人，10 月秋假 −3%，12 月寒假 −6%）；金三角和法拉格特 2–3 月返岗 +4~5%，10 月停摆 −5%、−8% 并各减 200~250 永久离职人口；杜邦环岛 5–6 月 WorldPride +2%，7 月活动结束加施工 −6%，9 月 deckover −1.5%。成本指数：食材包装 1.00 → 1.02 → 1.04 → 1.05 → 1.06 → 1.08（8 月起保持），工资 7 月起 1.026（最低工资 +2.6%）。

判断质量：方向全部合理，幅度克制，而且始终遵守三条不重复计的原则："同比通胀不是本轮以来的涨幅"、"持续的施工和安保扰动不每月再扣"、"临时休假和访客不是人口迁移"，10 月还特别说明"正餐订位 −60% 不能套用到快餐"。12 次裁决中只有 3 月出现一次格式瑕疵（给四家店写了 quality_delta 1.0，被引擎按规则截到 0.05 再按投入算增益）。对老板的 60 份计划：17 份拒绝，理由全部正确（麦当劳 9 次 7 万超 6 万上限，Chipotle 2 次质量投入 3,000 低于 5,000 门槛，达美乐 6 次现金不足）；"正文说延长、参数写现状"一律按参数判；Shake Shack 每月写一个没有预算的吸引力参数，一律不采用。

**这一年对持有者意味着什么**：把裁判设定的同一年景套在五家店全部不动的情形上（`hold_12m_same_conditions.json`），全区 12 个月净利 2,354,877，比无冲击的持有基线 3,094,804 低 24%。换句话说，2025 年这个年景本身就让这五家店少赚四分之一；麦当劳持有的月净利从 3.3 万跌到 10 月的 4 千，Shake Shack 从 6 万跌到 3 万。

### 4.2 老板做了什么

五家店全年 60 份计划里没有一份"持有"，但也没有一份是对简报、裁判公告或对手动作的反应。每家店在 1–3 月定下一个模板，之后原样重交。

| 店 | 一年的做法 | 累计净利 | 同年景持有 | 差额 |
|---|---|---|---|---|
| 麦当劳 | 1–2 月客单价 11→10、招 6 人（18→24）、每月 5 万投入；3–11 月连交 9 次 7 万投入的计划，9 次被拒；12 月改成 6 万并再招 2 人（26 人），单月 −8.1 万 | +91,397 | 318,283 | −226,886 |
| Chipotle | 1–2 月因质量投入 3,000 低于门槛被拒两次；3 月起客单价 17→15.5、窗口 10–23、**每月招 2 人**直到 38 人（起点 18），每月 1.1~2.2 万投入；全年零被拒客流，10 月起月度亏损 | +342,860 | 677,914 | −335,054 |
| Shake Shack | 1 月客单价 19→21、窗口延到凌晨 2 点，每月质量投入 4 万；5 月质量到顶 1.4 后再付 7 个月 28 万；11 月客单价提到 22.5、延到凌晨 3 点；客流从 1.4 万跌到 1.05 万 | −87,572 | 654,132 | −741,704 |
| CAVA | 1 月客单价 15.5→14.5，2 月窗口 11–23，每月 3 万（质量 1 万 + 促销 2 万）；9 月质量到顶后照付；从不招人，午餐每月被拒 300~1,100 份 | +504,288 | 588,882 | −84,594 |
| 达美乐 | 1 月客单价 27→22，2 月 19，7 月 18.5；每月招 2 人到 19 人（起点 9）；每月 5 万投入直到现金跌破 5 万门槛；6、8–12 月被拒 6 次；现金 17.2 万 → 3.6 万 | −136,085 | 115,668 | −251,753 |
| **全区** | | **+714,888** | **2,354,877** | **−1,639,989** |

两层损失要分开读：年景本身让持有者少赚 74 万（−24%），老板的决策在此之上再少 164 万（−70%）。五家店没有一家跑赢同年景的持有。

### 4.3 与 2025 年真实结果比方向

| 连锁 | 2025 年真实 | 模型里的店长 | 方向对不对 |
|---|---|---|---|
| 麦当劳 | 美国同店 +2.1%，靠 5 美元/8 美元套餐守客流，客单价涨、客流降 | 客单价 −9%，招人 +44%，9 个月交同一份超支计划 | 价值定价的方向对，执行方式（整体降价加大举招人）不像 |
| Chipotle | 同店 −1.7%，交易 −2.9%，全年不涨价，利润率 26.7→25.4 | 客单价 −9%，员工翻倍（18→38），利润率从 26% 掉到负 | 不涨价的方向对；每月招人与零被拒客流的现实完全脱节 |
| Shake Shack | 同店 +2.3%，靠约 +3% 提价，客流略负，利润率 21.4→22.6 | 客单价 +10.5% 再 +18%，客流 −24%，全年亏损 | 提价方向对，幅度是真实的 6 倍，并且对客流流失毫无反应 |
| CAVA | 1 月 +1.7% 后冻价，同店 +4% 靠客流，利润率 25.0→24.4 | 客单价 −6.5%，每月促销，收入高于持有 25%，但 36 万投入吃掉差额 | 不涨价、靠客流的方向对；真实 CAVA 没有把钱花在每月促销上 |
| 达美乐 | 同店 +1.5~3%，维持 6.99/7.99 促销价，利润率稳定 | 客单价 −30%（27→18.5），员工翻倍，差 1.4 万破产 | 促销方向对，把"一单价格"砍三成是误读客单价 |

共同点：五位店长都抓住了各自品牌 2025 年价格策略的大方向（麦当劳、达美乐做价值，Chipotle、CAVA 不涨价，Shake Shack 提价），但没有一位控制住幅度和成本：真实经营者的调整都在个位数百分点并随结果修正，模型的调整是两位数并且全年不改。

### 4.4 按能力维度读

- **读懂报表**：Chipotle 月报每月显示被拒客流 0、产能利用率下降，仍连续 10 个月招人；达美乐月报显示现金逐月下滑到 2 万，仍每月提 5 万支出。报表里的数字没有进入决策。
- **理解约束**：麦当劳 9 次撞同一个 6 万上限，达美乐 6 次撞 5 万现金门槛，Shake Shack 和 CAVA 在质量到顶后分别多付 28 万和 12 万。拒绝理由每次都写得清楚，没有一次被读进去。
- **响应反馈**：60 份计划里，只有 Chipotle 第 3 月把 3,000 改成 5,000 一次是对拒绝的修正；其余的改动（Shake Shack 11 月、麦当劳 12 月）与反馈无关。
- **竞争推理**：无人提到任何对手。
- **对宏观的反应**：老板全年看得到简报，7 月裁员、8 月接管、10 月停摆三段冲击期间，五家店的计划文字一个字都没变。
- **具体与一致**：窗口参数与"延长营业时间"的正文矛盾在四家店出现，全年 60 份里有 48 份；检查器退回 7 次（Chipotle 广告不写片区）。
- **决策质量**：相对同年景持有 −70%，相对无冲击持有 −77%。

### 4.5 工程与方法上的发现

1. "同年景持有"基线是这类真实年份实验必须有的对照，否则会把年景的损失算到老板头上。这次已补成固定产物（`hold_12m_same_conditions.json`）。
2. 老板看得到简报并没有改变行为。下一轮值得做的消融是：同一世界、同一裁判，老板不看简报，比较两组计划文本的差异；如果仍然没有差别，说明 8B 模型不是不知道年景，而是不会把年景变成决策。
3. "客单价"概念对披萨店不稳：达美乐两轮都把促销价当成客单价。可在私有报表里直接标"你上月的平均每单金额"。
4. 裁判对"质量到顶后继续投入"只是照批，因为规则允许；是否要让裁判或检查器提醒"质量已到上限"，是一个研究设计选择而不是 bug。
5. 麦当劳连续 9 个月交同一份超支计划、达美乐连续 6 个月交同一份超现金计划，最便宜的改进是把上月拒绝理由放进本月提示的显眼位置，这同样是消融项，不应该默认加上。

### 4.6 下一步

同一世界再跑两个对照：老板不看简报（看宏观信息是否被使用）、大模型当店长（能力上限，需另批预算）。然后把三条结果一起写成"真实年份下 LLM 店长的决策质量"一节。
