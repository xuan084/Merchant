# 华盛顿特区 Foggy Bottom 至 Dupont Circle 片区 五家真实快餐店 12 个月运行完整报告（run2_bigmodel_reflection）

**地点**：华盛顿特区 Foggy Bottom 至 Dupont Circle 片区，英文 central Washington, DC, between the George Washington University campus and Dupont Circle。真实地点，五个片区：杜邦环岛（Dupont Circle）、金三角（Golden Triangle）、雾谷（GWU）（Foggy Bottom）、西端（West End）、法拉格特广场（Farragut Square）。
**模拟时段**：2025-01 至 2025-12（第 1 月 = January 2025，第 12 月 = December 2025；每月简报给的是该月的真实数据）。
**五家店（真实门店）**：麦当劳 M 街店 McDonald's (1916 M St NW)，1916 M Street NW, Washington, DC 20036 (19th and M, Golden Triangle)；Chipotle 2000 Penn 店 Chipotle Mexican Grill (2000 Pennsylvania Ave NW)，2000 Pennsylvania Avenue NW, Lobby 15, Washington, DC 20006 (The Shops at 2000 Penn / Western Market, at the George Washington University campus)；Shake Shack 杜邦环岛店 Shake Shack (Dupont Circle)，1216 18th Street NW, Washington, DC 20036 (18th Street and Jefferson Place, just south of Dupont Circle)；CAVA 康涅狄格大道店 CAVA (1222 Connecticut Ave NW)，1222 Connecticut Avenue NW, Washington, DC 20036 (Connecticut Avenue between M and N Street, south of Dupont Circle)；达美乐 K 街店 Domino's Pizza (2029 K St NW)，2029 K Street NW, Suite 2, Washington, DC 20006 (K Street between 20th and 21st, at the edge of the West End and the Golden Triangle)。


程序版本 0.8.0；输出目录 `outputs/v08_dc/run2_bigmodel_reflection`。数据来自 `events.jsonl`、`financial_ledger.csv`、`initial_world.json`。老板的提案和裁判理由原文是英文，本文给中文译文（未翻译的保留英文并在文末列出），原文见同目录 `MONTHLY_REPORT_zh.md`。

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

每月一次调用：一条系统提示（约 10,501 字符）加一个 JSON 包（第 1 月约 25,131 字符，10,273 个输入 token）。JSON 包有 4 个顶层部分：`snapshot`, `proposals`, `env_kind`, `briefing`。原文逐月保存在 `prompts.jsonl`。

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
- 全区景气乘数 0.96（景气指数 1.0 → 0.96）：严寒、暴雪和交通中断压低需求；游行活动和地铁客流增长部分抵消。
- 金三角：需求乘数 0.98，人口变化 +0：就职期间的通行中断削弱办公区生意；返岗令尚未视为已到岗。
- 雾谷（GWU）：需求乘数 0.95，人口变化 +0：月初校园放假减少客流；春季 1 月 13 日开学。
- 法拉格特广场：需求乘数 0.97，人口变化 +0：办公核心区受就职典礼通行限制、惯常人群缺席；联邦出勤没有立即激增。
- 成本指数：食材包装 1.0，工资 1.0（environment_model）：1 月是成本起点；同比食材通胀和现行最低工资不算基准之上的新涨幅。
- 裁判公告：1 月的严寒、暴雪和交通中断使全区需求减少 4%。办公片区在就职典礼前后另受扰动，雾谷在 1 月 13 日开学前失去部分月初校园生意。杜邦环岛和西端无单独调整。不设人口变化。联邦返岗令不视为立即到岗。食材和工资指数从 1.00 起：年度通胀不算本轮以来的涨幅。各店的投入、招人和写明的窗口在限额内批准；宣传与设备支出分开记。全国菜单消息不自动改变各店计划。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价定为 11.5，保留超值定位；改为每日 06:00–23:00，取消稀薄的夜班，保住早中晚三餐；招 3 名全职当量员工到 21 人，人手集中在早餐和午餐高峰；投 2 万买厨房保温与出餐暂存设备提高出餐速度（另 1 万餐厅翻新） | 价格 11.5，开门 06:00，关门 23:00，招人 3，quality_investment_equipment 20,000，quality_investment_dining_room_refurbish 10,000 | - | 通过 | 写明的人手、设备、翻新和营业窗口都在支出与营业限额内。 | 执行：价格 11.5，支出 30,000，时间 -7 小时，营业窗口 06:00-23:00，员工 +3，质量 +0.0316。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| Chipotle 2000 Penn 店 | 客单价保持 17；招 3 人到 21 人，负责午餐装配、补料和餐厅清洁；每日 10:00–23:00 供应现有菜单；投 1.5 万买冷热食材保温设备、5 千建数字取餐台、5 千做食品安全、补料与出餐速度培训；广告 3 千 | 价格 17，招人 3，开门 10:00，关门 23:00，ingredient_holding_equipment 15,000，digital_pickup_station 5,000，crew_training 5,000，广告 3,000 | 退回 1 次（name the neighbourhood the advertising i），改了参数后送审 | 通过 | 人手、服务投入、提前开门和有预算的广告都可行且在限额内。 | 执行：价格 17，支出 25,000，时间 +1 小时，营业窗口 10:00-23:00，员工 +3，质量 +0.0283，广告 3,000 投雾谷（GWU）。实扣 28,000，比参数合计 3,000 多 25,000（裁判补的金额）。引擎备注：quality_delta set to 0.0283 by the town's rule for a spend of 25000 |
| Shake Shack 杜邦环岛店 | 客单价保持 19，员工保持 23 人不招不裁；每日 10:00–24:00；投 2 万买厨房保温设备并安装，保证午晚高峰汉堡温度和一致性；花 4 千在杜邦环岛做付费广告，突出高端汉堡、室内座位和晚间营业 | 价格 19，招人 0，开门 10:00，关门 24:00，质量投入 20,000，广告 4,000 | 退回 2 次（促销有名无金额），改了参数后送审 | 通过 | 设备投入和写明片区的广告在预算内；人手和营业时间不变。 | 执行：价格 19，支出 20,000，质量 +0.0243，广告 4,000 投杜邦环岛。引擎备注：quality_delta set to 0.0243 by the town's rule for a spend of 20000 |
| CAVA 康涅狄格大道店 | 客单价保持 15.5；招 3 人从 17 到 20 人，支持午餐出餐量和数字取餐订单的准确性；每日 10:00–22:00（提前 1 小时开门）；投 2 万买冷藏食材暂存设备和装配线保温设备 | 价格 15.5，招人 3，开门 10:00，关门 22:00，质量投入 20,000 | - | 通过 | 招 3 人、提前开门和写明的保温设备符合营业与投入要求。 | 执行：价格 15.5，支出 20,000，时间 +1 小时，营业窗口 10:00-22:00，员工 +3，质量 +0.0243。引擎备注：quality_delta set to 0.0243 by the town's rule for a spend of 20000 |
| 达美乐 K 街店 | 客单价保持 27，每日 10:00–24:00；招 5 人到 14 人，专注午晚高峰的制作、调度和配送；投 1.5 万买保温配送袋和控温取餐保温设备，减少"披萨冷了"的投诉 | 价格 27，招人 5，开门 10:00，关门 24:00，质量投入 15,000 | 退回 1 次（促销有名无金额），改了参数后送审 | 通过 | 招 5 人正好到每月招人上限；配送设备是合规的投入。 | 执行：价格 27，支出 15,000，员工 +5，质量 +0.0197。引擎备注：quality_delta set to 0.0197 by the town's rule for a spend of 15000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 24,219 | 278,516 | 107,804 | 33,050 | 7,012 | 06:00-23:00 | 269.5 | 121,433 | 30,000 | 0 | -20,784 | 479,216 | 11.5 | 21 | 17 | 1.03 | 1.000 | - |
| Chipotle 2000 Penn 店 | 15,604 | 265,267 | 82,522 | 13,388 | 7,254 | 10:00-23:00 | 206.3 | 109,290 | 28,000 | 3,000 | +24,814 | 424,814 | 17 | 21 | 13 | 1.11 | 1.000 | 雾谷（GWU） 0.97→0.98 |
| Shake Shack 杜邦环岛店 | 16,445 | 312,463 | 92,445 | 25,359 | 8,232 | 10:00-00:00 | 231.1 | 126,547 | 24,000 | 4,000 | +35,880 | 530,880 | 19 | 23 | 14 | 1.27 | 1.000 | 杜邦环岛 0.95→0.96 |
| CAVA 康涅狄格大道店 | 15,347 | 237,885 | 75,900 | 17,429 | 6,516 | 10:00-22:00 | 189.7 | 93,489 | 20,000 | 0 | +24,551 | 384,551 | 15.5 | 20 | 12 | 1.20 | 1.000 | - |
| 达美乐 K 街店 | 4,028 | 108,765 | 56,271 | 6,881 | 2,293 | 10:00-00:00 | 140.7 | 51,120 | 15,000 | 0 | -22,799 | 149,201 | 27 | 14 | 14 | 0.97 | 1.000 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 28，07时 71，08时 79，09时 43，10时 24，11时 48，12时 85，13时 69，14时 29，15时 21，16时 24，17时 43，18时 80，19时 74，20时 45，21时 27，22时 18
- Chipotle 2000 Penn 店：10时 21，11时 42，12时 75，13时 61，14时 26，15时 19，16时 21，17时 38，18时 71，19时 66，20时 40，21时 24，22时 15
- Shake Shack 杜邦环岛店：10时 22，11时 44，12时 78，13时 63，14时 27，15时 19，16时 22，17时 39，18时 73，19时 68，20时 41，21时 24，22时 16，23时 13
- CAVA 康涅狄格大道店：10时 22，11时 43，12时 76，13时 62，14时 26，15时 19，16时 22，17时 38，18时 72，19时 67，20时 41，21时 24
- 达美乐 K 街店：10时 5，11时 11，12时 19，13时 15，14时 7，15时 5，16时 5，17时 10，18时 18，19时 17，20时 10，21时 6，22时 4，23时 3

全镇本月：五店客流合计 75,644 份，收入合计 1,202,896，净利合计 +41,661；居民预算 3,683,145，花在别处 2,480,249。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Raised check to $11.50, cut hours to 06:00–23:00, added 3 staff and spent $30,000 on equipment/refurbishment. Sold 24,219 meals for $278,516; no customers turned away, load 64%. Food costs were $121,433, wages $107,804 and rent $33,050. Operating profit was $9,216; investment left a $20,784 net loss. Quality rose to 1.0316; reputation stayed 1.0. Golden Triangle and Farragut supplied most revenue. No prior sales baseline establishes growth. Capacity is ample; cash returns need attention.
  手册：Keep the $11.50 check and 06:00–23:00 hours provisionally; review demand and margins before changing either. Use the upgraded kitchen and dining room rather than repeat major spending. Pause hiring: 64% load and no turnaways do not justify more capacity. Review hourly demand and shift coverage, concentrating existing staff at breakfast and lunch and testing leaner off-peak coverage. Track food costs, wages, operating profit and cash monthly. Test a small, measurable lunch offer aimed at Golden Triangle and Farragut customers; retain it only if incremental margin covers its cost. Check whether sales improve after January disruption before judging the schedule or price; do not assume the quality gain has improved reputation.
- **Chipotle 2000 Penn 店** 教训：Held the $17 check, added 3 staff (21 total), opened 10–23 and spent $25,000 on equipment/training plus $3,000 on ads. Sold 15,604 meals for $265,267; no prior sales baseline to judge growth. Food costs were $109,290, wages $82,522 and rent $13,388. Operating profit was $52,814; net was $24,814 after investment/ads. Quality rose to 1.1083; reputation stayed 1.0. All demand was served at 68.5% load. Foggy Bottom supplied $117,139 of sales, but its awareness barely rose. Capacity is ample; more expansion is not yet justified.
  手册：Keep the $17 check, existing menu and service improvements. Hold staffing at 21 for now; avoid further hiring or equipment purchases while load is only 68.5%. Track hourly sales and labor use to test whether the 10:00 opening earns its cost, then adjust shifts or hours if warranted. Maintain food-safety, replenishment and pickup routines. Do not automatically repeat the $3,000 Foggy Bottom ad buy: awareness rose only 0.0054 from an already high base, and I cannot isolate incremental sales. Try a small, measured outreach test in lower-awareness Dupont Circle, comparing added sales with spend. Preserve cash and watch whether quality gains translate into reputation and repeat demand.
- **Shake Shack 杜邦环岛店** 教训：Kept the $19 check, 23 staff and 10:00–24:00 hours; spent $20,000 on holding equipment and $4,000 on Dupont ads. Sold 16,445 meals for $312,463 revenue, with no customers turned away at 80.65% load. Variable costs were $126,547, wages $92,445 and rent $25,359. Operating profit was $59,880; net profit after spending was $35,880. Quality rose to 1.2743; reputation stayed 1.0. Dupont awareness rose only 0.0117. We remained profitable in a disrupted month, but I cannot establish sales growth or ad payback from one month.
  手册：Keep the $19 check, 23 staff and current hours for now: capacity covered all demand with room to spare. Retain and maintain the new holding equipment; do not repeat the capital spend without evidence of need. Pause the $4,000 Dupont campaign rather than assume its small awareness gain paid for itself. Track meals, margins, quality and reputation as disruption eases. Golden Triangle and Farragut Square supplied our largest revenue streams; next test a small, measurable office-area promotion, judging incremental profit rather than awareness alone. Review sales by hour before changing hours or staffing, and use spare capacity before hiring.
- **CAVA 康涅狄格大道店** 教训：Kept the $15.50 check, added 3 staff to reach 20, opened 10–22 and spent $20,000 on staging/holding equipment. Sold 15,347 meals for $237,885; food costs were $93,489, wages $75,900 and rent $17,429. Operating profit was $44,551; net was $24,551 after equipment. Quality rose to 1.2043, but reputation stayed 1.0. No customers were turned away at 68.2% service load. Golden Triangle and Farragut supplied most sales. We were profitable, but spare capacity means more hiring is not justified yet.
  手册：Hold the $15.50 check and retain the improved staging/holding equipment. Keep 20 staff and 10–22 hours provisionally; track hourly sales and labor use before deciding whether the earlier opening earns its cost. Pause further hiring and equipment spending: current capacity exceeds demand, and the quality gain has not yet moved reputation. Test a small, measured promotion aimed at Golden Triangle and Farragut customers, our largest revenue sources. Compare incremental contribution with promotion costs, and stop if it does not pay. Track repeat demand, reputation and service load before expanding.
- **达美乐 K 街店** 教训：Held the $27 check and 10:00–24:00 hours, hired five to reach 14 staff, and spent $15,000 on delivery/pickup equipment. Sold 4,028 meals for $108,765; no customers were turned away. Wages were $56,271, food costs $51,120 and rent $6,881. Operating loss was $7,799; net loss $22,799. Quality rose to 0.9697; reputation stayed 1.0. West End supplied the most revenue. At 52.4% capacity use, staffing exceeded demand; better quality alone did not deliver profitability.
  手册：Keep the delivery bags and heated holding equipment; avoid further equipment spending until it earns its keep. Hold the $27 check initially. Reverse excess staffing through a smaller roster and tighter peak scheduling, checking service quality and turnaways before further cuts. Review hourly sales before changing 10:00–24:00 hours. Track operating profit separately from one-off investment costs. West End and Foggy Bottom are our largest customer sources; try a small, measured promotion there only after labor costs are under control. Do not assume demand will rebound enough to solve the loss; preserve cash and expand staffing only when sustained sales justify it.

### 第 2 月

**环境调控**（裁判依据当月简报设定）

- 简报：February 2025（2025-02）
- 全区景气乘数 1.01（景气指数 0.96 → 0.9696）：1 月严重扰动的部分恢复略盖过 2 月降雪、信心下滑和就业疲软。
- 金三角：需求乘数 1.04，人口变化 +0：就职扰动结束，月末返岗带来小幅出勤增长；空置和解雇限制恢复。
- 雾谷（GWU）：需求乘数 1.04，人口变化 +0：整月上课扭转 1 月校园疲软的大部分，校假和 2 月 15–17 日地铁中断部分抵消。
- 法拉格特广场：需求乘数 1.05，人口变化 +0：办公核心区从 1 月扰动恢复，加上月末返岗的小幅增长；不假设永久人口流入。
- 成本指数：食材包装 1.0，工资 1.0（environment_model）：保持 1 月水平：同比食材通胀和餐厅菜单涨价不构成月度成本变化；无新的工资上涨。
- 裁判公告：2 月仍然艰难：降雪、信心走弱和联邦裁员压制需求。全区需求比 1 月升 1%，是从 1 月严重扰动中部分恢复，不是回到正常。金三角和法拉格特从就职扰动恢复并因月末返岗略有增长，空置限制改善。雾谷受益于整月上课，2 月 17 日停课和地铁施工部分抵消。杜邦环岛和西端无额外变化，不设人口流动。食材和工资指数保持 1 月水平。五份计划照批。继续用设备和流程不算新投入；CAVA 的宣传只记为广告。减员照常受按小时产能和服务后果的约束。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价提到 12，仍是五家里最低；裁 2 人从 21 到 19 人；保持每日 06:00–23:00，保住早中晚三餐 | 价格 12，裁员 2，开门 06:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 提价和裁 2 人在限额内；写明的窗口不变。 | 执行：价格 12，员工 -2 |
| Chipotle 2000 Penn 店 | 客单价保持 17，21 人不招，10:00–23:00 不变；延续现有的补料、食品安全、取餐和清洁流程（即持有） | 价格 17，招人 0，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 维持现状，没有新支出，也不改质量。 | 执行：价格 17 |
| Shake Shack 杜邦环岛店 | 客单价 19、23 人、10:00–24:00 都不变；继续用 1 月买的保温设备，盯着午晚餐排队情况（即持有） | 价格 19，招人 0，裁员 0，开门 10:00，关门 24:00 | 退回 2 次（name the neighbourhood the advertising i），改了参数后送审 | 通过 | 价格、人手、时间不变有效；继续用已有设备不算新投入。 | 执行：价格 19 |
| CAVA 康涅狄格大道店 | 客单价 15.5、20 人、10:00–22:00 不变；花 3 千在金三角做定向广告，宣传现有碗类、皮塔和提前下单自取，按正价 | 价格 15.5，招人 0，开门 10:00，关门 22:00，广告 3,000 | 退回 2 次（促销有名无金额），改了参数后送审 | 通过 | 定向广告在预算内；正价宣传只记为广告，不给促销吸引力。 | 执行：价格 15.5，广告 3,000 投金三角 |
| 达美乐 K 街店 | 裁 3 人从 14 到 11 人，人手集中在午晚餐制作、调度和配送；客单价 27、10:00–24:00 不变；继续用现有配送袋和保温设备，本月不再有一次性支出 | 价格 27，裁员 3，开门 10:00，关门 24:00 | - | 通过 | 裁 3 人后人数仍合规；设备不变，没有新支出或质量效果。 | 执行：价格 27，员工 -3 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 22,963 | 275,560 | 97,537 | 33,050 | 7,012 | 06:00-23:00 | 243.8 | 120,144 | 0 | 0 | +17,816 | 497,033 | 12 | 19 | 17 | 1.03 | 1.000 | - |
| Chipotle 2000 Penn 店 | 16,348 | 277,920 | 82,522 | 13,388 | 7,254 | 10:00-23:00 | 206.3 | 114,503 | 0 | 0 | +60,254 | 485,067 | 17 | 21 | 13 | 1.11 | 1.000 | 雾谷（GWU） 0.98→0.97 |
| Shake Shack 杜邦环岛店 | 17,151 | 325,868 | 92,445 | 25,359 | 8,232 | 10:00-00:00 | 231.1 | 131,977 | 0 | 0 | +67,856 | 598,735 | 19 | 23 | 14 | 1.27 | 1.000 | 杜邦环岛 0.96→0.96 |
| CAVA 康涅狄格大道店 | 16,071 | 249,098 | 75,900 | 17,429 | 6,516 | 10:00-22:00 | 189.7 | 97,895 | 3,000 | 3,000 | +48,357 | 432,908 | 15.5 | 20 | 12 | 1.20 | 1.000 | 金三角 0.90→0.92 |
| 达美乐 K 街店 | 4,188 | 113,075 | 44,426 | 6,881 | 2,293 | 10:00-00:00 | 111.0 | 53,145 | 0 | 0 | +6,330 | 155,530 | 27 | 11 | 14 | 0.97 | 1.000 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 26，07时 68，08时 75，09时 41，10时 23，11时 45，12时 81，13时 65，14时 28，15时 20，16时 23，17时 40，18时 76，19时 70，20时 43，21时 25，22时 17
- Chipotle 2000 Penn 店：10时 22，11时 44，12时 79，13时 64，14时 27，15时 20，16时 22，17时 40，18时 74，19时 69，20时 42，21时 25，22时 16
- Shake Shack 杜邦环岛店：10时 23，11时 46，12时 81，13时 66，14时 28，15时 20，16时 23，17时 40，18时 76，19时 71，20时 43，21时 25，22时 17，23时 13
- CAVA 康涅狄格大道店：10时 23，11时 45，12时 80，13时 65，14时 28，15时 20，16时 23，17时 40，18时 75，19时 70，20时 43，21时 25
- 达美乐 K 街店：10时 6，11时 11，12时 20，13时 16，14时 7，15时 5，16时 6，17时 10，18时 19，19时 17，20时 11，21时 6，22时 4，23时 3

全镇本月：五店客流合计 76,721 份，收入合计 1,241,521，净利合计 +200,612；居民预算 3,833,760，花在别处 2,592,239。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Raised check to $12, cut staff from 21 to 19 and kept 06:00–23:00 hours. Meals fell 5.2% to 22,963 and revenue fell 1.1% to $275,560. Food costs were $120,144, wages $97,537 and rent $33,050. Operating profit rose to $17,816; with no investment, net profit matched it. Load was 67%, with no turnaways; quality and reputation stayed unchanged. Golden Triangle and Farragut still supplied most revenue. Lower staffing costs helped profit despite softer sales; I cannot isolate the price effect.
  手册：Keep the $12 check, 19 staff and 06:00–23:00 hours provisionally: profit improved without turnaways or a quality decline. Drop the old $11.50 price target and avoid new hiring or major investment while capacity remains ample. Review hourly demand before further staffing or hours cuts; protect breakfast and lunch coverage. Track meals, revenue, food costs, wages, profit, service load and reputation monthly. Test a small, measurable lunch offer for Golden Triangle and Farragut customers, retaining it only if incremental margin covers its cost. Watch whether volume keeps falling at $12; do not attribute this month's decline solely to price or assume unchanged quality will lift reputation.
- **Chipotle 2000 Penn 店** 教训：Held $17, 21 staff and 10–23 hours; maintained routines with no new spending. Sold 16,348 meals, up 4.8%; revenue rose to $277,920. Food costs were $114,503, wages $82,522 and rent $13,388. Operating and net profit were $60,254; cash reached $485,067. Quality stayed 1.1083 and reputation 1.0. Served all demand at 71.7% load; Foggy Bottom remained our largest customer source. Sales improved without fresh ads or investment, though I cannot attribute the gain to our choices. Spare capacity still argues against expansion.
  手册：Keep the $17 check, 21 staff and 10–23 hours for now, with replenishment, food-safety, pickup and cleaning routines intact. Avoid additional hiring or equipment while load remains 71.7% and no customers are turned away. Track hourly sales and labor use before changing the 10:00 opening or shifts. Do not resume broad Foggy Bottom advertising automatically: awareness remains high, and this month’s sales grew without it. Try a small, measured Dupont Circle outreach test, comparing incremental margin with spend; it remains untested. Preserve cash, monitor food costs and profit, and watch whether steady quality eventually improves reputation or repeat demand.
- **Shake Shack 杜邦环岛店** 教训：Held $19, 23 staff and 10:00–24:00 hours; kept holding equipment with no new spend or ads. Meals rose 4.3% to 17,151 and revenue to $325,868. Variable costs rose to $131,977; wages stayed $92,445 and rent $25,359. Operating and net profit were $67,856, versus January's $59,880 operating and $35,880 net. Quality and reputation held steady; no customers were turned away at 84.11% load. Dupont awareness slipped slightly. Existing capacity covered growth; these results do not isolate equipment or advertising effects.
  手册：Keep the $19 check, 23 staff and 10:00–24:00 hours while demand fits capacity. Maintain holding equipment without repeating capital spending absent a demonstrated need. Keep broad Dupont advertising paused: awareness slipped slightly without it, but I still have no evidence of profitable payback. Golden Triangle and Farragut Square remain our largest revenue sources; next test a small, measurable office-area promotion and judge incremental profit, not awareness alone. Track meal volume, variable cost per meal, margins, quality, reputation and peak queues. Review hourly sales before changing staffing or hours; use spare capacity before hiring, but watch the rise in load.
- **CAVA 康涅狄格大道店** 教训：Held $15.50, 20 staff and 10–22 hours; spent $3,000 advertising in Golden Triangle. Sold 16,071 meals, up 4.7%; revenue reached $249,098. Food costs rose to $97,895; wages stayed $75,900 and rent $17,429. Operating profit was $51,357; net was $48,357 after ads. Golden Triangle awareness rose to 0.9181, but reputation stayed 1.0. Served all demand at 71.4% capacity. Sales improved, but I cannot separate advertising gains from the broader recovery; spare capacity still argues against hiring.
  手册：Keep the $15.50 check, improved staging/holding equipment, 20 staff and provisional 10–22 hours. Avoid more hiring or equipment spending while capacity remains spare. Log hourly sales and labor use to judge whether early opening pays. Golden Triangle advertising raised awareness, but its incremental profit remains unproven; do not scale it yet. Next, test a pause in advertising and compare district sales and contribution, allowing for changing demand. Resume only if evidence supports covering its cost. Track quality, reputation, repeat demand and service load; stable reputation despite improved quality does not justify further quality investment yet.
- **达美乐 K 街店** 教训：Cut staff from 14 to 11, kept $27 checks and 10:00–24:00 hours, reused equipment and spent nothing new. Sales rose from 4,028 to 4,188 meals; revenue reached $113,075. Wages fell to $44,426; food costs rose to $53,145; rent held at $6,881. Operating and net profit were $6,330, versus last month's losses. Quality stayed 0.9697 and reputation 1.0; no customers were turned away at 69% capacity use. West End remained our largest customer source. The smaller roster supported demand profitably without measured service damage.
  手册：Keep 11 staff with lunch/dinner preparation, dispatch and delivery coverage; hold the $27 check and 10:00–24:00 hours for now. Retain insulated bags and heated holding equipment without new spending. Do not return to 14 staff without sustained demand to justify it; avoid further cuts until peak-hour loads, quality and turnaways support them. Review hourly sales before changing hours. Track food costs, wages, operating profit and investment separately. With labor costs lower and profit positive, try a small, capped promotion in West End and Foggy Bottom, measuring incremental contribution rather than revenue alone. Preserve cash and stop the promotion if added sales do not cover its costs.

### 第 3 月

**环境调控**（裁判依据当月简报设定）

- 简报：March 2025（2025-03）
- 全区景气乘数 1.03（景气指数 0.9696 → 0.9987）：回暖、冬季扰动恢复和樱花访客盖过信心疲软；地铁同比增长不当作月度增长。
- 杜邦环岛：需求乘数 1.01，人口变化 +0：户外休闲和访客活动带来小幅本地增益。
- 金三角：需求乘数 1.02，人口变化 +0：更多联邦机构返岗，工作日生意超过 2 月的部分恢复。
- 雾谷（GWU）：需求乘数 0.98，人口变化 +0：春假和新开的 Panda Express 抵消了国务院返岗的部分增益。
- 西端：需求乘数 1.01，人口变化 +0：首个樱花访客周末给酒店带来小幅增益。
- 法拉格特广场：需求乘数 1.025，人口变化 +0：联邦出勤更满，支撑办公核心区的工作日早餐和午餐。
- 成本指数：食材包装 1.005，工资 1.0（environment_model）：小幅包装成本上调反映新的金属关税，对食材影响有限；同比对比不构成本轮以来的同等涨幅。
- 裁判公告：3 月回暖、冬季扰动减少和月末樱花访客支撑全区需求回升 3%，信心疲软有所抵消。联邦返岗范围扩大，办公区略有额外增长。雾谷因春假和新校园竞争净下降，国务院返岗部分抵消。杜邦环岛和西端有小幅访客增益。不设人口变化。食材包装因新关税压力小幅上调；工资不变。五份计划全部通过。麦当劳和 Chipotle 的培训算质量投入；达美乐的数字宣传只算广告。既有设备和不变的经营不给额外效果。高峰服务约束继续适用。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价 12、06:00–23:00 不变；19 人全留，办公出勤回升时保住早餐和午餐服务；投 8 千做结构化培训：餐厅卫生、洗手间巡检、食品温度检查、订单准确性，含督导实操和经理认证 | 价格 12，开门 06:00，关门 23:00，quality_investment_training 8,000 | - | 通过 | 写明的培训是可行的质量投入；人手、价格、窗口不变且合规。 | 执行：价格 12，支出 8,000，质量 +0.0117。引擎备注：quality_delta set to 0.0117 by the town's rule for a spend of 8000 |
| Chipotle 2000 Penn 店 | 客单价 17、21 人、10:00–23:00 不变；花 1 万做补料、份量一致、食品安全、午餐出餐速度和餐厅清洁的追加培训；菜单和取餐服务不变 | 价格 17，招人 0，开门 10:00，关门 23:00，crew_training 10,000 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 员工培训算质量投入，在支出限额内；其余不变。 | 执行：价格 17，支出 10,000，质量 +0.0142。引擎备注：quality_delta set to 0.0142 by the town's rule for a spend of 10000 |
| Shake Shack 杜邦环岛店 | 客单价 19、23 人、10:00–24:00 都不变（持有） | 价格 19，招人 0，裁员 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 维持现有价格、人手和时间可行，无自由支出。 | 执行：价格 19 |
| CAVA 康涅狄格大道店 | 客单价 15.5、20 人、10:00–22:00 都不变（持有） | 价格 15.5，招人 0，开门 10:00，关门 22:00 | 退回 2 次（name the neighbourhood the advertising i），改了参数后送审 | 通过 | 计划维持现状，在限额内，无新支出。 | 执行：价格 15.5 |
| 达美乐 K 街店 | 客单价 27、11 人、10:00–24:00 不变；花 1,500 向西端公寓居民和酒店客做数字广告，宣传正价外送和自取；设备不新投 | 价格 27，招人 0，裁员 0，开门 10:00，关门 24:00，广告 1,500 | 退回 2 次（促销有名无金额），改了参数后送审 | 通过 | 定向数字广告写得明确且可负担；继续用设备不算新的质量投入。 | 执行：价格 27，广告 1,500 投西端 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 24,157 | 289,879 | 97,537 | 33,050 | 7,012 | 06:00-23:00 | 243.8 | 126,831 | 8,000 | 0 | +17,449 | 514,481 | 12 | 19 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 17,034 | 289,574 | 82,522 | 13,388 | 7,254 | 10:00-23:00 | 206.3 | 119,736 | 10,000 | 0 | +56,675 | 541,742 | 17 | 21 | 13 | 1.12 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 17,834 | 338,851 | 92,445 | 25,359 | 8,232 | 10:00-00:00 | 231.1 | 137,712 | 0 | 0 | +75,103 | 673,838 | 19 | 23 | 14 | 1.27 | 1.000 | 杜邦环岛 0.96→0.96 |
| CAVA 康涅狄格大道店 | 16,699 | 258,836 | 75,900 | 17,429 | 6,516 | 10:00-22:00 | 189.7 | 102,102 | 0 | 0 | +56,889 | 489,797 | 15.5 | 20 | 12 | 1.20 | 1.000 | 金三角 0.92→0.91 |
| 达美乐 K 街店 | 4,347 | 117,368 | 44,426 | 6,881 | 2,293 | 10:00-00:00 | 111.0 | 55,351 | 1,500 | 1,500 | +6,917 | 162,447 | 27 | 11 | 14 | 0.97 | 1.000 | 西端 0.92→0.93 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 28，07时 71，08时 79，09时 43，10时 24，11时 48，12时 85，13时 69，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 17
- Chipotle 2000 Penn 店：10时 23，11时 46，12时 82，13时 67，14时 28，15时 21，16时 23，17时 41，18时 77，19时 72，20时 44，21时 26，22时 17
- Shake Shack 杜邦环岛店：10时 24，11时 47，12时 84，13时 68，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 17，23时 14
- CAVA 康涅狄格大道店：10时 23，11时 47，12时 83，13时 68，14时 29，15时 21，16时 23，17时 42，18时 78，19时 73，20时 44，21时 26
- 达美乐 K 街店：10时 6，11时 12，12时 21，13时 17，14时 7，15时 5，16时 6，17时 10，18时 19，19时 18，20时 11，21时 6，22时 4，23时 3

全镇本月：五店客流合计 80,071 份，收入合计 1,294,507，净利合计 +213,032；居民预算 3,983,737，花在别处 2,689,230。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Kept the $12 check, 19 staff and 06:00–23:00 hours; spent $8,000 on training. Meals rose 5.2% to 24,157 and sales rose 5.2% to $289,879. Food/packaging cost $126,831; wages stayed $97,537 and rent $33,050. Operating profit rose to $25,449, but training left net profit at $17,449, slightly below February. Quality rose to 1.0433; reputation stayed 1.0. Load was 71%, with no turnaways. Golden Triangle and Farragut remained our largest customer sources. Training improved measured quality, but I cannot credit it for the sales recovery.
  手册：Keep $12 pricing, 19 staff and 06:00–23:00 hours provisionally; capacity still exceeds demand. Retain sanitation, temperature and accuracy routines from training, but do not repeat the $8,000 spend automatically or assume quality gains will lift reputation. Avoid hiring or capacity expansion for now. Review hourly sales before changing coverage, protecting breakfast and lunch. Try a small, tracked lunch offer for Golden Triangle and Farragut customers; retain it only if incremental margin covers its cost. Track food cost per meal, sales, operating and net profit, quality, reputation and turnaways. Distinguish demand recovery from effects of our own changes.
- **Chipotle 2000 Penn 店** 教训：Kept $17, 21 staff, 10–23 hours and menu/pickup; spent $10,000 on training. Meals rose 4.2% to 17,034; sales reached $289,574. Food/packaging cost $119,736; wages stayed $82,522 and rent $13,388. Operating profit rose to $66,675, but net fell to $56,675 after training. Quality rose to 1.1225; reputation stayed 1.0. Served all demand at 74.8% load; Foggy Bottom remained our largest customer source. Training improved quality, but its sales payoff is unproven; spare capacity still makes expansion unnecessary.
  手册：Retain $17, 21 staff, 10–23 hours, existing menu and pickup. Keep replenishment, portion, food-safety, lunch-flow and cleaning routines. Avoid hiring or equipment expansion while all demand is served with spare capacity. Do not repeat $10,000 training automatically: quality improved, but reputation did not and incremental sales returns are unclear. Track quality, repeat demand, hourly sales and labor use before changing shifts or hours. Keep broad Foggy Bottom ads off for now given high awareness. Try the still-untested small Dupont outreach campaign with a fixed budget; judge incremental contribution after food costs and campaign spend. Monitor food/packaging costs and margins; preserve cash rather than chase volume.
- **Shake Shack 杜邦环岛店** 教训：Held $19, 23 staff and 10:00–24:00 hours with no new spending or ads. Meals rose 4.0% to 17,834 and revenue to $338,851. Variable costs rose to $137,712; wages held at $92,445 and rent at $25,359. Net profit rose to $75,103 from $67,856. Quality stayed 1.2743 and reputation 1.0. Served all demand at 87.46% load; Golden Triangle and Farragut Square led sales. Dupont awareness slipped to 0.9557. Unchanged operations covered growth profitably, but shrinking spare capacity warrants watching.
  手册：Keep the $19 check, 23 staff and 10:00–24:00 hours while service holds up. Maintain existing equipment; avoid new capital spending without a demonstrated need. Keep broad Dupont ads paused: awareness is slipping slightly, but profitable payback remains unproven. The office-area promotion was not tested this month; next try a small, measurable campaign focused on Golden Triangle or Farragut Square, judging incremental profit rather than awareness alone. With load now 87.46%, track peak queues and hourly sales before adding demand, staff or hours. Monitor meals, variable cost per meal, margins, quality and reputation; use spare capacity cautiously and revisit staffing if queues or lost sales emerge.
- **CAVA 康涅狄格大道店** 教训：Held $15.50, 20 staff and 10–22 hours; paused advertising and made no investments. Sold 16,699 meals, up 3.9%, for $258,836 revenue. Food/packaging cost $102,102; wages stayed $75,900 and rent $17,429. Net profit rose to $56,889. Quality and reputation stayed unchanged; no demand was turned away at 74.2% service load. Golden Triangle awareness slipped to 0.9127. Profit improved without ads, but recovering demand prevents concluding ads had no value. Spare capacity still argues against expansion.
  手册：Keep the $15.50 check, 20 staff, existing equipment and provisional 10–22 hours. Maintain the advertising pause: sales and profit grew without spending, though demand recovery confounds the comparison. Do not add staff, equipment or quality spending while capacity is spare and reputation remains flat. Track district sales, contribution and awareness, especially Golden Triangle; resume a small ad test only with a clear cost-recovery benchmark. Next, log hourly sales and labor use to test whether the opening window earns its keep before changing hours. Watch food/packaging cost per meal, service load and reputation; preserve service quality as demand grows.
- **达美乐 K 街店** 教训：Held $27 checks, 11 staff and 10:00–24:00 hours; spent $1,500 on West End ads. Sales rose to 4,347 meals and $117,368 revenue. Food/packaging cost $55,351, wages $44,426 and rent $6,881. Operating profit was $8,417; net profit $6,917 versus $6,330 last month. Quality stayed 0.9697, reputation 1.0; no customers were turned away at 71.6% load. West End led revenue at $39,960; awareness rose to 0.9276. Staffing still works, but seasonal recovery means I cannot credit ads alone for growth.
  手册：Keep the $27 check, 11 staff and 10:00–24:00 hours; retain delivery bags and heated pickup equipment without new investment. Maintain peak lunch/dinner preparation and dispatch coverage. Avoid hiring or further cuts until hourly loads, quality and turnaways justify changes. West End remains the largest customer source, but its high awareness and small awareness gain do not justify scaling ads. Next, test a lower or zero ad budget and compare district sales and contribution, allowing for seasonal demand changes. Retain ads only if incremental margin covers spending; avoid broad discounts. Track food/packaging costs, wages, operating profit and advertising separately, and preserve cash.

### 第 4 月

**环境调控**（裁判依据当月简报设定）

- 简报：April 2025（2025-04）
- 全区景气乘数 1.01（景气指数 0.9987 → 1.0087）：更暖更干的天气和 4 月市中心活动使需求比 3 月略好，尽管信心和联邦就业走弱。
- 雾谷（GWU）：需求乘数 1.02，人口变化 +0：春假结束，上课到 4 月 28 日；既有竞争持续，大学预算削减压低改善。
- 成本指数：食材包装 1.015，工资 1.0（environment_model）：进口和包装关税压力使食材水平从 1.005 小幅上调；鸡蛋回落部分抵消；无新的工资上涨。
- 裁判公告：4 月更暖更干的天气和市中心活动人群使全区需求比 3 月增 1%，信心疲软和联邦裁员有所抵消。办公片区保持不变：地铁旺盛不构成办公出勤的同等月度增长。雾谷因春假结束增 2%，校园竞争仍在。杜邦环岛和西端保持 3 月的访客水平不再加。临时访客不算人口增长。食材包装升到 1 月的 1.015，鸡蛋回落部分抵消；工资不变。五份计划全部通过。麦当劳调客单价，Shake Shack 加 1 人，CAVA 试提前开门。延续流程和设备不给新投入效果。达美乐暂停广告无新效果。按小时的人手、产能、工资和水电规则继续适用。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 通过调菜单价格和销售结构把客单价提到 12.5，保留超值菜单；19 人、06:00–23:00 不变 | 价格 12.5，开门 06:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 客单价调整在限额内；人手和窗口不变。 | 执行：价格 12.5 |
| Chipotle 2000 Penn 店 | 客单价 17、21 人、10:00–23:00 不变；菜单、取餐、补料、食品安全和清洁流程照旧（持有） | 价格 17，招人 0，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 维持现状可行；延续流程不算新的质量投入。 | 执行：价格 17 |
| Shake Shack 杜邦环岛店 | 客单价 19、10:00–24:00 不变；招 1 人从 23 到 24 人，加强午晚高峰人手 | 价格 19，招人 1，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 加 1 人在招人限额内，现金足够。 | 执行：价格 19，员工 +1 |
| CAVA 康涅狄格大道店 | 客单价 15.5、20 人不变；窗口延长到 07:00–22:00，早上用现有碗类和皮塔服务通勤者、附近居民和上班族；按各小时预期客流排班，高峰全员 | 价格 15.5，招人 0，开门 07:00，关门 22:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 提前开门允许；按小时排班的工资和产能规则照常适用。 | 执行：价格 15.5，时间 +3 小时，营业窗口 07:00-22:00 |
| 达美乐 K 街店 | 客单价 27、11 人、10:00–24:00 不变；暂停西端广告，本月广告 0；继续用现有配送袋和保温设备 | 价格 27，招人 0，裁员 0，开门 10:00，关门 24:00，广告 0 | 退回 2 次（name the neighbourhood the advertising i），改了参数后送审 | 通过 | 维持现状、暂停广告可行；已有设备无新投入效果。 | 执行：价格 27 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 21,716 | 271,446 | 97,537 | 33,050 | 7,012 | 06:00-23:00 | 243.8 | 119,596 | 0 | 0 | +14,250 | 528,731 | 12.5 | 19 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 17,413 | 296,024 | 82,522 | 13,388 | 7,254 | 10:00-23:00 | 206.3 | 123,285 | 0 | 0 | +69,575 | 611,317 | 17 | 21 | 13 | 1.12 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 18,135 | 344,566 | 96,464 | 25,359 | 8,232 | 10:00-00:00 | 241.1 | 141,007 | 0 | 0 | +73,504 | 747,342 | 19 | 24 | 14 | 1.27 | 1.000 | 杜邦环岛 0.96→0.95 |
| CAVA 康涅狄格大道店 | 22,084 | 342,308 | 96,838 | 17,429 | 8,145 | 07:00-22:00 | 242.1 | 136,031 | 0 | 0 | +83,864 | 573,661 | 15.5 | 20 | 15 | 1.20 | 1.000 | 金三角 0.91→0.91 |
| 达美乐 K 街店 | 4,424 | 119,439 | 44,426 | 6,881 | 2,293 | 10:00-00:00 | 111.0 | 56,710 | 0 | 0 | +9,130 | 171,577 | 27 | 11 | 14 | 0.97 | 1.000 | 西端 0.93→0.93 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 26，07时 58，08时 65，09时 35，10时 22，11时 44，12时 78，13时 64，14时 27，15时 20，16时 22，17时 39，18时 73，19时 69，20时 42，21时 24，22时 16
- Chipotle 2000 Penn 店：10时 24，11时 47，12时 84，13时 68，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 17
- Shake Shack 杜邦环岛店：10时 24，11时 48，12时 86，13时 70，14时 29，15时 21，16时 24，17时 43，18时 80，19时 75，20时 45，21时 27，22时 18，23时 14
- CAVA 康涅狄格大道店：07时 63，08时 70，09时 38，10时 24，11时 48，12时 85，13时 69，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26
- 达美乐 K 街店：10时 6，11时 12，12时 21，13时 17，14时 7，15时 5，16时 6，17时 10，18时 20，19时 18，20时 11，21时 7，22时 4，23时 3

全镇本月：五店客流合计 83,772 份，收入合计 1,373,782，净利合计 +250,323；居民预算 4,042,201，花在别处 2,668,418。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Raised check from $12 to $12.50; kept 19 staff and 06:00–23:00 hours. Meals fell 10.1% to 21,716 and sales fell 6.4% to $271,446. Food/packaging cost $119,596; wages $97,537 and rent $33,050. Operating profit fell 44% to $14,250; no investment meant net profit matched it. Quality held at 1.0433 and reputation at 1.0. Load was 64%, with no turnaways; Golden Triangle and Farragut remained our largest customer sources. The higher check did not offset lost volume; I cannot isolate its effect, but capacity is not the constraint.
  手册：Do not raise prices further for now. Test a limited, tracked $12 lunch option against the $12.50 mix, retaining value choices; keep it only if incremental contribution covers its cost. Keep 19 staff and 06:00–23:00 hours provisionally; review hourly sales before changing coverage, protecting breakfast and lunch. Avoid hiring, expansion and automatic repeat training spend. Maintain sanitation, temperature and accuracy routines. Focus the lunch test on Golden Triangle and Farragut customers. Track meals, food/packaging cost per meal, contribution, operating and net profit, quality, reputation and turnaways. Compare test and non-test periods carefully rather than attributing all demand changes to price.
- **Chipotle 2000 Penn 店** 教训：Kept $17, 21 staff, 10–23 hours and existing routines, with no new spending. Sold 17,413 meals, up 2.2%; revenue reached $296,024. Food/packaging cost rose to $123,285; wages stayed $82,522 and rent $13,388. Operating profit rose to $69,575, also net profit; cash reached $611,317. Quality held at 1.1225 and reputation at 1.0. Served all demand at 76.4% load; Foggy Bottom remained our largest customer source. Sales grew without fresh investment, but I cannot credit routines alone. Spare capacity still argues against expansion.
  手册：Keep $17, 21 staff, 10–23 hours, the menu and pickup. Maintain replenishment, portion control, food safety and cleaning. Avoid added staff or equipment while existing capacity serves all demand. Do not repeat training automatically: quality held this month, reputation stayed flat and incremental sales returns remain unclear. Track hourly sales, labor use, food/packaging cost per meal and contribution margin before changing shifts, hours or prices. Keep broad Foggy Bottom ads off given high awareness. The Dupont outreach test remains untried; try a small, fixed-budget campaign and measure incremental contribution after food costs and campaign spend. Preserve cash; expand only when measured demand warrants it.
- **Shake Shack 杜邦环岛店** 教训：Held $19 and 10:00–24:00 hours; added a 24th employee. Meals rose 1.7% to 18,135 and sales to $344,566, but net profit fell from $75,103 to $73,504. Variable costs rose to $141,007 and wages to $96,464; rent held at $25,359. Capacity rose to 21,279 meals and load fell to 85.23%, with no demand turned away. Quality stayed 1.2743 and reputation 1.0; Golden Triangle and Farragut Square led sales. Extra staffing added headroom, but its profit benefit is unproven.
  手册：Keep $19 and 10:00–24:00 hours. Hold 24 staff for now, deploy coverage around lunch and dinner, and track hourly sales and queues before further hiring; reconsider the extra position if spare capacity persists without a service benefit. Maintain existing equipment without new capital spending. Keep broad Dupont ads paused; awareness slipped to 0.954 and payback remains unproven. Next test a small, measurable Golden Triangle or Farragut Square promotion against incremental profit, using spare capacity rather than extending hours. Monitor food and packaging cost per meal, wages, margins, quality, reputation and lost demand. Sales growth alone is not enough if costs outpace it.
- **CAVA 康涅狄格大道店** 教训：Extended to 07–22, keeping $15.50 and 20 staff, with no ads or investment. Meals rose 32.3% to 22,084; revenue reached $342,308. Food/packaging cost $136,031, wages rose to $96,838 and rent held at $17,429. Net profit rose 47.4% to $83,864. Quality and reputation stayed flat; all demand was served at 76.9% load. Golden Triangle and Farragut remained our largest markets. Longer hours coincided with stronger sales and profit, but I still need hourly margins to judge the morning window.
  手册：Keep $15.50, 20 staff and provisionally 07–22 hours; preserve peak coverage and existing quality. Record sales, food/packaging, labor and utility costs by hour to test whether 07–10 adds profit; shorten unprofitable periods rather than retain them for volume alone. No hiring or equipment spending while capacity remains spare and all demand is served. Keep ads paused for now; track Golden Triangle awareness, which slipped to 0.9089, and district contribution before a small ad test with a cost-recovery target. Monitor food/packaging cost per meal, service load and reputation. Do not attribute the whole sales gain to earlier opening without a cleaner comparison.
- **达美乐 K 街店** 教训：Paused ads; kept $27 checks, 11 staff, 10:00–24:00 hours and existing equipment. Sold 4,424 meals versus 4,347; revenue rose to $119,439. Food/packaging cost $56,710, wages $44,426 and rent $6,881. Net profit rose to $9,130 from $6,917. Quality stayed 0.9697 and reputation 1.0; no turnaways at 72.9% load. West End still led at $40,431 despite awareness slipping to 0.9253. Zero ads supported higher profit this month, but seasonal demand prevents a clean estimate of advertising's value.
  手册：Keep $27 checks, 11 staff and daily 10:00–24:00 hours; reuse delivery bags and heated pickup equipment without new spending. Maintain peak preparation and dispatch coverage. Keep West End ads paused: sales and profit grew without them, though this is not proof ads have no value. Next, extend the zero-ad test and compare district sales, awareness and contribution while allowing for seasonal changes. Reconsider targeted ads only if expected incremental margin covers their cost. Avoid broad discounts and hiring or cuts without hourly load, quality and turnaway evidence. Track food/packaging inflation, wages and net profit separately; preserve cash.

### 第 5 月

**环境调控**（裁判依据当月简报设定）

- 简报：May 2025（2025-05）
- 全区景气乘数 0.99（景气指数 1.0087 → 0.9986）：信心疲软、就业减少和暴雨盖过毕业与节庆访客的小幅支撑。
- 杜邦环岛：需求乘数 1.03，人口变化 +0：WorldPride 开幕带来本地晚间和访客活动；临时访客不算人口增长。
- 雾谷（GWU）：需求乘数 0.95，人口变化 +0：毕业后学生离校减少需求，期末和探亲家庭部分抵消；季节性出勤不是永久迁移。
- 西端：需求乘数 1.01，人口变化 +0：毕业家庭和 WorldPride 酒店客带来小幅本地需求，无永久人口增长。
- 成本指数：食材包装 1.015，工资 1.0（environment_model）：保持 4 月水平：同比对比不构成新的月度成本通胀；关税缓和，最低工资不变。
- 裁判公告：5 月信心疲软、就业减少和极湿的下半月使全区需求比 4 月减 1%，尽管有毕业访客和 WorldPride。雾谷因毕业后校园活动下降另减 5%，探亲家庭部分抵消。WorldPride 使杜邦环岛增 3%、西端增 1%。办公区不变。临时访客和季节性校园出勤体现在需求上，不改人口。食材包装保持 1.015；工资不变。五份计划全部通过。提前开门用现有菜单和设备，不自动给促销或质量加分。Shake Shack 加 2 人；CAVA 投培训。按小时规则继续适用。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 通过常规菜单调价把客单价降回 12；19 人、06:00–23:00 不变 | 价格 12，开门 06:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 降价以及不变的人手和窗口都在限额内。 | 执行：价格 12 |
| Chipotle 2000 Penn 店 | 客单价 17、21 人不变；窗口延长到 07:00–23:00，一开门就卖现有的卷饼、碗、塔可和沙拉，不加早餐菜单；7 点前完成备料，现有人手按小时客流排班，保住午晚餐 | 价格 17，招人 0，开门 07:00，关门 23:00 | - | 通过 | 用现有菜单和人手提前营业允许；按小时的成本和产能规则适用。 | 执行：价格 17，时间 +3 小时，营业窗口 07:00-23:00 |
| Shake Shack 杜邦环岛店 | 窗口延长到 07:00–24:00，早上卖现有菜单和咖啡，抓通勤者、附近居民和酒店客；客单价 19 不变；招 2 人从 24 到 26 人，支撑更长的营业日和午晚高峰 | 价格 19，招人 2，开门 07:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 延长窗口和招 2 人符合人手与现金要求。 | 执行：价格 19，时间 +3 小时，营业窗口 07:00-00:00，员工 +2 |
| CAVA 康涅狄格大道店 | 客单价 15.5、20 人不变；窗口从 07:00–22:00 延长到 06:00–23:00，服务早通勤和晚间顾客；按小时客流排班，午晚高峰全员；投 1 万做补料、份量一致和食品安全培训 | 价格 15.5，招人 0，开门 06:00，关门 23:00，质量投入 10,000 | - | 通过 | 延长窗口有效；写明金额的培训算质量投入。 | 执行：价格 15.5，支出 10,000，时间 +2 小时，营业窗口 06:00-23:00，质量 +0.0142 |
| 达美乐 K 街店 | 窗口延长到 07:00–24:00，早上卖现有披萨、三明治和自取菜单，照常外送；客单价 27、11 人不变；用现有厨房和配送设备 | 价格 27，招人 0，裁员 0，开门 07:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 用现有设备做早间营业允许；没有新的投入效果。 | 执行：价格 27，时间 +3 小时，营业窗口 07:00-00:00 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 22,049 | 264,593 | 97,537 | 33,050 | 7,012 | 06:00-23:00 | 243.8 | 116,577 | 0 | 0 | +10,417 | 539,148 | 12 | 19 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 20,532 | 349,045 | 104,506 | 13,388 | 8,928 | 07:00-23:00 | 261.2 | 145,367 | 0 | 0 | +76,856 | 688,173 | 17 | 21 | 16 | 1.12 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 21,662 | 411,575 | 131,722 | 25,359 | 9,996 | 07:00-00:00 | 329.2 | 168,429 | 0 | 0 | +76,069 | 823,412 | 19 | 26 | 17 | 1.27 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 21,952 | 340,257 | 102,671 | 17,429 | 9,231 | 06:00-23:00 | 256.6 | 135,217 | 10,000 | 0 | +65,710 | 639,372 | 15.5 | 20 | 17 | 1.22 | 1.000 | 金三角 0.91→0.91 |
| 达美乐 K 街店 | 5,261 | 142,047 | 55,942 | 6,881 | 2,785 | 07:00-00:00 | 139.8 | 67,444 | 0 | 0 | +8,996 | 180,573 | 27 | 11 | 17 | 0.97 | 1.000 | 西端 0.93→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 24，07时 48，08时 53，09时 29，10时 24，11时 48，12时 85，13时 69，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 16
- Chipotle 2000 Penn 店：07时 46，08时 51，09时 28，10时 23，11时 46，12时 81，13时 66，14时 28，15时 20，16时 23，17时 41，18时 76，19时 71，20时 43，21时 25，22时 15
- Shake Shack 杜邦环岛店：07时 47，08时 53，09时 29，10时 24，11时 47，12时 84，13时 68，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 16，23时 14
- CAVA 康涅狄格大道店：06时 24，07时 47，08时 53，09时 29，10时 24，11时 47，12时 84，13时 68，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 16
- 达美乐 K 街店：07时 12，08时 13，09时 7，10时 6，11时 12，12时 20，13时 17，14时 7，15时 5，16时 6，17时 10，18时 19，19时 18，20时 11，21时 6，22时 4，23时 3

全镇本月：五店客流合计 91,456 份，收入合计 1,507,518，净利合计 +238,048；居民预算 3,975,008，花在别处 2,467,490。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Lowered the whole-menu average check from $12.50 to $12, keeping 19 staff and 06:00–23:00 hours. Meals rose 1.5% to 22,049, but sales fell 2.5% to $264,593. Variable costs were $116,577, wages $97,537 and rent $33,050. Net and operating profit fell 27% to $10,417. Quality and reputation held steady; no customers were turned away at 65% load. Golden Triangle and Farragut remained our largest customer sources. Extra volume did not offset the lower check; this was not a controlled lunch test, so I cannot isolate price effects.
  手册：Stop broad price cuts; the $12 check brought insufficient volume to protect profit this month. Hold it provisionally while testing a limited lunch offer against regular pricing, tracking contribution rather than meals alone. Focus on Golden Triangle and Farragut customers. Keep 19 staff and 06:00–23:00 hours pending hourly sales and labor review; spare capacity does not justify hiring or expansion. Preserve sanitation, temperature and order-accuracy routines; avoid automatic repeat training spend while quality holds. Track food/packaging cost per meal, hourly contribution, operating and net profit, quality, reputation and turnaways. Separate test and comparison periods and account for seasonal demand before drawing price conclusions.
- **Chipotle 2000 Penn 店** 教训：Extended to 07–23 at $17 with 21 staff and the same menu. Meals rose 17.9% to 20,532; sales reached $349,045. Food/packaging cost $145,367, wages rose to $104,506 and rent held at $13,388. Net profit rose to $76,856; cash reached $688,173. Quality held at 1.1225 and reputation at 1.0. Served all demand at 71.1% load; Foggy Bottom remained our largest customer source. Longer hours coincided with higher sales and profit, but higher wages absorbed much of the gain; morning profitability needs checking.
  手册：Keep $17, 21 staff, the existing menu and pickup; retain 07–23 provisionally. Track hourly sales and contribution after food, labor and utilities to judge the added morning hours; shorten them if incremental returns do not cover costs. Prepare before opening and align shifts with demand while protecting lunch and dinner. Maintain replenishment, portion control, food safety and cleaning. Avoid hiring, equipment expansion and automatic repeat training while capacity is ample and quality holds. Keep broad Foggy Bottom ads off given high awareness. Next, try a small fixed-budget Dupont outreach test and measure incremental contribution after campaign costs. Preserve cash and change one major lever at a time.
- **Shake Shack 杜邦环岛店** 教训：Opened 07:00–24:00, added two staff to reach 26 and held $19. Meals rose 19.4% to 21,662 and sales to $411,575. Variable costs rose to $168,429 and wages to $131,722; rent held at $25,359. Net profit rose only $2,565 to $76,069. Quality and reputation held steady; all demand was served at 74.55% load. Golden Triangle and Farragut Square led sales. Longer hours coincided with more sales, but higher costs absorbed most of the gain; morning profitability remains unproven.
  手册：Keep $19, existing menu and equipment, and peak lunch/dinner coverage. Treat 07:00 opening and 26 staff as a measured trial, not a permanent commitment. Track sales, food costs, labor and utilities by hour; retain early hours only if their contribution covers added costs, otherwise shorten them and adjust staffing. Avoid further hiring with load at 74.55% and no lost demand. Keep broad Dupont ads paused; awareness remains high and payback is unproven. Next test a small, measurable Golden Triangle or Farragut Square promotion using spare capacity, judged on incremental profit. Monitor campus-season demand, quality, reputation and margins; do not infer morning customer types or repeat business from total sales.
- **CAVA 康涅狄格大道店** 教训：Extended to 06–23 at $15.50 with 20 staff; spent $10,000 on training. Meals fell 0.6% to 21,952 and revenue to $340,257. Food/packaging cost $135,217; wages rose to $102,671; rent held at $17,429. Operating profit fell to $75,710; net was $65,710. Quality rose to 1.2185, reputation stayed 1.0. Served all demand at 72.1% load; Golden Triangle and Farragut led sales. Extra hours did not coincide with higher sales; weaker demand prevents isolating their effect. Training improved quality, not observed reputation.
  手册：Keep $15.50 and 20 staff, protect peak coverage and retain replenishment, portion and food-safety routines. No hiring or equipment expansion while all demand is served with spare capacity. Treat 06–23 as a trial, not a permanent commitment: measure sales and incremental labor, food and utility costs by hour; cut loss-making early or late periods. Do not repeat the $10,000 training spend automatically; track whether quality gains persist and translate into customer demand. Keep ads paused while checking district contribution and Golden Triangle awareness, now 0.9062; consider a small measurable ad test only with a cost-recovery target. Compare hours against seasonal demand rather than crediting or blaming hours alone.
- **达美乐 K 街店** 教训：Opened 07:00–24:00 with the same menu, $27 check and 11 staff; no new equipment or ads. Meals rose from 4,424 to 5,261 and revenue from $119,439 to $142,047. Food/packaging cost $67,444; wages rose to $55,942; rent held at $6,881. Net profit slipped from $9,130 to $8,996. Quality stayed 0.9697, reputation 1.0; no turnaways at 68.8% load. West End led sales at $48,854. Longer hours added capacity and coincided with more sales, but did not improve total profit; hourly margins need testing.
  手册：Keep $27 checks, 11 staff, existing equipment and ads paused while testing the value of 07:00–10:00 service. Track hourly sales, food costs, staffing and utilities against a 10:00 opening baseline; drop early hours if incremental contribution fails to cover added costs. Do not treat higher sales as proof that longer hours pay. Protect peak preparation, delivery and pickup coverage; avoid hiring or cuts without hourly load and service evidence. Track district sales and awareness, allowing for campus seasonality and visitor demand. Reconsider targeted West End ads only when expected incremental margin covers spending. Preserve cash and monitor quality, reputation, turnaways and net profit.

### 第 6 月

**环境调控**（裁判依据当月简报设定）

- 简报：June 2025（2025-06）
- 全区景气乘数 1.01（景气指数 0.9986 → 1.0086）：信心回升使需求比 5 月略好，高温、降雨、就业疲软和连锁客流低迷有所抵消。
- 杜邦环岛：需求乘数 1.01，人口变化 +0：WorldPride 主周末在 5 月之上再添小幅需求；安全事件和月末施工削弱增益。
- 雾谷（GWU）：需求乘数 0.98，人口变化 +0：完全进入暑期、毕业访客结束，活动再降；宣布的校内店重开尚未发生。
- 成本指数：食材包装 1.02，工资 1.0（environment_model）：包装关税压力支持食材包装小幅上调；同比对比不意味着每月重复上调；无工资上涨。
- 裁判公告：6 月需求定为比 5 月高 1%：信心回升抵消高温、潮湿和持续的就业疲软。杜邦因 WorldPride 主周末再增 1%，安全事件和月末施工有所抵消；西端保持 5 月水平。雾谷因暑期取代 5 月的部分学期和毕业访客再降 2%。办公区不变。临时人群和季节性出勤体现在需求上，不改人口。食材包装升到 1.02；工资不变。五份计划全部通过。Shake Shack 投冷藏改进，Chipotle 延长窗口，麦当劳和达美乐各减 1 人。延续流程不给额外质量效果。按小时的人手和产能规则仍适用，包括裁员后的高峰服务风险。行业涨价不改变各店自己写的价格。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价回到 12.5，保留超值菜单；裁 1 人从 19 到 18 人；06:00–23:00 不变，人手集中在三餐高峰；本月无一次性支出 | 价格 12.5，裁员 1，开门 06:00，关门 23:00 | - | 通过 | 调价、裁 1 人和保持的窗口都在限额内。 | 执行：价格 12.5，员工 -1 |
| Chipotle 2000 Penn 店 | 客单价 17、21 人不变；窗口延长到 06:00–24:00，全程卖现有菜单；现有人手按小时客流排班，保住午晚餐；流程照旧；本月无一次性支出 | 价格 17，招人 0，开门 06:00，关门 24:00 | - | 通过 | 写明的 06:00–24:00 窗口允许；延续流程无额外投入效果。 | 执行：价格 17，时间 +2 小时，营业窗口 06:00-00:00 |
| Shake Shack 杜邦环岛店 | 客单价 19、26 人、07:00–24:00 不变；投 1.5 万升级厨房冷藏并安装，改善夏季高温和高峰时的食材控温与奶昔一致性 | 价格 19，招人 0，裁员 0，开门 07:00，关门 24:00，质量投入 15,000 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 冷藏升级是可负担的质量投入；价格、人手、时间不变。 | 执行：价格 19，支出 15,000，质量 +0.0197 |
| CAVA 康涅狄格大道店 | 客单价 15.5、20 人、06:00–23:00 不变；食品安全、补料和订单准确流程照旧（持有） | 价格 15.5，招人 0，开门 06:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 维持现状允许；只延续流程不给新的质量或促销效果。 | 执行：价格 15.5 |
| 达美乐 K 街店 | 裁 1 人从 11 到 10 人，优先保午晚餐制作、调度和配送；客单价 27、07:00–24:00 不变；设备照用 | 价格 27，裁员 1，开门 07:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 裁 1 人合规；按小时的产能约束继续适用。 | 执行：价格 27，员工 -1 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 20,157 | 251,959 | 92,404 | 33,050 | 7,012 | 06:00-23:00 | 231.0 | 111,396 | 0 | 0 | +8,097 | 547,245 | 12.5 | 18 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 21,592 | 367,066 | 109,689 | 13,388 | 10,044 | 06:00-00:00 | 274.2 | 153,419 | 0 | 0 | +80,527 | 768,699 | 17 | 21 | 18 | 1.12 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 22,186 | 421,532 | 131,722 | 25,359 | 9,996 | 07:00-00:00 | 329.2 | 173,098 | 15,000 | 0 | +66,357 | 889,769 | 19 | 26 | 17 | 1.29 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 22,108 | 342,679 | 102,671 | 17,429 | 9,231 | 06:00-23:00 | 256.6 | 136,681 | 0 | 0 | +76,668 | 716,039 | 15.5 | 20 | 17 | 1.22 | 1.000 | 金三角 0.91→0.90 |
| 达美乐 K 街店 | 5,291 | 142,870 | 50,965 | 6,881 | 2,785 | 07:00-00:00 | 127.4 | 68,063 | 0 | 0 | +14,176 | 194,749 | 27 | 10 | 17 | 0.97 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 20，07时 44，08时 48，09时 27，10时 22，11时 44，12时 78，13时 63，14时 27，15时 19，16时 22，17时 39，18时 73，19时 68，20时 41，21时 24，22时 15
- Chipotle 2000 Penn 店：06时 21，07时 46，08时 51，09时 28，10时 23，11时 46，12时 82，13时 66，14时 28，15时 20，16时 23，17时 41，18时 77，19时 72，20时 43，21时 26，22时 15，23时 12
- Shake Shack 杜邦环岛店：07时 49，08时 54，09时 30，10时 24，11时 49，12时 86，13时 70，14时 30，15时 22，16时 24，17时 43，18时 81，19时 76，20时 46，21时 27，22时 16，23时 13
- CAVA 康涅狄格大道店：06时 22，07时 48，08时 53，09时 29，10时 24，11时 48，12时 85，13时 69，14时 29，15时 21，16时 24，17时 43，18时 80，19时 74，20时 45，21时 27，22时 16
- 达美乐 K 街店：07时 12，08时 13，09时 7，10时 6，11时 12，12时 21，13时 17，14时 7，15时 5，16时 6，17时 10，18时 19，19时 18，20时 11，21时 6，22时 4，23时 3

全镇本月：五店客流合计 91,335 份，收入合计 1,526,107，净利合计 +245,824；居民预算 4,001,385，花在别处 2,475,277。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Raised check to $12.50, cut staff to 18, kept 06:00–23:00 hours and spent nothing extra. Meals fell 8.6% to 20,157; sales fell 4.8% to $251,959. Variable costs were $111,396, wages $92,404 and rent $33,050. Net/operating profit fell 22.3% to $8,097 despite lower costs. Quality and reputation held; no turnaways at 62.5% load. Golden Triangle and Farragut remained our largest customer sources. Payroll savings did not offset weaker sales; simultaneous changes prevent isolating price effects.
  手册：Keep $12.50 provisionally with value choices, 18 staff and 06:00–23:00 hours; do not repeat broad price cuts or cut staff further without hourly evidence. Preserve peak coverage, sanitation, temperature checks and order accuracy. Spare monthly capacity is not proof every peak is covered. Next, test a limited lunch offer against comparable regular-price periods, focusing on Golden Triangle and Farragut customers; judge incremental contribution, not volume alone. Track hourly sales, labor coverage, food/packaging cost per meal, profit, quality, reputation and turnaways. Account for seasonal customer shifts before attributing results to pricing. Avoid expansion and repeat training expenditure while quality holds.
- **Chipotle 2000 Penn 店** 教训：Extended to 06–24 at $17 with 21 staff and no investment. Meals rose 5.2% to 21,592; sales reached $367,066. Food/packaging cost $153,419, wages $109,689 and rent $13,388. Net profit rose 4.8% to $80,527; cash reached $768,699. Quality held at 1.1225 and reputation at 1.0. Served all demand at 71.3% load; Foggy Bottom remained our largest customer source. Longer hours coincided with another profit gain, but monthly totals do not prove the added hours pay individually; spare capacity still argues against expansion.
  手册：Keep $17, 21 staff, menu and pickup; retain 06–24 provisionally, with no further extension. Track sales and incremental food, labor and utility costs separately for 06–07 and 23–24; shorten either window if it fails to cover added costs. Align shifts with demand and protect lunch and dinner. Maintain replenishment, portion control, food safety and cleaning. Avoid hiring, equipment expansion and repeat training while capacity is ample and quality holds. Keep broad Foggy Bottom ads off given high awareness. Next, test small fixed-budget Dupont outreach only after evaluating the new hours; measure incremental contribution after campaign costs. Preserve cash and change one major lever at a time.
- **Shake Shack 杜邦环岛店** 教训：Held $19, 26 staff and 07:00–24:00 hours; spent $15,000 on refrigeration. Meals rose 2.4% to 22,186 and sales to $421,532. Variable costs rose to $173,098; wages held at $131,722 and rent at $25,359. Operating profit reached $81,357, but investment cut net profit to $66,357 versus $76,069 last month. Quality rose to 1.294; reputation stayed 1.0. Served all demand at 76.36% load; Golden Triangle and Farragut Square led sales. Upgrades improved quality, but their sales payback remains unproven.
  手册：Keep $19 and maintain the upgraded refrigeration; do not repeat capital spending without a demonstrated need. Hold 26 staff for now, with no hiring while capacity remains spare. Keep 07:00–24:00 as a trial: track hourly sales and food, labor and utility costs, retaining early hours only if incremental contribution covers costs. Keep broad Dupont ads paused; awareness is still high. Next test a small, capped Golden Triangle or Farragut Square promotion, measuring incremental profit rather than sales alone. Monitor summer campus demand, food-cost pressure, quality and reputation. Compare post-upgrade margins before claiming refrigeration pays for itself; monthly totals do not establish morning profitability or repeat business.
- **CAVA 康涅狄格大道店** 教训：Kept $15.50, 20 staff and 06–23 hours, with no ads or investment. Sold 22,108 meals, up 0.7%; revenue reached $342,679. Food/packaging cost $136,681, wages $102,671 and rent $17,429. Operating profit rose to $76,668; net rose from $65,710, mainly because training spend did not recur. Quality and reputation held steady. Served all demand at 72.6% load; Golden Triangle and Farragut led sales. Spare capacity persists; this month does not establish that the extra hours pay.
  手册：Keep $15.50 and 20 staff; retain food-safety, replenishment and accuracy routines. Avoid hiring or capacity investment while all demand is served with room to spare. Keep 06–23 provisional: next track sales and incremental costs by hour, then cut consistently unprofitable windows rather than infer their value from monthly totals. Do not repeat training spend automatically; monitor whether quality holds and supports demand. Keep ads paused for now; Golden Triangle awareness slipped to 0.9043 despite leading revenue. Consider a small district-targeted test only with a measurable cost-recovery target. Watch food/packaging cost per meal and district sales through summer; separate seasonal demand from effects of our own changes.
- **达美乐 K 街店** 教训：Cut staff from 11 to 10; kept $27 checks, 07:00–24:00 hours and ads paused. Meals edged up to 5,291; revenue reached $142,870. Wages fell to $50,965; food/packaging rose to $68,063; rent stayed $6,881. Net profit rose from $8,996 to $14,176. Quality held at 0.9697 and reputation at 1.0; no customers were turned away at 76% load. West End led revenue at $49,298. The cut reduced costs without observed service damage this month, but monthly load does not establish peak-hour safety or early-hour profitability.
  手册：Keep 10 staff, $27 checks, the existing menu and equipment, and ads paused. Retain 07:00–24:00 provisionally; compare early-hour sales and incremental costs with a 10:00 opening before committing long term. Protect lunch/dinner preparation, dispatch and pickup coverage. Do not cut another position based only on monthly spare capacity: track hourly queues, delivery times, turnaways and quality first. Monitor food/packaging costs, wages and net profit. Track district sales and awareness, separating campus seasonality and visitor demand from our changes. Consider a small West End ad test only with a measurable incremental-margin target. Preserve cash; reverse staffing savings if service or reputation deteriorates.

### 第 7 月

**环境调控**（裁判依据当月简报设定）

- 简报：July 2025（2025-07）
- 全区景气乘数 0.995（景气指数 1.0086 → 1.0036）：信心改善部分抵消就业疲软、独立日中断、异常高温和洪水。
- 杜邦环岛：需求乘数 0.9613，人口变化 +0：撤回 5、6 月累加的 WorldPride 提振；临时访客不是永久人口。
- 金三角：需求乘数 0.99，人口变化 +0：假期办公缺席和 Pennsylvania Avenue 部分月份的通行中断略减本地客流。
- 雾谷（GWU）：需求乘数 0.97，人口变化 -250：施工围挡和地铁短暂中断减少通行；有限的上班族流出反映国务院裁员；暑期状况已含在基数里。
- 西端：需求乘数 0.9901，人口变化 +0：撤回 5 月 WorldPride 的临时访客提振，不重复既有季节因素。
- 法拉格特广场：需求乘数 0.99，人口变化 +0：假期办公缺席略弱化工作日客流；地铁同比增长不构成月度办公增长。
- 成本指数：食材包装 1.02，工资 1.026（environment_model）：保持 6 月食材包装水平，同比对比不构成新的月度上调；计入 7 月 2.6% 的最低工资上涨。
- 裁判公告：7 月全区需求定为比 6 月低 0.5%：信心改善被就业疲软、假期中断、高温和洪水盖过。杜邦环岛和西端失去 WorldPride 的临时提振。雾谷面对新的施工围挡和上班族减少，暑期的校园减量不重复。小幅人口流出代表国务院失去的上班族顾客，不是居民离开。办公区因假期小幅减少。地铁同比增长不构成月度出勤增量，一天的车站中断权重有限。工资因最低工资上调升到 1.026；食材保持 1.02。五份计划全部通过。Chipotle 的引路标识算本地宣传，不算质量投入。Shake Shack 提前 1 小时开门，麦当劳减 1 人，达美乐降客单价。既有流程不给额外效果。按小时的约束继续适用；全国连锁优惠不自动施加到各店。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价 12.5、06:00–23:00 不变；裁 1 人从 18 到 17 人，人手集中在三餐高峰；保留超值菜单和卫生、订单准确流程；本月无一次性支出 | 价格 12.5，裁员 1，开门 06:00，关门 23:00 | - | 通过 | 写明的减员和不变的窗口合规；高峰产能是餐厅自己的责任。 | 执行：价格 12.5，员工 -1 |
| Chipotle 2000 Penn 店 | 客单价 17、21 人、06:00–24:00 不变；花 1,500 在 Western Market 内和店门口做可移动的施工绕行与取餐指引标识，只放在许可范围内不占人行道；更新 app 和商户信息里的到店路线 | 价格 17，招人 0，开门 06:00，关门 24:00，construction_access_signage 1,500 | - | 通过 | 许可范围内的引路和取餐标识算小额本地宣传；人手、价格、时间不变有效。 | 执行：价格 17。引擎备注：advertising dropped: no basis in the plan text or parameters |
| Shake Shack 杜邦环岛店 | 窗口延长到 06:00–24:00，多出的早晨一小时卖现有菜单和咖啡；客单价 19、26 人不变 | 价格 19，招人 0，裁员 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 多开一小时早晨在营业限额内，用现有菜单和人手。 | 执行：价格 19，时间 +1 小时，营业窗口 06:00-00:00 |
| CAVA 康涅狄格大道店 | 客单价 15.5、20 人、06:00–23:00 不变；流程照旧，午晚高峰全员在岗（持有） | 价格 15.5，招人 0，开门 06:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 维持现状有效；延续既有流程无额外投入效果。 | 执行：价格 15.5 |
| 达美乐 K 街店 | 客单价从 27 降到 26；10 人不变；07:00–24:00 不变，现有菜单通过外送和自取销售 | 价格 26，招人 0，裁员 0，开门 07:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 写明的降价在限额内；人手和时间不变，未提促销。 | 执行：价格 26 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 19,590 | 244,874 | 89,539 | 33,050 | 7,012 | 06:00-23:00 | 218.1 | 108,264 | 0 | 0 | +7,009 | 554,253 | 12.5 | 17 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 20,836 | 354,210 | 112,540 | 13,388 | 10,044 | 06:00-00:00 | 274.2 | 148,045 | 0 | 0 | +70,192 | 838,891 | 17 | 21 | 18 | 1.12 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 22,171 | 421,258 | 139,336 | 25,359 | 10,584 | 06:00-00:00 | 339.5 | 172,985 | 0 | 0 | +72,994 | 962,762 | 19 | 26 | 18 | 1.29 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 21,441 | 332,332 | 105,340 | 17,429 | 9,231 | 06:00-23:00 | 256.6 | 132,554 | 0 | 0 | +67,778 | 783,817 | 15.5 | 20 | 17 | 1.22 | 1.000 | 金三角 0.90→0.90 |
| 达美乐 K 街店 | 5,631 | 146,413 | 52,290 | 6,881 | 2,785 | 07:00-00:00 | 127.4 | 69,751 | 0 | 0 | +14,706 | 209,455 | 26 | 10 | 17 | 0.97 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 17，07时 43，08时 47，09时 26，10时 21，11时 43，12时 76，13时 61，14时 26，15时 19，16时 21，17时 38，18时 71，19时 66，20时 40，21时 24，22时 14
- Chipotle 2000 Penn 店：06时 18，07时 44，08时 49，09时 27，10时 22，11时 44，12时 79，13时 64，14时 27，15时 20，16时 22，17时 40，18时 74，19时 69，20时 42，21时 25，22时 15，23时 12
- Shake Shack 杜邦环岛店：06时 19，07时 47，08时 53，09时 29，10时 24，11时 47，12时 84，13时 68，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 16，23时 13
- CAVA 康涅狄格大道店：06时 19，07时 47，08时 52，09时 28，10时 23，11时 47，12时 83，13时 67，14时 28，15时 21，16时 23，17时 41，18时 78，19时 72，20时 44，21时 26，22时 16
- 达美乐 K 街店：07时 12，08时 14，09时 8，10时 6，11时 12，12时 22，13时 18，14时 8，15时 5，16时 6，17时 11，18时 21，19时 19，20时 12，21时 7，22时 4，23时 3

全镇本月：五店客流合计 89,669 份，收入合计 1,499,086，净利合计 +232,678；居民预算 3,899,330，花在别处 2,400,245。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Kept $12.50 and 06:00–23:00, cut staff to 17 and spent nothing extra. Meals fell 2.8% to 19,590; sales fell 2.8% to $244,874. Variable costs were $108,264, wages $89,539 and rent $33,050. Net/operating profit fell 13.4% to $7,009. Quality and reputation held; no customers were turned away at 64.3% load. Golden Triangle and Farragut remained our largest customer sources. Lower payroll did not offset weaker sales; spare monthly capacity alone does not justify more cuts.
  手册：Keep $12.50, value choices, 17 staff and 06:00–23:00 provisionally. Preserve peak coverage, sanitation and order accuracy; avoid further staffing cuts without hourly evidence. Drop broad price cuts: the earlier volume gain did not cover lost revenue. Next test a limited lunch offer for Golden Triangle and Farragut customers against comparable regular-price periods; retain only if incremental contribution improves. Track hourly demand, coverage, turnaways, food/packaging costs, wages, profit, quality and reputation. Separate seasonal and access-related demand shifts from price effects. Avoid expansion and repeat training spending while quality holds.
- **Chipotle 2000 Penn 店** 教训：Kept $17, 21 staff, 06–24 and the menu. Sold 20,836 meals, down 3.5%; sales fell to $354,210. Food/packaging cost fell to $148,045, but wages rose to $112,540; rent held at $13,388. Net profit fell 12.8% to $70,192; cash reached $838,891. Quality and reputation held. Served all demand at 68.8% load; Foggy Bottom remained our largest customer source. Planned signs produced no recorded spend or promotional effect, so I cannot credit them. Softer sales and higher wages squeezed profit; expansion is unwarranted.
  手册：Keep $17, 21 staff, menu and pickup; retain 06–24 provisionally, with no extension. Measure sales and incremental costs for 06–07 and 23–24; shorten either window if it fails to cover added costs. Align shifts with demand while protecting lunch, dinner, food safety and portion control. Avoid hiring or capacity investment at 68.8% load. Reconcile the intended $1,500 access-sign plan with zero recorded spend and publicity before treating it as implemented; next try a clearly specified, permitted, capped access-sign test and measure pickup traffic and contribution. Keep broad Foggy Bottom ads off; defer Dupont outreach until access and hourly profitability are evaluated. Preserve cash and change one major lever at a time.
- **Shake Shack 杜邦环岛店** 教训：Opened 06:00–24:00 with 26 staff and a $19 check. Meals slipped to 22,171 and sales to $421,258. Food costs eased to $172,985, but wages rose to $139,336; rent stayed $25,359. Operating profit fell to $72,994; net rose from $66,357 without last month's investment. Quality held at 1.294 and reputation at 1.0. Served all demand at 74.01% load; Golden Triangle and Farragut Square led sales. The extra hour added capacity, not demonstrated sales or profit; its payoff remains unproven.
  手册：Keep $19, 26 staff and upgraded refrigeration; spare capacity gives no reason to hire or invest further now. Treat 06:00–07:00 as a short trial, not a permanent commitment: measure hourly sales against incremental food, labor and utility costs, and return to 07:00 opening if contribution is inadequate. Separate wage-rate pressure from the cost of longer hours. Keep broad Dupont ads paused while awareness remains high. Next test a small, capped Golden Triangle or Farragut Square promotion, judging incremental profit rather than revenue alone. Monitor summer campus demand and access barriers, quality and reputation. Do not infer morning profitability, repeat visits or refrigeration payback from monthly totals.
- **CAVA 康涅狄格大道店** 教训：Kept $15.50, 20 staff and 06–23 hours, with no ads or investment. Sold 21,441 meals, down 3.0%; revenue fell to $332,332. Food/packaging cost fell to $132,554, but wages rose to $105,340; rent held at $17,429. Net profit fell 11.6% to $67,778. Quality and reputation stayed unchanged. Served all demand at 70.4% load; Golden Triangle and Farragut remained our largest markets. Lower sales and higher wages squeezed profit. Spare capacity persists; monthly totals still do not prove the extra hours pay.
  手册：Keep $15.50 and 20 staff for now, preserving food-safety, replenishment, accuracy and peak coverage. Avoid hiring, capacity investment or automatic repeat training while all demand is served and quality holds. Keep 06–23 provisional: track sales and incremental costs by hour, then cut consistently loss-making windows. Watch wage cost per meal as well as food/packaging costs. Keep ads paused; Golden Triangle awareness slipped to 0.903 despite leading sales. Consider a small targeted test only with a measurable cost-recovery target. Track district sales through summer and distinguish local demand weakness from effects of our changes; do not assume a price cut would restore profit.
- **达美乐 K 街店** 教训：Cut the check from $27 to $26; kept 10 staff, 07:00–24:00 hours and ads paused. Meals rose from 5,291 to 5,631; revenue rose to $146,413. Variable costs reached $69,751, wages $52,290 and rent $6,881. Net profit rose from $14,176 to $14,706. Quality held at 0.9697 and reputation at 1.0; no turnaways at 80.9% load. West End led with $50,882 in sales. The lower check coincided with higher volume and modestly higher profit, but one month does not isolate its effect.
  手册：Hold the $26 check provisionally; keep 10 staff, existing menu, equipment and channels, and ads paused. Retain 07:00–24:00 pending an hourly margin comparison with a 10:00 opening; longer hours remain unproven. Track volume, contribution per meal and net profit before cutting prices further. Protect peak preparation, dispatch and pickup coverage; check queues, delivery times and quality before any staffing cut. Monitor wages and food/packaging costs as load rises. Track district sales separately from seasonal and access changes. Consider a small West End ad test only with a measurable incremental-profit target. Preserve cash and restore coverage if service deteriorates.

### 第 8 月

**环境调控**（裁判依据当月简报设定）

- 简报：August 2025（2025-08）
- 全区景气乘数 0.97（景气指数 1.0036 → 0.9735）：市中心扰动、信心和就业走弱盖过天气改善；正餐订位统计不直接套用到快餐。
- 金三角：需求乘数 0.99，人口变化 +0：8 月办公休假略盖过 7 月假期中断的回补；地铁同比增长不构成月度出勤增长。
- 雾谷（GWU）：需求乘数 1.06，人口变化 +0：月末入住和开学部分扭转暑期疲软，校内竞争重开有所抵消；既有施工影响不重复。
- 法拉格特广场：需求乘数 0.99，人口变化 +0：办公休假的疲软略超 7 月假期中断的恢复；市中心扰动已在全区层面计入。
- 成本指数：食材包装 1.03，工资 1.026（environment_model）：关税和食材压力使食材成本小幅上调；同比涨幅不当作月度涨幅；7 月工资水平保持。
- 裁判公告：8 月全区需求定为比 7 月低 3%：市中心扰动、信心和就业走弱盖过凉爽干燥的天气。正餐订位的下降只定方向，不等于快餐的同等下降。办公区另受休假影响，7 月假期中断的结束部分抵消。雾谷因月末入住和开学受益，校内竞争重开有所抵消；既有施工不再扣减。临时出勤影响需求而不是人口。地铁同比增长不构成月度增量。食材包装因关税和食材压力升到 1.03；工资保持 1.026。全部通过：Chipotle 和达美乐更换控温设备，Shake Shack 减 1 人，其余维持。既有流程不给额外质量效果。按小时人手约束仍适用。全国品牌的调价和优惠不施加到这些店。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价 12.5、17 人、06:00–23:00 不变；保留超值菜单、高峰人手、卫生和订单准确流程；本月无一次性支出（持有） | 价格 12.5，开门 06:00，关门 23:00 | - | 通过 | 维持现状合规；延续流程无额外投入或促销效果。 | 执行：价格 12.5 |
| Chipotle 2000 Penn 店 | 客单价 17、21 人、06:00–24:00 不变；投 1 万更换装配线的冷藏保温设备并安装，保证午晚餐食材温度安全、供应稳定；菜单和取餐不变 | 价格 17，招人 0，开门 06:00，关门 24:00，质量投入 10,000 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 更换冷藏设备是可负担、合规的质量投入；价格、人手、时间不变。 | 执行：价格 17，支出 10,000，质量 +0.0142 |
| Shake Shack 杜邦环岛店 | 客单价 19、06:00–24:00 不变；裁 1 人从 26 到 25 人，优先保午晚高峰 | 价格 19，裁员 1，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 裁 1 人合规，但高峰产能收紧是服务风险。 | 执行：价格 19，员工 -1 |
| CAVA 康涅狄格大道店 | 客单价 15.5、20 人、06:00–23:00 不变；高峰全员在岗，流程照旧（持有） | 价格 15.5，招人 0，开门 06:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 不变的经营允许；常规食品安全和补料不算新的质量投入。 | 执行：价格 15.5 |
| 达美乐 K 街店 | 客单价 26、10 人、07:00–24:00 不变；花 5 千更换保温配送袋和加热取餐架，减少披萨变冷的投诉；本月无其他一次性支出 | 价格 26，招人 0，裁员 0，开门 07:00，关门 24:00，质量投入 5,000 | - | 通过 | 配送袋和加热货架是可负担的质量投入；无促销和人手变动。 | 执行：价格 26，支出 5,000，质量 +0.0077 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 19,050 | 238,120 | 89,539 | 33,050 | 7,012 | 06:00-23:00 | 218.1 | 106,006 | 0 | 0 | +2,512 | 556,765 | 12.5 | 17 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 20,855 | 354,530 | 112,540 | 13,388 | 10,044 | 06:00-00:00 | 274.2 | 149,236 | 10,000 | 0 | +59,322 | 898,212 | 17 | 21 | 18 | 1.14 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 21,548 | 409,422 | 133,977 | 25,359 | 10,584 | 06:00-00:00 | 326.4 | 169,279 | 0 | 0 | +70,222 | 1,032,985 | 19 | 25 | 18 | 1.29 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 20,835 | 322,940 | 105,340 | 17,429 | 9,231 | 06:00-23:00 | 256.6 | 129,754 | 0 | 0 | +61,186 | 845,003 | 15.5 | 20 | 17 | 1.22 | 1.000 | 金三角 0.90→0.90 |
| 达美乐 K 街店 | 5,542 | 144,103 | 52,290 | 6,881 | 2,785 | 07:00-00:00 | 127.4 | 69,112 | 5,000 | 0 | +8,035 | 217,490 | 26 | 10 | 17 | 0.98 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 17，07时 41，08时 46，09时 25，10时 21，11时 41，12时 74，13时 60，14时 25，15时 18，16时 21，17时 37，18时 69，19时 64，20时 39，21时 23，22时 14
- Chipotle 2000 Penn 店：06时 18，07时 45，08时 49，09时 27，10时 22，11时 45，12时 79，13时 64，14时 27，15时 20，16时 22，17时 40，18时 74，19时 69，20时 42，21时 25，22时 15，23时 12
- Shake Shack 杜邦环岛店：06时 19，07时 46，08时 51，09时 28，10时 23，11时 46，12时 82，13时 66，14时 28，15时 20，16时 23，17时 41，18时 77，19时 72，20时 43，21时 26，22时 15，23时 12
- CAVA 康涅狄格大道店：06时 18，07时 45，08时 50，09时 28，10时 23，11时 45，12时 80，13时 65，14时 28，15时 20，16时 23，17时 40，18时 75，19时 70，20时 43，21时 25，22时 15
- 达美乐 K 街店：07时 12，08时 13，09时 7，10时 6，11时 12，12时 22，13时 18，14时 7，15时 5，16时 6，17时 11，18时 20，19时 19，20时 11，21时 7，22时 4，23时 3

全镇本月：五店客流合计 87,830 份，收入合计 1,469,114，净利合计 +201,277；居民预算 3,812,492，花在别处 2,343,378。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Kept $12.50, 17 staff and 06:00–23:00, with no extra spending. Meals and sales fell 2.8% to 19,050 and $238,120. Variable costs were $106,006, wages $89,539 and rent $33,050; net profit fell 64.2% to $2,512. Quality and reputation held; all demand was served at 62.5% load. Golden Triangle and Farragut remained our largest customer sources. Lower variable costs did not offset lost sales; the thin margin needs attention, but spare monthly capacity does not establish safe staffing cuts.
  手册：Keep $12.50, value choices, 17 staff and 06:00–23:00 provisionally; preserve peak coverage, sanitation and order accuracy. Avoid broad price cuts, expansion and repeat training spending while quality holds. The lunch test remains untried: next test a limited Golden Triangle/Farragut offer against comparable regular-price periods, retaining it only if incremental contribution improves. Track hourly sales and staffing needs before changing hours or headcount; no turnaways and low monthly load alone are insufficient. Monitor food/packaging cost per meal, waste, wages, profit, quality and reputation. Separate seasonal demand shifts from offer effects; protect the now-thin margin.
- **Chipotle 2000 Penn 店** 教训：Kept $17, 21 staff and 06–24; spent $10,000 replacing refrigerated holding equipment. Sold 20,855 meals; sales edged up to $354,530. Food/packaging rose to $149,236; wages held at $112,540 and rent at $13,388. Operating profit was $69,322; net fell to $59,322 after investment. Quality rose to 1.1367; reputation stayed 1.0. Served all demand at 68.9% load; Foggy Bottom remained our largest customer source. Replacement improved quality, but I cannot credit it with extra sales; spare capacity still rules out expansion.
  手册：Keep $17, 21 staff, menu and pickup; retain 06–24 provisionally. Measure sales and incremental costs for 06–07 and 23–24, trimming either window if unprofitable. Align shifts with lunch and dinner; monitor food costs, waste, portions and replacement-equipment temperatures. Avoid hiring, capacity expansion or another discretionary equipment purchase at 68.9% load. Keep broad Foggy Bottom ads off. The earlier sign plan remains unverified; next try one explicitly specified, permitted, capped access-sign test, recording spend, pickup traffic and contribution. Defer Dupont outreach until access and hourly profitability are evaluated. Preserve cash and change one major lever at a time.
- **Shake Shack 杜邦环岛店** 教训：Held $19 and 06:00–24:00 hours; cut staffing from 26 to 25. Meals fell 2.8% to 21,549 and sales to $409,422. Food/packaging costs fell to $169,279 and wages to $133,977; rent held at $25,359. Net profit fell to $70,222 from $72,994. Quality stayed 1.294 and reputation 1.0; all demand was served at 74.81% load. Golden Triangle and Farragut Square led sales. Leaner staffing covered demand, but savings did not offset lower sales; the early hour's payoff remains unproven.
  手册：Keep $19, 25 staff and upgraded refrigeration, protecting lunch and dinner coverage. Hold off on hiring, further cuts or investment until peak service and demand justify changes; monthly spare capacity alone does not establish peak slack. Keep 06:00–24:00 provisionally, but measure 06:00–07:00 sales against incremental costs and return to 07:00 if contribution is inadequate. Keep broad Dupont ads paused while awareness remains high. Next test a small, capped Golden Triangle or Farragut Square promotion, retaining it only if incremental profit warrants it. Track food cost per meal, campus demand, peak queues, quality and reputation. Do not credit staffing cuts with preventing lost sales or infer morning profitability or refrigeration payback from monthly totals.
- **CAVA 康涅狄格大道店** 教训：Kept $15.50, 20 staff and 06–23, with no ads or investment. Sold 20,835 meals, down 2.8%; revenue fell to $322,940. Food/packaging cost $129,754; wages held at $105,340 and rent at $17,429. Net profit fell 9.7% to $61,186. Quality held at 1.2185 and reputation at 1.0. Served all demand at 68.4% load; Golden Triangle and Farragut led sales. Falling volume squeezed profit despite lower total food costs. Spare capacity remains; monthly totals do not show whether extended hours pay.
  手册：Keep $15.50 and 20 staff for now, with peak coverage, food-safety, replenishment and accuracy routines. Avoid hiring, capacity investment and repeat training while all demand is served and quality holds. Keep 06–23 provisional: measure hourly sales against avoidable costs, then cut consistently unprofitable windows. Track food cost and wages per meal as volume weakens; do not assume a price cut will recover profit. Keep ads paused unless a small Golden Triangle test has a clear incremental-profit target; awareness slipped to 0.9021. Track district sales as campus activity returns rather than assuming a rebound. Preserve cash and change one lever at a time so results are interpretable.
- **达美乐 K 街店** 教训：Kept $26 checks, 10 staff and 07:00–24:00 hours; spent $5,000 on delivery bags and heated pickup shelving. Meals fell from 5,631 to 5,542; sales fell to $144,103. Variable costs were $69,112, wages $52,290 and rent $6,881. Operating profit fell to $13,035; net was $8,035 after equipment. Quality rose to 0.9774; reputation held at 1.0. No turnaways at 79.6% load; West End led sales. Equipment improved measured quality, but complaint reduction and a sales payoff remain unproven.
  手册：Keep the $26 check, 10 staff, delivery/carry-out and new temperature-control equipment; avoid another equipment spend without evidence of need. Keep ads paused. Retain 07:00–24:00 provisionally; compare hourly contribution with a 10:00 opening before changing hours. Track temperature complaints, delivery times and pickup waits to assess the investment beyond its quality score. Protect peak coverage; monthly spare capacity alone does not justify a staffing cut. Monitor food/packaging cost per meal, volume and operating profit separately from one-off spending. Track district sales through campus move-in and office-season changes. Consider a small West End ad test only with a measurable incremental-profit target; preserve cash and avoid another price cut without stronger evidence.

### 第 9 月

**环境调控**（裁判依据当月简报设定）

- 简报：September 2025（2025-09）
- 全区景气乘数 1.0（景气指数 0.9735 → 0.9735）：稳定的餐饮月度支出和正常天气与信心疲软、就业担忧相抵；持续的警务影响已含在基数里。
- 杜邦环岛：需求乘数 0.99，人口变化 +0：月末 deckover 施工限制通行，部分月份影响有限；9 月 29 日咖啡店关闭的月度影响可忽略。
- 金三角：需求乘数 1.02，人口变化 +0：8 月休假后办公出勤小幅恢复；持续的联邦就业疲软不重复扣减。
- 雾谷（GWU）：需求乘数 1.06，人口变化 -43：整学期出勤比 8 月末返校更好，两天地铁中断有所抵消；大学裁员减少 43 名上班族顾客；既有施工持续。
- 法拉格特广场：需求乘数 1.02，人口变化 +0：休假后办公出勤支撑小幅恢复，不把地铁同比增长当作月度增量。
- 成本指数：食材包装 1.03，工资 1.026（environment_model）：保持 8 月水平：食材同比和菜单涨价不构成新的月度成本上调；无新的工资法规。
- 裁判公告：9 月全区需求保持不变：信心低迷和就业担忧与正常天气、稳定的餐饮支出相抵。8 月与警务相关的减量已含在基数里不再扣。办公区从暑期休假小幅恢复，雾谷受益于整学期而非 8 月末的出勤。杜邦环岛因 9 月 23 日开工的施工小幅减少；月末咖啡店关闭影响可忽略。雾谷周末地铁中断略压恢复。大学裁员减少 43 名上班族顾客；其他临时出勤变化不改人口。地铁同比增长不当作月度增长。食材和工资水平不变。全部通过：麦当劳减 1 人，CAVA 向金三角上班族做广告，其余维持。既有设备和流程不给新效果。按小时人手约束仍适用，尤其在午餐。全国菜单发布和优惠不自动套用到各店。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价 12.5、06:00–23:00 不变；裁 1 人从 17 到 16 人，人手集中在三餐高峰；本月无一次性支出 | 价格 12.5，裁员 1，开门 06:00，关门 23:00 | - | 通过 | 裁 1 人合规；时间和价格不变允许，高峰产能风险仍在。 | 执行：价格 12.5，员工 -1 |
| Chipotle 2000 Penn 店 | 客单价 17、21 人、06:00–24:00 不变；菜单和 app 取餐不变；按小时客流排班保午晚餐；流程照旧（持有） | 价格 17，招人 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 维持现状可行；常规清洁和检查不算新投入。 | 执行：价格 17 |
| Shake Shack 杜邦环岛店 | 客单价 19、25 人、06:00–24:00 都不变（持有） | 价格 19，招人 0，裁员 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 计划维持现有价格、人手和有效窗口，无其他措施。 | 执行：价格 19 |
| CAVA 康涅狄格大道店 | 客单价 15.5、20 人、06:00–23:00 不变；花 1,500 向金三角上班族做数字广告，告知 1222 Connecticut Ave 的位置、营业时间和正价提前下单自取 | 价格 15.5，招人 0，开门 06:00，关门 23:00，广告 1,500 | 退回 2 次（促销有名无金额），改了参数后送审 | 通过 | 可负担、写明片区的数字广告算广告，不是促销也不是质量投入。 | 执行：价格 15.5，广告 1,500 投金三角 |
| 达美乐 K 街店 | 客单价 26、10 人、07:00–24:00 都不变（持有） | 价格 26，招人 0，裁员 0，开门 07:00，关门 24:00 | 退回 1 次（促销有名无金额），只改了措辞后送审 | 通过 | 维持现状允许；用已购设备不再产生投入效果。 | 执行：价格 26 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 19,444 | 243,051 | 84,272 | 33,050 | 7,012 | 06:00-23:00 | 205.3 | 108,202 | 0 | 0 | +10,515 | 567,281 | 12.5 | 16 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 21,510 | 365,667 | 112,540 | 13,388 | 10,044 | 06:00-00:00 | 274.2 | 153,924 | 0 | 0 | +75,771 | 973,983 | 17 | 21 | 18 | 1.14 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 21,921 | 416,490 | 133,977 | 25,359 | 10,584 | 06:00-00:00 | 326.4 | 172,202 | 0 | 0 | +74,368 | 1,107,353 | 19 | 25 | 18 | 1.29 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 21,232 | 329,093 | 105,340 | 17,429 | 9,231 | 06:00-23:00 | 256.6 | 132,226 | 1,500 | 1,500 | +63,367 | 908,370 | 15.5 | 20 | 17 | 1.22 | 1.000 | 金三角 0.90→0.91 |
| 达美乐 K 街店 | 5,649 | 146,861 | 52,290 | 6,881 | 2,785 | 07:00-00:00 | 127.4 | 70,435 | 0 | 0 | +14,471 | 231,961 | 26 | 10 | 17 | 0.98 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 17，07时 42，08时 47，09时 26，10时 21，11时 42，12时 75，13时 61，14时 26，15时 19，16时 21，17时 38，18时 70，19时 66，20时 40，21时 23，22时 14
- Chipotle 2000 Penn 店：06时 19，07时 46，08时 51，09时 28，10时 23，11时 46，12时 82，13时 66，14时 28，15时 20，16时 23，17时 41，18时 77，19时 71，20时 43，21时 26，22时 15，23时 12
- Shake Shack 杜邦环岛店：06时 19，07时 47，08时 52，09时 29，10时 23，11时 47，12时 83，13时 68，14时 29，15时 21，16时 23，17时 42，18时 78，19时 73，20时 44，21时 26，22时 16，23时 12
- CAVA 康涅狄格大道店：06时 19，07时 46，08时 51，09时 28，10时 23，11时 46，12时 82，13时 67，14时 28，15时 20，16时 23，17时 41，18时 77，19时 72，20时 44，21时 26，22时 15
- 达美乐 K 街店：07时 12，08时 14，09时 8，10时 6，11时 12，12时 22，13时 18，14时 8，15时 6，16时 6，17时 11，18时 21，19时 19，20时 12，21时 7，22时 4，23时 3

全镇本月：五店客流合计 89,755 份，收入合计 1,501,163，净利合计 +238,492；居民预算 3,894,674，花在别处 2,393,511。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Kept $12.50 and 06:00–23:00, cut staff from 17 to 16 and spent nothing extra. Meals rose 2.1% to 19,444; sales reached $243,051. Variable costs were $108,202, wages $84,272 and rent $33,050. Net profit rose from $2,512 to $10,515. Quality and reputation held; all demand was served at 67.8% load. Golden Triangle and Farragut supplied most sales. Lower payroll and recovering sales improved profit, but monthly spare capacity does not prove further cuts are safe.
  手册：Keep $12.50, 16 staff and 06:00–23:00 provisionally; protect breakfast, lunch and dinner coverage, sanitation and accuracy. Do not repeat headcount cuts without hourly staffing and queue evidence. Avoid broad discounts, expansion and repeat training spending while quality holds. Next test a limited Golden Triangle/Farragut lunch offer against comparable regular-price periods; retain it only if incremental contribution improves. Track hourly demand, queues, turnaways, food/packaging cost per meal, waste, payroll, profit, quality and reputation. Separate seasonal recovery from offer effects; use the improved margin as a buffer, not proof that further cuts will work.
- **Chipotle 2000 Penn 店** 教训：Kept $17, 21 staff, 06–24, menu and pickup; no investment. Meals rose 3.1% to 21,510 and sales to $365,667. Variable costs rose to $153,924; wages held at $112,540 and rent at $13,388. Operating and net profit were $75,771, versus August's $69,322 operating and $59,322 net. Quality held at 1.1367 and reputation at 1.0. Served all demand at 71.0% load; Foggy Bottom led sales at $160,086. Higher volume improved operating profit; no investment also lifted net profit. Spare capacity still argues against expansion.
  手册：Keep $17, 21 staff, menu, pickup and 06–24 provisionally. Protect lunch and dinner coverage while matching shifts to hourly demand. Measure sales and incremental costs at 06–07 and 23–24; trim a window only if unprofitable. Maintain replenishment, temperature checks and cleaning; track waste and portions. Avoid hiring, capacity expansion and discretionary equipment purchases at 71% load. Keep broad Foggy Bottom ads off. No sign test was executed this month; next specify one permitted, capped access-sign test and record spend, pickup traffic and contribution. Defer Dupont outreach until access and hourly profitability are evaluated. Preserve cash and change one major lever at a time.
- **Shake Shack 杜邦环岛店** 教训：Held $19, 25 staff and 06:00–24:00 hours. Meals rose 1.7% to 21,921 and sales to $416,490. Food/packaging costs rose to $172,202; wages held at $133,977 and rent at $25,359. Net profit recovered to $74,368 from $70,222, with no investment. Quality held at 1.294 and reputation at 1.0. Served all demand at 76.1% load; Golden Triangle and Farragut Square led sales. Unchanged operations handled the recovery, but monthly totals still do not prove the early hour pays.
  手册：Keep $19, 25 staff and current quality routines; protect lunch and dinner coverage. Avoid hiring, further cuts or investment until peak queues and demand justify changes; monthly spare capacity does not prove peak slack. Retain 06:00–24:00 provisionally, measuring 06:00–07:00 sales against incremental costs; revert to 07:00 if contribution is inadequate. Keep broad Dupont ads paused while awareness remains near 95%. Next test a small, capped Golden Triangle or Farragut Square promotion, keeping it only if incremental profit covers its cost. Track food cost per meal, campus demand, peak queues, quality and reputation. Do not infer early-hour profitability or refrigeration payback from monthly totals.
- **CAVA 康涅狄格大道店** 教训：Kept $15.50, 20 staff and 06–23; spent $1,500 on Golden Triangle ads. Sold 21,232 meals, up 1.9%; revenue rose to $329,093. Food costs rose to $132,226; wages held at $105,340 and rent at $17,429. Net profit rose to $63,367 after ads. Quality and reputation held steady; all demand was served at 69.7% load. Golden Triangle awareness rose to 0.9109 and sales there were $90,056. Recovery improved profit, but I cannot separate advertising gains from seasonal demand.
  手册：Keep $15.50, 20 staff and quality routines; no hiring or capacity investment while all demand is served. Keep 06–23 provisional and measure hourly contribution before cutting weak windows. Do not automatically renew Golden Triangle ads: awareness improved, but incremental profit is unproven. Try a comparable no-ad period, tracking district meals, contribution and seasonal shifts; require added contribution above ad cost before sustained spending. Track food cost and wages per meal, preserve cash and change one lever at a time. Do not infer that spare monthly capacity eliminates lunch staffing needs.
- **达美乐 K 街店** 教训：Kept $26 checks, 10 staff, 07:00–24:00 delivery/carry-out and existing equipment; no new spending or ads. Meals rose from 5,542 to 5,649; sales rose to $146,861. Variable costs rose to $70,435; wages held at $52,290 and rent at $6,881. Operating and net profit were $14,471. Quality held at 0.9774 and reputation at 1.0; no customers were turned away at 81.1% load. West End led sales at $49,634. Recovery improved profit, but equipment's sales payoff remains unproven.
  手册：Keep $26 checks, 10 staff, existing menu and temperature-control equipment; keep ads paused and avoid further equipment spending without evidence of need. Retain 07:00–24:00 delivery/carry-out provisionally; compare hourly contribution with a 10:00 opening before changing hours. Protect lunch coverage: spare monthly capacity does not establish safe staffing cuts. Track food/packaging cost per meal, district sales and operating profit separately from investment. Monitor delivery temperatures, complaints and pickup waits to assess equipment benefits beyond its quality score. Consider a small West End ad test only with a measurable incremental-profit target. Preserve cash; do not cut prices again without stronger evidence.

### 第 10 月

**环境调控**（裁判依据当月简报设定）

- 简报：October 2025（2025-10）
- 全区景气乘数 0.88（景气指数 0.9735 → 0.8567）：停摆扰动和信心走弱压低需求；干燥天气和 10 月大型活动部分抵消；既有的警卫队相关疲软不重复计。
- 金三角：需求乘数 0.94，人口变化 -190：停摆造成的办公出勤损失增加本地疲软；小幅永久性上班人口减少反映延迟辞职，不是临时休假。
- 雾谷（GWU）：需求乘数 0.97，人口变化 -180：联邦机构敞口和 10 月 9–10 日秋假盖过 9 月短暂地铁中断的解除；永久性岗位流失小幅减少人口。
- 西端：需求乘数 1.01，人口变化 +0：居民和马拉松相关的酒店访客对全区疲软提供小幅缓冲。
- 法拉格特广场：需求乘数 0.92，人口变化 -270：依赖办公的核心区出勤下滑最重；永久性联邦岗位流失小幅减少其顾客人口。
- 成本指数：食材包装 1.03，工资 1.026（environment_model）：保持 9 月水平：10 月物价未发布，已报时薪不构成新的餐厅成本或工资变化。
- 裁判公告：10 月需求随联邦停摆、信心走弱和联邦裁员下降。全区需求减 12%，办公区另有疲软，校园影响较小。干燥天气、集会和马拉松只提供有限抵消，主要在酒店和周末。这不是按个别餐厅最大跌幅一刀切的减量。永久性岗位流失小幅减少顾客人口；临时休假影响需求而不是人口。既有警务和施工影响不再扣减。地铁同比增长不当作月度增长；餐厅签约不算开业。没有新的可比成本证据，食材和工资水平不变。五家减员全部通过，价格和窗口保持。批准不保证高峰人手充足：按小时产能约束仍适用。既有安全和服务流程不给新投入效果。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价 12.5、06:00–23:00 不变；因联邦停摆和办公出勤下降，裁 2 人从 16 到 14 人；保住三餐高峰人手；本月无一次性支出 | 价格 12.5，裁员 2，开门 06:00，关门 23:00 | - | 通过 | 裁 2 人合规；价格和时间不变允许，高峰产能是风险。 | 执行：价格 12.5，员工 -2 |
| Chipotle 2000 Penn 店 | 客单价 17、06:00–24:00 不变；因停摆导致办公区生意转弱，裁 2 人从 21 到 19 人；剩余人手按小时客流排班，优先午晚餐；菜单不变 | 价格 17，裁员 2，开门 06:00，关门 24:00 | - | 通过 | 裁 2 人在限额内；校园需求可能让缩编后的午餐人手吃紧。 | 执行：价格 17，员工 -2 |
| Shake Shack 杜邦环岛店 | 客单价 19、06:00–24:00 不变；因停摆导致需求转弱，裁 2 人从 25 到 23 人；缩编后优先保午晚高峰 | 价格 19，裁员 2，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 减员合规并保持现有窗口；按小时的服务约束仍适用。 | 执行：价格 19，员工 -2 |
| CAVA 康涅狄格大道店 | 客单价 15.5、06:00–23:00 不变；裁 2 人从 20 到 18 人；剩余 18 人按小时客流排班，午晚高峰全员；流程照旧 | 价格 15.5，裁员 2，开门 06:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 裁 2 人允许；既有流程不算新的质量投入。 | 执行：价格 15.5，员工 -2 |
| 达美乐 K 街店 | 裁 1 人从 10 到 9 人，优先保午餐制作和晚间配送；客单价 26、07:00–24:00 不变 | 价格 26，裁员 1，开门 07:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 9 人在人手限额内；配送时间不变允许，高峰产能仍是瓶颈。 | 执行：价格 26，员工 -1 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 16,204 | 202,547 | 73,738 | 33,050 | 7,012 | 06:00-23:00 | 179.6 | 90,170 | 0 | 0 | -1,423 | 565,857 | 12.5 | 14 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 18,046 | 306,781 | 101,822 | 13,388 | 10,044 | 06:00-00:00 | 248.1 | 129,136 | 0 | 0 | +52,390 | 1,026,373 | 17 | 19 | 18 | 1.14 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 18,380 | 349,212 | 123,259 | 25,359 | 10,584 | 06:00-00:00 | 300.3 | 144,385 | 0 | 0 | +45,625 | 1,152,978 | 19 | 23 | 18 | 1.29 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 17,787 | 275,706 | 94,806 | 17,429 | 9,231 | 06:00-23:00 | 231.0 | 110,776 | 0 | 0 | +43,464 | 951,833 | 15.5 | 18 | 17 | 1.22 | 1.000 | 金三角 0.91→0.91 |
| 达美乐 K 街店 | 4,788 | 124,486 | 47,184 | 6,881 | 2,785 | 07:00-00:00 | 115.0 | 59,704 | 0 | 0 | +7,933 | 239,894 | 26 | 9 | 17 | 0.98 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 14，07时 35，08时 39，09时 22，10时 18，11时 35，12时 63，13时 51，14时 22，15时 16，16时 18，17时 31，18时 59，19时 55，20时 33，21时 20，22时 12
- Chipotle 2000 Penn 店：06时 16，07时 39，08时 43，09时 24，10时 19，11时 39，12时 69，13时 56，14时 24，15时 17，16时 19，17时 34，18时 64，19时 60，20时 36，21时 21，22时 13，23时 10
- Shake Shack 杜邦环岛店：06时 16，07时 39，08时 44，09时 24，10时 20，11时 39，12时 70，13时 57，14时 24，15时 17，16时 20，17时 35，18时 65，19时 61，20时 37，21时 22，22时 13，23时 10
- CAVA 康涅狄格大道店：06时 16，07时 39，08时 43，09时 24，10时 19，11时 39，12时 69，13时 56，14时 24，15时 17，16时 19，17时 34，18时 64，19时 60，20时 36，21时 21，22时 13
- 达美乐 K 街店：07时 10，08时 12，09时 6，10时 5，11时 10，12时 19，13时 15，14时 6，15时 5，16时 5，17时 9，18时 17，19时 16，20时 10，21时 6，22时 3，23时 3

全镇本月：五店客流合计 75,205 份，收入合计 1,258,732，净利合计 +147,989；居民预算 3,265,595，花在别处 2,006,863。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Kept $12.50 and 06:00–23:00, cut staff from 16 to 14 and made no extra expenditures. Meals and sales fell 16.7% to 16,204 and $202,547. Variable costs were $90,170, wages $73,738 and rent $33,050; profit swung from $10,515 to a $1,423 loss. Quality and reputation held; all demand was served at 64.6% load. Golden Triangle and Farragut remained our largest customer sources. Payroll savings did not offset weaker shutdown-month sales; spare monthly capacity does not establish safe peak staffing.
  手册：Keep $12.50, 14 staff and 06:00–23:00 provisionally; preserve peak coverage, sanitation and accuracy. Do not make further staffing cuts without hourly demand and queue evidence. Avoid broad discounts, expansion and extra training spending while quality holds. Next test a small, capped Golden Triangle/Farragut lunch offer against comparable regular-price periods; keep it only if incremental contribution covers its costs. Track hourly queues, turnaways, payroll, food/packaging costs, waste, profit, quality and reputation. Review weak hours before changing the opening window. Separate shutdown recovery from offer effects; restore staffing if peak service deteriorates.
- **Chipotle 2000 Penn 店** 教训：Kept $17 and 06–24; cut staff from 21 to 19. Meals fell 16.1% to 18,046 and sales to $306,781. Variable costs fell to $129,136; wages fell to $101,822; rent held at $13,388. Net profit fell 30.9% to $52,390; cash reached $1,026,373. Quality and reputation held. Served all demand at 65.9% load; Foggy Bottom remained our largest customer source. Staffing savings cushioned weaker sales but did not offset them; aggregate spare capacity does not establish adequate peak coverage.
  手册：Keep $17, 19 staff, menu, pickup and 06–24 provisionally. Match shifts to hourly demand, protecting lunch, dinner, replenishment, food safety and cleaning. Check peak waits and pickup delays before any further staffing cut; monthly spare capacity alone is insufficient. Measure sales and incremental costs at 06–07 and 23–24; trim only demonstrably unprofitable hours. Track waste and portions. Avoid hiring, expansion and discretionary equipment spending while demand is weak. Keep broad Foggy Bottom ads off. No sign test was executed; next try one permitted, capped access-sign test and record spend, pickup traffic and contribution. Defer Dupont outreach pending access and hourly-profitability results. Preserve cash; change one major lever at a time.
- **Shake Shack 杜邦环岛店** 教训：Held $19 and 06:00–24:00; cut staff from 25 to 23. Meals fell 16.2% to 18,380 and sales to $349,212 amid shutdown weakness. Food/packaging costs fell to $144,385 and wages to $123,259; rent stayed $25,359. Net profit fell to $45,625 from $74,368. Quality held at 1.294 and reputation at 1.0. Served all demand at 69.36% load; Golden Triangle and Farragut Square still led sales. Staffing savings did not offset lost sales; monthly spare capacity does not establish peak slack.
  手册：Keep $19, 23 staff and quality routines; prioritize lunch and dinner coverage. Pause further cuts, hiring and investment until demand and peak queues justify changes. Retain 06:00–24:00 provisionally; measure early-hour sales against incremental costs and revert to 07:00 if contribution is inadequate. Keep broad Dupont ads paused with awareness near 95%. Next try a small, capped Golden Triangle or Farragut Square promotion; retain it only if incremental profit covers its cost. Track shutdown-sensitive office demand, campus trade, peak queues, food cost per meal, quality and reputation. Do not treat monthly spare capacity as proof that every peak is covered or that the early hour pays.
- **CAVA 康涅狄格大道店** 教训：Held $15.50 and 06–23 hours, cut staff from 20 to 18 and stopped ads. Sold 17,787 meals, down 16.2%; revenue fell to $275,706. Food costs fell to $110,776 and wages to $94,806; rent stayed $17,429. Net profit fell 31.4% to $43,464. Quality and reputation held; all demand was served at 64.9% load. Golden Triangle and Farragut remained our largest markets. Leaner staffing covered this month's demand, but savings did not offset weaker sales. The shutdown and ad pause prevent a clean test of advertising.
  手册：Keep $15.50, 18 staff and safety, replenishment and accuracy routines; retain 06–23 provisionally. Match shifts to hourly demand and protect lunch and dinner coverage; monthly spare capacity does not establish peak adequacy. No further cuts or capacity investment until hourly evidence supports them. Next, measure sales, labor and contribution by hour to test whether weak opening windows pay. Keep ads paused while tracking district meals and contribution; do not attribute October's decline to the ad pause alone. Reconsider a controlled ad test when demand is more comparable, requiring incremental contribution above its cost. Track food and wage cost per meal, preserve cash and change one lever at a time.
- **达美乐 K 街店** 教训：Cut staffing from 10 to 9; kept $26 checks and 07:00–24:00 service. Meals fell from 5,649 to 4,788 and sales from $146,861 to $124,486 amid weaker demand. Wages fell to $47,184, variable costs to $59,704; rent stayed $6,881. Profit fell from $14,471 to $7,933. Quality held at 0.9774 and reputation at 1.0; no turnaways at 76.2% load. West End still led sales. The cut lowered payroll without measured service damage, but did not offset lost sales; peak coverage still needs checking.
  手册：Keep 9 staff provisionally, $26 checks, existing menu/equipment and 07:00–24:00 delivery/carry-out. Protect lunch preparation and dinner delivery; check hourly waits, turnaways, temperatures and complaints before any further staffing cut. Restore coverage if peaks suffer: monthly spare capacity is not proof of hourly slack. Keep ads paused and avoid new equipment spending without evidence. Track district sales, food/packaging cost per meal and operating profit as demand changes. Compare early-hour contribution with a 10:00 opening before shortening hours. Consider a small West End ad test only with a measurable incremental-profit target. Preserve cash; avoid another price cut without stronger evidence.

### 第 11 月

**环境调控**（裁判依据当月简报设定）

- 简报：November 2025（2025-11）
- 全区景气乘数 1.05（景气指数 0.8567 → 0.8995）：停摆部分逆转和补发工资盖过信心走弱和季节性疲软；恢复不是 10 月的完全反转。
- 杜邦环岛：需求乘数 1.01，人口变化 +0：小幅净提升，反映三家永久关店转移过来的食客；持续施工已含在基数里。
- 金三角：需求乘数 1.025，人口变化 +0：联邦雇员返岗支撑办公午餐部分恢复，受感恩节和月中才复工限制。
- 雾谷（GWU）：需求乘数 0.98，人口变化 +0：感恩节校园缺席盖过全区恢复之外的本地复工收益；缺席是临时的。
- 西端：需求乘数 0.99，人口变化 +0：10 月马拉松带来的酒店提振结束，办公活动恢复部分抵消。
- 法拉格特广场：需求乘数 1.03，人口变化 +0：密集的办公核心区从联邦雇员返岗受益最多，感恩节限制月度反弹。
- 成本指数：食材包装 1.03，工资 1.026（environment_model）：保持此前水平：同比对比、菜单涨价和关税豁免不构成新的月度成本篓或工资变化。
- 裁判公告：11 月部分恢复：联邦雇员 11 月 13 日带补发工资返岗。全区需求升 5%，极弱的信心、转凉和感恩节缺席有所抵消。办公区额外小幅恢复；雾谷在 11 月 24–29 日失去部分校园生意。杜邦餐厅关店可能把部分食客转到本地其他店。临时出勤变化不改顾客人口。持续的警卫队部署和施工不再扣减，地铁同比增长不是月度增长。食材和工资水平不变。五份计划全部通过，包括 Chipotle 和 CAVA 各加 1 人。既有流程和设备不给新效果。高峰产能限制仍适用；全国促销不自动套用到本地。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 通过小幅调价把客单价提到 13，保留超值菜单；14 人、06:00–23:00 不变，联邦雇员返岗期间保住三餐人手；本月无一次性支出 | 价格 13，开门 06:00，关门 23:00 | - | 通过 | 小幅提价以及不变的人手和窗口都在限额内。 | 执行：价格 13 |
| Chipotle 2000 Penn 店 | 客单价 17、06:00–24:00 不变；联邦雇员返岗，招 1 人从 19 到 20 人保午晚餐服务；按小时客流排班；菜单不变 | 价格 17，招人 1，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 加 1 人可负担且合规；既有流程不算新投入。 | 执行：价格 17，员工 +1 |
| Shake Shack 杜邦环岛店 | 客单价 19、23 人、06:00–24:00 都不变（持有） | 价格 19，招人 0，裁员 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 维持现状允许；高峰产能仍是瓶颈。 | 执行：价格 19 |
| CAVA 康涅狄格大道店 | 客单价 15.5、06:00–23:00 不变；联邦雇员返岗，招 1 人从 18 到 19 人加强午晚高峰；按小时客流排班、至少 3 人在岗；流程照旧，不做新广告 | 价格 15.5，招人 1，开门 06:00，关门 23:00 | - | 通过 | 写明的价格、时间和招 1 人可行；正文被截断的结尾不授权其他措施。 | 执行：价格 15.5，员工 +1 |
| 达美乐 K 街店 | 客单价 26、9 人、07:00–24:00 都不变（持有） | 价格 26，招人 0，裁员 0，开门 07:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 不变的经营合规；用现有配送设备不给新投入效果。 | 执行：价格 26 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 15,744 | 204,673 | 73,738 | 33,050 | 7,012 | 06:00-23:00 | 179.6 | 91,116 | 0 | 0 | -244 | 565,613 | 13 | 14 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 19,004 | 323,062 | 107,181 | 13,388 | 10,044 | 06:00-00:00 | 261.1 | 135,990 | 0 | 0 | +56,459 | 1,082,832 | 17 | 20 | 18 | 1.14 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 19,569 | 371,817 | 123,259 | 25,359 | 10,584 | 06:00-00:00 | 300.3 | 153,731 | 0 | 0 | +58,884 | 1,211,862 | 19 | 23 | 18 | 1.29 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 18,933 | 293,466 | 100,073 | 17,429 | 9,231 | 06:00-23:00 | 243.8 | 117,912 | 0 | 0 | +48,821 | 1,000,655 | 15.5 | 19 | 17 | 1.22 | 1.000 | 金三角 0.91→0.91 |
| 达美乐 K 街店 | 5,056 | 131,469 | 47,184 | 6,881 | 2,785 | 07:00-00:00 | 115.0 | 63,052 | 0 | 0 | +11,566 | 251,460 | 26 | 9 | 17 | 0.98 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 14，07时 34，08时 38，09时 21，10时 17，11时 34，12时 61，13时 49，14时 21，15时 15，16时 17，17时 30，18时 57，19时 53，20时 32，21时 19，22时 11
- Chipotle 2000 Penn 店：06时 16，07时 41，08时 45，09时 25，10时 20，11时 41，12时 72，13时 59，14时 25，15时 18，16时 20，17时 36，18时 68，19时 63，20时 38，21时 23，22时 14，23时 10
- Shake Shack 杜邦环岛店：06时 17，07时 42，08时 46，09时 26，10时 21，11时 42，12时 74，13时 60，14时 26，15时 19，16时 21，17时 37，18时 70，19时 65，20时 39，21时 23，22时 14，23时 11
- CAVA 康涅狄格大道店：06时 17，07时 41，08时 46，09时 25，10时 21，11时 41，12时 73，13时 59，14时 25，15时 18，16时 21，17时 37，18时 69，19时 64，20时 39，21时 23，22时 14
- 达美乐 K 街店：07时 11，08时 12，09时 7，10时 6，11时 11，12时 20，13时 16，14时 7，15时 5，16时 6，17时 10，18时 18，19时 17，20时 10，21时 6，22时 4，23时 3

全镇本月：五店客流合计 78,307 份，收入合计 1,324,487，净利合计 +175,486；居民预算 3,454,024，花在别处 2,129,537。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Raised the check from $12.50 to $13; kept 14 staff, 06:00–23:00 and no extra spending. Meals fell 2.8% to 15,744, but sales rose 1.0% to $204,673. Variable costs rose to $91,116; wages held at $73,738 and rent at $33,050. Loss narrowed from $1,423 to $244. Quality and reputation held; no customers were turned away at 62.7% load. Golden Triangle and Farragut remained our largest customer sources. Higher pricing helped revenue, but we still missed break-even; recovery alone does not establish the price effect.
  手册：Keep $13 provisionally, value choices, 14 staff and 06:00–23:00; preserve sanitation, accuracy and peak coverage. Drop the old $12.50 baseline, but avoid another price rise until volume and contribution are clearer. No broad discounts, expansion or extra training spending while quality holds. Next test a small, capped Golden Triangle/Farragut lunch offer against comparable regular-price periods; retain only if incremental contribution covers costs. Track meals, contribution, food/packaging costs, waste, payroll, hourly queues and turnaways. Review weak hours before changing service times; monthly spare capacity alone does not justify cuts. Separate office recovery and holiday effects from pricing or offer results.
- **Chipotle 2000 Penn 店** 教训：Kept $17, 06–24 and the menu; hired one employee, reaching 20. Meals rose 5.3% to 19,004 and sales to $323,062. Variable costs rose to $135,990 and wages to $107,181; rent held at $13,388. Net profit rose to $56,459; cash reached $1,082,832. Quality and reputation held. Served all demand at 65.9% load; Foggy Bottom led sales at $139,527. Recovery covered the added wage bill, but I cannot attribute higher sales to hiring. Spare monthly capacity still argues against expansion.
  手册：Keep $17, 20 staff, the menu, pickup and 06–24 provisionally. Match shifts to hourly demand; protect lunch, dinner, replenishment, food safety and cleaning. Check peak waits and pickup delays before changing headcount; pause further hiring and expansion. Measure sales and incremental costs at 06–07 and 23–24, trimming only demonstrably unprofitable hours. Track waste and portions. Keep broad Foggy Bottom ads off and defer discretionary equipment spending. The access-sign test remains untried: next run one permitted, capped test and record spend, pickup traffic and contribution. Defer Dupont outreach until access and hourly-profitability results are clear. Preserve cash and change one major lever at a time.
- **Shake Shack 杜邦环岛店** 教训：Held $19, 23 staff and 06:00–24:00. Meals recovered 6.5% to 19,569; sales rose to $371,817. Food/packaging costs rose to $153,731; wages held at $123,259 and rent at $25,359. Net profit rose to $58,884 from $45,625. Quality stayed 1.294 and reputation 1.0. Served all demand at 73.85% load; Golden Triangle and Farragut Square led sales. Unchanged staffing handled the recovery, but sales remain below September and neither peak slack nor the early hour's profitability is proven.
  手册：Keep $19, 23 staff and quality routines, prioritizing lunch and dinner coverage. Hold off on hiring, cuts and investment until demand and peak queues justify changes. Retain 06:00–24:00 provisionally; measure early-hour contribution and revert to 07:00 if inadequate. Keep broad Dupont ads paused with awareness near 95%. Next test a small, capped Golden Triangle or Farragut Square promotion; continue only if incremental profit covers its cost. Track office recovery, campus trade, peak queues, food cost per meal, quality and reputation. Do not mistake the partial sales recovery for a full return to September demand or monthly spare capacity for spare peak capacity.
- **CAVA 康涅狄格大道店** 教训：Held $15.50 and 06–23, hired to 19 staff, and kept ads paused. Sold 18,933 meals, up 6.4%; revenue rose to $293,466. Food costs rose to $117,912 and wages to $100,073; rent held at $17,429. Net profit rose 12.3% to $48,821. Quality and reputation held steady; all demand was served at 65.4% load. Golden Triangle and Farragut remained our largest markets. Recovery improved profit, but I cannot credit the extra hire with generating sales or infer peak coverage from monthly spare capacity.
  手册：Keep $15.50, 19 staff and 06–23 provisionally; retain replenishment, safety and accuracy routines. Match shifts to hourly demand with at least three on duty and protect lunch and dinner coverage. Pause further hiring and capacity investment until peak-hour evidence warrants them. Measure sales, labor, waits and contribution by hour to test staffing and whether early and late service pay. Keep ads paused for now; track district sales and Golden Triangle awareness before a controlled test requiring incremental contribution above cost. Do not treat this month's recovery as proof that hiring drove demand or that ads are unnecessary. Track food and wage cost per meal, preserve cash and change one lever at a time.
- **达美乐 K 街店** 教训：Kept $26 checks, 9 staff and 07:00–24:00 delivery/carry-out; no new spending or ads. Meals rose from 4,788 to 5,056.5; sales rose to $131,469. Variable costs rose to $63,053; wages held at $47,184 and rent at $6,881. Profit rose from $7,933 to $11,566; cash reached $251,460. Quality stayed 0.9774 and reputation 1.0. No customers were turned away at 80.5% load; West End led sales at $45,978. Higher volume improved profit without added payroll, but monthly spare capacity does not establish peak-hour slack.
  手册：Keep $26 checks, 9 staff, existing menu/equipment and 07:00–24:00 delivery/carry-out. Maintain lunch preparation and dinner delivery coverage; track hourly waits, turnaways, temperatures and complaints before cutting staff or hours. Restore coverage if peaks deteriorate. Keep routine ads paused and avoid new equipment spending: current quality and reputation held without it. Track district sales, variable cost per meal and profit as demand changes. Measure early-hour contribution before testing a 10:00 opening. Consider a small West End ad test only with a measurable incremental-profit target; its sales lead alone does not prove advertising will pay. Preserve cash and avoid another price cut without evidence.

### 第 12 月

**环境调控**（裁判依据当月简报设定）

- 简报：December 2025（2025-12）
- 全区景气乘数 0.98（景气指数 0.8995 → 0.8815）：异常寒冷和假期缺席略盖过联邦更全面的复工；持续的信心和旅游疲软不重复扣减。
- 金三角：需求乘数 0.96，人口变化 +0：年末办公缺席减少工作日生意，尽管联邦整月复工；临时出勤变化不改变人口。
- 雾谷（GWU）：需求乘数 0.92，人口变化 +0：12 月 8 日结课、12 月 19 日放寒假；净减少替代 11 月较短的感恩节中断。
- 法拉格特广场：需求乘数 0.95，人口变化 +0：办公密集区假期缺席集中，联邦整月复工部分抵消。
- 成本指数：食材包装 1.03，工资 1.026（environment_model）：保持 11 月水平：食材与时薪的同比对比和菜单涨价不构成可比的月度成本变化。
- 裁判公告：12 月全区需求定为比 11 月低 2%：异常寒冷和假期缺席盖过联邦整月复工。本地另减：金三角 4%、法拉格特 5%、雾谷 8%（12 月 19 日起寒假）。杜邦环岛和西端无额外变化。临时离开影响需求而不是人口。此前已计的就业损失、施工和警卫队影响不再扣减；地铁同比增长不是月度增长。餐厅售价通胀和食材同比对比不构成新的月度成本变化，食材和工资水平不变。五份计划全部通过。麦当劳、Chipotle 和 CAVA 各减 1 人；Shake Shack 和达美乐人手不变。价格和窗口不变。既有流程和设备不给新效果，按小时人手约束仍适用。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价 13 不变，保留超值菜单；因 12 月办公和校园需求转弱，裁 1 人从 14 到 13 人；06:00–23:00 不变，人手集中在三餐高峰；本月无一次性支出 | 价格 13，裁员 1，开门 06:00，关门 23:00 | - | 通过 | 裁 1 人在限额内；价格和时间不变允许，高峰产能风险保留。 | 执行：价格 13，员工 -1 |
| Chipotle 2000 Penn 店 | 客单价 17、06:00–24:00 不变；因 12 月校园和假期需求转弱，裁 1 人从 20 到 19 人；按小时客流排班保午晚餐；菜单不变，无一次性支出 | 价格 17，裁员 1，开门 06:00，关门 24:00 | - | 通过 | 写明的减员、价格和窗口合规；既有服务流程无投入效果。 | 执行：价格 17，员工 -1 |
| Shake Shack 杜邦环岛店 | 客单价 19、23 人、06:00–24:00 都不变（持有） | 价格 19，招人 0，裁员 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 维持现有价格、人手和窗口可行，无新支出。 | 执行：价格 19 |
| CAVA 康涅狄格大道店 | 客单价 15.5、06:00–23:00 不变；因 12 月校园和办公需求转弱，裁 1 人从 19 到 18 人；按小时客流排班，午晚高峰全员、全天至少 3 人在岗；流程照旧 | 价格 15.5，裁员 1，开门 06:00，关门 23:00 | - | 通过 | 裁 1 人在限额内；在岗人数按本区规则排，不保证高峰全员。 | 执行：价格 15.5，员工 -1 |
| 达美乐 K 街店 | 客单价 26、9 人、07:00–24:00 都不变（持有） | 价格 26，招人 0，裁员 0，开门 07:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 维持现状可行；保留已有设备不算新的质量投入。 | 执行：价格 26 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 14,814 | 192,589 | 68,471 | 33,050 | 7,012 | 06:00-23:00 | 166.8 | 85,737 | 0 | 0 | -1,682 | 563,932 | 13 | 13 | 17 | 1.04 | 1.000 | - |
| Chipotle 2000 Penn 店 | 17,672 | 300,417 | 101,822 | 13,388 | 10,044 | 06:00-00:00 | 248.1 | 126,458 | 0 | 0 | +48,705 | 1,131,537 | 17 | 19 | 18 | 1.14 | 1.000 | - |
| Shake Shack 杜邦环岛店 | 18,503 | 351,556 | 123,259 | 25,359 | 10,584 | 06:00-00:00 | 300.3 | 145,354 | 0 | 0 | +47,000 | 1,258,862 | 19 | 23 | 18 | 1.29 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 17,895 | 277,375 | 94,806 | 17,429 | 9,231 | 06:00-23:00 | 231.0 | 111,447 | 0 | 0 | +44,463 | 1,045,117 | 15.5 | 18 | 17 | 1.22 | 1.000 | 金三角 0.91→0.90 |
| 达美乐 K 街店 | 4,786 | 124,446 | 47,184 | 6,881 | 2,785 | 07:00-00:00 | 115.0 | 59,684 | 0 | 0 | +7,912 | 259,372 | 26 | 9 | 17 | 0.98 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 13，07时 32，08时 36，09时 20，10时 16，11时 32，12时 57，13时 46，14时 20，15时 14，16时 16，17时 29，18时 54，19时 50，20时 30，21时 18，22时 11
- Chipotle 2000 Penn 店：06时 15，07时 38，08时 42，09时 23，10时 19，11时 38，12时 67，13时 55，14时 23，15时 17，16时 19，17时 34，18时 63，19时 59，20时 36，21时 21，22时 13，23时 10
- Shake Shack 杜邦环岛店：06时 16，07时 40，08时 44，09时 24，10时 20，11时 40，12时 70，13时 57，14时 24，15时 18，16时 20，17时 35，18时 66，19时 61，20时 37，21时 22，22时 13，23时 10
- CAVA 康涅狄格大道店：06时 16，07时 39，08时 43，09时 24，10时 19，11时 39，12时 69，13时 56，14时 24，15时 17，16时 19，17时 35，18时 65，19时 60，20时 37，21时 22，22时 13
- 达美乐 K 街店：07时 10，08时 12，09时 6，10时 5，11时 10，12时 19，13时 15，14时 6，15时 5，16时 5，17时 9，18时 17，19时 16，20时 10，21时 6，22时 3，23时 3

全镇本月：五店客流合计 73,671 份，收入合计 1,246,383，净利合计 +146,398；居民预算 3,250,589，花在别处 2,004,206。

**老板的月末反思**（只有本人下月能看到；lesson = 这个月学到了什么，playbook = 修订后的行动手册；有译文的给译文，其余保留原文，要点见第四部分）

- **麦当劳 M 街店** 教训：Kept $13 and 06:00–23:00, cut staff to 13 and spent nothing extra. Meals fell 5.9% to 14,815; sales fell to $192,589. Variable costs were $85,737, wages $68,471 and rent $33,050. Loss widened from $244 to $1,682 despite payroll savings. Quality and reputation held; no demand went unserved at 63.6% load. Golden Triangle and Farragut remained our largest customer sources. Staffing savings did not offset weaker sales; spare monthly capacity alone does not justify more cuts.
  手册：Keep $13 provisionally, value choices, 13 staff and 06:00–23:00; protect sanitation, accuracy and peak coverage. Do not restore the old 14-staff baseline automatically or cut further without hourly evidence. Avoid broad discounts, expansion and extra training spending while quality holds. Next test a small, capped Golden Triangle/Farragut lunch offer against comparable regular-price periods; keep only if incremental contribution covers costs. Track meals, food/packaging costs, waste, payroll, queues and turnaways; review weak hours before changing service times. Separate holiday and campus-break demand effects from pricing or offer results. Reassess staffing as customers return rather than assuming recovery will restore profit.
- **Chipotle 2000 Penn 店** 教训：Kept $17 and 06–24; cut staff from 20 to 19. Meals fell 7.0% to 17,672 and sales to $300,417. Variable costs fell to $126,458 and wages to $101,822; rent held at $13,388. Net profit fell to $48,705; cash reached $1,131,537. Quality and reputation held. Served all demand at 64.5% load; Foggy Bottom remained the largest customer source at $125,796. Lower costs cushioned weaker sales but did not offset them. Monthly spare capacity supports restraint, not a conclusion that every peak is adequately staffed.
  手册：Keep $17, 19 staff, the menu, pickup and 06–24 provisionally. Match shifts to hourly demand while protecting lunch, dinner, replenishment, food safety and cleaning. Pause further staffing cuts until peak waits and pickup delays are checked; reassess as campus demand returns. Measure sales and incremental costs at 06–07 and 23–24, trimming only demonstrably unprofitable hours. Track waste and portions. Keep broad Foggy Bottom ads off; defer expansion and discretionary equipment spending. Next run one permitted, capped access-sign test, recording spend, pickup traffic and contribution. Defer Dupont outreach until access and hourly-profitability results are clear. Preserve cash and change one major lever at a time.
- **Shake Shack 杜邦环岛店** 教训：Held $19, 23 staff and 06:00–24:00. Meals fell 5.4% to 18,503 and sales to $351,556. Food/packaging costs fell to $145,354; wages held at $123,259 and rent at $25,359. Net profit fell to $47,000 from $58,884. Quality stayed 1.294 and reputation 1.0. Served all demand at 69.82% load; Golden Triangle and Farragut Square led sales. Lower volume squeezed profit despite lower variable costs. Spare monthly capacity still does not prove peak slack or that 06:00 opening pays.
  手册：Keep $19, 23 staff and quality routines, with lunch and dinner coverage protected. Avoid hiring or investment without evidence of unmet profitable demand; do not cut staff on monthly load alone. Retain 06:00–24:00 provisionally, measure early-hour contribution and move opening to 07:00 if inadequate. Keep broad Dupont ads paused with awareness near 95%. Next try a small, capped Golden Triangle or Farragut Square promotion; retain only if incremental profit covers cost. Track campus and office demand, peak queues, food cost per meal, quality and reputation. December's weaker volume reinforces the need to distinguish seasonal demand changes from operating problems.
- **CAVA 康涅狄格大道店** 教训：Held $15.50 and 06–23, cut staff from 19 to 18 and kept ads paused. Sold 17,895 meals, down 5.5%; revenue fell to $277,375. Food costs fell to $111,447 and wages to $94,806; rent held at $17,429. Net profit fell 8.9% to $44,463. Quality and reputation held; no customers were turned away at 65.3% load. Golden Triangle and Farragut remained our largest markets. Staffing savings cushioned weaker sales, but monthly spare capacity does not prove every peak was adequately covered.
  手册：Keep $15.50, 18 staff and 06–23 provisionally; retain replenishment, safety and accuracy routines. Match shifts to hourly demand, maintain at least three on duty and protect lunch and dinner coverage. Drop the extra position for now; neither hiring nor further cuts are justified by monthly load alone. Track hourly sales, waits, labor and contribution to test peak coverage and whether early and late hours pay. Avoid capacity investment until evidence warrants it. Keep ads paused while tracking district sales and Golden Triangle awareness; next try a controlled ad test only with a way to measure incremental contribution against cost. Monitor food and wage cost per meal, preserve cash and change one lever at a time.
- **达美乐 K 街店** 教训：Kept $26 checks, 9 staff and 07:00–24:00 delivery/carry-out, with no new spending or ads. Meals fell from 5,056.5 to 4,786.4; sales fell to $124,446. Variable costs fell to $59,684; wages held at $47,184 and rent at $6,881. Profit fell from $11,566 to $7,912; cash reached $259,372. Quality held at 0.9774 and reputation at 1.0. No customers were turned away at 76.2% load; West End led sales at $45,055. Lower volume squeezed profit despite stable staffing and service; monthly spare capacity alone does not justify cuts.
  手册：Keep $26 checks, 9 staff, existing menu/equipment and 07:00–24:00 delivery/carry-out. Preserve lunch preparation and dinner delivery coverage; check hourly waits, temperatures, complaints and turnaways before cutting staff or hours. Keep routine ads paused and avoid new equipment spending: quality and reputation held without either. Track district sales, variable cost per meal and profit as demand changes. Measure early-hour sales and avoidable costs before testing a 10:00 opening. Consider a small West End ad test only with a measurable incremental-profit target; its sales lead does not prove ads will pay. Preserve cash and avoid further price cuts without evidence.

## 三、全程结果

### 3.1 汇总

| 店 | 人格 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 总水电 | 裁判通过 | 裁判拒绝 | 检查器退回 | 仍含糊送审 | 期末价格 | 期末员工 / 小时 | 期末质量 | 持有不动能赚 | 上一轮累计净利 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | - | +63,932 | 563,932 | 500,000 | 2,957,807 | 38,000 | 0 | 84,150 | 12 | 0 | 3 | 0 | 13 | 13 / 17 | 1.04 | 379,654 | +91,397 |
| Chipotle 2000 Penn 店 | - | +731,537 | 1,131,537 | 400,000 | 3,849,563 | 48,000 | 3,000 | 108,252 | 12 | 0 | 7 | 0 | 17 | 19 / 18 | 1.14 | 705,836 | +342,860 |
| Shake Shack 杜邦环岛店 | - | +763,862 | 1,258,862 | 495,000 | 4,474,609 | 39,000 | 4,000 | 116,424 | 12 | 0 | 12 | 0 | 19 | 23 / 18 | 1.29 | 714,612 | -87,572 |
| CAVA 康涅狄格大道店 | - | +685,117 | 1,045,117 | 360,000 | 3,601,974 | 34,500 | 4,500 | 101,541 | 12 | 0 | 8 | 0 | 15.5 | 18 / 17 | 1.22 | 634,286 | +504,288 |
| 达美乐 K 街店 | - | +87,372 | 259,372 | 172,000 | 1,561,343 | 21,500 | 1,500 | 31,450 | 12 | 0 | 10 | 0 | 26 | 9 / 17 | 0.98 | 135,453 | -136,085 |
| **全镇** |  | **+2,331,820** | 4,258,820 | 1,927,000 | 16,445,296 | 181,000 | 13,000 | 441,817 | 60 | 0 | 40 | 0 |  |  |  | 2,569,842 | +714,888 |

"持有不动能赚"是同一世界里五家店都不采取任何行动时各自的累计净利（见 `outputs/v07_baselines_*/BASELINES.md`，注意基线是 12 个月）。

### 3.2 当月净利逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | -20,784 | +17,816 | +17,449 | +14,250 | +10,417 | +8,097 | +7,009 | +2,512 | +10,515 | -1,423 | -244 | -1,682 |
| Chipotle 2000 Penn 店 | +24,814 | +60,254 | +56,675 | +69,575 | +76,856 | +80,527 | +70,192 | +59,322 | +75,771 | +52,390 | +56,459 | +48,705 |
| Shake Shack 杜邦环岛店 | +35,880 | +67,856 | +75,103 | +73,504 | +76,069 | +66,357 | +72,994 | +70,222 | +74,368 | +45,625 | +58,884 | +47,000 |
| CAVA 康涅狄格大道店 | +24,551 | +48,357 | +56,889 | +83,864 | +65,710 | +76,668 | +67,778 | +61,186 | +63,367 | +43,464 | +48,821 | +44,463 |
| 达美乐 K 街店 | -22,799 | +6,330 | +6,917 | +9,130 | +8,996 | +14,176 | +14,706 | +8,035 | +14,471 | +7,933 | +11,566 | +7,912 |

### 3.3 客流（份）逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 24,219 | 22,963 | 24,157 | 21,716 | 22,049 | 20,157 | 19,590 | 19,050 | 19,444 | 16,204 | 15,744 | 14,814 |
| Chipotle 2000 Penn 店 | 15,604 | 16,348 | 17,034 | 17,413 | 20,532 | 21,592 | 20,836 | 20,855 | 21,510 | 18,046 | 19,004 | 17,672 |
| Shake Shack 杜邦环岛店 | 16,445 | 17,151 | 17,834 | 18,135 | 21,662 | 22,186 | 22,171 | 21,548 | 21,921 | 18,380 | 19,569 | 18,503 |
| CAVA 康涅狄格大道店 | 15,347 | 16,071 | 16,699 | 22,084 | 21,952 | 22,108 | 21,441 | 20,835 | 21,232 | 17,787 | 18,933 | 17,895 |
| 达美乐 K 街店 | 4,028 | 4,188 | 4,347 | 4,424 | 5,261 | 5,291 | 5,631 | 5,542 | 5,649 | 4,788 | 5,056 | 4,786 |

### 3.4 月末现金逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 479,216 | 497,033 | 514,481 | 528,731 | 539,148 | 547,245 | 554,253 | 556,765 | 567,281 | 565,857 | 565,613 | 563,932 |
| Chipotle 2000 Penn 店 | 424,814 | 485,067 | 541,742 | 611,317 | 688,173 | 768,699 | 838,891 | 898,212 | 973,983 | 1,026,373 | 1,082,832 | 1,131,537 |
| Shake Shack 杜邦环岛店 | 530,880 | 598,735 | 673,838 | 747,342 | 823,412 | 889,769 | 962,762 | 1,032,985 | 1,107,353 | 1,152,978 | 1,211,862 | 1,258,862 |
| CAVA 康涅狄格大道店 | 384,551 | 432,908 | 489,797 | 573,661 | 639,372 | 716,039 | 783,817 | 845,003 | 908,370 | 951,833 | 1,000,655 | 1,045,117 |
| 达美乐 K 街店 | 149,201 | 155,530 | 162,447 | 171,577 | 180,573 | 194,749 | 209,455 | 217,490 | 231,961 | 239,894 | 251,460 | 259,372 |

### 3.5 质量逐月（上限 1.4）

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 1.03 | 1.03 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 |
| Chipotle 2000 Penn 店 | 1.11 | 1.11 | 1.12 | 1.12 | 1.12 | 1.12 | 1.12 | 1.14 | 1.14 | 1.14 | 1.14 | 1.14 |
| Shake Shack 杜邦环岛店 | 1.27 | 1.27 | 1.27 | 1.27 | 1.27 | 1.29 | 1.29 | 1.29 | 1.29 | 1.29 | 1.29 | 1.29 |
| CAVA 康涅狄格大道店 | 1.20 | 1.20 | 1.20 | 1.20 | 1.22 | 1.22 | 1.22 | 1.22 | 1.22 | 1.22 | 1.22 | 1.22 |
| 达美乐 K 街店 | 0.97 | 0.97 | 0.97 | 0.97 | 0.97 | 0.97 | 0.97 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 |

### 3.6 每日营业小时逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 |
| Chipotle 2000 Penn 店 | 13 | 13 | 13 | 13 | 16 | 18 | 18 | 18 | 18 | 18 | 18 | 18 |
| Shake Shack 杜邦环岛店 | 14 | 14 | 14 | 14 | 17 | 17 | 18 | 18 | 18 | 18 | 18 | 18 |
| CAVA 康涅狄格大道店 | 12 | 12 | 12 | 15 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 |
| 达美乐 K 街店 | 14 | 14 | 14 | 14 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 |

### 3.7 运行配置

- 命令：`python town.py --mode llm --months 12 --seed 1 --role-model openai/gpt-6.1-sol --role-base-url https://openrouter.ai/api/v1 --role-api chat_reasoning --role-reasoning-effort low --role-max-tokens 4000 --role-budget-usd 6.0 --allow-remote-role --json-mode --env-model openai/gpt-6.1-sol --env-fallback abort --role-fallback abort --reflection --restaurant-profiles profiles/dc_foggy_dupont_2025.json --scenario scenarios/dc_2025.json --brand-stories --plan-detail specific --history-months 6 --timeout 600 --max-retries 2 --api-budget-usd 1.0 --output-dir outputs/v08_dc/run2_bigmodel_reflection`
- 老板模型 openai/gpt-6.1-sol，167 次调用，0 次失败；裁判 openai/gpt-6.1-sol（chat_reasoning，effort low），12 次调用，0 次失败，实际扣费 0.544 美元；用时 30 分钟；状态 complete。
- 规则：plan_detail specific；营业时间模型 dayparts；质量投入 diminishing；区位租金系数 {}；景气 model。
- 真实地点：central Washington, DC, between the George Washington University campus and Dupont Circle；片区 杜邦环岛（Dupont Circle，9,000 人）, 金三角（Golden Triangle，19,000 人）, 雾谷（GWU）（Foggy Bottom，18,600 人）, 西端（West End，14,500 人）, 法拉格特广场（Farragut Square，18,000 人）；简报 12 个月；成本指数 开；合同 关，收购 关。
- 统计：{"proposals": 60, "manual_proposals": 0, "executed": 60, "no_effect": 0, "rejected_by_environment": 0, "rejected_by_engine": 0, "fallback_holds": 0, "environment_fallbacks": 0, "bankruptcies": 0, "entries": 0, "reflections": 60, "reflection_failures": 0, "plans_returned_for_detail": 40, "vague_plans_submitted": 0, "contracts_awarded": 0}

## 四、我的总结（12 个月，大模型店长 + 月末反思，华盛顿五家真实店，2025 年）

**这轮改了什么**：与上一轮（`run1`）同一个世界、同一个裁判模型、同样的简报，只换两件事。店长从本地 Qwen3-8B 换成 gpt-6.1-sol（经 OpenRouter，推理强度 low，无人格）；开启月末反思，每家店月末写一条"教训"和一份"行动手册"，下月只有本人能看到。费用：店长 167 次调用（60 份计划、47 次检查器退回后的重交、60 次反思）扣费 5.61 美元，裁判 12 次 0.54 美元，本轮 6.16 美元，用时 30 分钟，零失败。开发阶段累计约 8.5 美元，超过先前说的 5 美元上限，这是按你的要求跑的。

### 4.1 结果：三家店跑赢了同年景的持有

| 店 | 大模型店长（本轮） | 同年景持有 | 差额 | Qwen 店长（上轮） | 上轮同年景持有 |
|---|---|---|---|---|---|
| 麦当劳 | +63,932 | 379,654 | −315,722 | +91,397 | 318,283 |
| Chipotle | +731,540 | 705,836 | **+25,704** | +342,860 | 677,914 |
| Shake Shack | +763,861 | 714,612 | **+49,249** | −87,572 | 654,132 |
| CAVA | +685,118 | 634,286 | **+50,832** | +504,288 | 588,882 |
| 达美乐 | +87,373 | 135,453 | −48,080 | −136,085 | 115,668 |
| **全区** | **+2,331,824** | 2,569,842 | −238,018（−9%） | +714,888 | 2,354,877（−70%） |

两轮的"同年景持有"略有不同，因为两个裁判对同样的简报给的乘数不完全一样（本轮 10 月停摆给了 0.88，上轮 0.92；2 到 4 月本轮略高）。这是本项目第一次有 LLM 店长跑赢持有基线：Chipotle、Shake Shack、CAVA 三家都做到了，办法都一样，把窗口提前到早上 6 到 7 点开门，抓早餐和通勤客流，其余基本不动。全区仍低于持有 9%，差额几乎全部来自麦当劳一家。

### 4.2 大模型店长怎么做的

- **计划具体，零拒绝**。60 份计划全部通过，没有一份被裁判拒绝；检查器退回 40 次，但每次重交都改对了，最终 0 份含糊送审。投入分项写明用途（"2 万设备、1 万餐厅翻新、5 千培训"），广告写明片区，窗口与正文一致。上轮 Qwen 是 17 次拒绝、7 次含糊送审。
- **价格几乎不动**。Chipotle 全年 17、Shake Shack 全年 19、CAVA 全年 15.5、达美乐 27 降到 26。麦当劳是例外，11 → 11.5 → 12 → 12.5 → 12 → 12.5 → 13，一路小步试价。
- **投入节制**。第一个月各投 1.5 万到 3 万买设备，之后只有零星的培训（8 千到 1.5 万）和有片区的广告（1,500 到 5,000）。全年五店总投入 18.1 万（另广告 1.3 万），上轮 139 万。没有一家把质量推到 1.4 上限（最高 Shake Shack 1.294）。
- **员工按负载调**。第一个月五家都招了 3 到 5 人，月末反思全部写下"产能超过需求，停止加人"，第二个月麦当劳裁 2、达美乐裁 3，之后随需求小幅增减；10 月停摆五家同时裁 1 到 2 人，11 月复工 Chipotle 和 CAVA 各加回 1 人。
- **对简报有反应**。10 月五份计划都写明"因联邦停摆和办公出勤下降而减员"；11 月写"联邦雇员返岗，加人保午晚餐"；12 月写"校园和假期需求转弱"；7 月 Chipotle 为门前 Pennsylvania Avenue 施工花 1,500 做引路标识。上轮 Qwen 看同样的简报，计划文字全年一字未变。
- **反思被用上了**。手册里的话下个月照做：麦当劳 4 月提价到 12.5 后销量跌 10%，手册写"不再提价，测一个 12 美元午餐选项"，5 月果然把客单价降回 12；5 月销量没涨多少，手册写"停止普遍降价"，6 月回到 12.5。Chipotle 2 月手册写"负载只有 68%，不再招人买设备"，之后 8 个月确实没再招人。

### 4.3 麦当劳为什么输这么多

第一个月它把 24 小时营业改成 6 到 23 点，理由是"取消稀薄的夜班"。这在真实世界是常见判断，但在这个引擎里夜间 0 到 5 点有全区 3.9% 的快餐预算，而麦当劳是唯一开着的店，夜间加深夜客流一个月值 4 万美元左右，关掉之后收入从持有的 31 万掉到 28 万。此后它又把客单价一路提到 13（+18%），交易数从 2.4 万跌到 1.5 万，员工从 21 裁到 13，全年 +6.4 万对持有 38 万。它的反思每月都准确写出"销量跌、收入跌"，手册也说"不要再普遍提价"，但从未回到夜间营业，因为手册第一条就是"暂时保持 06:00–23:00"。这是一个用真实经验（夜班不赚钱）替代数据判断的例子；私有月报从第 2 月起就有每小时销量，但夜间已经关了，看不到那部分。

### 4.4 与 2025 年真实结果比方向

| 连锁 | 2025 真实 | 本轮大模型店长 | 上轮 Qwen 店长 |
|---|---|---|---|
| 麦当劳 | 推 5 美元、8 美元套餐守客流，客单涨客流跌 | 客单价 +18%、停夜班、裁员 | 客单价 −9%、大举招人 |
| Chipotle | 全年不提价，交易 −2.9% | 价格不动，延长到 6–24，招后回调 | 降价 9%，员工翻倍 |
| Shake Shack | 两次小幅提价共约 +3%，客流略负 | 价格不动，延长到 6–24 | 提价 18%，客流 −24% |
| CAVA | 1 月 +1.7% 后冻价，靠客流 | 价格不动，延长到 6–23 | 降价 6.5%，每月促销 |
| 达美乐 | 维持促销价，同店 +1.5~3% | 27 → 26，员工先加后减 | 客单价 −30%，差 1.4 万破产 |

大模型店长的幅度量级与真实经营者接近（个位数调整、按月修正），方向上三家对、麦当劳反、达美乐大致对；共同的偏离是五家都把窗口提前到 6 到 7 点，真实 2025 年没有一家这么做。

### 4.5 按能力维度读（与上轮对照）

- 读懂报表：反思里每月准确复述收入、各成本行、利润变化和负载，并据此定下月人手。上轮做不到。
- 理解约束：零拒绝；40 次退回全部一次改对。上轮 17 次拒绝、9 次原样重交。
- 响应反馈：手册与下月计划一致，价格试探有来有回。上轮一次。
- 竞争推理：弱，但不是零（2026-11-22 更正：此前写"仍然没有"，查计划原文后不成立）。60 份计划没有一份提到对手的价格；但 CAVA 4 月提前开门后利润大增，5 月 Chipotle、Shake Shack、达美乐的计划都写明"CAVA 提前开门后销量大增，照此测试早间时段"，三家是从公开记录里模仿 CAVA，不是各自独立判断。60 份里点名对手的 5 份（1 月 CAVA 提到 Chipotle 和 Shake Shack，5 月三家提到 CAVA），泛指对手的 5 份。
- 对宏观的反应：有，且写明理由。上轮无。
- 决策质量：相对同年景持有 −9%，三家跑赢；上轮 −70%，无一跑赢。
- 剩下的失误是先验压过数据：麦当劳关夜班、第一个月五家一起加人。

### 4.6 这轮改了两个变量

反思和模型一起换了，所以"三家跑赢"不能单独归给哪一个。要拆开只需再跑两轮里的任一轮：Qwen + 反思（裁判 0.5 美元，店长免费），或大模型不开反思（约 3 美元）。另外值得单独验证的是夜间需求：引擎把 3.9% 的预算放在 0 到 5 点，是否偏高，可以和麦当劳公开的日分时结构核一下，这决定了"关夜班"在这个世界里是不是真错。
