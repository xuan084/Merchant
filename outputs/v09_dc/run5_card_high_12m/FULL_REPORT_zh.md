# 华盛顿特区 Foggy Bottom 至 Dupont Circle 片区 五家真实快餐店 12 个月运行完整报告（run5_card_high_12m）

**地点**：华盛顿特区 Foggy Bottom 至 Dupont Circle 片区，英文 central Washington, DC, between the George Washington University campus and Dupont Circle。真实地点，五个片区：杜邦环岛（Dupont Circle）、金三角（Golden Triangle）、雾谷（GWU）（Foggy Bottom）、西端（West End）、法拉格特广场（Farragut Square）。
**模拟时段**：2025-01 至 2025-12（第 1 月 = January 2025，第 12 月 = December 2025；每月简报给的是该月的真实数据）。
**五家店（真实门店）**：麦当劳 M 街店 McDonald's (1916 M St NW)，1916 M Street NW, Washington, DC 20036 (19th and M, Golden Triangle)；Chipotle 2000 Penn 店 Chipotle Mexican Grill (2000 Pennsylvania Ave NW)，2000 Pennsylvania Avenue NW, Lobby 15, Washington, DC 20006 (The Shops at 2000 Penn / Western Market, at the George Washington University campus)；Shake Shack 杜邦环岛店 Shake Shack (Dupont Circle)，1216 18th Street NW, Washington, DC 20036 (18th Street and Jefferson Place, just south of Dupont Circle)；CAVA 康涅狄格大道店 CAVA (1222 Connecticut Ave NW)，1222 Connecticut Avenue NW, Washington, DC 20036 (Connecticut Avenue between M and N Street, south of Dupont Circle)；达美乐 K 街店 Domino's Pizza (2029 K St NW)，2029 K Street NW, Suite 2, Washington, DC 20006 (K Street between 20th and 21st, at the edge of the West End and the Golden Triangle)。


程序版本 0.9.2；输出目录 `outputs/v09_dc/run5_card_high_12m`。数据来自 `events.jsonl`、`financial_ledger.csv`、`initial_world.json`。老板的提案和裁判理由原文是英文，本文给中文译文（未翻译的保留英文并在文末列出），原文见同目录 `MONTHLY_REPORT_zh.md`。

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

每月一次调用：一条系统提示（约 11,704 字符）加一个 JSON 包（第 1 月约 31,964 字符，12,510 个输入 token）。JSON 包有 4 个顶层部分：`snapshot`, `proposals`, `env_kind`, `briefing`。原文逐月保存在 `prompts.jsonl`。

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
- 全区景气乘数 0.95（景气指数 1.0 → 0.95）：严寒、降雪导致的出行受阻和冷清的就职典礼出席率削弱需求；游行访客和更强的公共交通基础客流提供部分抵消。
- 金三角：需求乘数 0.99，人口变化 +0：就职典礼期间市中心的通行和公共交通受阻适度削弱办公人群到店；联邦政府的重返办公室命令尚未完全落实。
- 雾谷（GWU）：需求乘数 0.94，人口变化 +0：乔治·华盛顿大学1月13日开课，月初校园处于假期；学生的暂时缺席体现在需求而非人口迁移上。
- 法拉格特广场：需求乘数 0.98，人口变化 +0：市中心公共交通和就职典礼通行受阻拖累办公核心区，部分被游行人流抵消；不存在即时的全面返岗提振。
- 成本指数：食材包装 1.0，工资 1.0（environment_model）：一月确立本轮的食品包装和工资基准。同比的投入成本上涨不构成相对该基准的额外变化；未报告新的最低工资上调。
- 裁判公告：一月的严寒、降雪和冷清的就职典礼出席率使全区域需求下降5%。市中心公共交通受阻使办公核心区略有走弱，部分被游行访客抵消。乔治·华盛顿大学1月13日开学，校园只有部分月份在学。杜邦环岛和西端不作额外的本地调整。不推断任何人口迁移，联邦政府的重返办公室命令也不视为已完全落实。食品和工资指数从1.00起步；年度通胀数据不构成相对一月起始基准的额外上涨。全部五项计划均在其预算和业态范围内获批。明确的营业窗口直接生效，人员成本和水电按区域的分时规则计算。投入收益按区域的支出公式计算。广告提升知名度，不附带额外的促销加成。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 将客单价设为$11.50。每日06:00至24:00营业，在一月严寒期间暂停通宵服务，同时保留早餐至晚间后段的供应。保留现有18名员工，不招聘也不裁员。投入$30,000翻新磨损的餐厅台面和座椅，采用耐用、易清洁的饰面，以改善清洁度和顾客舒适度。投入$5,000面向金三角办公人群和通勤者投放广告，突出早餐、咖啡和手机下单自取。 | 价格 11.5，开门 06:00，关门 24:00，招人 0，质量投入 30,000，广告 5,000 | - | 通过 | 审核：所有措施均可受理：$11.50的价格；18名员工不变；明确的06:00–24:00营业窗口，18小时在24小时业态之内；$30,000翻新；$5,000金三角广告。明确的营业窗口不受四小时hours_delta限制的约束。翻新不增加座位。合并支出$35,000符合月度限额和可用资金限额。 理由：所有措施均符合能力目录；翻新改善清洁度，不改变座位容量或业态。 | 执行：价格 11.5，支出 30,000，时间 -6 小时，营业窗口 06:00-00:00，质量 +0.0316，广告 5,000 投金三角。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| Chipotle 2000 Penn 店 | 客单价维持在$17。招聘3名全职当量员工，使人手达到21人，以支持备餐、高峰服务和清洁。每日10:00至23:00营业，增加一个上午后段营业小时，但不引入早餐。投入$20,000更换冷藏食材保存设备，以改善食材供应和温度控制。投入$5,000面向雾谷投放数字广告，宣传现有的应用下单自取，目标是返校的乔治·华盛顿大学学生、医院员工和附近办公人群。一次性投入合计$25,000。 | 价格 17，招人 3，开门 10:00，关门 23:00，质量投入 20,000，广告 5,000 | - | 通过 | 审核：所有措施均可受理：$17的价格不变；招聘三人使人手达到21人，在招聘和人手限额之内，并满足招聘资金要求；10:00–23:00共13小时，在18小时业态和受支持的时段之内。$20,000的设备投入符合条件，$5,000的雾谷数字广告受支持。合并支出$25,000符合两项支出限额。 理由：人员配置、设备和宣传均被允许；提前开门服务上午后段，而不引入早餐。 | 执行：价格 17，支出 20,000，时间 +1 小时，营业窗口 10:00-23:00，员工 +3，质量 +0.0243，广告 5,000 投雾谷（GWU）。引擎备注：quality_delta set to 0.0243 by the town's rule for a spend of 20000 |
| Shake Shack 杜邦环岛店 | 客单价维持在$19，每日10:00至午夜营业。招聘2名全职当量员工，将员工从23人增至25人，以加强午餐和晚餐时段的人力覆盖。投入$30,000购置温控烤架和热保温设备，以提升汉堡品质的一致性，在营业时间之外安装。投入$10,000在杜邦环岛面向居民、附近上班族和酒店客人投放广告，强调晚间用餐、现有外送和应用下单自取。 | 价格 19，招人 2，开门 10:00，关门 24:00，质量投入 30,000，广告 10,000 | - | 通过 | 审核：所有措施均可受理：$19的价格和10:00–24:00营业窗口不变，14小时在20小时业态之内；招聘两人使人手达到25人并满足招聘要求。$30,000的烤架和热保温设备投入符合条件；$10,000的杜邦环岛广告受支持。合并支出$40,000符合月度限额和可用资金限额。 理由：该计划保留了允许的定价和营业时间，同时增加符合条件的人员、设备和片区宣传。 | 执行：价格 19，支出 30,000，员工 +2，质量 +0.0316，广告 10,000 投杜邦环岛。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| CAVA 康涅狄格大道店 | 客单价维持在$15.50。招聘2名全职当量员工，将人手从17人增至19人，人力集中安排在午餐和晚餐高峰。使用现有菜单，将每日营业时间延长至10:00–23:00。投入$30,000购置温控食材保存设备，以保证高峰时段的新鲜度和一致性。投入$8,000面向金三角办公人群投放数字广告，展示我们的碗装餐、皮塔饼、门店位置和现有的提前下单自取服务。 | 价格 15.5，招人 2，开门 10:00，关门 23:00，质量投入 30,000，广告 8,000 | 退回 1 次（促销有名无金额），改了参数后送审 | 通过 | 审核：所有措施均可受理：$15.50的价格不变；招聘两人使人手达到19人并满足招聘要求；10:00–23:00共13小时，在16小时业态和受支持的时段之内。$30,000的食材保存设备投入符合条件。尽管餐厅位于杜邦环岛，广告仍可面向金三角投放。合并支出$38,000符合两项支出限额。 理由：更长的营业窗口符合现有菜单和业态；人员配置、食材设备和面向相邻片区的广告均被允许。 | 执行：价格 15.5，支出 30,000，时间 +2 小时，营业窗口 10:00-23:00，员工 +2，质量 +0.0316，广告 8,000 投金三角。引擎备注：quality_delta set to 0.0316 by the town's rule for a spend of 30000 |
| 达美乐 K 街店 | 客单价维持在$27，每日营业时间维持10:00–24:00。招聘1名全职当量员工，将人手从9人增至10人，负责午餐和晚餐高峰的披萨制作和外送调度。投入$5,000购置加热出餐保温柜，使做好的披萨在取餐前保持热度。投入$4,000面向西端公寓居民和酒店客人投放数字广告，展示我们的门店位置、营业时间和外送/外带下单链接。 | 价格 27，招人 1，开门 10:00，关门 24:00，质量投入 5,000，广告 4,000 | 退回 1 次（促销有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$27的价格和10:00–24:00营业窗口不变，14小时在18小时业态之内；招聘一人使人手达到10人并满足招聘要求。$5,000的加热保温柜达到投入最低额；$4,000的西端数字广告宣传现有服务。合并支出$9,000符合两项支出限额。 理由：适度的人员和设备增加符合现有的外送业态；定向数字宣传可受理。 | 执行：价格 27，支出 5,000，员工 +1，质量 +0.0077，广告 4,000 投西端。引擎备注：quality_delta set to 0.0077 by the town's rule for a spend of 5000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 24,412 | 280,735 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 122,400 | 35,000 | 5,000 | -11,159 | 488,841 | 11.5 | 18 | 18 | 1.03 | 1.000 | 金三角 0.97→0.98 |
| Chipotle 2000 Penn 店 | 15,333 | 260,662 | 82,522 | 13,388 | 7,254 | 10:00-23:00 | 206.3 | 107,393 | 25,000 | 5,000 | +25,105 | 425,105 | 17 | 21 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.98 |
| Shake Shack 杜邦环岛店 | 16,340 | 310,452 | 100,483 | 25,359 | 8,232 | 10:00-00:00 | 251.2 | 125,733 | 40,000 | 10,000 | +10,645 | 505,645 | 19 | 25 | 14 | 1.28 | 1.000 | 杜邦环岛 0.95→0.97 |
| CAVA 康涅狄格大道店 | 15,859 | 245,822 | 74,662 | 17,429 | 7,059 | 10:00-23:00 | 186.6 | 96,608 | 38,000 | 8,000 | +12,063 | 372,063 | 15.5 | 19 | 13 | 1.21 | 1.000 | 金三角 0.90→0.94 |
| 达美乐 K 街店 | 3,938 | 106,319 | 40,496 | 6,881 | 2,293 | 10:00-00:00 | 101.2 | 49,970 | 9,000 | 4,000 | -2,322 | 169,678 | 27 | 10 | 14 | 0.96 | 1.000 | 西端 0.92→0.94 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 28，07时 71，08时 79，09时 43，10时 24，11时 48，12时 84，13时 69，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 16，23时 13
- Chipotle 2000 Penn 店：10时 21，11时 42，12时 74，13时 60，14时 26，15时 19，16时 21，17时 37，18时 70，19时 65，20时 39，21时 23，22时 14
- Shake Shack 杜邦环岛店：10时 22，11时 44，12时 78，13时 63，14时 27，15时 19，16时 22，17时 39，18时 73，19时 68，20时 41，21时 24，22时 15，23时 12
- CAVA 康涅狄格大道店：10时 22，11时 43，12时 77，13时 62，14时 26，15时 19，16时 22，17时 38，18时 72，19时 67，20时 41，21时 24，22时 14
- 达美乐 K 街店：10时 5，11时 11，12时 19，13时 15，14时 6，15时 5，16时 5，17时 9，18时 18，19时 16，20时 10，21时 6，22时 4，23时 3

全镇本月：五店客流合计 75,882 份，收入合计 1,203,989，净利合计 +34,333；居民预算 3,653,422，花在别处 2,449,433。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：客单价从$11上调至$11.50，营业时间缩短为06–24，保留18名员工；翻新投入$30k，广告投入$5k。售出24,412份/$280,735，而估算基准为30,044份/$330,488。扣除食材及其他成本$122,400、工资$94,019、租金$33,050和水电$7,425后，剩下$23,841经营利润；扣除支出后净利-$11,159，现金$488,841。品质达到1.0316；口碑保持1.0。负载为74.36%，没有拒客。早餐贡献$19,497：予以保留。价格、缩短营业、翻新和广告的效应仍未能单独分离。
  改写栏目 market_and_rivals：M1公开报告/当前简报：Chipotle 10–23、$17、21名员工（+3）、冷藏升级、雾谷广告$5k/应用自取；Shake Shack 10–24、$19、25人（+2）、烹饪设备升级、杜邦广告$10k；CAVA 10–23、$15.50、19人（+2）、食材保温升级、金三角广告$8k；达美乐 10–24、$27、10人（+1）、调度保温升级、西端广告$4k。所有门店均继续营业且品质有所提升。我们的客单价最低，也是唯一在10点前开门的门店；CAVA在我们的广告区域竞争。M1公开报告：经济指数从1.00降至0.95；各片区人口不变。对手的销售/利润未提供，因此其扩张不是成功的证据。
  改写栏目 tested_facts：M1账簿：客单价$11→$11.50；营业时间从每天24小时改为06–24；员工维持18人。售出24,412份/$280,735，而估算基准为30,044份/$330,488——这并非观测到的对照组。负载74.36%，没有拒客；早餐收入$19,497。食材及其他成本$122,400、工资$94,019、租金$33,050、水电$7,425；经营利润$23,841。翻新$30,000加金三角广告$5,000导致净利-$11,159；期末现金$488,840.61。M2官方状态简报确认$11.50、18名员工、06–24、品质1.0316和口碑1.0。价格、缩短营业、翻新和广告同时变动：没有任何一项有单独测得的效应。
  改写栏目 standing_decisions_and_open_questions：M2意向，而非已执行的决定：暂时保留$11.50、06–24和18名员工（当前官方状态简报）。保留早餐：M1账簿显示收入$19,497；74.36%的负载/零拒客不构成扩张的产能理由。拟议的下一步测试：暂停$5k的广告投放，同时保持价格/营业时间/员工稳定；在获得回报证据之前避免再次翻新。跟踪份数、早餐、经营利润和现金，并考虑翻新/广告的延续效应和走弱的经济（M1公开报告）。M1账簿未能解答价格弹性、00–06时段的盈利性和翻新/广告的回报；仅凭早餐收入不能确立早餐盈利。任何变动都需通过月度方案执行。
- **Chipotle 2000 Penn 店** 教训：保持$17；招聘3人（21名员工），10-23营业，冷藏投入$20k，广告投入$5k。份数15,333、收入$260,662，比M00估算下降约2.7%。经营成本$210,556，其中工资$82,522；经营利润$50,105，净利$25,105，而估算为$70,262。品质升至1.1043；口碑保持1.0。在67.3%的负载下满足了全部需求；雾谷销售额为$114,322。继续招聘看来为时过早。10-11时段$5,053的贡献无法单独分离出新增小时的回报。
  改写栏目 market_and_rivals：M01公开报告/当前简报：麦当劳$11.50、06-00、18名员工、金三角广告$5k；Shake Shack $19、10-00、25名员工、杜邦广告$10k；CAVA $15.50、10-23、19名员工、金三角广告$8k；达美乐$27、10-00、10名员工、西端广告$4k。麦当劳将24小时缩短至18小时并提价；Shack/CAVA/达美乐分别增加2/2/1名员工。四家都升级了设备/内装；品质分别为1.03/1.28/1.21/0.96。五家均继续营业；口碑均为1.0。我们的$17位于CAVA和Shack之间，尽管品质更低；提价空间尚未证实。人口持平；经济指数降至0.95，因此销售走弱未必只反映执行问题。
  改写栏目 tested_facts：M01账簿/教训：保持$17；15,333份，收入$260,662，比M00估算低约2.7%，而非观测到的前后对比下滑。经营成本$210,556，其中工资$82,522；经营利润$50,105，净利$25,105，而M00估算为$70,262。增加3名员工至21人；10-23营业，13小时对比12小时。在67.3%的负载下满足了全部需求：继续招聘为时过早。冷藏投入$20k，雾谷广告投入$5k；品质达到1.1043，口碑保持1.0。雾谷销售额$114,322不能确立广告回报。10-11时段$5,053的贡献无法单独分离出新增小时的回报。M02规划简报：营业中，现金$425,105.40。
  改写栏目 standing_decisions_and_open_questions：M02意向，基于M01账簿和当前简报：保持$17和21名员工；在获得需求或回报证据之前推迟进一步招聘和设备支出。暂时保留10-23，但不视为已证实盈利的延长。下一步测试：将新增小时的增量销售和可避免成本与可比的12小时排班进行比较，每次只改变一个杠杆。不自动重复$5k广告；测试受控的雾谷广告支出变动，并跟踪本地销售和净利。尚无定论：冷藏/广告的因果回报、最佳营业时间，以及在M01公开报告0.95的经济指数下，改价是否优于保持$17。这些意向需通过月度方案执行；本卡不执行任何操作。
- **Shake Shack 杜邦环岛店** 教训：保持$19和10:00–24:00；员工23→25；设备投入$30k，杜邦广告投入$10k。销售额$310,452/16,340份，比估算基准低约5.7%。工资$100,483、变动成本$125,733、租金$25,359、水电$8,232；经营利润$50,645，净利$10,645。品质1.25→1.2816；口碑保持1.0不变；杜邦知名度.95→.9743。负载73.72%，没有拒客。晚间后段在扣除租金/一次性投入前贡献$2,147。额外增员的必要性和广告/设备的回报仍未证实。
  改写栏目 market_and_rivals：M1公开报告/当前简报：麦当劳：$11.50、06:00–24:00、18名员工；翻新$30k、金三角广告$5k。Chipotle：$17、10:00–23:00、21名员工（+3）；冷藏$20k、雾谷广告$5k。CAVA：$15.50、10:00–23:00、19名员工（+2）；保温升级$30k、金三角广告$8k。达美乐：$27、10:00–24:00、10名员工（+1）；调度保温$5k、西端广告$4k。五家均继续营业。M1公开报告：经济指数降至.95；人口/顾客当量不变。我们的$19高于Chipotle/CAVA；CAVA在本地竞争，而两者都比我们早一小时闭店（M1简报）。对手的销售未披露：其投入并不能确立市场份额的增长。
  改写栏目 tested_facts：M1账簿：保持$19和10:00–24:00；员工23→25。售出16,340份、$310,452，比估算基准低约5.7%，并非受控比较。工资$100,483；变动成本$125,733；租金$25,359；水电$8,232。经营利润$50,645；扣除$30k设备和$10k杜邦广告后，净利$10,645。品质1.25→1.2816；口碑保持1.0；杜邦知名度.95→.9743。负载73.72%，没有拒客：账簿不能证明多出的两名员工是必要的。晚间后段在扣除租金/一次性投入前贡献$2,147，支持暂时保留，但不能证明在全额分摊成本后仍然盈利。设备/广告的销售回报仍未证实。
  改写栏目 standing_decisions_and_open_questions：仅为M2意向；执行需通过月度方案。暂时保留$19和10:00–24:00：M1账簿显示经营利润为正、晚间后段贡献$2,147，但没有价格测试。M2官方状态简报显示我们的起点为25名员工、品质1.2816、口碑1.0和现金$505,644.72。在增员之前按班次复核人员配置；鉴于M1账簿73.72%的负载和零拒客，测试更少的员工能否维持服务。不自动重复设备或广告投入：M1账簿显示的是品质/知名度提高，而非增量销售或回报。下一步只改变一项并跟踪份数、贡献、负载和服务；价格测试仍待进行。将任何处理效应与M1公开报告中的经济放缓区分开来。
- **CAVA 康涅狄格大道店** 教训：保持$15.50；员工17→19，营业时长11→13小时（10–23），品质升级$30k，广告$8k。与估算参考值相比，份数增长3.0%至15,859；销售额增加$7,055至$245,822，工资增加$13,580至$74,662。经营利润下降$10,383至$50,063；净利为$12,063。品质达到1.2116；口碑保持1.0。在71.6%的负载下满足了全部需求。金三角知名度从.9000升至.9413。晚间后段在扣除租金/支出前贡献$969。额外增员的收益和广告/品质的投资回报仍未证实；在重复支出之前先做测试。
  改写栏目 market_and_rivals：M1公开报告/当前简报：五家店全部营业。麦当劳：$11.50，06–00，18名员工；$30k翻新，$5k金三角广告；停止通宵营业。Chipotle：$17，10–23，21名员工（+3）；$20k冷藏设备，$5k雾谷广告。Shake Shack：$19，10–00，25名员工（+2）；$30k设备，$10k杜邦广告。达美乐：$27，10–00，10名员工（+1）；$5k调度保温设备，$4k西端广告。M1公开报告：各家品质分别为1.03/1.10/1.28/0.96；口碑均为1.0。我们的$15.50高于麦当劳、低于其他几家（M1账簿/报告），但各家客单价并非可比的餐篮。人口持平；经济指数下滑1.00→0.95（M1公开报告）。守住利润率；对手的投入并不能证明有可盈利的回报。
  改写栏目 tested_facts：M1账簿/教训：维持$15.50；员工17→19，营业时长11→13小时（10–23）；$30k品质升级，$8k广告。与估算参考值相比：餐数+3.0%至15,859；销售额+$7,055至$245,822；工资+$13,580至$74,662；经营利润−$10,383至$50,063；扣除$38k投入后净利$12,063。全部需求均得到满足，负载71.6%。品质达到1.2116；口碑保持1.0。金三角知名度.9000→.9413。晚间后段租金/投入前贡献$969。多项变动捆绑在一起，无法单独区分人员、营业时长、广告或品质的回报。M2官方状态（简报）：营业中，现金$372,063.33；客单价$15.50，19名员工，10–23。
  改写栏目 standing_decisions_and_open_questions：基于M1账簿/教训的M2意向：保留$15.50和已安装的品质；以当前10–23营业时段作为测试基线，而非已证实的最优解。不自动重复$30k升级或$8k广告。优先进行小幅减员测试，比较期间保持其他杠杆稳定；跟踪餐数、工资、服务/负载和经营利润。随后评估晚间后段营业时段：M1租金/投入前贡献$969支持谨慎对待，而非明确的关闭理由。未解决事项：增量人员的回报、广告利润与知名度的关系、品质投资回报，以及经济走弱的影响（M1公开报告：指数0.95）。以上仅为意向；人员、营业时长和支出的变动需通过月度计划执行。
- **达美乐 K 街店** 教训：维持$27和10:00–24:00；新增1名员工（共10人），投入$5,000购置加热保温设备、$4,000用于广告。售出3,937.73份餐，收入$106,318.59；变动成本$49,969.74，工资$40,496.20，租金$6,881。经营利润$6,678.45转为净亏损$2,321.55；期末现金$169,678.45。品质升至0.9577；口碑保持1.0。西端知名度上升0.92→0.9387。无拒客；负载71.15%。需复核人员配置和深夜时段：22:00–24:00贡献为-$143.17。广告带来的增量销售仍未得到证实。
  改写栏目 market_and_rivals：M1公开报告+当前简报：五家店均继续营业。麦当劳/金三角：$11.50，06–00，18名员工；餐厅升级，$5k本地广告。Chipotle/雾谷：$17，10–23，21人（+3）；冷藏设备升级，$5k本地/应用自取广告。Shake Shack/杜邦环岛：$19，10–00，25人（+2）；烹饪设备升级，$10k本地广告。CAVA/杜邦环岛：$15.50，10–23，19人（+2）；保温设备升级，$8k金三角广告。对手品质：1.03/1.10/1.28/1.21，而我们四舍五入后为0.96。我们仍是价格最高、品质最低的一家；溢价优势未经证实。M1公开报告：人口持平，经济指数下滑1.0→0.95。应测试价值，而不是假定市场会增长。
  改写栏目 tested_facts：M1账簿：维持$27和10:00–00:00；新增一名员工（共10人）。售出3,937.73份餐；收入$106,318.59，变动成本$49,969.74，工资$40,496.20，租金$6,881。经营利润$6,678.45；$5,000加热保温设备加$4,000广告后，净亏损$2,321.55。期末现金$169,678.45。品质升至0.9577；口碑保持1.0。西端知名度上升0.92→0.9387。负载71.15%，无拒客：新增人员并非已被证明的产能需要。22:00–00:00时段贡献为-$143.17。广告与知名度上升同时出现；增量销售和回本仍未得到证实。单个捆绑变动的月份无法单独区分人员或设备的效果。
  改写栏目 standing_decisions_and_open_questions：M2仅为意向；执行需通过月度计划。当前基线为$27、10:00–00:00、10名员工（M2官方状态），并非已证实的最优解。保留已安装的保温设备；不自动重复资本支出（M1账簿：已投入$5k）。针对M1账簿中-$143.17的深夜贡献，优先测试22:00闭店；核查实际节省的工资和被挤出的销售额。在保护品质的前提下评估9名员工或班次重新分配：M1账簿的71.15%负载和零拒客并不证明9人足够。在能够衡量增量销售之前，避免自动续投广告；M1账簿显示投入$4k且知名度上升，但回本未经证实。鉴于M1公开报告中的价格/品质差距，考虑单独做价格/价值测试。在可行时逐项隔离变动。

### 第 2 月

**环境调控**（裁判依据当月简报设定）

- 简报：February 2025（2025-02）
- 全区景气乘数 0.99（景气指数 0.95 → 0.9405）：消费信心和就业走弱的影响略微超过一月严寒缓解带来的好处；二月的暴风雪限制了恢复。这是一次增量变化，而非再一次完整的冬季惩罚。
- 金三角：需求乘数 1.03，人口变化 +0：月末的返岗出勤和一月公共交通受阻的缓解支持适度反弹；裁员和持续的空置限制了反弹。出勤不是人口迁移。
- 雾谷（GWU）：需求乘数 1.05，人口变化 +0：完整的教学月基本逆转了一月校园部分在学造成的下降；2月17日大学闭校和2月15–17日铁路中断使恢复有所减弱。
- 法拉格特广场：需求乘数 1.04，人口变化 +0：随着二月下旬联邦雇员出勤上升，办公核心区从一月公共交通疲软中反弹；空置和就业减少限制了增幅。
- 成本指数：食材包装 1.0，工资 1.0（environment_model）：维持一月的基准水平。当前大宗商品价格和年度涨幅缺乏可比的一月投入价格；餐厅菜单通胀不等于投入成本通胀。未报告工资率上调。
- 裁判公告：二月的全区域需求设定为比一月低1%：消费信心走弱、就业减少和新一轮降雪的影响超过了天气的部分好转。月末联邦雇员返岗和一月公共交通受阻的缓解使金三角需求上升3%、法拉格特广场上升4%；高空置率限制了反弹。完整的校园在学月使雾谷上升5%，但受大学假日和2月15–17日铁路施工的影响有所减弱。杜邦环岛和西端不作额外的本地调整。出勤变化影响需求，而非人口。食品和工资指数维持1.00：年度价格对比和当前大宗商品价格不构成相对一月基准的上涨，也未报告工资率上调。全部五项计划均可受理。减员仍受每小时服务产能的约束；总体的闲置产能并不保证午餐时段人手充足。继续使用现有设备不获得新的投入计入。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 维持$11.50的客单价和每日06:00–24:00的营业窗口。保留全部18名员工，招聘0人。本月面向金三角的广告支出设为$0；不重复一月的广告活动。 | 价格 11.5，招人 0，开门 06:00，关门 24:00，广告 0 | 退回 1 次（促销有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$11.50在价格限额之内；06:00–24:00共18小时，上限为24小时；保留18名员工被允许。广告和其他支出为零。 理由：维持经营和不再投放广告均可受理；此前的广告活动支出不重复发生。 | 执行：价格 11.5 |
| Chipotle 2000 Penn 店 | 按兵不动（hold） | 无 | - | 通过 | 审核：维持当前设置可受理：$17的价格、21名员工和现有的13小时营业窗口符合所有限额和18小时的业态上限。未申请新的支出。 理由：明确的按兵不动保留当前设置，没有新的投入、宣传或人员效应。 | 执行：无效果（持有） |
| Shake Shack 杜邦环岛店 | 客单价维持在$19，继续每日10:00至午夜营业。裁减2名全职当量员工，将人手从25人减至23人。本月不做其他变动。 | 价格 19，裁员 2，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$19在价格限额之内；裁减两人后剩余23名员工，在人手限额之内；10:00–24:00共14小时，上限为20小时。未申请支出。 理由：裁减两人符合人手限额；可能出现的午餐时段拥堵属于经营风险，而非可受理性问题。 | 执行：价格 19，员工 -2 |
| CAVA 康涅狄格大道店 | 客单价维持在$15.50，每日营业时间维持10:00–23:00。裁减1名全职当量员工，将人手从19人减至18人。在价格和营业时间不变的前提下，测试这一小幅减员。 | 价格 15.5，裁员 1，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$15.50在价格限额之内；裁减一人后剩余18名员工，在人手限额之内；10:00–23:00共13小时，上限为16小时。未申请支出。 理由：减员在限额之内；不变的价格和营业时间仍与餐厅的业态相符。 | 执行：价格 15.5，员工 -1 |
| 达美乐 K 街店 | 通过对现有菜单重新定价，将客单价从$27降至$25.50。将每日外送和外带时间改为10:00–22:00，提前两小时结束营业。保留现有10名员工，继续使用已安装的加热出餐保温柜。 | 价格 25.5，开门 10:00，关门 22:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$25.50在价格限额之内；10:00–22:00共12小时，上限为18小时；保留10名员工被允许。对现有菜单重新定价不改变业态；使用保温柜不涉及新的投入。 理由：对现有菜单重新定价和提前结束营业均可受理；保留已安装的设备不产生额外的品质投入或促销效应。 | 执行：价格 25.5，时间 -2 小时，营业窗口 10:00-22:00 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 24,848 | 285,747 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 124,586 | 0 | 0 | +26,668 | 515,508 | 11.5 | 18 | 18 | 1.03 | 1.000 | 金三角 0.98→0.98 |
| Chipotle 2000 Penn 店 | 15,671 | 266,407 | 82,522 | 13,388 | 7,254 | 10:00-23:00 | 206.3 | 109,760 | 0 | 0 | +53,484 | 478,589 | 17 | 21 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.98→0.98 |
| Shake Shack 杜邦环岛店 | 16,572 | 314,869 | 92,445 | 25,359 | 8,232 | 10:00-00:00 | 231.1 | 127,522 | 0 | 0 | +61,311 | 566,956 | 19 | 23 | 14 | 1.28 | 1.000 | 杜邦环岛 0.97→0.97 |
| CAVA 康涅狄格大道店 | 16,046 | 248,713 | 70,733 | 17,429 | 7,059 | 10:00-23:00 | 176.8 | 97,744 | 0 | 0 | +55,748 | 427,811 | 15.5 | 18 | 13 | 1.21 | 1.000 | 金三角 0.94→0.93 |
| 达美乐 K 街店 | 4,324 | 110,273 | 37,950 | 6,881 | 1,966 | 10:00-22:00 | 94.9 | 51,828 | 0 | 0 | +11,648 | 181,327 | 25.5 | 10 | 12 | 0.96 | 1.000 | 西端 0.94→0.93 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 28，07时 72，08时 80，09时 44，10时 24，11时 48，12时 86，13时 70，14时 29，15时 21，16时 24，17时 43，18时 80，19时 75，20时 46，21时 27，22时 17，23时 14
- Chipotle 2000 Penn 店：10时 21，11时 43，12时 76，13时 62，14时 26，15时 19，16时 21，17时 38，18时 71，19时 66，20时 40，21时 24，22时 15
- Shake Shack 杜邦环岛店：10时 22，11时 44，12时 78，13时 64，14时 27，15时 20，16时 22，17时 39，18时 74，19时 69，20时 42，21时 25，22时 15，23时 13
- CAVA 康涅狄格大道店：10时 22，11时 44，12时 78，13时 63，14时 27，15时 19，16时 22，17时 39，18时 73，19时 68，20时 41，21时 24，22时 15
- 达美乐 K 街店：10时 6，11时 12，12时 22，13时 18，14时 7，15时 5，16时 6，17时 11，18时 20，19时 19，20时 11，21时 7

全镇本月：五店客流合计 77,461 份，收入合计 1,226,009，净利合计 +208,859；居民预算 3,718,851，花在别处 2,492,842。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：维持$11.50、06–24和18名员工；暂停$5k广告，无新投入。餐数增长1.8%至24,848；销售额$285,747（+$5,012）。扣除食材/其他$124,586、工资$94,019、租金$33,050和水电$7,425后，经营/净利$26,668（M1为$23,841/-$11,159）；现金$515,508。口碑保持1.0；负载75.69%，无拒客。早餐租金前贡献$20,269：应予保留。暂定继续停投广告；知名度回落0.9785→0.9759。公开的需求变化和广告的延续效应使暂停广告的效果无法单独分离。
  改写栏目 market_and_rivals：M2公开报告/M3简报：五家店均继续营业。Chipotle维持10–23、$17、21名员工，无新支出。Shake Shack维持10–24/$19，员工25→23。CAVA（杜邦环岛）维持10–23/$15.50，员工19→18。达美乐降价$27→$25.50、缩短营业时段10–24→10–22，保留10名员工。未报告对手有新促销；M1的广告投放未确认仍在持续。我们仍是最便宜的一家，也是唯一在10点前开门的店。M2公开报告：经济指数0.95→0.9405；各片区人口/顾客当量不变；食材/包装和工资投入成本维持在起始水平。对手的销售额/利润不可得：削减既不能证明其陷入困境，也不能证明其成功。
  改写栏目 tested_facts：M2账簿：维持$11.50、06–24、18名员工；广告$0，无新投入。餐数24,848（较M1的24,412增长1.8%）；销售额$285,747（+$5,012）。负载75.69%（M1为74.36%）；无拒客。食材/其他$124,586，工资$94,019，租金$33,050，水电$7,425；经营/净利$26,668（M1为$23,841/-$11,159，已扣除$30k翻新/$5k广告）；现金$515,508.19。早餐租金前贡献$20,269。M3官方状态简报：客单价/营业时段/员工不变，品质1.0316，口碑1.0。M1账簿：价格/营业时段、翻新和广告同时变动；基线销量为估算值，而非对照组。M2账簿：知名度0.9785→0.9759。公开的需求变化和广告延续效应使暂停广告的效果无法单独分离。
  改写栏目 standing_decisions_and_open_questions：M3意向，而非已执行的决定：保留$11.50、06–24和18名员工（M3官方状态简报）；鉴于M2账簿中早餐租金前贡献$20,269，保留早餐。暂定继续停投广告，避免新投入。M2账簿的75.69%负载/无拒客，目前不构成扩张的产能理由。跟踪餐数、早餐贡献、知名度、经营利润和现金；若知名度下滑伴随需求走弱，则重新考虑广告。M2公开报告中走弱的经济和对手的变动使比较更复杂；广告延续效应也仍然存在。M1–M2账簿无法单独区分价格弹性、00–06时段盈利能力、翻新回报或广告增量。任何行动都需通过月度计划执行。
- **Chipotle 2000 Penn 店** 教训：维持$17、21名员工和10-23；无广告或投入。餐数增长2.2%至15,671；销售额达$266,407。经营成本$212,923，M01为$210,556；经营/净利$53,484，M01为$50,105/$25,105。口碑保持1.0；全部需求均得到满足，负载68.8%。雾谷销售额在没有新广告的情况下由$114,322升至$118,456，但广告回本仍未得到证实。进一步招聘为时过早；10-11时段$5,445的贡献仍无法单独区分新增小时的回报。
  改写栏目 goals_and_constraints：基于M02账簿的M03方针：以可持续的净利为目标，保住现金，在产能闲置时避免增加固定成本。M03简报：营业中；现金$478,588.97，品质1.1043，口碑1.0；当前设置为$17、21名员工、10-23。M02账簿：全部需求均得到满足，负载68.8%，因此产能不构成增加招聘的理由。在增加人工、设备或经常性广告之前，须有增量利润的证据。M03简报未提供具体的现金底线数值或额外的区域经营规则。以上为工作方针，而非已执行的行动。
  改写栏目 market_and_rivals：M02公开报告/M03简报：麦当劳$11.50，06-00，18名员工，品质1.03；简报称无新广告。Shake Shack $19，10-00，23名员工（减2），品质1.28；CAVA $15.50，10-23，18名员工（减1），品质1.21。达美乐将$27降至$25.50、10-00缩短为10-22，保留10名员工；品质0.96。五家店全部营业；口碑均为1.0。我们的$17高于CAVA，而品质却更低，因此提价空间未经证实。M02报告：人口和顾客当量持平；经济指数由0.95降至0.9405；食材/包装和工资成本维持在初始水平的100%。其他对手当前的广告支出未见报告。
  改写栏目 tested_facts：M02账簿/教训：维持$17、21名员工、10-23；无广告或投入。餐数15,671（较M01的15,333增长2.2%）；销售额$266,407，M01为$260,662。经营成本$212,923，M01为$210,556；经营/净利$53,484/$53,484，M01为$50,105/$25,105。全部需求均得到满足，负载68.8%，M01为67.3%；口碑保持1.0。雾谷销售额$118,456，M01为$114,322，期间无新广告：这不能证明广告回本。10-11时段贡献$5,445，M01为$5,053，仍无法单独区分新增小时的回报。M01账簿：$20k冷藏设备和$5k雾谷广告；品质达到1.1043。两者的因果回报仍未得到证实。
  改写栏目 standing_decisions_and_open_questions：基于M02账簿和M03简报的M03意向：暂定维持$17、21名员工和10-23；若无合理的测试方案，不新增广告或设备支出。进一步招聘为时过早。下一步设计一项与可比的12小时排班对照的营业时段比较，衡量增量销售额和可避免成本，而非整个10-11时段的贡献。一次只改变一个杠杆。之后任何雾谷广告测试都需要有效的对照，并跟踪本地销售额和净利；M02在无广告情况下的增长并不能证明M01的广告已回本。待解决：最佳营业时段、冷藏设备/广告的回报，以及在M02报告0.9405的经济指数下调价是否能改善利润。只有月度计划才能执行变动。
- **Shake Shack 杜邦环岛店** 教训：维持$19和10:00–24:00；员工25→23。餐数增长1.4%至16,572；销售额达$314,869。工资减少$8,038至$92,445；食材/其他成本$127,522，水电$8,232，租金$25,359。经营利润由$50,645升至$61,311；无新的一次性投入，净利由$10,645上升。口碑保持1.0；负载81.27%，无拒客。晚间后段租金前贡献$3,105。暂定保留23名员工和当前营业时段；需求和对手的变化使销售增长无法归因于裁员。
  改写栏目 market_and_rivals：M2公开报告/当前简报：五家店全部营业。麦当劳：$11.50，06:00–24:00，18名员工，无新广告。Chipotle：$17，10:00–23:00，21名员工，无新支出。CAVA：$15.50，10:00–23:00，员工19→18。达美乐：$27→$25.50，闭店时间午夜→22:00，10:00开门，10名员工。我们的$19高于Chipotle/CAVA；我们比它们晚一小时闭店，比达美乐晚两小时。麦当劳保留其早餐营业窗口。M2公开报告：经济指数.95→.9405；人口/顾客当量不变；食材/包装和工资投入成本维持在初始水平。对手销售额未披露；人员、价格和营业时段的变动不能证明其市场份额有所增加。
  改写栏目 tested_facts：M2账簿（与M1比较）：维持$19和10:00–24:00；员工25→23。餐数16,340→16,572（+1.4%）；销售额$310,452→$314,869。工资$100,483→$92,445（-$8,038）；M2食材/其他$127,522，水电$8,232，租金$25,359。经营利润$50,645→$61,311；净利$10,645→$61,311，无新的一次性投入（M1设备/广告花费$40k）。口碑保持1.0；负载73.72%→81.27%，两个月均无拒客。晚间后段租金前贡献$2,147→$3,105。人工下降改善了利润；需求和对手的变化使销售增长无法归因于裁员。M1设备/广告的增量销售和回本仍未得到证实。
  改写栏目 standing_decisions_and_open_questions：M3仅为意向；执行需通过月度计划。暂定保留$19、23名员工和10:00–24:00：M2账簿显示经营/净利$61,311、负载81.27%下零拒客、晚间后段租金前贡献$3,105，但这并非完全分摊成本后的盈利能力。M3官方状态简报：营业中，23名员工，品质1.2816，口碑1.0，现金$566,956.04。在进一步调整人员前监测各班次负载和服务；一个月不足以证明产能可持续。单独的价格测试仍待进行。不自动重复设备/广告投入：M1账簿显示品质/知名度有提升，而非销售回本。跟踪餐数、贡献和服务，同时考虑M2公开报告中走弱的经济和当前简报中对手的变动。
- **CAVA 康涅狄格大道店** 教训：维持$15.50和10–23；员工19→18，无一次性投入。餐数增长1.2%至16,046；销售额增加约$2,891至$248,713。工资减少约$3,929至$70,733；经营利润增加约$5,685至$55,748，亦即净利，而M1扣除$38k投入后为$12,063。口碑保持1.0；负载76.5%，无拒客。晚间后段租金前贡献$1,313。暂定保留18人；公开报告的需求/对手变化干扰归因，且月度闲置产能并不证明午餐时段有余量。
  改写栏目 market_and_rivals：M2公开报告/简报：五家店全部营业。麦当劳：$11.50，06–00，18名员工；Chipotle：$17，10–23，21人；Shake Shack：$19，10–00，23人（−2）；达美乐：$25.50（原$27），10–22（−2h），10人。未报告对手有新促销（M2简报）。对手品质分别为1.03/1.10/1.28/0.96；口碑均为1.0（M2公开报告）。我们的$15.50高于麦当劳、低于其他几家，但各家客单价并非匹配的餐篮（M2账簿/报告）。人口/顾客当量不变；经济指数0.95→0.9405；食材/包装和工资投入价格为初始水平的100%（M2公开报告）。对手的调整和需求走弱干扰了我们的人员配置比较；他们的削减并不能证明有可盈利的回报。
  改写栏目 tested_facts：M2账簿/教训：维持$15.50和10–23；员工19→18；无一次性投入。餐数15,859→16,046（+1.2%）；销售额$245,822→$248,713；工资$74,662→$70,733；经营利润$50,063→$55,748。M2净利$55,748，M1扣除$30k品质/$8k广告投入后为$12,063（M1–2账簿）。负载71.6%→76.5%；无拒客；口碑保持1.0。晚间后段租金前贡献$969→$1,313（M1–2账簿/教训）。成本节省与减员同时出现，但M2的需求/对手变化使其无法干净归因（M2公开报告）。M3官方状态（简报）：营业中，18名员工，$15.50，10–23，品质1.2116；现金$427,811.38。
  改写栏目 standing_decisions_and_open_questions：基于M2账簿/教训的M3意向：暂定保留18名员工、$15.50、10–23和已安装的品质；不自动重复M1的$30k升级/$8k广告。在自身其他杠杆保持稳定的情况下验证人员配置；跟踪餐数、工资、利润、口碑以及高峰排队/拒客。M2的76.5%月度负载和无拒客并不能证明午餐时段有余量；再次减员前应先获取高峰时段的证据。随后评估晚间后段：M2租金前贡献$1,313支持对关闭该时段持谨慎态度，但不代表这就是最优营业时段（M2账簿）。待解决：人员配置的因果关系、广告利润与知名度的关系、品质投资回报，以及经济走弱/对手的影响（M2公开报告）。以上仅为意向；变动需通过月度计划执行。
- **达美乐 K 街店** 教训：客单价$27→$25.50，营业时段缩短至10:00–22:00；保留10名员工和保温柜，无新支出。餐数增长9.8%至4,324.43；收入增长3.7%至$110,273.07。变动成本增加$1,858.60至$51,828.34；工资减少$2,546.20至$37,950；租金维持$6,881。经营/净利$11,648.13，上月经营利润为$6,678.45、净利为-$2,321.55。口碑保持1.0，品质0.9577；负载83.38%，无拒客。暂定保留：结果有所改善，但价格、营业时段和市场的影响无法分开；关闭的时段并不证明需求不存在。
  改写栏目 market_and_rivals：M2公开报告/当前简报：五家店均继续营业。麦当劳/金三角：$11.50，06:00–00:00，18名员工，无新广告。Chipotle/雾谷：$17，10:00–23:00，21名员工，无新支出。Shake Shack/杜邦环岛：$19，10:00–00:00，员工25→23。CAVA/杜邦环岛：$15.50，10:00–23:00，员工19→18。M2报告：对手品质1.03/1.10/1.28/1.21，而我们四舍五入后为0.96。在$25.50的价位上，我们仍是价格最高、品质最低的一家；溢价优势未经证实。人口和顾客当量持平；经济指数下滑0.95→0.9405。不要假定市场会增长，也不要在没有证据表明奏效的情况下照搬对手的减员。
  改写栏目 tested_facts：M2账簿对比M1：客单价$27→$25.50；营业时段10:00–00:00→10:00–22:00；保留10名员工和保温柜，无新支出。餐数3,937.73→4,324.43（+9.8%）；收入$106,318.59→$110,273.07（+3.7%）。变动成本$49,969.74→$51,828.34；工资$40,496.20→$37,950；租金$6,881。经营利润$6,678.45→$11,648.13；净利-$2,321.55→$11,648.13；期末现金$181,326.58。品质0.9577和口碑1.0保持不变；负载71.15%→83.38%，两个月均无拒客。M1账簿：$5k保温柜+$4k广告；知名度0.92→0.9387，广告回本未经证实；深夜贡献-$143.17。M2作为一个整体有所改善：价格、营业时段和市场的影响无法分开；关闭的时段并不证明需求不存在。
  改写栏目 standing_decisions_and_open_questions：M3基线（官方状态/简报）：$25.50，10:00–22:00，10名员工。暂定保留这一组合和保温柜；执行需通过月度计划。M2账簿显示利润改善、品质稳定，但并非最优解。下一步在可行时单独进行价格/价值或人员/班次测试；83.38%的负载和无拒客并不证明9名员工足够。跟踪餐数、贡献、品质和流失客源。22:00闭店保持暂定状态：M1账簿中-$143.17的深夜贡献支持谨慎，但M2无法揭示被挤出的深夜需求。不自动进行资本支出或续投广告：M1账簿显示有支出和知名度提升，但没有增量销售或回本。M2公开报告中走弱的经济和对手的人员变动使归因更复杂。

### 第 3 月

**环境调控**（裁判依据当月简报设定）

- 简报：March 2025（2025-03）
- 全区景气乘数 1.03（景气指数 0.9405 → 0.9687）：相对二月，温暖的天气、从降雪扰动中恢复以及月末的樱花旅游支撑需求；消费信心疲软限制了反弹。年度对比不是月度增长。
- 金三角：需求乘数 1.03，人口变化 +0：更完整的一个月办公返岗使工作日生意较二月的部分落实进一步加强。出勤增加不是人口迁移。
- 雾谷（GWU）：需求乘数 0.98，人口变化 +0：春假和客流被新开的Panda Express分走的影响，略微超过国务院员工返岗和二月临时铁路施工结束的利好。
- 法拉格特广场：需求乘数 1.04，人口变化 +0：三月包括财政部在内的各机构返岗，使工作日办公需求较二月的部分返岗进一步增加。不推断人口流动。
- 成本指数：食材包装 1.01，工资 1.0（environment_model）：因新的、部分生效的关税压力，食品和包装成本设定为略高于一月；豁免限制了受影响的范围。年度大宗商品对比不构成基准上涨。工资率保持不变。
- 裁判公告：三月的全区域需求设定为比二月高3%：异常温暖的天气和月末的樱花游客抵消了消费信心的部分疲软。年度销售额和地铁客流的对比不视为月度增长率。更多办公人群返岗使金三角需求上升3%、法拉格特广场上升4%。雾谷需求总体下降2%，因为春假和新增竞争的影响超过了国务院员工返岗和二月铁路施工结束的利好。杜邦环岛和西端不作额外的本地调整。出勤变化不是人口迁移，因此人口流动保持为零。食品和包装成本设定为相对一月的1.01，计入新生效关税及其有限覆盖范围带来的轻微压力。工资维持1.00，因为未确认新的工资率上调。全部五项计划均可受理。Shake Shack的深夜营业窗口延至次日02:00结束；CAVA在午夜前增加一小时。人员、工资和水电按分时规则计算。保留现有设备不获得新的投入计入。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 测试将客单价从$11.50上调至$12.00。保留全部18名员工，招聘0人，不裁员。继续每日06:00至24:00营业，保留早餐至晚间后段的服务。本月不进行一次性投入。 | 价格 12，招人 0，开门 06:00，关门 24:00 | - | 通过 | 审核：$12的客单价在$5–$60之间。保留18名员工可受理。不变的06:00–24:00营业窗口共18小时，在24小时业态之内，服务受支持的时段。未申请支出或其他变动。 理由：仅调价格的测试以及不变的人手和营业窗口满足所有限额。 | 执行：价格 12 |
| Chipotle 2000 Penn 店 | 按兵不动（hold） | 无 | - | 通过 | 审核：维持当前设置可受理：$17客单价、21名员工和10:00–23:00营业，共13小时，在18小时业态之内。未申请新的支出；继续使用冷藏设备不是新的品质投入。 理由：维持当前经营不引入任何不可受理的措施或新支出。 | 执行：无效果（持有） |
| Shake Shack 杜邦环岛店 | 客单价维持在$19，保留全部23名全职当量员工。将每日营业时间从10:00–午夜延长至10:00–次日02:00，营业窗口为16小时。在新增时段通过现有的堂食、自取和外送渠道供应现有菜单，由现有员工按需求安排人力。 | 价格 19，开门 10:00，关门 02:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：不变的$19客单价和23名员工可受理。10:00–次日02:00营业为16小时的营业窗口，在20小时业态之内；其现有菜单可供应新增的夜间时段。现有服务渠道保持不变。分时人员和运营成本自动适用。 理由：延长至深夜的安排符合餐厅的业态和受支持的夜间服务，不改变其菜单或外送能力。 | 执行：价格 19，时间 +2 小时，营业窗口 10:00-02:00 |
| CAVA 康涅狄格大道店 | 客单价维持在$15.50。招聘0名全职当量员工，保留现有18名员工。将每日营业时间从10:00–23:00延长至10:00–24:00，以现有菜单测试增加一个晚间后段营业小时。 | 价格 15.5，招人 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），改了参数后送审 | 通过 | 审核：不变的$15.50客单价和保留18名员工可受理。申请的10:00–24:00营业窗口共14小时，在16小时业态之内，新增的一小时属于受支持的晚间后段时段。未申请可自主支配支出；分时运营成本适用。 理由：新增的晚间后段营业小时在业态允许的窗口之内，使用现有菜单。 | 执行：价格 15.5，时间 +1 小时，营业窗口 10:00-00:00 |
| 达美乐 K 街店 | 维持$25.50的客单价和每日10:00–22:00的外送和外带时间。保留全部10名员工，继续使用已安装的加热出餐保温柜。 | 价格 25.5，开门 10:00，关门 22:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：不变的$25.50客单价、10名员工和10:00–22:00营业窗口可受理。每日12小时在18小时业态之内，外送和外带已经存在。继续使用保温柜不申请新的投入或品质提升。 理由：所有申请的设置均在能力目录限额之内；使用现有设备不产生新的投入效应。 | 执行：价格 25.5 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 23,605 | 283,263 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 124,370 | 0 | 0 | +24,400 | 539,908 | 12 | 18 | 18 | 1.03 | 1.000 | 金三角 0.98→0.97 |
| Chipotle 2000 Penn 店 | 16,263 | 276,477 | 82,522 | 13,388 | 7,254 | 10:00-23:00 | 206.3 | 114,732 | 0 | 0 | +58,581 | 537,170 | 17 | 21 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.98→0.97 |
| Shake Shack 杜邦环岛店 | 17,888 | 339,876 | 95,193 | 25,359 | 9,408 | 10:00-02:00 | 237.9 | 138,608 | 0 | 0 | +71,308 | 638,264 | 19 | 23 | 16 | 1.28 | 1.000 | 杜邦环岛 0.97→0.96 |
| CAVA 康涅狄格大道店 | 17,170 | 266,139 | 72,348 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 105,373 | 0 | 0 | +63,388 | 491,199 | 15.5 | 18 | 14 | 1.21 | 1.000 | 金三角 0.93→0.92 |
| 达美乐 K 街店 | 4,507 | 114,940 | 37,950 | 6,881 | 1,966 | 10:00-22:00 | 94.9 | 54,390 | 0 | 0 | +13,754 | 195,080 | 25.5 | 10 | 12 | 0.96 | 1.000 | 西端 0.93→0.93 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 27，07时 69，08时 76，09时 42，10时 23，11时 46，12时 82，13时 66，14时 28，15时 20，16时 23，17时 41，18时 77，19时 71，20时 43，21时 26，22时 16，23时 12
- Chipotle 2000 Penn 店：10时 22，11时 44，12时 79，13时 64，14时 27，15时 20，16时 22，17时 39，18时 74，19时 69，20时 42，21时 25，22时 15
- Shake Shack 杜邦环岛店：00时 11，01时 7，10时 23，11时 46，12时 82，13时 67，14时 28，15时 21，16时 23，17时 41，18时 77，19时 72，20时 44，21时 26，22时 16，23时 12
- CAVA 康涅狄格大道店：10时 23，11时 46，12时 81，13时 66，14时 28，15时 20，16时 23，17时 41，18时 76，19时 71，20时 43，21时 25，22时 16，23时 12
- 达美乐 K 街店：10时 6，11时 13，12时 22，13时 18，14时 8，15时 6，16时 6，17时 11，18时 21，19时 20，20时 12，21时 7

全镇本月：五店客流合计 79,435 份，收入合计 1,280,696，净利合计 +231,430；居民预算 3,876,283，花在别处 2,595,587。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：测试$12对比$11.50；保留18名员工/06–24，无广告或投入。餐数下降5.0%至23,605；销售额$283,263（-0.9%），经营/净利$24,400（较M2减少$2,268）。食材/其他成本减少$216至$124,370；工资$94,019、租金$33,050、水电$7,425不变。现金达$539,908。口碑保持1.0；负载71.9%，无拒客。早餐租金前贡献$19,769：应予保留。$12未能改善利润；公开的需求、投入成本和对手变化使下滑无法仅归因于价格。
  台账 D01-1：need_more_data（在$11.50的价位上，M1售出24,411.72份餐，经营利润$23,840.61；M2售出24,847.57份，经营利润$26,667.58。$11的参考月为估算值，而非对照组，且M1同时还改变了营业时段、品质和广告。M3测试$12，售出23,605.26份餐，利润$24,399.82；这无法单独区分最初$11→$11.50提价的效果。）
  台账 D01-2：keep（保留06–24。估算的参考月通宵贡献为-$99.34，而非当前观察到的亏损。工资由参考值$101,231.16降至$94,018.79，水电由$9,900降至$7,425。M3保留的各时段租金前贡献均为正：早餐$19,768.99，晚间后段$725.68。负载71.9%，营业时间内无拒客；已关闭的夜间时段需求仍未被衡量。）
  台账 D01-3：need_more_data（M1的$30,000投入使品质从1.0升至1.0316，并在没有进一步投入的情况下持续至M3。口碑保持1.0。M1–M3经营利润分别为$23,840.61、$26,667.58和$24,399.82，但价格、营业时段、广告和市场同时变化，使增量销售和投入回本无法衡量。）
  台账 D01-4：drop（不将$5,000的广告投放保留为常规做法。M1知名度上升0.9700→0.9785，但增量利润未得到证实。在无广告的情况下，M2售出24,847.57份餐，净利$26,667.58；M3净利$24,399.82，知名度回落至0.9741。这些结果支持继续不做这项支出，但不等于断言广告没有效果；M3还改变了价格。）
  改写栏目 market_and_rivals：M3公开报告/M4简报：五家店全部营业。Chipotle维持10–23/$17/21名员工。Shake Shack维持$19/23名员工，延长营业时段10–24→10–02。CAVA维持$15.50/18名员工，延长营业时段10–23→10–24。达美乐维持10–22/$25.50/10名员工。未报告对手有新促销；此前的广告投放未确认仍在持续。我们仍是最便宜的一家，也是唯一在10点前开门的店；对手延长营业时段加剧了深夜服务的竞争，但并不证明其盈利。M3公开报告：经济指数0.9405→0.9687；各片区人口/顾客当量不变；食材/包装投入为起始水平的101%，工资为100%。对手的销售额/利润仍不可得。
  改写栏目 tested_facts：M2→M3账簿：$11.50→$12；06–24/18名员工不变；无广告或投入。餐数24,848→23,605（-5.0%）；销售额$285,747→$283,263；经营/净利$26,668→$24,400。食材/其他$124,586→$124,370；工资$94,019、租金$33,050、水电$7,425不变。负载75.69%→71.9%，无拒客；M3期末现金$539,908。M3账簿/台账：早餐租金前贡献$19,769，晚间后段$726；知名度0.9741。M4简报：品质1.0316，口碑1.0，$12/18名员工/06–24。M3账簿/公开报告：$12未能改善利润；需求、投入成本和对手的变化使其效果无法单独分离。
  改写栏目 standing_decisions_and_open_questions：M4意向，而非行动：保留06–24/18名员工；保留早餐（M3账簿：租金前贡献$19,769）。在营业时段/员工/支出固定的情况下重新测试$11.50：M2–M3账簿显示$12未能改善利润，但这不是干净的弹性估计。继续停投广告并推迟投入（M3台账）；71.9%负载/无拒客不构成扩张理由（M3账簿）。跟踪餐数、各时段贡献、知名度、利润和现金。M3台账的M1–M3证据仍未解决最初$11→$11.50的效果、翻新回本和广告增量；00–06时段需求未被衡量，并非已证实的亏损。M3公开的需求/投入变化和对手延长营业时段干扰比较。只有月度计划才能执行变动；M4简报仍为$12。
- **Chipotle 2000 Penn 店** 教训：维持$17、21名员工和10-23；无广告或投入。餐数增长3.8%至16,263；销售额增加$10,070至$276,477。经营成本增加$4,973至$217,896，工资维持$82,522不变。经营/净利增加$5,097至$58,581；现金达$537,170。口碑保持1.0；全部需求均得到满足，负载71.37%。雾谷销售额在无新广告的情况下达$119,827。持续的产能闲置值得测试减少员工；新增小时和广告仍缺乏已证实的增量回报。
  台账 D01-1：drop（在21名员工、每日营业13小时的情况下，M01-M03负载分别为67.28%、68.77%和71.37%，每月均零拒客。月工资维持$82,521.62。持续的产能闲置不足以支持将多出的三名员工作为常设政策。这并不证明减员在高峰时段无害；减员需要单独的计划和监测。）
  台账 D01-2：need_more_data（M03两小时的10-11时段售出1,993.6份餐，贡献$6,069.56，M02为$5,444.74。M00估算中一小时的时段贡献$5,640.29，但人员配置和市场条件也有所不同。两项比较均无法单独区分新增的10:00小时的增量利润；应与可比的11-23排班进行对照测试。）
  台账 D01-3：keep（M01的$20,000投入使品质从1.08升至1.1043；在没有进一步投入的情况下，品质至M03仍保持1.1043。M03口碑保持1.0，净利$58,580.76。保留已安装的设备，不再新增支出；这些数字证明了品质提升的持续性，而非购置成本已收回。）
  台账 D01-4：drop（M01的$5,000广告使本地知名度从0.9700升至0.9785；到M03回落至0.9741。雾谷销售额由M01的$114,321.74升至M02的$118,455.75和M03的$119,826.93，M02-M03期间无新广告。足以覆盖广告成本的增量利润仍未得到证实；在没有对照测试的情况下，不将付费广告保留为常规做法。）
  改写栏目 goals_and_constraints：基于M03账簿/教训的M04方针：以可持续的净利为目标，保住现金，在产能闲置时避免新增固定成本。M04简报：营业中；现金$537,169.73，品质1.1043，口碑1.0；当前设置为$17、21名员工、10-23。M03账簿：全部需求均得到满足，负载71.37%。M03台账：M01-M03在67.28-71.37%负载下无拒客；多出的人员不再是常设承诺，但减员需要监测高峰服务。新增人工、设备或经常性广告须有增量利润的证据。M04简报未提供具体的现金底线数值或额外的区域规则。没有月度计划，这些方针不会执行任何事项。
  改写栏目 market_and_rivals：M03公开报告/M04简报：五家店全部营业，口碑均为1.0。麦当劳将$11.50上调至$12；06-00，18名员工，品质1.03。Shake Shack：$19，23名员工，品质1.28；营业时段由10-00延长至10-02。CAVA：$15.50，18名员工，品质1.21；营业时段由10-23延长至10-00。达美乐不变：$25.50，10-22，10名员工，品质0.96。对手广告支出未见报告。我们的$17高于CAVA，而品质却更低（M04简报/M03报告）；提价空间仍未经证实。M03报告：人口/顾客当量持平；经济指数由0.9405回升至0.9687；食材/包装成本为初始水平的101%，工资为100%。对手更长的营业窗口并不能证明这些时段对我们有利可图。
  改写栏目 tested_facts：M03账簿/教训：维持$17、21名员工、10-23；无广告/投入。餐数16,263，M02为15,671（+3.8%）；销售额$276,477，M02为$266,407；经营成本$217,896，M02为$212,923；经营/净利$58,581，M02为$53,484。工资维持$82,522；负载由68.77%升至71.37%，无拒客。M03台账：10-11（两小时）贡献$6,069.56，M02为$5,444.74，并非单独分离的新增小时利润。雾谷销售额M01/M02/M03：$114,322/$118,456/$119,827；M02-M03无新广告，因此M01的$5k广告回本未经证实。M03台账：M01的$20k设备使品质从1.08升至1.1043，至M03保持不变；持续性不等于成本已收回。
  改写栏目 standing_decisions_and_open_questions：基于M03账簿/教训和台账的M04意向：暂定保留$17和10-23；先通过单独的月度计划测试少于21名员工，监测高峰服务、拒客、负载、品质和净利。不将新增的三名员工保留为常设政策。保留已安装的冷藏设备；不新增设备或常规付费广告。一次只改变一个杠杆。随后在可比条件下比较10-23与11-23，衡量增量销售额和可避免成本。未来任何雾谷广告测试都需要有效的对照，且增量利润须覆盖成本。待解决：安全的人员底线、新增小时的回报、设备/广告回本，以及M03报告经济回升后的可盈利定价。只有月度计划才能执行变动。
- **Shake Shack 杜邦环岛店** 教训：维持$19/23名员工；营业时段延长至10:00–02:00。餐数增长7.9%至17,888；销售额$339,876（+$25,007）。工资$95,193（+$2,748），变动成本$138,608（+$11,086），水电$9,408（+$1,176）；租金$25,359。经营/净利$71,308（+$9,997）；现金$638,264。口碑保持1.0；负载85.19%，零拒客。午夜–02:00售出542份餐，租金前贡献$2,169。暂定保留深夜时段和23名员工；公开报告中更强的需求和对手的变动使全部增长无法归因于更长的营业时段。
  台账 D01-1：drop（观察到的需求不足以支持多出的两名员工。M1的25名员工在73.72%负载下花费$100,483.37。M2回到23人后，工资降至$92,444.70，零拒客。M3的23名员工在更长的营业时段内售出17,888.23份餐，负载85.19%，零拒客，口碑保持1.0不变。这一回调已在M2执行。）
  台账 D01-2：need_more_data（$30,000的设备投入使M1品质从1.25升至1.2816；在没有额外投入的情况下，品质至M3仍保持1.2816。这证明了品质提升是持久的，但不等于财务上已回本。M1扣除$40,000设备/广告合计支出后净利$10,644.72；M3净利$71,308.19无法单独区分设备的增量贡献。推迟对回报的裁定；不要据此推断值得再次购置。）
  台账 D01-3：drop（不将$10,000的杜邦环岛广告活动作为常规做法。M1广告使知名度从0.9500升至0.9743，但在没有重复投入的情况下，M2回落至0.9670，M3回落至0.9619。M3杜邦环岛收入为$55,201.74，这并非可归因于广告活动的利润。知名度收益有记录在案，但足以覆盖$10,000的增量贡献没有；重复投放能否盈利仍无依据。）
  改写栏目 market_and_rivals：M3公开报告/M4简报：五家店全部营业。麦当劳$11.50→$12，18名员工，06:00–24:00；Chipotle $17，21名员工，10:00–23:00，无新支出；CAVA $15.50，18名员工，10:00开门，闭店时间23:00→24:00；达美乐不变，$25.50，10名员工，10:00–22:00。我们的$19高于Chipotle/CAVA；我们02:00闭店，比麦当劳/CAVA晚2h，比Chipotle晚3h，比达美乐晚4h。麦当劳保留其早餐营业窗口。M3公开报告：经济指数.9405→.9687；人口/顾客当量不变；食材/包装成本为初始水平的101%，工资为100%。更强的需求和对手的变动干扰了我们增长的归因；对手的销售额/份额未披露。
  改写栏目 tested_facts：M3账簿对比M2：维持$19/23名员工；营业时段10:00–24:00→10:00–02:00。餐数16,572→17,888（+7.9%）；销售额$314,869→$339,876。工资$92,445→$95,193；变动成本$127,522→$138,608；水电$8,232→$9,408；租金$25,359。经营/净利$61,311→$71,308（+$9,997）；现金$638,264。负载81.27%→85.19%，零拒客；口碑保持1.0。M3午夜–02:00售出542份餐，租金前贡献$2,169，并非完全分摊成本后的利润。M2账簿：员工25→23节省工资$8,038且无拒客；M3支持保留23人。M3公开报告中更强的经济和对手的变动使全部增长无法归因于更长的营业时段。
  改写栏目 standing_decisions_and_open_questions：M4仅为意向；通过月度计划执行。暂定保留$19、23名员工和10:00–02:00，依据是M3账簿：净利$71,308、零拒客、午夜–02:00租金前贡献为正。M4官方状态简报：营业中，品质1.2816，口碑1.0，现金$638,264.23。监测各班次负载、服务和深夜时段贡献；可持续性仍未解决。单独的价格测试仍待进行。M3台账：放弃多配两名员工的想法。M1的$30k设备带来的品质提升持续至M3，但财务回本未经证实。不默认重复$10k广告活动：在没有重复投入的情况下，知名度下降.9743 M1→.9670 M2→.9619 M3；足以覆盖成本的增量利润未经证实。不自动进行设备/广告支出。
- **CAVA 康涅狄格大道店** 教训：维持$15.50和18名员工；闭店时间由23:00延至午夜，无一次性投入。餐数增长7.0%至17,170；销售额增加$17,426至$266,139。变动成本增加$7,628，工资增加$1,615，水电增加$543；经营/净利增加$7,640至$63,388。口碑保持1.0；负载80%，无拒客。晚间后段租金前贡献上升$1,313→$2,612，但这两小时的合计无法单独区分延至午夜新增的那一小时。18名员工仍然可行；保留此前的营业时段，午夜延时继续观察。公开的需求/对手变化干扰归因。
  台账 D01-1：drop（19名员工不足以作为常规做法。在10–23营业时段不变的情况下，M2减至18人的同时，工资下降$74,662→$70,733，餐数上升15,859→16,046，经营利润上升$50,063→$55,748。M3的18名员工在更长的营业时段内售出17,170份餐，零拒客，口碑1.0。这支持保留18人，但不支持再次减员，也不能说明高峰时段有余量。）
  台账 D01-2：keep（保留最初延长至10–23的安排。上午后段租金前贡献M1为$5,789、M2为$6,586、M3为$7,386；晚间后段贡献分别为$969、$1,313和$2,612。M1–M2的晚间后段仅涵盖22–23，直接支持这一小时。合并的10–11时段无法单独区分10点开门的效果，M3合并的22–23时段也无法对单独的午夜延时做出定论。）
  台账 D01-3：need_more_data（$30,000的升级使品质提升1.18→1.2116，并在没有进一步投入的情况下持续至M3；口碑保持1.0。M1–M3经营利润为$50,063/$55,748/$63,388，而估算参考值为$60,447。人员、营业时段、广告和市场同时变化，使升级的增量利润或回本无法识别。保留已安装的设备，但暂不认可其回报。）
  台账 D01-4：drop（在未衡量增量利润的情况下，不将$8,000的广告活动保留为常规做法。金三角知名度在M1上升.9000→.9413，随后在没有重复投入的情况下回落至.9289和.9202。片区收入却上升$67,305→$68,013→$73,595。知名度提升已得到证实，但这些账簿无法识别出足以覆盖$8,000的贡献；这也不能证明广告没有收益。）
  改写栏目 market_and_rivals：M3公开报告/简报：五家店全部营业。麦当劳$12（原$11.50），06–00，18名员工；Chipotle $17，10–23，21人；Shake Shack $19，10–02（原00闭店），23人；达美乐$25.50，10–22，10人。未报告对手有新促销（M3简报）。品质分别为1.03/1.10/1.28/0.96；口碑均为1.0（M3报告）。我们的$15.50高于麦当劳/低于其他几家，但各家客单价并非匹配的餐篮（M3账簿/报告）。人口/顾客当量不变；经济指数0.9405→0.9687；食材/包装为初始水平的101%，工资为100%（M3报告）。需求回升、麦当劳提价和Shake Shack延后闭店干扰了我们的营业时段测试；对手的动作并不证明有回报。
  改写栏目 tested_facts：M2账簿：$15.50、10–23，员工19→18；餐数15,859→16,046，工资$74,662→$70,733，经营利润$50,063→$55,748；无拒客。M3账簿/教训：维持$15.50/18名员工；闭店时间23→00，无一次性投入。餐数17,170（+7.0%）；销售额$266,139（+$17,426）；变动成本+$7,628，工资+$1,615，水电+$543；经营/净利$63,388（+$7,640）。负载76.5%→80%，无拒客，口碑1.0。M1→M2→M3晚间后段租金前贡献$969→$1,313→$2,612（账簿）；M3涵盖两小时，因此无法单独区分23–00。18名员工仍然可行，但不能证明高峰时段有余量；需求/对手变化干扰因果判断（M3报告/教训）。
  改写栏目 standing_decisions_and_open_questions：M4意向（M3账簿/教训）：保留$15.50、18名员工和已安装的品质；保留10–23，23–00暂定保留并继续观察。M4官方状态：营业中，10–00，品质1.2116，现金$491,199.17（简报）。在再次减员或调整营业时段之前，先获取每小时销售额、增量人工/水电和高峰排队数据。M1–2账簿支持22–23；M3两小时的晚间合计无法单独区分23–00，合并的上午时段也无法单独区分10点开门的效果（M3台账）。不设常规$8k广告，也不自动重复$30k升级：M1–3账簿/台账显示品质持续但回本未解决，知名度回落且未识别出广告利润——但这不等于证明没有收益。仅为意向；实施需通过月度计划。
- **达美乐 K 街店** 教训：维持$25.50、10:00–22:00、10名员工和保温柜；无新支出。餐数增长4.2%至4,507.46；销售额增加$4,667.10至$114,940.17。变动成本增加$2,561.35至$54,389.69；工资维持$37,950，租金$6,881，水电$1,965.60。经营/净利增加$2,105.75至$13,753.88；现金达$195,080.46。口碑保持1.0，品质0.9577；负载达86.91%，无拒客。保留人员配置/保温柜，不自动投放广告。已公布的需求提振使销售增长无法归因于我们未变的经营设置。
  台账 D01-1：keep（在10名员工的情况下，M2→M3餐数增加4,324.43→4,507.46，负载83.38%→86.91%，无拒客。M3工资$37,950，利润$13,753.88，品质0.9577，口碑1.0。保留当前的服务余量；这些结果既不能证明九名员工足够，也无法单独区分该次招聘的回报。）
  台账 D01-2：keep（$5,000的保温柜投入伴随M1品质上升0.95→0.9577。品质至M3保持0.9577，口碑1.0，无进一步投入。保留已安装的保温柜；M3利润$13,753.88支持继续经营，但不能证明保温柜带来的增量销售或回本。）
  台账 D01-3：drop（M1的$4,000广告活动伴随西端知名度上升0.92→0.9387，但未识别出增量销售。M3广告支出为$0；西端知名度回落0.9331→0.9292，而总销售额增加$4,667.10，西端收入为$38,705.19。在没有可衡量回本的情况下，我不再支持将这项广告活动作为常规采购；但这些数字并不证明它无效。）
  改写栏目 market_and_rivals：M3公开报告/简报：五家店全部营业。麦当劳/金三角提价$11.50→$12；06:00–00:00，18名员工。Chipotle/雾谷维持$17、10:00–23:00、21名员工，无新支出。Shake Shack/杜邦环岛维持$19/23名员工，延长至10:00–02:00；CAVA/杜邦环岛维持$15.50/18名员工，延长至10:00–00:00。M3报告：对手品质1.03/1.10/1.28/1.21，而我们四舍五入后为0.96；我们仍是价格最高、品质最低的一家，溢价未经证实。人口/顾客当量持平；经济指数上升0.9405→0.9687。食材/包装成本为初始水平的101%，工资为100%。M3简报中的需求提振干扰销售归因；对手更长的营业时段并不证明扩张划算。
  改写栏目 tested_facts：M3账簿对比M2：维持$25.50、10:00–22:00、10名员工和保温柜；无新支出。餐数4,324.43→4,507.46（+4.2%）；销售额$110,273.07→$114,940.17（+$4,667.10）。变动成本$51,828.34→$54,389.69；工资$37,950、租金$6,881和水电$1,965.60不变。经营/净利$11,648.13→$13,753.88（+$2,105.75）；现金$181,326.58→$195,080.46。品质0.9577/口碑1.0保持不变；负载83.38%→86.91%，无拒客。M3账簿：广告$0，西端知名度0.9331→0.9292，收入$38,705.19；总销售额上升并不证明广告无效。M3简报公布了需求提振：增长不能归因于我们未变的经营设置。
  改写栏目 standing_decisions_and_open_questions：M4官方状态基线：$25.50，10:00–22:00，10名员工。保留人员配置/余量和保温柜；执行需通过月度计划。M3账簿：86.91%负载/无拒客不能证明九名员工足够。M1账簿：$5,000保温柜伴随品质0.95→0.9577；M3账簿中稳定的品质不能证明已回本。不自动投放广告/资本支出：M1账簿的$4,000广告活动与知名度0.92→0.9387同时出现，增量销售未经证实。下一步单独进行价格/价值或班次测试；跟踪餐数、贡献、品质和流失客源。22:00闭店保持暂定状态：M1账簿中-$143.17的深夜贡献支持谨慎，但不代表需求不存在。关注对手延长营业时段（M3简报）；简报公布的需求提振使归因更复杂。

### 第 4 月

**环境调控**（裁判依据当月简报设定）

- 简报：April 2025（2025-04）
- 全区景气乘数 0.99（景气指数 0.9687 → 0.959）：相对三月，消费信心和就业走弱的影响略微超过温暖干燥的天气和四月活动游客。不重复计入三月的樱花提振，也不将年度客流和交通对比视为月度变化。
- 雾谷（GWU）：需求乘数 1.02，人口变化 +0：三月春假扰动的结束恢复了校园客源，课程持续至4月28日。现有竞争持续；已宣布的预算削减不构成人口迁移。
- 成本指数：食材包装 1.02，工资 1.0（environment_model）：四月进口和铝关税增加成本，食品和包装成本从三月的1.01水平小幅上升，部分被鸡蛋价格回落抵消。工资维持一月水平；未确认新的工资率上调。
- 裁判公告：四月的全区域需求设定为比三月低1%：消费信心和就业走弱的影响略微超过温暖干燥的天气和市中心活动人潮。三月与樱花相关的提振不再重复计入。春假扰动结束，课程持续至4月28日，雾谷本地上升2%。其他片区设置保持不变；此前的办公返岗增益持续，但不再追加上调。强劲的地铁使用支持通达性，但其年度对比不是月度增长。因未确认人口迁移，人口流动保持为零。食品和包装成本上升至相对一月的1.02，反映四月进口和铝关税的轻微影响，部分被鸡蛋价格回落抵消。工资维持1.00，因为未确认新的工资率上调。全部五项计划均可受理。降价不获得单独的促销加成，保留现有设备不获得新的投入计入。人员、工资成本和服务产能继续按分时规则计算。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 将客单价从$12.00降回$11.50，重新测试我们此前的平价定价。保留全部18名员工，招聘0人，裁员0人。继续每日06:00至24:00营业。本月不做其他变动。 | 价格 11.5，招人 0，裁员 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），改了参数后送审 | 通过 | 审核：可受理：$11.50客单价在限额之内；保留18名员工被允许；06:00–24:00共18小时，在24小时业态之内。未申请其他措施。 理由：降价以及不变的人手和营业窗口满足所有限额。 | 执行：价格 11.5 |
| Chipotle 2000 Penn 店 | 减少1名全职当量员工，将人手从21人减至20人，作为一次谨慎的工资效率测试。客单价维持在$17，每日营业窗口维持10:00–23:00。 | 裁员 1，价格 17，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：减少一人后剩余20名员工，在两项人手限额之内；$17被允许；10:00–23:00共13小时，在18小时业态之内。 理由：减员可受理，但现有的午餐时段拥堵可能带来进一步的分时服务压力。 | 执行：价格 17，员工 -1 |
| Shake Shack 杜邦环岛店 | 将客单价从$19降至$18，进行平价促量测试，保留现有菜单。招聘2名全职当量员工，将人手从23人增至25人，以应对新增顾客并加强高峰时段的人力覆盖。每日营业时间维持10:00–次日02:00，营业窗口为16小时。 | 价格 18，招人 2，开门 10:00，关门 02:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：$18客单价；招聘两人后为25名员工，满足招聘现金要求；10:00–次日02:00共16小时，在20小时业态之内。保留现有菜单。 理由：更低的价格和招聘两人满足所有限额；不变的深夜营业窗口受餐厅业态支持。 | 执行：价格 18，员工 +2 |
| CAVA 康涅狄格大道店 | 四月将客单价从$15.50降至$15.00，作为吸引更多到店的平价定价测试。保留全部18名员工，招聘0人，每日营业时间维持10:00至24:00。 | 价格 15，招人 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：$15客单价在限额之内；保留18名员工被允许；10:00–24:00共14小时，在16小时业态之内。现有设备不获得新的投入计入。 理由：价格测试在人手和营业时间不变的情况下可受理；尽管总体有闲置产能，高峰时段产能仍是需要关注的问题。 | 执行：价格 15 |
| 达美乐 K 街店 | 通过对外送和外带的现有菜单组合重新定价，将客单价从$25.50降至$24.50。保留全部10名员工和每日10:00–22:00的营业时间。继续使用现有的加热出餐保温柜。 | 价格 24.5，开门 10:00，关门 22:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：将现有组合重新定价至$24.50客单价不改变菜单业态；保留10名员工；10:00–22:00在18小时上限之内。保留保温柜不是新的投入。 理由：对现有组合重新定价可受理；不变的人手、营业时间和设备不产生额外的投入或促销效应。 | 执行：价格 24.5 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 25,521 | 293,496 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 129,760 | 0 | 0 | +29,242 | 569,150 | 11.5 | 18 | 18 | 1.03 | 1.000 | 金三角 0.97→0.97 |
| Chipotle 2000 Penn 店 | 15,964 | 271,388 | 78,592 | 13,388 | 7,254 | 10:00-23:00 | 196.4 | 113,429 | 0 | 0 | +58,724 | 595,894 | 17 | 20 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 19,791 | 356,232 | 103,366 | 25,359 | 9,408 | 10:00-02:00 | 258.4 | 146,283 | 0 | 0 | +71,816 | 710,080 | 18 | 25 | 16 | 1.28 | 1.000 | 杜邦环岛 0.96→0.96 |
| CAVA 康涅狄格大道店 | 18,051 | 270,772 | 72,348 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 108,000 | 0 | 0 | +65,393 | 556,592 | 15 | 18 | 14 | 1.21 | 1.000 | 金三角 0.92→0.91 |
| 达美乐 K 街店 | 4,793（拒 39） | 117,431 | 37,950 | 6,881 | 1,966 | 10:00-22:00 | 94.9 | 55,944 | 0 | 0 | +14,690 | 209,770 | 24.5 | 10 | 12 | 0.96 | 1.000 | 西端 0.93→0.93 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 29，07时 75，08时 83，09时 46，10时 25，11时 49，12时 88，13时 71，14时 30，15时 22，16时 25，17时 44，18时 82，19时 77，20时 47，21时 27，22时 17，23时 13
- Chipotle 2000 Penn 店：10时 22，11时 43，12时 77，13时 63，14时 27，15时 19，16时 22，17时 39，18时 72，19时 68，20时 41，21时 24，22时 15
- Shake Shack 杜邦环岛店：00时 12，01时 8，10时 26，11时 51，12时 91，13时 74，14时 31，15时 23，16时 26，17时 46，18时 85，19时 80，20时 48，21时 28，22时 18，23时 13
- CAVA 康涅狄格大道店：10时 24，11时 48，12时 86，13时 70，14时 29，15时 21，16时 24，17时 43，18时 80，19时 75，20时 45，21时 27，22时 17，23时 12
- 达美乐 K 街店：10时 7，11时 14，12时 23(1)，13时 20，14时 8，15时 6，16时 7，17时 12，18时 23，19时 21，20时 13，21时 8

全镇本月：五店客流合计 84,120 份，收入合计 1,309,317，净利合计 +239,864；居民预算 3,855,036，花在别处 2,545,719。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：客单价$12→$11.50；保留18名员工/06–24，无广告或投入。餐数增长8.1%至25,521；销售额增加$10,232至$293,496。扣除食材/其他成本$129,760、工资$94,019、租金$33,050和水电$7,425后，利润$29,242（+$4,842）；现金$569,150。口碑保持1.0；负载77.74%，无拒客。早餐租金前贡献$21,483。$11.50看起来优于$12，但公开报告的需求/投入变化和对手降价干扰归因；最初的$11比较和翻新回本仍未解决。
  台账 D01-1：need_more_data（M4在$11.50的价位上售出25,521.35份餐，收入$293,495.53，利润$29,241.50；M3在$12时为23,605.26份餐、利润$24,399.82。这支持暂定保留$11.50而非$12，但不能证明最初$11→$11.50提价的收益。$11的参考值为估算值，且M1同时还改变了营业时段、品质和广告。）
  台账 D01-3：need_more_data（M1的$30,000投入使品质从1.0升至1.0316；M4品质在新投入为$0的情况下仍为1.0316，口碑保持1.0。M4利润随降价由M3的$24,399.82升至$29,241.50。观察到品质得以维持，但增量销售和翻新回本仍未衡量。）
  改写栏目 market_and_rivals：M4公开报告/M5简报：五家店全部营业。Chipotle $17/20名员工（原21），10–23；Shake Shack $18（原$19）/25名员工（原23），10–02；CAVA $15（原$15.50）/18名员工，10–24；达美乐$24.50（原$25.50）/10名员工，10–22，保留调度保温柜。未报告新促销。我们仍是最便宜的一家，也是唯一在10点前开门的店；对手降价加剧了价格竞争，但并不证明其盈利。M4公开报告：达美乐拒客约39份；对手的销售额/利润不可得。经济指数0.9687→0.959；人口/顾客当量不变；食材/包装成本为起始水平的102%，工资为100%。需求/投入变化和对手的变动干扰了我们的价格比较。
  改写栏目 tested_facts：M3→M4账簿：客单价$12→$11.50；06–24/18名员工不变，无广告/投入。餐数23,605→25,521（+8.1%）；销售额$283,263→$293,496；利润$24,400→$29,242（+$4,842）。食材/其他$124,370→$129,760；工资$94,019、租金$33,050、水电$7,425不变。负载71.9%→77.74%，无拒客；期末现金$539,908→$569,150。M4账簿：早餐租金前贡献$21,483。M5简报：$11.50/18名员工/06–24；品质1.0316，口碑1.0。M4台账：$11.50暂时表现优于$12，但因果关系未经证实；最初的$11比较和M1 $30,000翻新的回本仍未解决。
  改写栏目 standing_decisions_and_open_questions：M5仅为意向：在06–24/18名员工固定、停投广告且无新投入的情况下重复$11.50；在再次调价前先观察。M4账簿：早餐租金前贡献$21,483支持早间营业；77.74%负载/无拒客不构成扩张产能的理由。跟踪餐数、各时段贡献、成本、知名度、利润和现金。M4台账：$11.50优于$12的偏好是暂定的；最初的$11基线为估算值，且M1将营业时段、品质和广告捆绑变动，使最初的价格效果和翻新回本均未得到证实。M3台账：广告增量未解决；00–06时段需求未被衡量，并非已证实的亏损。M4公开报告：需求/投入变化和对手降价干扰归因。只有月度计划才能执行变动。
- **Chipotle 2000 Penn 店** 教训：员工由21减至20；维持$17和10-23。餐数下降1.8%至15,964；销售额减少约$5,089至$271,388。经营成本减少约$5,233至$212,663，其中工资减少约$3,930至$78,592。经营/净利增加约$143至$58,724。品质1.1043和口碑1.0保持不变；负载73.56%，无拒客。暂定保留20人并监测高峰；进一步减员仍未测试。公开报告的需求疲软和对手降价干扰销售归因。两小时的10-11时段贡献（$6,206.50）仍无法单独区分新增小时的回报。
  台账 D01-2：need_more_data（M04合并的两小时10-11时段售出1,956.8份餐，收入$33,265.43，贡献$6,206.50，M03贡献为$6,069.56。这些数字无法单独区分新增的10:00小时；员工也由21变为20。仍需进行可比的11-23试验来确定增量利润。）
  改写栏目 goals_and_constraints：M05简报：营业中；现金$595,894.19；$17，20名员工，10-23；品质1.1043，口碑1.0。目标：可持续的净利，保住现金，在产能闲置时避免新增固定成本。M04账簿/教训：员工21->20后全部需求均得到满足，负载73.56%；暂定保留20人并监测高峰服务；进一步减员未测试。M01-M03账簿/台账同样显示在67.28-71.37%负载下无拒客。新增人工、设备或经常性广告须有增量利润的证据。M05简报未提供具体的现金底线数值或额外的区域规则。没有月度计划，工作卡方针不会执行任何事项。
  改写栏目 market_and_rivals：M04公开报告/M05简报：五家店全部营业，口碑均为1.0。麦当劳降价$12->$11.50：06-00，18名员工，品质1.03。Shake Shack降价$19->$18，员工23->25：10-02，品质1.28。CAVA降价$15.50->$15：10-00，18名员工，品质1.21。达美乐降价$25.50->$24.50：10-22，10名员工，品质0.96；拒客约39份（M04报告）。对手广告支出未见报告。我们的$17高于品质更高的CAVA；提价空间仍未经证实。M04报告：人口/顾客当量持平；经济指数0.9687->0.959；食材/包装为初始水平的102%，工资为100%。对手更长的营业窗口并不能证明这些时段对我们有利可图。
  改写栏目 tested_facts：M04账簿/教训（对比M03）：维持$17/10-23，员工21->20。餐数16,263->15,964（-1.8%）；销售额$276,477->$271,388；成本$217,896->$212,663；工资$82,522->$78,592；经营/净利$58,581->$58,724。负载71.37%->73.56%，无拒客；品质1.1043/口碑1.0保持不变。M04报告中走弱的经济和对手降价干扰销售归因。M04台账：两小时10-11时段贡献$6,206.50，M03为$6,069.56；并非单独分离的新增小时利润。M01-M03账簿/台账：M01的$5k广告回本未经证实，M02-M03无新广告；M01的$20k设备使品质提升1.08->1.1043，但持续性不等于成本已收回。
  改写栏目 standing_decisions_and_open_questions：基于M04账簿/教训的M05意向：暂定保留$17、20名员工和10-23；监测高峰服务、拒客、负载、品质和净利。21->20的减员小幅改善了利润；进一步减员仍未测试。保留已安装的冷藏设备；不新增设备或常规付费广告。通过月度计划一次只改变一个杠杆。下一项营业时段测试：可比的11-23对比10-23，衡量增量销售额和可避免成本；M04台账中两小时的时段无法单独区分10:00。任何广告测试都需要有效的对照，且增量利润须覆盖支出（M01-M03台账）。待解决：人员底线、新增小时的回报、设备/广告回本，以及在M04报告经济走弱和对手降价背景下的可盈利定价。工作卡文本本身不执行任何事项。
- **Shake Shack 杜邦环岛店** 教训：降价$19→$18，员工23→25，保留10:00–02:00。餐数增长10.6%至19,791；销售额$356,232（+$16,356）。工资$103,366（+$8,173），变动成本$146,283（+$7,675）；水电$9,408和租金$25,359不变。净利$71,816（+$507）；现金$710,080。口碑保持1.0；负载86.8%，零拒客。午夜–02:00租金前贡献$2,340。销量增长，但利润几乎未增。价格/人员的同步变动以及公开报告的需求/对手变化使两者的效果均无法单独分离；设备回本仍未得到证实。
  台账 D01-2：need_more_data（M1的$30,000投入使品质从1.25升至1.2816；在没有进一步投入的情况下，品质至M4仍保持1.2816。这确认了持续性，而非财务上的回本。M4在价格和人员水平均已改变的情况下净利$71,815.63，无法单独区分设备的增量收益。）
  台账 D02-1：need_more_data（M2减至23名员工节省工资$8,038且无拒客；M3在85.19%负载下保留23人。M4同时恢复25名员工并将客单价降至$18：餐数达19,790.65，产能上升20,998.1→22,801.0，负载86.8%，拒客仍为零。工资增加约$8,173至$103,366.08，而净利仅增加$507.44至$71,815.63。同步变动无法确定在更低价位上23名员工是否仍然足够。）
  改写栏目 market_and_rivals：M4公开报告/M5简报：五家店全部营业。麦当劳$12→$11.50，18名员工，06:00–24:00；Chipotle $17，员工21→20，10:00–23:00；CAVA $15.50→$15，18名员工，10:00–24:00；达美乐$25.50→$24.50，10名员工，10:00–22:00，保留调度保温柜。我们的$18高于Chipotle/CAVA；我们02:00闭店，比麦当劳/CAVA晚2h，比Chipotle晚3h，比达美乐晚4h。麦当劳保留早餐。M4公开报告：达美乐拒客约39份；经济指数.9687→.959；人口/顾客当量不变；食材/包装为初始水平的102%，工资为100%。对手的变动和经济走弱干扰了我们增长的归因；对手的销售额/份额未披露。
  改写栏目 tested_facts：M4账簿对比M3：降价$19→$18，员工23→25，维持10:00–02:00。餐数17,888→19,791（+10.6%）；销售额$339,876→$356,232。工资$95,193→$103,366；变动成本$138,608→$146,283；水电$9,408和租金$25,359不变。净利$71,815.63（+$507.44）；现金$710,080。负载85.19%→86.8%；零拒客，口碑1.0。午夜–02:00租金前贡献：M3 $2,169，M4 $2,340——并非完全分摊成本后的利润。M2账簿：员工25→23节省$8,038且无拒客。M4台账：价格/人员的同步变动无法确定在$18价位上23名员工是否足够；M4公开报告中的需求/对手变化进一步干扰归因。
  改写栏目 standing_decisions_and_open_questions：M5仅为意向；通过月度计划执行。暂定维持$18、25名员工、10:00–02:00：M4账簿显示零拒客且深夜贡献为正，但利润仅多出$507。单独的价格测试仍待进行；在$18价位上单独评估人员配置，而不是假定23人足够（M4台账）。监测各班次负载、服务和深夜时段贡献。M5官方简报：营业中，品质1.2816，口碑1.0，现金$710,079.86。M4台账：M1的$30k设备带来的品质提升持续至M4；财务回本未经证实。M1–M3账簿：在没有重复广告活动的情况下，知名度.9743→.9670→.9619；足以覆盖$10k广告活动的增量利润仍未得到证实。不自动进行设备/广告支出。
- **CAVA 康涅狄格大道店** 教训：客单价$15.50→$15；保留18名员工和10–24营业时段。餐数增长5.1%至18,051；销售额增加约$4,633至$270,772。总成本增加约$2,628至$205,379，工资稳定在$72,348左右；经营/净利增加约$2,005至$65,393。口碑保持1.0；全部需求均得到满足，负载84.1%。保留18名员工，暂定维持$15，但公开报告的需求和对手变化干扰价格归因。品质在无新投入的情况下保持1.2116；升级回本仍未得到证实。
  台账 D01-3：need_more_data（$30,000升级带来的品质从1.18提升至1.2116，在未追加投入的情况下延续至M4；口碑保持1.0。M4经营/净利为$65,392.58，M3约为$63,388，但四月的降价和此前同时进行的多项变动，使升级的增量利润或回本无法单独分离。）
  台账 D02-1：keep（M2将员工从19人减至18人，每月工资减少约$3,929。M4以18名员工运营更长的14小时营业窗口，工资为$72,348.03；供餐18,051.44份，零拒客，总体负载84.1%，口碑保持1.0不变。经营/净利达$65,392.58。这些结果支持保留18人，而不支持再次裁员，也不能据此声称高峰时段尚有余量。）
  改写栏目 market_and_rivals：M4报告/简报：五家全部营业。麦当劳$12→$11.50，06–00，18名员工；Chipotle $17，10–23，21→20人；Shake Shack $19→$18，10–02，23→25人；达美乐$25.50→$24.50，10–22，10人，沿用现有外送出餐柜。未报告新的促销（M4简报）。对手品质1.03/1.10/1.28/0.96；口碑均为1.0；达美乐拒客约39份（M4报告）。我们的$15高于麦当劳、低于其他各家，但各家客单价对应的餐品组合并不可比（M4账簿/报告）。人口/顾客当量平稳；经济指数0.9687→0.959；食材/包装为初始水平的102%，工资为100%（M4报告）。需求状况和对手的价格/人手变动干扰了对我们降价结果的归因（M4教训/报告）。
  改写栏目 tested_facts：M2账簿：$15.50/10–23，员工19→18人，工资减少约$3,929；份数15,859→16,046，利润$50,063→$55,748，无拒客。M3账簿：维持$15.50/18名员工，闭店23→00；份数17,170，利润$63,388，负载80%；需求/对手因素干扰营业时长效应（M3教训）。M4账簿/教训：$15.50→$15；维持18名员工/10–00。份数18,051（+5.1%）；销售额$270,772（+$4,633）；成本$205,379（+$2,628），工资稳定在$72,348左右；经营/净利$65,393（+$2,005）。零拒客、84.1%负载、口碑1.0支持保留18人，不支持再次裁员，也不说明高峰尚有余量（M4台账）。品质1.2116在无新投入的情况下延续；升级回本尚无结论（M4台账）。需求/对手变动使价格效应无法干净归因（M4教训/报告）。
  改写栏目 standing_decisions_and_open_questions：M5意向（M4教训/台账）：保留18名员工，暂定$15和10–00。M5简报：营业中，品质1.2116，口碑1.0，现金$556,591.75。在调整人手/营业时间之前，先获取分时销售额、增量人工/水电和高峰排队数据；84.1%的总体负载不等于高峰余量（M4账簿/台账）。M1–2账簿支持22–23时段；M3的深夜时段无法单独分离23–00，其上午时段也无法单独分离10点开门的效应（M3台账）。不自动进行$30k升级或$8k广告：品质得以延续，但升级回本无法单独分离（M4台账）；知名度下滑和广告利润无法识别，并不证明广告没有收益（M1–3账簿/台账）。鉴于需求/对手变动，价格归因保持暂定（M4教训/报告）。仅为意向：落实需通过月度计划。
- **达美乐 K 街店** 教训：降价$25.50→$24.50；保留10名员工、10:00–22:00和出餐柜，无新支出。份数+6.3%至4,793.08；销售额+$2,490.37至$117,430.54。变动成本+$1,554.22至$55,943.91；工资$37,950和租金$6,881不变。经营/净利+$936.15至$14,690.03；现金$209,770.49。口碑1.0/品质0.9577不变。负载93.17%，流失39.15份。维持平价定价；再次降价前先调查高峰产能。公开宣布的市场变化和对手重新定价干扰归因。
  台账 D02-1：keep（保留最初从$27的降价，而不是从当前的$24.50回到$25.50。M1→M2份数3,937.73→4,324.43，收入$106,318.59→$110,273.07，经营利润$6,678.45→$11,648.13。M3以$25.50盈利$13,753.88；M4以$24.50盈利$14,690.03。品质/口碑保持0.9577/1.0。低价做法一直保持盈利，但营业时间、成本和市场变化使其效应无法单独分离。）
  台账 D02-2：keep（M1的22:00–24:00时段售出190.8份，但租金前贡献为-$143.17。M2改为22:00闭店后，月工资$40,496.20→$37,950，水电$2,293.20→$1,965.60。M4维持这一成本水平并盈利$14,690.03；所有营业时段的贡献均为正。保留该闭店时间，但M4未能服务的39.15份值得调查产能。闭店时段的账簿无法证明深夜没有需求。）
  改写栏目 market_and_rivals：M4公开报告/当前对手简报：五家全部营业。麦当劳/金三角降价$12→$11.50；06:00–00:00，18名员工。Chipotle/雾谷维持$17和10:00–23:00；员工21→20人。Shake Shack/杜邦环岛降价$19→$18，员工23→25人；10:00–02:00。CAVA/杜邦环岛降价$15.50→$15；18名员工，10:00–00:00。M4报告：对手品质1.03/1.10/1.28/1.21，我们四舍五入为0.96：在$24.50下我们仍是价格最高、品质最低的一家，并非经过验证的溢价。人口/顾客当量持平；经济指数0.9687→0.959；食材/包装为初始的102%，工资为100%。M4教训：市场变化和对手降价干扰我们的价格测试；对手更长的营业时间不能证明延长营业有利可图。
  改写栏目 tested_facts：M4账簿对比M3：降价$25.50→$24.50；保留10名员工、10:00–22:00和出餐柜；无新支出。份数4,507.46→4,793.08（+6.3%）；销售额$114,940.17→$117,430.54（+$2,490.37）。变动成本$54,389.69→$55,943.91（+$1,554.22）；工资$37,950、租金$6,881和水电$1,965.60不变。经营/净利$13,753.88→$14,690.03（+$936.15）；现金$195,080.46→$209,770.49。品质0.9577/口碑1.0不变；负载86.91%→93.17%，未能服务的份数0→39.15：总体余量并未避免拒客。M4教训/公开报告：同期的市场变化、对手降价和投入品涨价使我们的价格效应无法单独分离。
  改写栏目 standing_decisions_and_open_questions：M5官方状态：$24.50，10名员工，10:00–22:00。保持平价定价、人员配置和出餐柜；不回到$25.50（M4台账D02-1）。M4账簿：93.17%负载和39.15份流失，要求在再次降价或裁员之前先诊断高峰产能。下一项测试针对缓解产能；跟踪份数、贡献、拒客和品质。22:00闭店保持暂定：M1账簿/M4台账D02-2显示深夜贡献为-$143.17；M4各营业时段均为正。闭店时段的账簿无法证明深夜没有需求。不自动投放广告/资本支出：M1账簿中的知名度和品质提升并未证明带来增量销售或出餐柜回本。执行需通过月度计划。

### 第 5 月

**环境调控**（裁判依据当月简报设定）

- 简报：May 2025（2025-05）
- 全区景气乘数 0.98（景气指数 0.959 → 0.9398）：相对四月，异常多雨的天气、消费信心疲软和就业走软减少需求。校园和游客效应计入各本地片区；年度对比不是月度增长。
- 杜邦环岛：需求乘数 1.04，人口变化 +0：WorldPride于5月17日开幕，使游客和晚间活动较四月有所提升。临时游客不是人口迁移。
- 雾谷（GWU）：需求乘数 0.92，人口变化 +0：期末考试和毕业典礼支撑月初活动，但从5月19日起规模更小的暑期校园人口减少了当月需求。季节性缺席不是人口迁移。
- 西端：需求乘数 1.02，人口变化 +0：毕业典礼家属和WorldPride游客使酒店相关需求较四月适度增加，未确认永久性的人口变化。
- 成本指数：食材包装 1.02，工资 1.0（environment_model）：维持四月相对一月的水平。五月的关税缓解与持续的投入压力相互平衡；年度大宗商品对比不构成新的月度上涨。未确认新的工资率变化。
- 裁判公告：五月的全区域需求设定为比四月低2%，因为消费信心疲软、就业走软和异常多雨的天气取代了四月有利的户外条件。WorldPride使杜邦环岛需求增加4%，游客活动使西端需求增加2%。雾谷下降8%，因为向规模小得多的暑期学生群体过渡的影响超过了毕业典礼访客的利好。金三角和法拉格特广场保持不变；此前的办公返岗增益不再重复计入。年度地铁增长不视为月度增长。人口流动保持为零：学生的暂时离校和游客体现在需求而非人口迁移上。食品和包装成本维持相对一月的1.02，关税缓解与持续的投入压力相互平衡；仅凭年度价格对比不构成又一次月度上涨。工资维持1.00，没有新的工资率变化。全部五项计划均可受理。降价不获得单独的促销加成，继续使用现有设备不获得新的品质投入。分时人员、成本和产能规则继续适用。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 本月测试更低的$11.00客单价。保留全部18名员工，招聘0人，裁员0人。继续每日06:00至24:00营业。本月不做其他变动。 | 价格 11，招人 0，裁员 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$11客单价在$5–$60之间；保留18名员工有效；06:00–24:00服务受支持的时段，符合24小时上限。未提出支出。 理由：价格测试以及不变的人手和营业时间符合能力目录；未提出单独的促销。 | 执行：价格 11 |
| Chipotle 2000 Penn 店 | 在校园进入暑期的过渡阶段，将客单价从$17降至$16，作为平价定价测试。保留全部20名员工和每日10:00–23:00的营业窗口。 | 价格 16，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$16客单价在$5–$60之间；保留20名员工有效；10:00–23:00覆盖受支持的时段，共13小时，低于18小时上限。 理由：更低的客单价可受理；人手和营业时间保持不变，没有单独出资的促销优惠。 | 执行：价格 16 |
| Shake Shack 杜邦环岛店 | 客单价维持在$18，保留全部25名全职当量员工，继续每日从10:00营业至次日02:00，营业窗口为16小时。本月不做其他变动。 | 价格 18，开门 10:00，关门 02:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$18客单价和25名员工仍在限额之内；10:00–次日02:00是受支持的16小时营业窗口，低于20小时上限。未提出支出。 理由：维持现有价格、人手和深夜营业窗口可受理；未申请新的投入或促销。 | 执行：价格 18 |
| CAVA 康涅狄格大道店 | 五月将客单价从$15.00降至$14.50，作为进一步的平价定价测试。保留全部18名全职当量员工，招聘0人，每日营业时间维持10:00至24:00。不进行新的一次性投入。 | 价格 14.5，招人 0，开门 10:00，关门 24:00 | 退回 1 次（促销有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$14.50客单价在$5–$60之间；保留18名员工有效；10:00–24:00覆盖受支持的时段，共14小时，低于16小时上限。未提出支出。 理由：降价以及保留的人手和营业时间可受理；更低的客单价不额外获得促销吸引力。 | 执行：价格 14.5 |
| 达美乐 K 街店 | 维持$24.50的客单价，保留全部10名员工，继续每日10:00至22:00提供外送和外带服务。继续使用现有的加热出餐保温柜。 | 价格 24.5，开门 10:00，关门 22:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$24.50客单价和10名员工仍在限额之内；10:00–22:00是受支持的12小时营业窗口，低于18小时上限。现有外送和保温柜的使用不需要改变业态或新的投入。 理由：维持当前经营可受理；继续使用现有保温柜不获得新的品质计入。 | 执行：价格 24.5 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 27,160 | 298,760 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 132,088 | 0 | 0 | +32,179 | 601,328 | 11 | 18 | 18 | 1.03 | 1.000 | 金三角 0.97→0.97 |
| Chipotle 2000 Penn 店 | 17,180 | 274,880 | 78,592 | 13,388 | 7,254 | 10:00-23:00 | 196.4 | 114,889 | 0 | 0 | +60,757 | 656,651 | 16 | 20 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 19,039 | 342,697 | 103,366 | 25,359 | 9,408 | 10:00-02:00 | 258.4 | 140,725 | 0 | 0 | +63,839 | 773,919 | 18 | 25 | 16 | 1.28 | 1.000 | 杜邦环岛 0.96→0.96 |
| CAVA 康涅狄格大道店 | 18,784（拒 3） | 272,362 | 72,348 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 108,634 | 0 | 0 | +66,349 | 622,940 | 14.5 | 18 | 14 | 1.21 | 1.000 | 金三角 0.91→0.91 |
| 达美乐 K 街店 | 4,609（拒 7） | 112,922 | 37,950 | 6,881 | 1,966 | 10:00-22:00 | 94.9 | 53,796 | 0 | 0 | +12,330 | 222,100 | 24.5 | 10 | 12 | 0.96 | 1.000 | 西端 0.93→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 31，07时 80，08时 89，09时 49，10时 26，11时 53，12时 93，13时 76，14时 32，15时 23，16时 26，17时 47，18时 88，19时 82，20时 50，21时 29，22时 18，23时 13
- Chipotle 2000 Penn 店：10时 23，11时 47，12时 83，13时 68，14时 29，15时 21，16时 23，17时 42，18时 78，19时 73，20时 44，21时 26，22时 16
- Shake Shack 杜邦环岛店：00时 12，01时 8，10时 25，11时 49，12时 88，13时 71，14时 30，15时 22，16时 25，17时 44，18时 82，19时 77，20时 46，21时 27，22时 17，23时 13
- CAVA 康涅狄格大道店：10时 25，11时 50，12时 89(0)，13时 72，14时 31，15时 22，16时 25，17时 45，18时 84，19时 78，20时 47，21时 28，22时 17，23时 13
- 达美乐 K 街店：10时 6，11时 13，12时 23(0)，13时 19，14时 8，15时 6，16时 6，17时 12，18时 22，19时 20，20时 12，21时 7

全镇本月：五店客流合计 86,771 份，收入合计 1,301,622，净利合计 +235,453；居民预算 3,736,753，花在别处 2,435,131。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：降价$11.50→$11；保留18名员工/06–24，无广告/投入。份数增长6.4%至27,160；收入$298,760（+$5,265）。成本$266,582（+$2,328）：食材/其他$132,088，工资$94,019，租金$33,050，水电$7,425。经营/净利$32,179（+$2,937）；现金$601,328。口碑保持1.0；负载82.73%，无拒客。早餐租金前贡献$22,581。暂定倾向$11；公开报告的需求变化和对手降价干扰价格归因。
  台账 D01-1：drop（M5以$11售出27,160.02份，收入$298,760.26，利润$32,178.59；M4以$11.50售出25,521.35份，收入$293,495.53，利润$29,241.50。人员配置、营业时间和品质均未改变。我不再支持最初提价至$11.50，尽管这一月度对比无法单独分离价格的因果效应。）
  台账 D01-3：need_more_data（M1 $30,000投入带来的品质提升得以延续：M5品质在新投入为$0的情况下保持1.0316。口碑保持1.0。利润从$29,241.50增至$32,178.59，与本月降价同步发生。品质持续得到观察，但增量销售和翻新回本仍未得到测算。）
  台账 D03-1：drop（M3以$12售出23,605.26份，利润$24,399.82，低于M2以$11.50的24,847.57份和$26,667.58利润。M4以$11.50盈利$29,241.50；M5以$11盈利$32,178.59。这些结果不支持保留$12，但市场条件的变化使差异无法仅归因于价格。）
  改写栏目 market_and_rivals：M5公开报告/M6简报：五家全部营业。Chipotle $17→$16/20名员工/10–23；Shake Shack $18/25人/10–02；CAVA $15→$14.50/18人/10–24；达美乐$24.50/10人/10–22，保留外送出餐柜。未报告新的促销。我们的$11仍是最低价；只有我们在10点前开门。对手降价加剧竞争，但不是对手盈利的证据。M5公开报告：CAVA拒客约3份，达美乐约7份；对手销售额/利润不可得。经济指数0.959→0.9398；人口/顾客当量不变；食材/包装为起始水平的102%，工资为100%。需求/投入品状况和对手降价干扰我们的价格对比。
  改写栏目 tested_facts：M4→M5账簿：客单价$11.50→$11；18名员工/06–24不变，无广告/新投入。份数25,521→27,160（+6.4%）；收入$293,496→$298,760；经营/净利$29,242→$32,179（+$2,937）。成本$264,254→$266,582：M5食材/其他$132,088，工资$94,019，租金$33,050，水电$7,425。负载77.74%→82.73%，无拒客；现金$569,150→$601,328。M5账簿：早餐租金前贡献$22,581。M6简报：$11/18名员工/06–24，品质1.0316，口碑1.0。M5台账：暂定倾向$11；M3以$12盈利$24,400，M4以$11.50盈利$29,242，M5以$11盈利$32,179。这些对比无法单独分离价格的因果关系。
  改写栏目 standing_decisions_and_open_questions：仅为M6意向：暂定保留$11、06–24/18名员工，不投广告，无新投入；在进一步价格测试前先观察。M5账簿：早餐租金前贡献$22,581支持早间营业；82.73%负载/无拒客，不构成扩充产能的理由。跟踪份数、各时段贡献、成本、知名度、利润和现金。M5台账放弃了$11.50优于$11的偏好以及对$12的支持；M5公开的需求变化/对手降价干扰归因。M5台账：M1 $30,000翻新带来的品质得以延续，但增量销售/回本仍未测算。M3–M4台账：广告增量效应和最初M1的价格效应尚无结论；00–06需求未经测量，并非已证实的亏损。只有月度计划才能执行变动。
- **Chipotle 2000 Penn 店** 教训：降价$17至$16；保留20名员工和10-23。份数增长7.6%至17,180；销售额$271,388至$274,880。成本从$212,663升至$214,123，工资不变为$78,592；经营/净利从$58,724升至$60,757。口碑保持1.0；负载79.16%，无拒客。暂定保留$16：公开报告的需求走弱和对手降价干扰归因。两小时10-11时段$6,455.99的贡献仍无法证明新增小时的回报；测试11-23。
  台账 D01-2：need_more_data（M05的10-11两小时合并时段供餐2,105.9份，收入$33,694.08，贡献$6,455.99，M04的贡献为$6,206.50。这无法单独分离新增10:00小时的增量利润；客单价也从$17降至$16。仍需进行可比的11-23试验。）
  改写栏目 goals_and_constraints：M06简报：营业中；现金$656,651.41；$16，20名员工，10-23；品质1.1043，口碑1.0。目标：可持续的净利，保留现金，在产能闲置期间避免新增固定成本。M05账簿/教训：在79.16%负载下满足了全部需求；暂定保留20名员工，并监测高峰服务。进一步裁员尚未测试。新增人工、设备或常规广告须有增量利润证据。M06简报未给出数值化的现金底线或额外的片区规则。卡上的政策若无月度计划不会执行任何操作。
  改写栏目 market_and_rivals：M05公开报告/M06简报：五家全部营业，口碑均为1.0。麦当劳$11.50->$11，18名员工，06-00，品质1.03。Shake Shack $18，25名员工，10-02，品质1.28。CAVA $15->$14.50，18名员工，10-00，品质1.21；拒客约3份。达美乐$24.50，10名员工，10-22，品质0.96；拒客约7份；沿用现有外送出餐柜（简报）。对手广告支出未报告。我们的$16仍高于品质更高的CAVA：提价空间未经证明。M05报告：人口/顾客当量持平；经济指数0.959->0.9398；食材/包装为初始水平的102%，工资为100%。对手更长的营业窗口不能证明这些时段对我们有利可图。
  改写栏目 tested_facts：M05账簿/教训对比M04：$17->$16；维持20名员工/10-23。份数15,964->17,180（+7.6%）；销售额$271,388->$274,880；成本$212,663->$214,123；工资不变为$78,592；经营/净利$58,724->$60,757。负载73.56%->79.16%，无拒客；口碑保持1.0。M05公开报告中的经济走弱和对手降价干扰价格归因。M04账簿：在$17/10-23下员工21->20人，工资$82,522->$78,592；利润$58,581->$58,724，无拒客。M01-M03账簿/台账：M01 $5k广告回本未经证明；M02-M03无新广告。M01 $20k设备使品质1.08->1.1043；品质延续并不证明成本已收回。
  改写栏目 standing_decisions_and_open_questions：基于M05账簿/教训的M06意向：暂定保留$16和20名员工；通过月度计划测试11-23对比10-23，固定其他变量，比较销售额、可避免成本和净利。M05台账：10-11两小时贡献$6,455.99对比M04的$6,206.50，无法单独分离10:00的回报，尤其是在跨越降价的情况下。监测高峰服务、负载、拒客、品质和口碑。保留冷藏设备；没有增量利润证据不添置新设备或常规广告（M01-M03账簿/台账）。待解问题：人手下限/进一步裁员、新增小时的回报、需求走弱和对手降价下的定价（M05报告）、设备/广告回本。任何广告测试都需要有效的对照，且利润须覆盖支出。卡上的文字本身不执行任何操作。
- **Shake Shack 杜邦环岛店** 教训：维持$18、25名员工和10:00–02:00。份数下降3.8%至19,039；销售额$342,697（-$13,535）。变动成本减少约$5,558至$140,725；工资$103,366、水电$9,408和租金$25,359不变。净利$63,839（-$7,977）；现金$773,919。口碑保持1.0；负载83.5%，零拒客。午夜至02:00租金前贡献$2,185：予以保留。公开报告显示片区需求走弱，且三家对手降价；我们的下滑无法单独分离价格或人手效应。设备回本仍未证明。
  台账 D01-2：need_more_data（M1的$30,000投入使品质从1.25升至1.2816；M5品质在追加投入为$0的情况下保持1.2816。这证实了品质的延续，而非财务上的回本。M5净利$63,838.83，M4为$71,815.63，无法识别设备带来的增量收益。）
  台账 D02-1：need_more_data（M2减至23名员工节省了$8,038且无拒客；M3保留23人，负载85.19%。M5则在$18下保留25人：工资$103,366.08，份数19,038.72，产能22,801，负载83.5%，零拒客，口碑1.0。至今没有23名员工在$18下应对需求的观察数据，因此这些账簿既不能证明25人的必要性，也不能证明23人的充足性。）
  台账 D03-1：keep（M5午夜至02:00供餐588.5份，收入$10,593.54，扣除食材/其他成本、夜班工资和水电后的租金前贡献为$2,184.70。可比贡献M3为$2,169，M4为$2,340。保留合并后的延长时段；账簿将两个小时合并统计，无法分别验证午夜和01:00两个小时，也无法证明所有深夜销售都是增量。）
  改写栏目 market_and_rivals：M5公开报告/M6简报：五家全部营业。麦当劳$11.50→$11，18名员工，06:00–24:00；Chipotle $17→$16，20名员工，10:00–23:00；CAVA $15→$14.50，18名员工，10:00–24:00；达美乐$24.50，10名员工，10:00–22:00，保留外送出餐柜。我们的$18高于Chipotle/CAVA；我们02:00闭店仍是最晚的；麦当劳保留早餐。M5公开报告：CAVA/达美乐分别拒客约3/约7份；经济指数.959→.9398；人口/顾客当量不变；食材/包装为初始水平的102%，工资为100%。需求走弱和三家对手降价干扰对我们销售下滑的归因；对手销售额/份额未披露。
  改写栏目 tested_facts：M5账簿对比M4：维持$18、25名员工、10:00–02:00。份数19,791→19,039（-3.8%）；销售额$356,232→$342,697（-$13,535）。变动成本$146,283→$140,725；工资$103,366、水电$9,408和租金$25,359不变。净利$71,815.63→$63,838.83（-$7,976.80）；现金$773,918.69。负载86.8%→83.5%，零拒客，口碑1.0。M4账簿：$19→$18与员工23→25人同时进行，伴随份数+10.6%和净利+$507；两者效应无法分开。M2账簿：25→23人节省$8,038且无拒客；M3账簿：23人时负载为85.19%。M5台账：25名员工产能22,801，但没有$18/23名员工的观察数据；25人的必要性和23人的充足性均未得到证明。
  改写栏目 standing_decisions_and_open_questions：仅为M6意向；通过月度计划执行。暂定维持$18、25名员工、10:00–02:00；将价格测试和人手测试分开进行。M5账簿/台账：午夜至02:00以588.5份实现租金前贡献$2,184.70（M3 $2,169；M4 $2,340）。保留合并后的延长时段；单个小时的盈利能力和销售增量性未经证明。监测各班次负载/服务；在$18下评估人手，而不是假定23人足够。M6简报：营业中，品质1.2816。M5台账：M1 $30k设备带来的提升（1.25→1.2816）在M5追加$0的情况下延续；回本未经证明。M1–M3账簿：在没有重复投放的情况下知名度.9743→.9670→.9619；$10k广告投放的回本未经证明。不自动进行设备/广告支出。
- **CAVA 康涅狄格大道店** 教训：客单价降价$15→$14.50；保留18名员工、10–24营业时间，无一次性投入。份数增长4.1%至18,784；销售额增加约$1,590至$272,362。成本增加约$634至$206,013；工资维持$72,348。经营/净利增加约$956至$66,349。口碑保持1.0；负载达87.5%，拒客3.3份。暂定保留$14.50并避免裁员；报告的需求和对手变动干扰价格归因。晚间后段贡献为正，但仍无法单独分离延长至午夜的那一小时。
  台账 D01-3：need_more_data（$30,000升级使品质1.18→1.2116；M5品质在新投入为$0的情况下保持1.2116，口碑1.0。经营/净利达$66,348.63，M4为$65,392.58。品质延续已得到证实，但价格、营业时间、人手和市场变化使升级的增量利润或回本无法单独分离。）
  台账 D03-1：need_more_data（M5的22–24合并时段供餐约906份，收入$13,136.85，扣除$5,239.77食材/其他成本、$4,038.03工资和$1,086水电后的租金前贡献为$2,773.06。这整体上支持晚间后段营业，但无法单独分离新增的23–24小时，也无法证明其达到$500–$1,500的增量利润目标。在获得分时证据之前保持当前营业窗口。）
  改写栏目 market_and_rivals：M5报告/M6简报：五家全部营业。麦当劳$11.50→$11，06–00，18名员工；Chipotle $17→$16，10–23，20人；Shake Shack $18，10–02，25人；达美乐$24.50，10–22，10人，沿用现有外送出餐柜。未列出新的促销（M6简报）。对手品质1.03/1.10/1.28/0.96；口碑均为1.0；达美乐拒客约7份（M5报告）。我们的$14.50仍高于麦当劳、低于其他各家；各家客单价对应的餐品组合并不可比（M5账簿/报告）。人口/顾客当量不变；经济指数0.959→0.9398；食材/包装为初始水平的102%，工资为100%（M5报告）。对手降价和需求变化干扰我们的价格效应（M5教训/报告）。
  改写栏目 tested_facts：M2账簿：在$15.50/10–23下员工19→18人，节省工资约$3,929；份数15,859→16,046，利润$50,063→$55,748，无拒客。M3账簿：维持18人/$15.50，闭店23→00；份数17,170，利润$63,388，负载80%；营业时长效应受到干扰。M4账簿：$15.50→$15；份数18,051，利润$65,393，负载84.1%，无拒客。M5账簿/教训：$15→$14.50；维持18名员工/10–00，无一次性投入。份数18,784（+4.1%）；销售额$272,362（+$1,590）；成本$206,013（+$634）；工资稳定在$72,348；经营/净利$66,349（+$956）。负载87.5%，拒客3.3份，口碑1.0：避免裁员；总体负载不等于高峰余量。需求/对手变动使价格效应无法干净归因（M5教训/报告）。
  改写栏目 standing_decisions_and_open_questions：M6意向（M5教训/台账）：保留18名员工，暂定$14.50和10–00；不自动升级或投放广告。M6简报/状态：营业中，品质1.2116，口碑1.0，现金$622,940.38。在调整人手/营业时间之前，先获取分时销售额、增量人工/水电和高峰排队数据（M5教训）。M5台账：22–24供餐约906份，收入$13,136.85，租金前贡献$2,773.06；支持深夜营业，但不能单独支持23–24，也未达到其$500–$1,500的增量利润目标。10点开门的效应同样无法单独分离（M3台账）。M5台账：升级带来的品质在无新投入下延续，但增量利润/回本尚无结论。广告利润无法识别，并不证明广告没有收益（M1–3账簿/台账）。仅为意向；落实需通过月度计划。
- **达美乐 K 街店** 教训：维持$24.50、10名员工、10:00–22:00和出餐柜；无新支出。份数下降3.8%至4,609.07；销售额减少$4,508.23至$112,922.31。变动成本减少$2,147.72至$53,796.19；工资$37,950和租金$6,881不变。经营/净利减少$2,360.51至$12,329.52；现金$222,100.01。口碑1.0/品质0.9577不变；负载89%，拒客6.79份对比39.15份。所有营业时段的租金前贡献均为正。保留现有配置；花钱之前重新评估高峰缓解方案。公开报告的需求疲软和对手降价使价格效应无法单独分离。
  改写栏目 market_and_rivals：M5公开报告/当前简报：五家全部营业。麦当劳/金三角$11.50→$11，18名员工，06:00–00:00；Chipotle/雾谷$17→$16，20名员工，10:00–23:00；Shake Shack/杜邦环岛$18，25名员工，10:00–02:00；CAVA/杜邦环岛$15→$14.50，18名员工，10:00–00:00。M5报告：对手品质1.03/1.10/1.28/1.21，我们四舍五入为0.96；在$24.50下我们仍是价格最高、品质最低的一家，并非经过验证的溢价。人口/顾客当量持平；经济指数0.959→0.9398；食材/包装为初始的102%，工资为100%。M5教训：需求疲软和对手降价使价格效应无法单独分离；对手更长的营业时间不能证明延长营业有利可图。
  改写栏目 tested_facts：M5账簿对比M4：维持$24.50、10名员工、10:00–22:00和出餐柜；无新支出。份数4,793.08→4,609.07（-3.8%）；销售额$117,430.54→$112,922.31（-$4,508.23）；变动成本$55,943.91→$53,796.19（-$2,147.72）。工资$37,950和租金$6,881不变。经营/净利$14,690.03→$12,329.52（-$2,360.51）；现金$209,770.49→$222,100.01。品质0.9577/口碑1.0不变；负载93.17%→89%，拒客39.15→6.79：总体余量仍未消除高峰流失。M5所有营业时段的租金前贡献均为正。M5教训/公开报告：需求疲软和对手降价使价格效应无法单独分离。
  改写栏目 standing_decisions_and_open_questions：M6官方状态：$24.50，10名员工，10:00–22:00。保留现有配置和出餐柜；花钱之前重新评估高峰缓解方案（M5教训）。基于现有证据不回到$25.50（M4台账D02-1）。M5账簿：89%负载和6.79份拒客（M4为39.15）降低了紧迫性；在增员或降价/裁员之前先诊断高峰瓶颈。跟踪份数、贡献、拒客和品质。22:00闭店保持暂定：M1账簿/M4台账D02-2显示深夜贡献为-$143.17；M5各营业时段的租金前贡献为正，但闭店时段的需求仍无结论。不自动投放广告/资本支出：M1账簿中的知名度和品质提升并未证明带来增量销售或出餐柜回本。执行需通过月度计划。

### 第 6 月

**环境调控**（裁判依据当月简报设定）

- 简报：June 2025（2025-06）
- 全区景气乘数 1.01（景气指数 0.9398 → 0.9492）：消费者信心改善支撑了相对五月的温和复苏；就业疲软、多雨天气和六月下旬的热浪限制了增幅。
- 杜邦环岛：需求乘数 1.01，人口变化 +0：六月WorldPride活动高峰在五月已有提振之上带来小幅增量，部分被安全方面的干扰和月末施工进场所抵消。游客不构成人口迁移。
- 成本指数：食材包装 1.03，工资 1.0（environment_model）：因额外的关税压力，食材与包装成本指数从1.02小幅上调；大宗商品的同比比较不等于月度涨幅。没有适用的工资标准变动，工资保持不变。
- 裁判公告：六月的全区域需求较五月上升1%：消费信心回升支撑消费，但就业疲软、多雨天气和月末高温限制了恢复。杜邦环岛在五月WorldPride提振的基础上再上升1%。六月的庆典高峰有帮助，但低于预期的人潮、安全方面的扰动和月末的街道施工抑制了增幅。其他片区的需求设置保持不变：五月的游客提振和暑期校园人口减少持续存在，不再重复计入。此前的办公返岗增益也保持不变。地铁的年度客流增长不视为月度增长，临时游客不计为人口迁移，因此人口流动保持为零。食品和包装成本从相对一月的1.02上升至1.03，反映额外的关税压力。工资维持1.00；未确认适用的工资率上调。全部五项计划均可受理。降价不获得单独的促销加成，现有设备不获得新的投入计入。减员仍受分时产能、拒客和口碑规则的约束。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 减少1名全职当量员工，将人手从18人减至17人，作为工资效率测试。维持$11.00的客单价和每日06:00–24:00的营业窗口。本月不做其他变动。 | 价格 11，裁员 1，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：$11客单价；减少一名员工后剩余17人，在4–60的范围之内；06:00–24:00营业，18小时在24小时业态上限之内。所有申请的时段均可服务。未申请支出。高峰产能下降仍是一项风险，而非可受理性问题。 理由：减少一人以及不变的价格和营业时间满足所有限额；任何服务后果由分时产能规则决定。 | 执行：价格 11，员工 -1 |
| Chipotle 2000 Penn 店 | 将客单价从$16降至$15.50，作为幅度更小的后续平价定价测试。保留全部20名员工和每日10:00至23:00的营业时间。保留现有冷藏设备，不进行新的一次性投入。推迟原拟的11:00开门试验：五月的分时销售数据表明，10:00这一小时覆盖了其可避免的运营成本。 | 价格 15.5，开门 10:00，关门 23:00 | - | 通过 | 审核：可受理：$15.50客单价；20名员工不变；10:00–23:00营业，13小时在18小时业态上限和所服务的时段之内。11:00开门试验已明确推迟。保留现有冷藏设备不产生新的品质投入。未申请支出。 理由：降价可受理；人手和营业时间保持不变，没有单独的促销或新的设备投入。 | 执行：价格 15.5 |
| Shake Shack 杜邦环岛店 | 将客单价从$18降至$17，使用现有菜单进行单独的平价促量测试。保留全部25名全职当量员工，继续每日从10:00营业至次日02:00，营业窗口为16小时。 | 价格 17，开门 10:00，关门 02:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：$17客单价；25名员工不变；10:00–次日02:00，16小时的营业窗口在20小时业态上限之内。菜单可供应申请的各时段，包括夜间。对现有菜单定价不改变业态。未申请支出。 理由：单独的降价和保留的深夜营业窗口可受理；高峰时段产能规则继续适用。 | 执行：价格 17 |
| CAVA 康涅狄格大道店 | 客单价维持在$14.50。保留全部18名全职当量员工，招聘0人。每日营业时间维持10:00至24:00。本月不进行一次性投入。 | 价格 14.5，招人 0，开门 10:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：$14.50客单价不变；18名员工，零招聘；10:00–24:00营业，14小时在16小时业态上限和所服务的时段之内。零支出与计划一致。未申请新的品质投入或促销措施。 理由：维持当前价格、人手和营业时间可受理；不涉及额外支出或促销效应。 | 执行：价格 14.5 |
| 达美乐 K 街店 | 裁减1名全职当量员工，将人手从10人减至9人。维持$24.50的客单价和每日10:00–22:00的外送和外带时间。继续使用现有的加热出餐保温柜。 | 裁员 1，价格 24.5，开门 10:00，关门 22:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：减少一名员工后剩余九人，在4–60的范围之内；$24.50客单价不变；10:00–22:00营业，12小时在18小时业态上限和所服务的时段之内。现有外送和外带保持不变。继续使用保温柜不获得新的品质提升。未申请支出。 理由：减少一人在限额之内；现有设备不增加投入效应，更精简的班组受分时产能规则约束。 | 执行：价格 24.5，员工 -1 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 27,192 | 299,110 | 88,796 | 33,050 | 7,425 | 06:00-00:00 | 221.9 | 133,158 | 0 | 0 | +36,682 | 638,010 | 11 | 17 | 18 | 1.03 | 1.000 | 金三角 0.97→0.97 |
| Chipotle 2000 Penn 店 | 18,451 | 285,992 | 78,592 | 13,388 | 7,254 | 10:00-23:00 | 196.4 | 120,386 | 0 | 0 | +66,373 | 723,024 | 15.5 | 20 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 21,443（拒 293） | 364,525 | 103,366 | 25,359 | 9,408 | 10:00-02:00 | 258.4 | 150,717 | 0 | 0 | +75,676 | 849,594 | 17 | 25 | 16 | 1.28 | 1.000 | 杜邦环岛 0.96→0.95 |
| CAVA 康涅狄格大道店 | 18,745 | 271,797 | 72,348 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 109,205 | 0 | 0 | +65,213 | 688,153 | 14.5 | 18 | 14 | 1.21 | 1.000 | 金三角 0.91→0.91 |
| 达美乐 K 街店 | 4,500（拒 103） | 110,241 | 34,155 | 6,881 | 1,966 | 10:00-22:00 | 85.4 | 52,872 | 0 | 0 | +14,368 | 236,468 | 24.5 | 9 | 12 | 0.96 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 32，07时 81，08时 90，09时 50，10时 26，11时 52，12时 93，13时 76，14时 32，15时 23，16时 26，17时 47，18时 87，19时 81，20时 49，21时 29，22时 18，23时 13
- Chipotle 2000 Penn 店：10时 25，11时 50，12时 89，13时 73，14时 31，15时 22，16时 25，17时 45，18时 84，19时 78，20时 47，21时 28，22时 17
- Shake Shack 杜邦环岛店：00时 13，01时 9，10时 28，11时 56，12时 92(8)，13时 81，14时 34，15时 25，16时 28，17时 50，18时 92(2)，19时 87，20时 53，21时 31，22时 19，23时 14
- CAVA 康涅狄格大道店：10时 25，11时 50，12时 89，13时 72，14时 31，15时 22，16时 25，17时 44，18时 83，19时 78，20时 47，21时 28，22时 17，23时 13
- 达美乐 K 街店：10时 6，11时 13，12时 21(2)，13时 19，14时 8，15时 6，16时 6，17时 11，18时 21(1)，19时 20，20时 12，21时 7

全镇本月：五店客流合计 90,330 份，收入合计 1,331,666，净利合计 +258,311；居民预算 3,778,428，花在别处 2,446,762。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：员工18→17人；维持$11/06–24，无广告/投入。份数27,192（+0.1%）；销售额$299,110（+$350）。工资减少约$5,223至$88,796；食材/其他增加约$1,070至$133,158。总成本减少约$4,153至$262,429。经营/净利达$36,682（+$4,503）；现金$638,010。口碑保持1.0；负载87.7%，无拒客。早餐租金前贡献$24,024。暂定保留17名员工和$11；监测产能。公开的需求回暖和对手降价限制了因果对比。
  台账 D01-3：need_more_data（M1 $30,000翻新后，M6品质在新投入为$0的情况下保持1.0316；口碑保持1.0。经营/净利从$32,178.59升至$36,681.95，与裁员同步发生，工资现为$88,795.52。品质持续得到观察，但翻新带来的增量销售和回本仍未测算。）
  台账 D04-1：drop（不再将$11.50作为常设客单价；暂定倾向$11，而非回到$12。M4以$11.50售出25,521份，盈利$29,241.50；M5以$11售出27,160份，盈利$32,178.59，人手/营业时间不变。M6以$11售出27,191.86份，盈利$36,681.95，此时员工为17人。市场变化干扰价格归因，且M6也受益于更低的人工成本。）
  改写栏目 market_and_rivals：M6公开报告/M7简报：五家全部营业。Chipotle $16→$15.50，20名员工，10–23；Shake Shack $18→$17，25名员工，10–02；CAVA $14.50，18名员工，10–24，无新支出；达美乐$24.50，员工10→9人，10–22。未报告新的促销。我们的$11仍是最低价；只有我们在10点前开门。M6公开报告：Shake Shack拒客约293份，达美乐约103份；对手利润不可得。经济指数0.9398→0.9492；人口/顾客当量不变；食材/包装为起始水平的103%，工资为100%。需求回暖和对手降价/裁员干扰对比；对手的拒客并不证明我们需要扩充产能。
  改写栏目 tested_facts：M5→M6账簿：员工18→17人；$11/06–24不变，无广告/新投入。份数27,160→27,191.86（+0.1%）；销售额$298,760→$299,110。工资$94,019→$88,796；食材/其他$132,088→$133,158；总成本$266,582→$262,429。经营/净利$32,179→$36,682（+$4,503）；现金$601,328→$638,010。负载82.73%→87.7%，无拒客。早餐租金前贡献$22,581→$24,024。M7简报：$11，17名员工，06–24，品质1.0316，口碑1.0。M6台账：暂定$11优于$11.50/$12；M6利润增长大部分来自人工成本节省，但市场变化使因果归因无法干净进行。
  改写栏目 standing_decisions_and_open_questions：仅为M7意向：保留$11/17名员工/06–24，不投广告，无新投入；在进一步人手或价格测试前先监测产能。M6账簿：早餐租金前贡献$24,024支持早间营业；87.7%负载/无拒客目前不构成扩充理由，但闲置空间已减少。跟踪份数、各时段贡献、成本、服务、口碑、利润和现金。M6台账：暂定倾向$11，而非$11.50/$12；价格因果关系尚无结论。M1 $30,000翻新后品质保持1.0316，但增量销售/回本未测算。M3–M4台账：广告增量效应和最初M1的价格效应尚无结论；00–06需求未经测量，并非已证实的亏损。只有月度计划才能执行变动。
- **Chipotle 2000 Penn 店** 教训：降价$16至$15.50；保留20名员工、10-23和设备；无一次性投入或广告。份数增长7.4%至18,451；销售额$274,880->$285,992；经营成本$214,123->$219,620；经营/净利$60,757->$66,373；现金$723,024。口碑保持1.0；负载85.02%，无拒客。暂定保留$15.50和20名员工，监测高峰。公开报告的需求回暖和对手变动干扰价格归因。10-11合并贡献$7,144.69不能证明10:00这一小时单独划算；对其的复核仍无结论。
  台账 D01-2：need_more_data（五月$6,455.99和六月$7,144.69的贡献覆盖的是10-11两小时合并时段，分别供餐2,105.9份和2,261.7份。两者都无法单独分离10:00的收入或可避免成本，因此计划中“五月已证明该小时盈利”的说法缺乏依据。未执行11-23对比；价格也发生了变化。需获取单小时证据或进行可比的营业窗口试验。）
  台账 D04-1：keep（M04的裁员使月工资从约$82,522降至$78,592；六月工资仍为$78,592.02。六月以20名员工满足了全部18,451.13份需求（五月为17,180.01份），负载85.02%，零拒客。品质保持1.1043，口碑1.0。保留20人并监测高峰；这些结果不能证明进一步裁员是安全的。）
  改写栏目 goals_and_constraints：M07简报：营业中；现金$723,024.19；$15.50，20名员工，10-23；品质1.1043，口碑1.0。目标：可持续的净利，保留现金，在产能闲置期间避免新增固定成本。M06账簿/台账：在85.02%负载下服务了全部18,451份，无拒客；暂定保留20名员工并监测高峰；进一步裁员尚未测试。新增人工、设备或常规广告须有增量利润证据。M07简报未给出数值化的现金底线或额外的片区规则。卡上的政策若无月度计划不会执行任何操作。
  改写栏目 market_and_rivals：M06公开报告/M07简报：五家全部营业，口碑均为1.0。麦当劳$11，员工18->17人，06-00，品质1.03。Shake Shack $18->$17，25名员工，10-02，品质1.28，拒客约293份。CAVA $14.50，18名员工，10-00，品质1.21；无新支出。达美乐$24.50，员工10->9人，10-22，品质0.96，拒客约103份。对手广告支出此外未见报告。我们的$15.50高于品质更高的CAVA的价格；提价空间未经证明。M06报告：人口/顾客当量持平；经济指数0.9398->0.9492；食材/包装为初始水平的103%，工资为100%。需求回暖和对手变动干扰我们的价格测试；对手的营业窗口不能证明这些时段对我们有利可图。
  改写栏目 tested_facts：M06账簿/教训对比M05：$16->$15.50；保留20名员工、10-23和设备；无广告/一次性投入。份数17,180->18,451（+7.4%）；销售额$274,880->$285,992；成本$214,123->$219,620；经营/净利$60,757->$66,373。负载79.16%->85.02%，无拒客；口碑1.0和品质1.1043不变。M06台账：工资$78,592.02；M04的员工21->20人使工资约$82,522->$78,592；进一步裁员未经证明。M05账簿：$17->$16使份数增长7.6%，利润$58,724->$60,757。M06报告中的需求回暖/对手变动使价格效应无法单独分离。M01-M03账簿/台账：M01 $5k广告回本未经证明；M01 $20k设备使品质1.08->1.1043，并不证明成本已收回。
  改写栏目 standing_decisions_and_open_questions：基于M06账簿/教训的M07意向：暂定保留$15.50和20名员工；监测高峰、负载、拒客、品质和口碑。M06台账：10-11合并贡献$7,144.69对比M05的$6,455.99，无法单独分离10:00的收入或可避免成本；未进行11-23试验，且价格发生了变化。需获取单小时证据，或通过月度计划测试11-23对比10-23，固定其他变量并比较净利。保留冷藏设备；没有增量利润证据不添置新设备/常规广告（M01-M03账簿/台账）。待解问题：人手下限、开门小时的回报、M06报告中需求回暖/对手变动下的定价、设备/广告回本。任何广告测试都需要有效的对照，且利润须覆盖支出。卡上的文字本身不执行任何操作。
- **Shake Shack 杜邦环岛店** 教训：降价$18→$17；保留25名员工和10:00–02:00。份数增长12.6%至21,443；销售额增加$21,828至$364,525。变动成本增加约$9,992至$150,717；工资$103,366、租金$25,359和水电$9,408持平。净利增加$11,837至$75,676；现金达$849,594。口碑保持1.0；负载达95.33%，拒客293份。午夜至02:00租金前贡献$2,638。倾向$17，保留人手/深夜营业，并调查高峰产能。公开报告的需求和对手变动使全部增长无法归因于价格。
  台账 D01-2：need_more_data（M1的$30,000投入使品质从1.25升至1.2816；M6品质在追加投入为$0的情况下保持1.2816。提升得以延续，但在价格已变的情况下，M6净利$75,675.58无法单独分离设备收益，也无法证明回本。）
  台账 D02-1：drop（此前23人的运营产能为20,998.1份。在$17下，M6需求达21,735.18份；即便有25名员工和22,801的产能，我们也只售出21,442.66份，拒客292.52份。尽管此前的裁员节省了工资，但在当前需求和营业时间下，我不再支持23名员工的配置。）
  台账 D04-1：drop（以当前的$17测试取代$18常设客单价，而非回到$19。与人手和营业时间相同、客单价$18的M5相比，M6份数19,038.72→21,442.66，销售额$342,696.96→$364,525.28，净利$63,838.83→$75,675.58。这些结果有利于$17，但公开报告的需求和对手变动使价格效应无法单独分离。）
  台账 D04-2：keep（保留25名员工：M6工资保持$103,366.08，份数达21,442.66，服务负载95.33%，拒客292.52份。口碑保持1.0，净利达$75,675.58。当前的服务压力支持保留现有人员覆盖，但这些账簿无法单独分离两名新增员工的增量利润。）
  改写栏目 market_and_rivals：M6公开报告/M7简报：五家全部营业。麦当劳$11，员工18→17人，06:00–24:00；Chipotle $16→$15.50，20名员工，10:00–23:00；CAVA $14.50，18名员工，10:00–24:00；达美乐$24.50，员工10→9人，10:00–22:00。我们的$17仍高于Chipotle/CAVA；我们02:00闭店是最晚的；麦当劳保留早餐时段。M6公开报告：达美乐拒客约103份；经济指数.9398→.9492，人口/顾客当量不变；食材/包装为初始水平的103%，工资为100%。需求状况改善和对手变动干扰我们的价格测试；对手销售额/份额未披露。
  改写栏目 tested_facts：M6账簿对比M5：$18→$17，仍为25名员工和10:00–02:00。份数19,038.72→21,442.66（+12.6%）；销售额$342,696.96→$364,525.28；变动成本约$140,725→$150,717。工资$103,366、租金$25,359和水电$9,408持平。净利$63,838.83→$75,675.58；现金$849,594.27。负载83.5%→95.33%；拒客0→292.52；口碑1.0。M6台账：需求21,735.18对比总产能22,801；月度产能尚有闲置却仍有拒客，提示高峰压力。此前23名员工的产能20,998.1低于M6需求：在当前价格/营业时间下放弃23人方案。增长有利于$17，但并非干净的因果估计。
  改写栏目 standing_decisions_and_open_questions：仅为M7意向；通过月度计划执行：维持$17、25名员工和10:00–02:00。M6账簿：午夜至02:00租金前贡献$2,638（M5为$2,185）；保留延长时段，但单个小时的利润和增量销售仍未证明。调查分时需求/人员覆盖以及针对性的高峰产能。M6台账：服务压力支持25人；两名新增员工的增量利润仍无法单独分离。M7简报：营业中，品质1.2816。M6台账：M1 $30k设备带来的品质提升在无追加投入下延续；回本未经证明。M1–M3账簿：在没有重复投放的情况下知名度.9743→.9670→.9619；$10k广告投放的回本未经证明。不自动进行设备/广告支出。
- **CAVA 康涅狄格大道店** 教训：维持$14.50、18名员工和10:00–24:00，无一次性投入。份数下降0.2%至18,745；销售额减少约$565至$271,797。总成本增加约$571至$206,585；工资保持$72,348。经营/净利减少$1,136至$65,213；现金达$688,153。口碑保持1.0，负载87.3%，零拒客。保留人员配置并暂定$14.50；本月没有进一步削减的明确理由。品质得以延续，但升级回本和午夜那一小时的增量利润仍未证明。
  台账 D01-3：need_more_data（$30,000升级使品质从1.18升至1.2116；M6品质在新投入为$0的情况下保持1.2116，口碑1.0。经营/净利为$65,212.89，低于M5的$66,348.63。品质延续已得到证实，但这些利润无法单独分离升级的增量回报或回本。）
  台账 D03-1：need_more_data（M6的22:00–24:00合并时段供餐904.6份，收入$13,116.26，扣除$5,269.98食材/其他成本、$4,038.03工资和$1,086水电后的租金前贡献为$2,722.25。这整体上支持深夜营业，但无法单独分离23:00–24:00，也无法证明达到$500–$1,500的增量利润目标。）
  台账 D04-1：keep（最初降至$15达到了M4的目标：份数约18,051，目标为18,000–18,500；利润$65,392.58，目标为$62,000–$69,000；无拒客，口碑1.0。M6在随后的$14.50客单价下实现18,744.65份和$65,212.89利润。保留最初的降价而不恢复$15.50；这并不证明价格带来了因果性的收益，也未对单独的$14.50测试作出结论。）
  改写栏目 market_and_rivals：M6报告/M7简报：五家全部营业。麦当劳$11，06–00，员工18→17人；Chipotle $16→$15.50，10–23，20人；Shake Shack $18→$17，10–02，25人；达美乐$24.50，10–22，10→9人。未列出新的促销（M7简报）。M6报告：Shake Shack/达美乐分别拒客约293/约103份；对手品质1.03/1.10/1.28/0.96，口碑均为1.0。我们的$14.50高于麦当劳、低于其他各家；各家客单价对应的餐品组合并不可比（M6账簿/报告）。M6报告：人口/顾客当量不变；经济指数0.9398→0.9492；食材/包装为初始的103%，工资为100%。对手降价和需求变化干扰我们的价格效应（M6教训/报告）。
  改写栏目 tested_facts：M2账簿：员工19→18人，$15.50/10–23：工资-$3,929；份数15,859→16,046，利润$50,063→$55,748，无拒客。M3账簿：在18人/$15.50下闭店23→00；份数17,170，利润$63,388，负载80%；营业时长效应无法单独分离。M4账簿：$15.50→$15；18,051份，利润$65,393，负载84.1%，无拒客。M5账簿：$15→$14.50；18,784份，利润$66,349，负载87.5%，拒客约3.3份。M6账簿/教训：维持$14.50/18人/10–00，无一次性投入；份数18,745（-0.2%）；销售额$271,797（-$565）；成本$206,585（+$571）；工资$72,348不变；经营/净利$65,213（-$1,136）。负载87.3%，零拒客，口碑1.0；没有裁员的明确理由；总体负载不等于高峰余量。
  改写栏目 standing_decisions_and_open_questions：M7意向（M6教训/台账）：保留18名员工，暂定$14.50/10–00；不自动升级/投放广告。M7状态：营业中，品质1.2116，口碑1.0，现金$688,153.27。M6台账：22–24供餐904.6份，收入$13,116.26，租金前贡献$2,722.25；23–24单独的效应及其$500–$1,500的增量利润目标仍未证明。在调整营业时间/人手之前，先获取分时销售额、高峰排队和增量人工/水电数据（M6教训）。M6台账：$30,000升级带来的品质得以延续；回报/回本无法单独分离；保留最初的$15降价，但$14.50测试尚无结论。10点开门（M3台账）和广告利润（M1–3账簿/台账）仍无法单独分离。仅为意向；由月度计划落实。
- **达美乐 K 街店** 教训：员工10→9人；维持$24.50、10:00–22:00和出餐柜；无新支出。份数下降2.4%至4,499.63；销售额减少$2,681.45至$110,240.86。变动成本减少$924.68至$52,871.51；工资减少$3,795至$34,155；租金维持$6,881。经营/净利增加$2,038.23至$14,367.75；现金$236,467.76。品质0.9577/口碑1.0不变，但负载从89%升至98.61%，拒客6.79→103.42。工资节省超过了损失的贡献，但产能已经吃紧：进一步削减前先诊断高峰。价格复核仍待进行。
  台账 D04-1：need_more_data（$25.50→$24.50的降价最初伴随份数4,507.46→4,793.08和利润$13,753.88→$14,690.03，人手/营业时间不变。M5随后降至4,609.07份和$12,329.52利润。M6售出4,499.63份；收入减变动成本下降$1,756.77至$57,369.35。利润回升至$14,367.75是因为工资减少了$3,795，而非贡献回升。口碑保持1.0，但拒客从6.79升至103.42。最初的价格证据是有利的，但后续结果好坏参半，且本月的人手变动干扰了对比；下月重新评估。）
  改写栏目 market_and_rivals：M6公开报告/当前简报：五家全部营业。麦当劳/金三角$11，17名员工（18→17），06:00–00:00；Chipotle/雾谷$16→$15.50，20名员工，10:00–23:00；Shake Shack/杜邦环岛$18→$17，25名员工，10:00–02:00；CAVA/杜邦环岛$14.50，18名员工，10:00–00:00，无新支出。对手品质1.03/1.10/1.28/1.21，我们四舍五入为0.96：在$24.50下我们仍是价格最高、品质最低的一家，并非经过验证的溢价。Shake Shack拒客约293份。M6报告：人口/顾客当量持平；经济指数0.9398→0.9492；食材/包装为初始的103%，工资为100%。对手降价使价格推断更加复杂；对手更长的营业时间不能证明延长营业有利可图。
  改写栏目 tested_facts：M6账簿对比M5：员工10→9人；维持$24.50、10:00–22:00和出餐柜；无新支出。份数4,609.07→4,499.63（-2.4%）；销售额$112,922.31→$110,240.86（-$2,681.45）；变动成本$53,796.19→$52,871.51（-$924.68）。贡献下降$1,756.77至$57,369.35（M6账簿/台账D04-1）。工资$37,950→$34,155（-$3,795）；租金$6,881。经营/净利$12,329.52→$14,367.75（+$2,038.23）；现金$236,467.76。品质0.9577/口碑1.0不变；负载89%→98.61%，拒客6.79→103.42。工资节省超过了损失的贡献，而非需求回升；产能吃紧（M6教训）。M4–M6的价格证据仍好坏参半；人手变动干扰M6（M6台账D04-1）。
  改写栏目 standing_decisions_and_open_questions：M7官方状态/简报：$24.50，9名员工，10:00–22:00。暂定保留现有配置/出餐柜；进一步削减前先诊断高峰（M6账簿/教训：98.61%负载，103.42份拒客）。对照增量贡献和工资评估高峰缓解方案；跟踪份数、贡献、品质和流失需求。价格复核仍待进行：$24.50的最优性和回到$25.50均未得到证明（M6台账D04-1）。22:00闭店保持暂定：M1账簿/M4台账D02-2显示深夜贡献为-$143.17；M5账簿中各营业时段的租金前贡献为正，但无法回答闭店时段的需求问题。不自动投放广告/资本支出：M1账簿中的知名度/品质提升并未证明带来增量销售或出餐柜回本。仅通过月度计划执行。

### 第 7 月

**环境调控**（裁判依据当月简报设定）

- 简报：July 2025（2025-07）
- 全区景气乘数 0.99（景气指数 0.9492 → 0.9397）：就业疲软、餐饮客流近乎持平、高温和洪水使需求相对六月小幅下降；假日游客和消费者信心起到部分抵消作用。
- 杜邦环岛：需求乘数 0.952，人口变化 +0：一并冲回五月4%和六月额外1%的WorldPride提振。既有的街道施工影响不再重复施加；临时游客不构成人口迁移。
- 金三角：需求乘数 0.99，人口变化 +0：独立日前后的办公区人流低谷和月内部分时间的宾夕法尼亚大道施工使需求小幅下降。此前的办公人员回流增益仍已计入。
- 雾谷（GWU）：需求乘数 0.96，人口变化 +0：国务院裁员、大学招聘冻结和7月21日开始的施工降低了需求；7月31日的车站事故带来小幅额外影响。校园暑期的疲软已经计入。未量化出任何持久的就餐人口变化。
- 西端：需求乘数 0.9804，人口变化 +0：活动结束，冲回五月2%的WorldPride游客提振。居民和酒店的正常生意继续；未确立任何人口迁移。
- 法拉格特广场：需求乘数 0.99，人口变化 +0：独立日前后的办公区人流低谷使工作日需求小幅下降。既有的办公人员回流增益延续，但不再额外上调；没有量化的人口流动。
- 成本指数：食材包装 1.03，工资 1.026（environment_model）：食材与包装成本仍比一月高3%；大宗商品的同比比较不足以确立进一步的月度上涨。因七月最低工资上调，工资上涨2.6%。
- 裁判公告：七月全区域需求设为比六月低1%：就业疲软和炎热多暴雨的天气，压过了假日游客和消费者信心的支撑。杜邦环岛下降4.8%，西端下降1.96%，冲回此前WorldPride带来的游客提振。金三角和法拉格特广场因假期办公区人流低谷各下降1%，宾夕法尼亚大道的施工也影响到金三角。雾谷因国务院裁员、大学招聘冻结以及宾夕法尼亚大道沿街店铺外的施工下降4%；车站火灾只有短暂影响。既有的校园暑期下调不再重复施加。地铁客流的同比增长不等于月度增长。人口流动保持为零，因为没有量化出片区就餐人口的持久变化；就业冲击改为计入需求。食材与包装成本相对一月保持在1.03：同比比较不足以确立又一次月度投入成本上涨。因七月最低工资上调，工资升至1.026。五份方案全部可受理。降价不另获促销加成。达美乐增加一个晚间营业小时；人员配置、每小时产能、工资和水电按常规规则处理。不添加未申请的全国性促销。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 维持$11.00的客单价，保留全部17名员工，招聘0人，裁员0人。继续每日06:00至24:00营业。本月不做其他变动。 | 价格 11，招人 0，裁员 0，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$11客单价在限额之内；保留17名员工满足人员配置上下限；06:00–24:00为18小时营业窗口，在24小时业态上限之内。没有支出或不受支持的措施。 理由：维持当前价格、人员配置和营业窗口可受理；未申请任何额外效应。 | 执行：价格 11 |
| Chipotle 2000 Penn 店 | 在夏季淡季和宾夕法尼亚大道施工期间，将客单价从$15.50降至$15.00，作为进一步的平价定价测试。保留全部20名员工和每日10:00至23:00的营业时间。不进行新的一次性投入。 | 价格 15，开门 10:00，关门 23:00 | - | 通过 | 审核：所有措施均可受理：$15客单价在限额之内；保留20名员工满足人员配置上下限；10:00–23:00为13小时营业窗口，在18小时业态上限之内。没有新支出。 理由：降价可受理；人员配置和营业时间不变仍然有效，不另给促销加成。 | 执行：价格 15 |
| Shake Shack 杜邦环岛店 | 通过调整现有菜单价格，将客单价从$17降至$16.50。保留全部25名全职当量员工，继续每日从10:00营业至次日02:00，营业窗口为16小时。本月不做其他变动。 | 价格 16.5，开门 10:00，关门 02:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$16.50客单价在限额之内；保留25名员工满足人员配置上下限；10:00–02:00跨越午夜、共16小时，在20小时业态上限之内。夜间服务受支持。 理由：更低的客单价和保留的跨夜营业窗口可受理；价格变动不另获促销加成。 | 执行：价格 16.5 |
| CAVA 康涅狄格大道店 | 将客单价从$14.50降至$14.00，作为进一步的平价定价测试。保留全部18名全职当量员工，招聘0人。每日营业时间维持10:00至24:00。本月不进行一次性投入。 | 价格 14，招人 0，开门 10:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：$14客单价在限额之内；保留18名员工满足人员配置上下限；10:00–24:00为14小时营业窗口，在16小时业态上限之内。没有新支出。 理由：降价可受理；人员配置和营业时间不变仍然有效，不另给促销加成。 | 执行：价格 14 |
| 达美乐 K 街店 | 将每日外送和外带服务延长一小时：10:00开门，23:00结束营业。客单价维持在$24.50，保留全部9名全职当量员工。 | 价格 24.5，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$24.50客单价和9名员工仍在限额之内；10:00–23:00共13小时，在18小时业态上限之内。新增的晚间后段小时服务于现有菜单覆盖的时段。 理由：延长一小时可受理；其对人员配置、工资、水电和产能的影响按分时规则处理。 | 执行：价格 24.5，时间 +1 小时，营业窗口 10:00-23:00 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 26,106 | 287,163 | 91,104 | 33,050 | 7,425 | 06:00-00:00 | 221.9 | 127,839 | 0 | 0 | +27,744 | 665,755 | 11 | 17 | 18 | 1.03 | 1.000 | 金三角 0.97→0.97 |
| Chipotle 2000 Penn 店 | 18,930 | 283,947 | 80,635 | 13,388 | 7,254 | 10:00-23:00 | 196.4 | 119,525 | 0 | 0 | +63,145 | 786,169 | 15 | 20 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 21,803（拒 430） | 359,744 | 106,054 | 25,359 | 9,408 | 10:00-02:00 | 258.4 | 148,740 | 0 | 0 | +70,183 | 919,778 | 16.5 | 25 | 16 | 1.28 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 19,309（拒 94） | 270,328 | 74,229 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 108,615 | 0 | 0 | +62,453 | 750,606 | 14 | 18 | 14 | 1.21 | 1.000 | 金三角 0.91→0.90 |
| 达美乐 K 街店 | 4,476（拒 43） | 109,657 | 36,286 | 6,881 | 2,129 | 10:00-23:00 | 88.4 | 52,591 | 0 | 0 | +11,769 | 248,237 | 24.5 | 9 | 13 | 0.96 | 1.000 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 31，07时 79，08时 87，09时 48，10时 25，11时 50，12时 89，13时 72，14时 31，15时 22，16时 25，17时 45，18时 84，19时 78，20时 47，21时 28，22时 17，23时 13
- Chipotle 2000 Penn 店：10时 26，11时 52，12时 92，13时 75，14时 32，15时 23，16时 26，17时 46，18时 86，19时 80，20时 49，21时 29，22时 17
- Shake Shack 杜邦环岛店：00时 14，01时 9，10时 29，11时 58，12时 92(10)，13时 83，14时 35，15时 26，16时 29，17时 51，18时 92(4)，19时 90，20时 54，21时 32，22时 19，23时 15
- CAVA 康涅狄格大道店：10时 26，11时 52，12时 89(3)，13时 75，14时 32，15时 23，16时 26，17时 46，18时 86，19时 81，20时 49，21时 29，22时 17，23时 13
- 达美乐 K 街店：10时 6，11时 12，12时 21(1)，13时 18，14时 8，15时 5，16时 6，17时 11，18时 21(0)，19时 19，20时 12，21时 7，22时 4

全镇本月：五店客流合计 90,623 份，收入合计 1,310,839，净利合计 +235,295；居民预算 3,656,274，花在别处 2,345,435。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：维持$11、17名员工和06–24；无广告/投入。份数下降4.0%至26,106；销售额减少约$11,947至$287,163。成本减少约$3,011至$259,418，但工资增加$2,309至$91,104。净利减少$8,937至$27,744；现金达$665,755。口碑保持1.0；负载84.2%，无拒客。早餐租金前贡献$22,115。保留$11/17名员工/早间营业。公开报告的需求疲软和对手降价干扰价格对比；翻新回本仍未证明。
  台账 D01-3：need_more_data（M1 $30,000翻新带来的品质提升延续在1.0316，M7新投入为$0。口碑保持1.0。M7销售额$287,162.83，净利$27,744.48，低于M6的$36,681.95利润。品质持续得到观察，但这些账簿无法单独分离翻新带来的增量销售，也无法证明回本。）
  台账 D05-1：keep（M4以$11.50售出约25,521份，收入$293,496，利润$29,241.50。M5以$11售出约27,160份（+6.4%），收入$298,760，利润$32,178.59。M7以$11仍保持盈利：26,105.71份，收入$287,162.83，利润$27,744.48，负载84.2%，无拒客。保留$11作为工作价格，但不将这些对比视为对其因果收益的干净估计。）
  改写栏目 market_and_rivals：M7公开报告/M8简报：五家全部营业。Chipotle $15.50→$15，20名员工，10–23；Shake Shack $17→$16.50，25名员工，10–02；CAVA $14.50→$14，18名员工，10–24；达美乐$24.50，9名员工，10–23（从22延长）。未报告促销。我们的$11是最低价；只有我们在10点前开门。M7公开报告：Shake Shack拒客约430份，CAVA 94份，达美乐43份；对手利润不可得。经济指数0.9492→0.9397；人口/顾客当量不变；食材/包装和工资均为起始水平的103%。需求走弱、对手降价和达美乐延长营业干扰对比；对手的拒客不构成我们扩充产能的理由。
  改写栏目 tested_facts：M6→M7账簿：维持$11/17名员工/06–24，无广告/新投入。份数27,191.86→26,105.71（−4.0%）；销售额$299,110→$287,163。成本$262,429→$259,418；人手不变但工资$88,796→$91,104上涨。净利$36,681.95→$27,744.48（−$8,937）；现金$638,010→$665,754.53。负载87.7%→84.2%，无拒客。早餐租金前贡献$24,024→$22,115。M5→M6账簿：员工18→17人，份数+0.1%，工资−$5,223；利润增长大部分来自人工成本节省。M8简报：$11，17名员工，06–24，品质1.0316，口碑1.0。M7台账：暂定保留$11；这些对比无法单独分离其因果收益。
  改写栏目 standing_decisions_and_open_questions：仅为M8意向：保留$11/17名员工/06–24，不投广告，无新投入。M7账簿：早餐租金前贡献$22,115支持早间营业；84.2%负载/无拒客目前不构成扩充理由。在人手/价格测试前监测份数、各时段、工资、服务、口碑、利润和现金。M6–M7台账：暂定$11优于$11.50/$12；价格因果关系尚无结论。M7台账/M8简报：M1 $30,000翻新带来的品质提升延续在1.0316，但增量销售/回本仍未证明。M3–M4台账：广告增量效应和最初M1的价格效应尚无结论；00–06需求未经测量，并非已证实的亏损。只有月度计划才能执行变动。
- **Chipotle 2000 Penn 店** 教训：降价$15.50->$15；保留20名员工和10-23，无一次性投入。份数增长2.6%至18,930，但销售额$285,992->$283,947下降；成本$219,620->$220,802上升，其中工资$78,592->$80,635。经营/净利$66,373->$63,145下降；现金达$786,169。口碑保持1.0；负载87.22%，无拒客。更多的销量并未保住利润：暂停进一步降价，等待受控的价格测试。公开报告的需求疲软和对手降价干扰归因。新增的10:00小时仍未得到证明。
  台账 D01-2：need_more_data（M07的10-11合并时段供餐2,323.2份，收入$34,848，贡献$6,710.75，M06的贡献为$7,144.69。这无法单独分离新增10:00小时的收入或可避免成本。价格发生了变化，总工资$78,592.02->$80,635.41上涨；未进行可比的11-23试验。）
  台账 D05-1：keep（M05最初的$17->$16测试使份数15,964->17,180，收入$271,388->$274,880，经营/净利$58,724->$60,757。工资维持$78,592；口碑保持1.0，负载79.16%，无拒客。这支持保留最初的平价定价一步，但不等于宣布$16为最优，也不等于认可之后的每一次降价。M07进一步降至$15伴随利润$66,373->$63,145下降。）
  改写栏目 goals_and_constraints：M08简报：营业中；现金$786,169.20；客单价$15，20名员工，10-23；品质1.1043，口碑1.0。目标为可持续的净利和保留现金；在产能闲置期间避免新增固定成本。M07账簿：18,930份，负载87.22%，无拒客，净利$63,145；暂定保留20名员工并监测高峰。M07公开报告：工资现为初始水平的103%。新增人工、设备或常规广告之前须有增量利润证据。M08简报未规定数值化的现金底线或额外的片区规则。卡上的政策仅通过月度计划生效。
  改写栏目 market_and_rivals：M07公开报告/M08简报：五家全部营业，口碑均为1.0。麦当劳：$11，17名员工，06-00，品质1.03。Shake Shack：$17->$16.50，25名员工，10-02，品质1.28，拒客约430份。CAVA：$14.50->$14，18名员工，10-00，品质1.21，拒客约94份。达美乐：$24.50，9名员工，10-22->10-23，品质0.96，拒客约43份。对手促销/广告支出未报告。我们的$15高于品质更高的CAVA的价格；提价空间未经证明。M07报告：人口/顾客当量持平；经济指数0.9492->0.9397；食材/包装和工资均为初始水平的103%。需求走弱、对手降价和达美乐延长营业干扰归因；对手的营业窗口不能证明我们的营业时段有利可图。
  改写栏目 tested_facts：M07账簿对比M06：$15.50->$15；保留20名员工、10-23；无一次性投入。份数18,451->18,930（+2.6%）；销售额$285,992->$283,947；成本$219,620->$220,802；经营/净利$66,373->$63,145。M07台账：工资$78,592.02->$80,635.41。M07账簿：负载85.02%->87.22%，无拒客，口碑1.0；M08简报品质1.1043。M06账簿：$16->$15.50使份数增长7.4%，净利$60,757->$66,373。M05账簿/M07台账：$17->$16使份数15,964->17,180，净利$58,724->$60,757；支持那一步降价，但不支持每一次降价，也不代表最优。M07报告中的工资上涨、需求走弱和对手降价使价格效应无法单独分离。
  改写栏目 standing_decisions_and_open_questions：基于M07教训的M08意向：暂停进一步降价；暂定保留$15和20名员工；监测高峰、负载、品质和口碑。寻求受控的$15对比$15.50测试，固定人手、营业时间和支出；以净利判断，并注意市场变化。M07台账：10-11贡献$6,710.75对比M06的$7,144.69，无法单独分离10:00的收入或可避免成本；未进行11-23试验。在获得单小时证据或单独的11-23测试之前保持10-23。M01-M03账簿/台账：保留冷藏设备；$20k设备使品质1.08->1.1043，但设备和$5k广告的回本仍未证明。没有增量利润证据不添置新设备/常规广告。待解问题：人手下限、最优价格和营业时间。仅通过月度计划执行。
- **Shake Shack 杜邦环岛店** 教训：降价$17→$16.50；保留25名员工、10:00–02:00。份数增长1.7%至21,803，但销售额减少$4,782至$359,744。变动成本减少约$1,977至$148,740；工资增加约$2,688至$106,054；租金$25,359和水电$9,408不变。净利减少$5,492至$70,183；现金$919,778。口碑保持1.0；负载97.51%，拒客430份。午夜至02:00租金前贡献$2,564。在接近产能上限的情况下进一步降价缺乏吸引力；保留人手/深夜营业，调查高峰。公开报告的需求走弱和对手降价干扰价格测试。
  台账 D01-2：need_more_data（M1的$30,000设备投入使品质从1.25升至1.2816。M7品质在追加投入为$0的情况下保持1.2816，证实了品质的延续。M7净利$70,183.47对比M6的$75,675.58，期间价格和工资成本都在变化，无法单独分离设备收益，也无法证明回本。）
  改写栏目 market_and_rivals：M7公开报告/M8简报：五家全部营业。麦当劳$11，17名员工，06:00–24:00；Chipotle $15.50→$15，20名员工，10:00–23:00；CAVA $14.50→$14，18名员工，10:00–24:00；达美乐$24.50，9名员工，10:00开门，闭店延长22:00→23:00。我们的$16.50高于Chipotle/CAVA；02:00闭店仍是最晚的；麦当劳保留早餐时段。M7公开报告：CAVA/达美乐分别拒客约94/约43份；经济指数.9492→.9397，人口/顾客当量不变；食材/包装和工资均为初始水平的103%。需求走弱、对手降价和达美乐延长营业干扰我们的价格测试；对手销售额/份额和促销未披露。
  改写栏目 tested_facts：M7对比M6账簿：$17→$16.50；25名员工、10:00–02:00不变。份数21,442.66→21,803（+1.7%）；销售额$364,525.28→$359,744（−$4,782）。变动成本约$150,717→$148,740；工资约$103,366→$106,054；租金$25,359/水电$9,408持平。净利$75,675.58→$70,183.47；现金$919,777.74。负载95.33%→97.51%；拒客约293→430份；口碑1.0。M7账簿：午夜至02:00租金前贡献$2,564（M6为$2,638）。新增销量未能抵消更低的客单价和更高的工资；价格效应未能单独分离。M6台账：月度产能尚有闲置却仍有拒客，提示高峰压力；23名员工的产能20,998份本已低于M6需求。
  改写栏目 standing_decisions_and_open_questions：仅为 M8 意向——须通过月度计划执行：维持 $16.50、25 名员工及 10:00–02:00；接近产能上限时避免进一步降价。M7 账簿支持保留员工/深夜营业；深夜时段的增量销售/利润以及两名新增员工的单独回报仍未证实。下一步：检查逐小时需求/排班覆盖，并测试有针对性的高峰产能。M8 简报：营业中，品质 1.2816。M7 台账：M1 的 $30k 设备带来的品质提升在无后续投入下持续；收益/回收未能分离。M1–M3 账簿：未重复投放广告，知名度 .9743→.9670→.9619；$10k 广告活动的回收未证实。不自动进行设备/广告支出。
- **CAVA 康涅狄格大道店** 教训：客单价 $14.50→$14 下调；维持 18 名员工、10–24 及一次性投入 $0。餐数增长 3.0% 至 19,309，但销售额减少约 $1,469 至 $270,328。成本增加约 $1,291 至 $207,875，其中工资增加约 $1,881 至 $74,229；营业/净利减少 $2,760 至 $62,453。口碑维持 1.0；负载达到 90.4%，拒客 94 份。额外销量未能抵消更低的客单价和更高的成本。下一份计划倾向 $14.50；保留现有人员。公开报告的需求疲软和对手变动使价格效应无法分离。
  台账 D01-3：need_more_data（$30,000 升级带来的品质由 1.18 升至 1.2116，在 M7 新投入为 $0 的情况下得以持续；口碑维持 1.0。营业/净利为 $62,452.99，对比 M6 的 $65,212.89。持续性已确立，但在价格、工资和市场变动交织下的总体利润无法分离该升级的增量回报或回收。）
  台账 D03-1：need_more_data（M7 的 22:00–24:00 合并时段供应 917.2 份餐，产生 $12,841.22 收入，扣除 $5,159.47 食材/其他成本、$4,143.02 工资和 $1,086 水电后：租金前贡献 $2,452.73。这从整体上支持晚间后段营业，但无法单独分离 23:00–24:00，也不能证实其目标中的 300–400 份额外餐数和 $500–$1,500 增量利润。）
  台账 D05-1：keep（在 $14.50 下，M5 供应 18,784 份餐、盈利 $66,348.63，达到 18,500–19,500 份餐和 $64,000–$71,000 利润的目标。M6 维持该客单价，实现 18,745 份餐/$65,212.89 利润。M4 在 $15 下以 18,051 份餐盈利 $65,392.58。M7 的 $14 带来 19,309 份餐，但在更高工资下利润仅 $62,452.99。将 $14.50 保留为首选的常设客单价，但不主张这是仅由价格带来的因果收益；恢复该价格需要未来的计划。）
  改写栏目 market_and_rivals：M7 公开报告/M8 规划简报：五家店均营业；未列出新促销。麦当劳 $11，06–00，17 名员工；Chipotle $15.50→$15，10–23，20 名；Shake Shack $17→$16.50，10–02，25 名；达美乐 $24.50，10–22→10–23，9 名。M7 报告：Shack/达美乐分别拒客约 430/约 43 份；对手品质 1.03/1.10/1.28/0.96，口碑均为 1.0。我们的 $14 高于麦当劳、低于其他各家；各家客单价并非同口径餐品组合（M7 账簿/报告）。M7 报告：人口/顾客当量不变；经济指数 0.9492→0.9397；食材/包装与工资均为初始水平的 103%。对手降价、达美乐延长营业时间和需求疲软对我们的价格测试构成干扰（M7 教训/报告）。
  改写栏目 tested_facts：M2 账簿：在 $15.50/10–23 下员工 19→18 名；餐数 15,859→16,046，利润 $50,063→$55,748。M3 账簿：在 18 名员工/$15.50 下闭店 23→00；17,170 份餐，$63,388 利润；营业时段效应未能分离。M4/M5 账簿：$15/$14.50 分别带来 18,051/18,784 份餐，$65,393/$66,349 利润。M6 账簿：维持 $14.50/18 名/10–00，一次性投入 $0；18,745 份餐，$65,213 利润，负载 87.3%，无拒客。M7 账簿/教训：$14，员工/营业时段不变/一次性投入 $0；19,309 份餐（+3.0%），销售额 $270,328（-$1,469），成本 $207,875（+$1,291），工资 $74,229（+$1,881）；营业/净利 $62,453（-$2,760），负载 90.4%，拒客约 94 份，口碑 1.0。额外销量未能弥补更低客单价/更高成本；价格效应未能分离。
  改写栏目 standing_decisions_and_open_questions：M8 意向（M7 教训/台账）：恢复首选的 $14.50；保留 18 名员工/10–00，一次性投入 $0。只有月度计划才能实施；当前客单价为 $14。M8 官方状态：营业中，品质 1.2116，口碑 1.0，现金 $750,606.26。M7 台账：22–24 供应 917.2 份餐，销售额 $12,841.22，租金前贡献 $2,452.73；23–24 目标中的 300–400 份额外餐数/$500–$1,500 增量利润仍未证实。在变动营业时段/人员前，先获取逐小时销售额、高峰排队和增量人工/水电数据；总体负载不等于高峰余量（M7 教训；M6 工作卡）。M7 台账：$30,000 升级带来的品质持续，回报/回收未能分离。10 点开门（M3 台账）与广告利润（M1–3 账簿/台账）仍未能分离。
- **达美乐 K 街店** 教训：在 $24.50 和 9 名员工下将闭店时间 22:00→23:00 延长。餐数下降 0.5% 至 4,475.78；销售额减少 $584.19 至 $109,656.67。变动成本减少 $280.18 至 $52,591.33；工资增加 $2,130.94 至 $36,285.94；水电 $2,129.40，租金 $6,881。营业/净利减少 $2,598.75 至 $11,769。口碑 1.0/品质 0.9577 维持；负载由 98.61% 回落至 93.5%，拒客 103.42→43.42。22:00–23:00 这一小时的租金前贡献为 $164.71：暂定保留，但这并不证明增量利润。价格问题仍未解决。
  台账 D04-1：need_more_data（最初的 $25.50→$24.50 降价与 M4 餐数 4,507.46→4,793.08、利润 $13,753.88→$14,690.03 的上升同时出现，当时人员/营业时段未变。此后的结果仍好坏参半。M7 餐数 4,499.63→4,475.78 下降；收入减变动成本由 $57,369.35 降至 $57,065.34；利润由 $14,367.75 降至 $11,769。口碑维持 1.0，拒客 103.42→43.42 减少，但营业时段有变，工资增加 $2,130.94。另外，公开报告描述了需求走弱和对手降价。这些观察无法分离更低客单价的效应，也不能证明恢复原价会改善利润。）
  改写栏目 market_and_rivals：M7 公开报告/简报：五家店均营业。麦当劳/金三角 $11，17 名员工，06:00–00:00；Chipotle/雾谷 $15.50→$15，20 名员工，10:00–23:00；Shake Shack/杜邦环岛 $17→$16.50，25 名员工，10:00–02:00；CAVA/杜邦环岛 $14.50→$14，18 名员工，10:00–00:00。对手品质 1.03/1.10/1.28/1.21，对比我们的 0.9577（M7 账簿）：在 $24.50 下我们仍是价格最高、品质最低的一家，并非经证实的溢价。M7 报告：Shake/CAVA 拒客约 430/约 94 份；人口/顾客当量持平；经济指数 0.9492→0.9397；食材/包装与工资均为初始水平的 103%。对手降价和经济走弱干扰我们的价格测试；对手的营业时段/排队并不证明扩张有利可图。
  改写栏目 tested_facts：M7 账簿对比 M6：维持 $24.50/9 名员工；闭店 22:00→23:00 延长，10:00 开门。餐数 4,499.63→4,475.78（-0.5%）；销售额 $110,240.86→$109,656.67；变动成本 $52,871.51→$52,591.33；贡献 $57,369.35→$57,065.34（M7 台账 D04-1）。工资 $34,155→$36,285.94；水电 $2,129.40，租金 $6,881；营业/净利 $14,367.75→$11,769（-$2,598.75）；现金 $248,236.76。品质 0.9577/口碑 1.0 维持；负载 98.61%→93.5%，拒客 103.42→43.42。M7 账簿/教训：延长的一小时租金前贡献 $164.71，并非经证实的增量利润。M6 账簿：员工 10→9 裁减尽管餐数减少仍使利润增加 $2,038.23。M7 的营业时段和工资率变动使价格无法得出清晰裁定（M7 台账/报告）。
  改写栏目 standing_decisions_and_open_questions：M8 简报/状态：计划暂定保留 $24.50、9 名员工、10:00–23:00；保留调度柜。仅通过月度计划执行。M7 账簿/教训：延长一小时的租金前贡献 $164.71 并不证明相对 22:00 闭店有增量利润。将逐小时贡献与额外工资/水电及总利润比较；在进一步裁员或扩张前先诊断高峰流失（M7 账簿：负载 93.5%，拒客 43.42）。价格仍是待解问题（M7 台账 D04-1）：M4 降价与收益改善同时出现，后续结果好坏参半；M7 营业时段/工资在对手降价和需求走弱之际发生变动。$24.50 的最优性与恢复 $25.50 均未得到确立。不自动投放广告/资本支出：M1 账簿的知名度/品质提升并未证明增量销售或调度柜回收。

### 第 8 月

**环境调控**（裁判依据当月简报设定）

- 简报：August 2025（2025-08）
- 全区景气乘数 0.97（景气指数 0.9397 → 0.9115）：进一步的就业流失、信心疲软以及8月11日安全管控行动之后全市范围的谨慎情绪，压过了天气的改善。正餐堂食客流短暂的同比下滑不等于快餐的月度下滑。
- 杜邦环岛：需求乘数 0.99，人口变化 +0：针对8月16–17日杜邦至白宫路线沿线的抗议干扰做小幅额外扣减；此前的游客提振已经冲回。
- 雾谷（GWU）：需求乘数 1.06，人口变化 +0：8月18–24日新生入住和8月25日起开学，部分扭转了校园暑期的下调。重新开业的校园竞争抑制了回升；既有的就业和施工影响不再重复。
- 法拉格特广场：需求乘数 0.98，人口变化 +0：本地对白宫附近安全管控干扰的额外暴露，使需求在全区域效应之外小幅下降；七月办公区人流低谷的下调不再重复。
- 成本指数：食材包装 1.04，工资 1.026（environment_model）：因八月额外的关税压力，食材与包装成本相对一月从1.03升至1.04，但不把大宗商品的同比涨幅当作月度变动套用。七月的工资水平延续。
- 裁判公告：八月全区域快餐需求设为比七月低3%。进一步的就业流失、信心疲软和市中心的安全管控干扰，压过了更凉爽干燥的天气。报告中正餐堂食客流的下滑不直接套用到快餐或整个月份。杜邦环岛因抗议相关干扰再降1%；法拉格特广场因更靠近白宫、暴露度更高再降2%。雾谷上升6%，新生入住和开学部分扭转了暑期低谷；重新开业的校园竞争者抑制了这一回升。金三角和西端本地不变。既有的办公、就业和施工影响不再重复施加。地铁客流的同比增长不等于月度增长。校园返校计入需求而非迁移，因此人口流动保持为零。因新的关税压力，食材与包装成本相对一月升至1.04；工资保持在1.026。所有方案均可受理。麦当劳减员一人；其他门店的人员配置和所有营业时间保持不变。价格变动不额外获得促销加成。不添加未申请的全国连锁价格变动和优惠。分时产能、拒客和口碑规则继续适用。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 减少1名全职当量员工，将人手从17人减至16人，作为进一步的工资效率测试。维持$11.00的客单价和每日06:00–24:00的营业窗口。本月不进行一次性投入，也不做其他变动。 | 价格 11，裁员 1，开门 06:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：$11客单价在$5–60之内；减少一人后剩16名员工，在4–60之内。保留的06:00–24:00营业窗口共18小时，在该业态24小时上限之内，且所有时段均有供应。未申请支出或其他变动。 理由：减少一人符合人员配置限额；分时产能规则仍然适用。价格和营业窗口保持不变。 | 执行：价格 11，员工 -1 |
| Chipotle 2000 Penn 店 | 将客单价从$15.00上调至$15.50，作为对七月降价的为期一个月的反向测试。保留全部20名员工和每日10:00至23:00的营业时间。 | 价格 15.5，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$15.50客单价在$5–60之内；保留20名员工满足人员配置限额。保留的10:00–23:00营业窗口共13小时，在该业态18小时上限之内，且使用的均为有供应的时段。未申请支出。 理由：所申请的提价在限额之内；人员配置和现有营业窗口保持不变。 | 执行：价格 15.5 |
| Shake Shack 杜邦环岛店 | 按兵不动（hold） | 无 | 退回 1 次（广告有名无金额），改了参数后送审 | 通过 | 审核：按兵不动的方案可受理。现有的$16.50价格、25名员工和10:00–02:00营业窗口仍在目录限额之内；每天16小时低于该业态20小时的上限。未申请投入、促销或全国性提价。 理由：维持当前设置可受理；未申请任何变动或支出。 | 执行：无效果（持有） |
| CAVA 康涅狄格大道店 | 将客单价从$14.00恢复至$14.50。保留全部18名全职当量员工，招聘0人。每日营业时间维持10:00至24:00。保留已安装的设备，本月不进行新的一次性投入。 | 价格 14.5，招人 0，开门 10:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：$14.50客单价在$5–60之内；保留18名员工、零招聘满足人员配置限额。保留的10:00–24:00营业窗口共14小时，在该业态16小时上限之内，且使用的均为有供应的时段。保留已安装的设备不产生新的投入效应。 理由：提价在限额之内。保留现有设备而无新支出，不会获得额外的品质效应。 | 执行：价格 14.5 |
| 达美乐 K 街店 | 通过对外送和外带的现有菜单组合重新定价，将客单价从$24.50降至$23.50。保留全部九名员工，每日营业时间维持10:00至23:00。 | 价格 23.5，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$23.50客单价在$5–60之内；保留9名员工满足人员配置限额。保留的10:00–23:00营业窗口共13小时，在该业态18小时上限之内。对现有套餐组合重新定价不改变菜单或外送业态，也不另获促销加成。 理由：对现有套餐组合重新定价作为价格变动可受理，不附加额外促销，也不添加未申请的全国性优惠。 | 执行：价格 23.5 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 25,534 | 280,872 | 85,745 | 33,050 | 7,425 | 06:00-00:00 | 208.9 | 125,898 | 0 | 0 | +28,754 | 694,508 | 11 | 16 | 18 | 1.03 | 1.000 | 金三角 0.97→0.97 |
| Chipotle 2000 Penn 店 | 17,461 | 270,643 | 80,635 | 13,388 | 7,254 | 10:00-23:00 | 196.4 | 114,731 | 0 | 0 | +54,635 | 840,804 | 15.5 | 20 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 21,441（拒 300） | 353,777 | 106,054 | 25,359 | 9,408 | 10:00-02:00 | 258.4 | 147,270 | 0 | 0 | +65,686 | 985,464 | 16.5 | 25 | 16 | 1.28 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 17,470 | 253,318 | 74,229 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 102,523 | 0 | 0 | +51,535 | 802,141 | 14.5 | 18 | 14 | 1.21 | 1.000 | 金三角 0.90→0.90 |
| 达美乐 K 街店 | 4,741（拒 160） | 111,419 | 36,286 | 6,881 | 2,129 | 10:00-23:00 | 88.4 | 53,793 | 0 | 0 | +12,330 | 260,567 | 23.5 | 9 | 13 | 0.96 | 0.999 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 30，07时 77，08时 85，09时 47，10时 25，11时 49，12时 87，13时 71，14时 30，15时 22，16时 25，17时 44，18时 82，19时 76，20时 46，21时 27，22时 16，23时 13
- Chipotle 2000 Penn 店：10时 24，11时 48，12时 85，13时 69，14时 29，15时 21，16时 24，17时 42，18时 79，19时 74，20时 45，21时 26，22时 16
- Shake Shack 杜邦环岛店：00时 13，01时 9，10时 28，11时 56，12时 92(8)，13时 81，14时 34，15时 25，16时 28，17时 50，18时 92(2)，19时 88，20时 53，21时 31，22时 19，23时 14
- CAVA 康涅狄格大道店：10时 23，11时 47，12时 83，13时 67，14时 29，15时 21，16时 23，17时 41，18时 78，19时 73，20时 44，21时 26，22时 16，23时 12
- 达美乐 K 街店：10时 7，11时 13，12时 21(3)，13时 19，14时 8，15时 6，16时 7，17时 12，18时 21(2)，19时 21(0)，20时 13，21时 7，22时 4

全镇本月：五店客流合计 86,647 份，收入合计 1,270,030，净利合计 +212,939；居民预算 3,570,518，花在别处 2,300,489。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：员工 17→16 裁减；维持 $11/06–24，无广告/投入。餐数下降 2.2% 至 25,534；销售额 $280,872（−$6,291）。成本减少 $7,300 至 $252,118，其中工资 $85,745（约 −$5,359）。营业/净利增加 $1,009 至 $28,754；现金 $694,508。口碑维持 1.0；负载由 84.2% 升至 87.5%，无拒客。早餐租金前贡献 $21,933。暂定保留 16 名员工、$11 和早间营业时段；公开报告的需求和对手变动使清晰的因果归因无法成立。
  台账 D01-3：need_more_data（M1 $30,000 翻新带来的品质提升维持在 1.0316，M8 新投入为 $0；口碑维持 1.0。M8 收入 $280,871.51，营业/净利 $28,753.52。这些账簿显示品质得以维持，但无法分离翻新带来的增量销售，也不能证实回收。）
  台账 D06-1：keep（M5→M6 的员工 18→17 裁减与工资减少约 $5,223 至 $88,796、餐数 27,160→27,192 上升以及净利 $32,178.59→$36,681.95 增长同时出现，且无拒客或口碑损失。M8 另行减至 16 名后，工资 $85,745.14，负载 87.5%，零拒客，口碑 1.0。保留第一次裁减；当前 16 人的水平仍属暂定，需求/对手变动限制了因果归因。）
  改写栏目 market_and_rivals：M8 公开报告/M9 简报：五家店均营业。Chipotle $15→$15.50，20 名员工，10–23；Shake Shack $16.50，25 名员工，10–02；CAVA $14→$14.50，18 名员工，10–24；达美乐 $24.50→$23.50，9 名员工，10–23。未报告促销。我们的 $11 仍是最低价；只有我们在 10 点前开门（M9 简报）。M8 公开报告：Shake Shack 拒客约 300 份，达美乐约 160 份；CAVA 未报告拒客。经济指数 0.9397→0.9115；人口/顾客当量不变；食材/包装为起始水平的 104%，工资为 103%。需求走弱和对手涨跌不一的价格变动干扰我们的人员配置比较；仅凭对手的拒客不足以支持我们扩大产能。
  改写栏目 tested_facts：M7→M8 账簿：员工 17→16 裁减；维持 $11/06–24，停投广告，无投入。餐数 26,106→25,534（−2.2%）；销售额 $287,163→$280,872。成本 $259,418→$252,118；工资 $91,104→$85,745。营业/净利 $27,744.48→$28,753.52（+$1,009）；现金 $665,754.53→$694,508.05。负载 84.2%→87.5%，零拒客，口碑 1.0；早餐租金前贡献 $22,115→$21,933。M8 台账：M5→M6 的 18→17 裁减与工资 −$5,223、餐数 27,160→27,192、利润 $32,178.59→$36,681.95 同时出现，无拒客/口碑损失；保留该次裁减，但 16 名仍属暂定。M8 公开报告的需求走弱和对手变动使清晰的因果归因无法成立。
  改写栏目 standing_decisions_and_open_questions：M9 意向（M8 账簿/M9 简报）：暂定保留 16 名员工、$11/06–24，停投广告，无新投入。M8 账簿：早餐租金前贡献 $21,933 支持早间营业；负载 87.5%/零拒客，目前不构成扩张理由。在进一步人员/价格测试前，监测餐数/时段、工资、负载、服务、口碑、利润和现金。M6–M7 台账：$11 暂定优于 $11.50/$12；价格的因果收益未解决。M8 台账/M9 简报：M1 $30,000 翻新的品质提升维持在 1.0316；增量销售/回收未证实。M3–M4 台账：广告增量效果和最初 M1 价格效应未解决；00–06 需求未经测量，并非经证实的亏损。只有月度计划才执行变动。
- **Chipotle 2000 Penn 店** 教训：客单价 $15->$15.50 上调；维持 20 名员工和 10-23，无一次性投入。餐数下降 7.8% 至 17,461；销售额 $283,947->$270,643；成本 $220,802->$216,009，工资维持 $80,635 不变。营业/净利 $63,145->$54,635 下降；现金达到 $840,804。口碑维持 1.0；负载 80.45%，无拒客。此次回调并未改善利润；公开报告的需求疲软、投入成本上涨和对手变动干扰归因。基于六月的证据保留 $15.50 而非 $16，但不视为经证实的最优值。新增的 10:00 这一小时仍未证实。
  台账 D01-2：need_more_data（M08 的 10-11 两小时合并时段供应 2,142.9 份餐，产生 $33,215.26 收入，贡献 $5,666.31，对比 M07 的 $6,710.75 贡献。这些数字无法分离新增 10:00 这一小时的收入或可避免成本。没有可比的 11-23 试验；价格也同时变动。需获取单独小时的证据，或另行测试更短的营业窗口。）
  台账 D06-1：keep（M06 的 $16->$15.50 降价与餐数 17,180->18,451（+7.4%）、收入 $274,880->$285,992 和营业/净利 $60,757->$66,373 的上升同时出现，且未增加员工或营业时段。M08 在 $15.50 下盈利 $54,634.76，无拒客，口碑 1.0。保留从 $16 的下调，同时认识到 M08 利润低于七月在 $15 下的 $63,145。公开报告的需求和投入成本变动使两组比较都不能视为单独的价格效应；$15.50 并未确立为最优。）
  改写栏目 goals_and_constraints：M09 官方状态/简报：营业中；现金 $840,803.96；客单价 $15.50，20 名员工，10-23；品质 1.1043，口碑 1.0。目标是可持续的净利和现金保全；在产能有闲置时避免增加固定成本。M08 账簿：17,461 份餐，负载 80.45%，无拒客，净利 $54,634.76，对比 M07 的 $63,145。人员配置保持暂定，视高峰/品质证据而定。M08 公开报告：食材/包装为初始成本的 104%，工资为 103%。额外人工、设备或持续广告均需增量利润证据。M09 简报未提供数值化的现金下限或额外的片区规则。工作卡的修改不执行决策；只有月度计划才执行。
  改写栏目 market_and_rivals：M08 公开报告/M09 简报：五家店均营业。麦当劳 $11，员工 17->16，06-00，品质 1.03；Shake Shack $16.50，25 名员工，10-02，品质 1.28，拒客约 300 份；CAVA $14->$14.50，18 名员工，10-00，品质 1.21；达美乐 $24.50->$23.50，9 名员工，10-23，品质 0.96，拒客约 160 份。Shake：无新支出；其他各家的广告/促销未报告。我们的 $15.50 高于品质更高的 CAVA 的价格；提价空间未证实。M08 报告：人口/顾客当量持平；经济指数 0.9397->0.9115；食材/包装为初始水平的 104%，工资为 103%。需求疲软、投入成本上涨和对手变动干扰我们的价格结果；对手的营业窗口并不证明我们的营业窗口有利可图。
  改写栏目 tested_facts：M08 对比 M07 账簿：$15->$15.50；维持 20 名员工、10-23，无一次性投入。餐数 18,930->17,461（-7.8%）；销售额 $283,947->$270,643；成本 $220,802->$216,009；工资 $80,635 不变；营业/净利 $63,145->$54,635。负载 87.22%->80.45%，无拒客，口碑 1.0。回调并未改善利润。M06 账簿/M08 台账：$16->$15.50 与餐数 17,180->18,451（+7.4%）、销售额 $274,880->$285,992、净利 $60,757->$66,373 同时出现；未增加员工/营业时段。M05 账簿/M07 台账：$17->$16 与餐数 15,964->17,180、净利 $58,724->$60,757 同时出现。M08 公开报告的需求疲软、投入成本上涨和对手变动使价格效应无法分离；未证实任何最优值。
  改写栏目 standing_decisions_and_open_questions：基于 M08 账簿/台账的 M09 意向：基于 M06 证据保留 $15.50 而非 $16，但不视为经证实的最优值；暂定保留 20 名员工和 10-23。监测高峰负载、品质和口碑。任何 $15/$15.50 的重测都应固定员工/营业时段/支出，并跟踪市场变动。M08 台账：10-11 合并贡献 $5,666.31，对比 M07 的 $6,710.75，无法分离 10:00 的收入或可避免成本；没有 11-23 试验。需获取单独小时的数据，或另行测试 11-23。M01-M03 账簿/台账：保留冷藏设备；$20k 设备使品质 1.08->1.1043；设备和 $5k 广告的回收仍未证实。待解问题：人员下限、最佳价格/营业时段。仅通过月度计划执行。
- **Shake Shack 杜邦环岛店** 教训：维持 $16.50、25 名员工和 10:00–02:00；无新支出。餐数下降 1.7% 至 21,441；销售额 $353,777（-$5,967）。变动成本减少约 $1,470 至 $147,270；工资 $106,054、租金 $25,359 和水电 $9,408 维持不变。净利 $65,686（-$4,497）。口碑维持 1.0；负载 95.35%，拒客 300 份。午夜–02:00 的租金前贡献 $2,348。保留员工/深夜营业，避免进一步降价，并检查高峰产能。公开报告的需求走弱和对手变动干扰比较；设备回收仍未证实。
  台账 D01-2：need_more_data（M1 的 $30,000 设备投入使品质由 1.25 升至 1.2816。M8 品质维持 1.2816，追加投入为 $0，口碑 1.0。这确认了持续性，但 M8 净利 $65,686.29 对比 M7 的 $70,183.47，无法分离设备收益或证实回收。）
  台账 D06-1：keep（$18→$17 的下调达到了最初目标：M6 售出 21,442.66 份餐、盈利 $75,675.58，对比 M5 在 $18 下的约 19,039 份餐和 $63,838.83——利润增加 $11,836.75。口碑维持 1.0。随后的 $16.50 各月分别盈利 $70,183.47 和 $65,686.29。继续支持最初的下调，但不主张这是单独的价格效应，也不自动撤回之后的 $16.50 测试。）
  改写栏目 market_and_rivals：M8 公开报告/M9 简报：五家店均营业。麦当劳 $11，员工 17→16，06:00–24:00；Chipotle $15→$15.50，20 名员工，10:00–23:00；CAVA $14→$14.50，18 名员工，10:00–24:00；达美乐 $24.50→$23.50，9 名员工，10:00–23:00。我们的 $16.50 仍高于 Chipotle/CAVA；02:00 闭店是最晚的；麦当劳保留早餐营业时段。M8 公开报告：达美乐拒客约 160 份；经济指数 .9397→.9115，人口/顾客当量不变；食材/包装为初始水平的 104%，工资为 103%。需求走弱和对手的重新定价/人员变动干扰比较；对手的销售额/份额和促销未披露。
  改写栏目 tested_facts：M8 对比 M7 账簿：维持 $16.50、25 名员工、10:00–02:00；无新支出。餐数 21,803→21,441（−1.7%）；销售额 $359,744→$353,777（−$5,967）。变动成本约 $148,740→$147,270；工资 $106,054、租金 $25,359、水电 $9,408 持平。净利 $70,183.47→$65,686.29（−$4,497.18）。M9 简报：现金 $985,464.03。M8 对比 M7 账簿：负载 97.51%→95.35%；拒客约 430→300 份；口碑 1.0。午夜–02:00 租金前贡献 $2,348，对比 M7 的 $2,564。M8 公开报告确认尽管月度产能有闲置仍有约 300 份拒客：应检查高峰，而非只看平均值。价格不变下的销量下降无法分离价格效应。
  改写栏目 standing_decisions_and_open_questions：仅为 M9 意向——须通过月度计划执行：保留 $16.50、25 名员工和 10:00–02:00；避免进一步降价；在进行有针对性的高峰产能测试前先检查逐小时需求/排班覆盖。M8 账簿支持保留员工/深夜营业，但不支持新增员工或延长营业时段有单独回报。M8 台账：M6 的 $18→$17 降价使餐数由约 19,039 升至 21,442.66、净利由 $63,838.83 升至 $75,675.58（对比 M5）；支持该次降价，但没有因果确定性，也不自动撤回 $16.50。M9 简报：营业中，品质 1.2816。M8 台账：M1 $30k 设备带来的提升持续；收益/回收未证实。M1–M3 账簿：未重复投放广告，知名度 .9743→.9670→.9619；$10k 广告活动的回收未解决。不自动进行设备/广告支出。
- **CAVA 康涅狄格大道店** 教训：客单价 $14→$14.50 恢复；维持 18 名员工、10–24 及一次性投入 $0。餐数下降 9.5% 至 17,470；销售额减少约 $17,010 至 $253,318。成本减少约 $6,092 至 $201,783；工资维持 $74,229。营业/净利减少 $10,918 至 $51,535；现金达到 $802,141。口碑维持 1.0；负载 81.4%，无拒客。$14.50 保持暂定：公开报告的需求疲软和对手变动干扰价格归因。晚间后段 $1,900 的贡献仍不能证实新增的午夜一小时有利可图。
  台账 D01-3：need_more_data（$30,000 升级带来的品质由 1.18 升至 1.2116，在新投入为 $0 的情况下持续至 M8；口碑维持 1.0。营业/净利由 M7 的 $62,452.99 降至 $51,535.13。品质的持续性已确立，但在价格、成本和市场变动交织下的总体利润无法分离该升级的增量回报或回收。）
  台账 D03-1：need_more_data（M8 的 22:00–24:00 合并时段供应 825.9 份餐，产生 $11,975.55 收入，扣除 $4,846.74 食材/其他成本、$4,143.02 工资和 $1,086 水电后：租金前贡献 $1,899.79，对比 M7 的 $2,452.73。这从整体上支持晚间后段营业，但无法单独分离 23:00–24:00，也不能证实其目标中的 300–400 份额外餐数和 $500–$1,500 每月增量利润。）
  改写栏目 market_and_rivals：M8 公开报告/M9 简报：五家店均营业；未列出新促销。麦当劳 $11，06–00，员工 17→16；Chipotle $15→$15.50，10–23，20 名；Shake Shack $16.50，10–02，25 名；达美乐 $24.50→$23.50，10–23，9 名。M8 报告：Shack/达美乐分别拒客约 300/约 160 份；对手品质 1.03/1.10/1.28/0.96，口碑 1/1/1/0.999。我们的 $14.50 高于麦当劳/低于其他各家，并非同口径餐品组合（M8 账簿/报告）。M8 报告：人口/顾客当量持平；经济指数 0.9397→0.9115；食材/包装为初始水平的 104%，工资为 103%。需求疲软和对手的价格/人员变动干扰我们的价格比较（M8 教训/报告）。
  改写栏目 tested_facts：M2 账簿：在 $15.50/10–23 下员工 19→18 名；餐数 15,859→16,046，利润 $50,063→$55,748。M3 账簿：闭店 23→00；17,170 份餐/$63,388 利润，效应未能分离。M4/M5 账簿：$15/$14.50；18,051/18,784 份餐，$65,393/$66,349 利润。M6 账簿：$14.50/18 名/10–00；18,745 份餐/$65,213 利润，负载 87.3%，无拒客。M7→M8 账簿/教训：$14→$14.50；维持 18 名员工/10–00/一次性投入 $0。餐数 19,309→17,470（-9.5%）；销售额 $270,328→$253,318；成本 $207,875→$201,783；工资维持 $74,229；营业/净利 $62,453→$51,535。M8 账簿：负载 81.4%，无拒客，口碑 1.0。M7 降价和 M8 回调都削减了利润；价格效应未能分离（M8 教训/报告）。
  改写栏目 standing_decisions_and_open_questions：M9 意向（M8 教训）：暂定保留 $14.50、18 名员工/10–00、一次性投入 $0；只有月度计划才能实施决策。M9 官方状态/简报：营业中，品质 1.2116，口碑 1.0，现金 $802,141.39。M8 台账：22–24 供应 825.9 份餐/销售额 $11,975.55/租金前贡献 $1,899.79（M7 为 $2,452.73）；这无法单独分离 23–24 或其目标中的 300–400 份额外餐数/$500–$1,500 每月增量利润。在变动营业时段/人员前，先获取逐小时销售额、高峰排队和增量人工/水电数据；总体负载不等于高峰余量（M8 教训/账簿）。M8 台账：$30,000 升级带来的品质持续；回报/回收未能分离。10 点开门与广告回报仍未能分离（M3 台账；M1–3 账簿/台账）。
- **达美乐 K 街店** 教训：客单价 $24.50→$23.50 下调；维持 9 名员工和 10:00–23:00。餐数增长 5.9% 至 4,741.25；销售额 +$1,762.69 至 $111,419.36。变动成本 +$1,201.94 至 $53,793.27；工资 $36,285.94、租金 $6,881 和水电 $2,129.40 维持不变。营业/净利 +$560.75 至 $12,329.75；现金 $260,566.51。品质维持 0.9577；口碑 1→0.999，负载 101.4%，拒客 43.42→159.65。保留九名员工，监测高峰压力，暂定保留 $23.50；销售额的增长无法分离价格效应。
  台账 D04-1：need_more_data（最初的 $25.50→$24.50 降价与 M4 餐数 4,507.46→4,793.08、利润 $13,753.88→$14,690.03 的上升同时出现，当时人员/营业时段未变，但此后的结果好坏参半。M8 再次将价格调整至 $23.50：餐数 4,475.78→4,741.25 上升，收入减变动成本 $57,065.34→$57,626.09，利润 $11,769→$12,329.75。这支持继续进行价格测试，而非对 $24.50 作出清晰裁定。另外，公开报告描述了整体需求走弱、校园复苏和两家对手提价。）
  台账 D06-1：keep（M6 的裁员节省了 $3,795 工资，并在销售额下降的情况下使利润增加 $2,038.23。M8 保留九名员工：工资 $36,285.94，利润 $12,329.75。按当前每份餐约 $12.15 的平均收入减变动成本计算，挽回全部 159.65 份观察到的拒客，在额外人工前约可贡献 $1,940，低于已证实的每月工资节省。在观察到的需求水平下保留九名员工，但不再进一步裁员：负载达到 101.4%，口碑由 1.000 下滑至 0.999。）
  改写栏目 market_and_rivals：M8 公开报告/简报：5 家店均营业。麦当劳：$11，员工 17→16，06:00–00:00；Chipotle：$15→$15.50，20 名员工，10:00–23:00；Shake Shack：$16.50，25 名员工，10:00–02:00；CAVA：$14→$14.50，18 名员工，10:00–00:00。对手品质 1.03/1.10/1.28/1.21，对比我们的 0.9577（M8 账簿）：我们的 $23.50 仍是最高客单价、最低品质，并非经证实的溢价。M8 报告：Shake 拒客约 300 份；人口/顾客当量持平；经济指数 0.9397→0.9115；食材/包装为初始水平的 104%，工资为 103%。需求走弱和两家对手提价干扰我们的价格测试（M8 台账 D04-1）；对手的排队/营业时段不能证明扩张有利可图。
  改写栏目 tested_facts：M8 账簿对比 M7：客单价 $24.50→$23.50 下调；维持 9 名员工、10:00–23:00。餐数 4,475.78→4,741.25（+5.9%）；销售额 $109,656.67→$111,419.36；变动成本 $52,591.33→$53,793.27；贡献 $57,065.34→$57,626.09（M8 台账 D04-1）。工资 $36,285.94、租金 $6,881、水电 $2,129.40 维持不变。营业/净利 $11,769→$12,329.75（+$560.75）；现金 $260,566.51。品质维持 0.9577；口碑 1→0.999；负载 93.5%→101.4%，拒客 43.42→159.65。M6 账簿/M8 台账 D06-1：员工 10→9 节省工资 $3,795，使利润增加 $2,038.23。M7 账簿/教训：23:00 闭店的 $164.71 租金前贡献并非经证实的增量利润。
  改写栏目 standing_decisions_and_open_questions：M9 意向（M9 状态/M8 教训）：暂定保留 $23.50、9 名员工和 10:00–23:00；保留调度柜。仅通过月度计划执行。M8 台账 D06-1：全部 159.65 份拒客按每份约 $12.15 贡献计算，在人工前仅约 $1,940，低于 M6 的 $3,795 工资节省；保留九名员工，不再进一步裁员。监测高峰、排队和口碑（M8 账簿：负载 101.4%，口碑 0.999）。M8 台账 D04-1：销售额/利润的增长支持价格测试，但不支持价格因果关系或 $23.50/$24.50 为最优。M7 账簿/教训：在延长营业时段前，将晚间时段贡献与额外工资/水电及总利润比较。不自动投放广告/资本支出：M1 账簿未能证实增量销售或调度柜回收。

### 第 9 月

**环境调控**（裁判依据当月简报设定）

- 简报：September 2025（2025-09）
- 全区景气乘数 0.995（景气指数 0.9115 → 0.9069）：餐饮月度销售持平、餐价轻微上涨加上脆弱的信心，支持实际需求的小幅下调。持续存在的安全管控和联邦就业影响不再重复施加；客流和地铁的同比比较不等于月度变化。
- 杜邦环岛：需求乘数 0.98，人口变化 +0：9月23日开始的环岛加盖工程和通行调整使本月需求小幅下降。9月29日的咖啡店关闭对月度影响微乎其微。既有的安全管控影响不再重复。
- 金三角：需求乘数 1.01，人口变化 +0：暑期过后办公区的温和回升部分扭转了假期低谷。此前施加的施工和就业影响仍已计入；未确立持久的人口变化。
- 雾谷（GWU）：需求乘数 1.04，人口变化 +0：整月的秋季学期在八月校园部分返校的基础上进一步增加需求。大学裁员和9月27–28日的地铁中断抑制了回升；到校人数变化计入需求，而非迁移。
- 法拉格特广场：需求乘数 1.01，人口变化 +0：暑期过后的办公活动小幅扭转了假期低谷。持续的安全管控限制和联邦就业疲软不再第二次施加。
- 成本指数：食材包装 1.04，工资 1.026（environment_model）：保留八月相对一月的成本水平。大宗商品的同比比较和消费端餐价通胀不足以确立又一次月度食材投入成本上涨；未报告新的法定工资变动。
- 裁判公告：九月全区域需求回落0.5%：餐饮月度销售持平、餐价略有上涨以及脆弱的信心，显示出轻微的潜在疲软。既有的联邦裁员和安全管控影响不再重复施加。金三角和法拉格特广场随着暑期办公区人流低谷缓解，各回升1%。雾谷因整月开学增长4%，但受大学裁员和周末短暂的地铁中断所抑制。杜邦环岛因9月23日开始的施工下降2%；咖啡店关闭来得太晚，不足以实质性地抵消这一影响。西端本地不变。地铁客流的同比增长不视为月度增长。人口流动保持为零，因为未确立片区就餐人口的持久变化。食材成本相对一月保持在1.04，工资保持在1.026；价格的同比比较不足以确立又一次月度上涨。所有方案均可受理。Chipotle和CAVA下调客单价；Shake Shack裁减一个岗位。其他门店的人员配置和所有营业窗口保持不变。降价不额外获得促销加成，全国性促销或新菜上市不添加到本地方案中。分时产能和口碑规则继续适用。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 维持$11.00的客单价，保留全部16名员工，招聘0人，裁员0人，继续每日06:00至24:00营业。本月不进行一次性投入，也不做其他变动。 | 价格 11，招人 0，裁员 0，开门 06:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：$11客单价在$5–$60之内；保留16名员工在4–60之内；06:00–24:00共18小时，低于24小时业态上限。其菜单覆盖整个营业窗口。未申请支出或其他变动。 理由：现有价格、人员配置和营业窗口可受理；未申请新支出或额外效应。 | 执行：价格 11 |
| Chipotle 2000 Penn 店 | 将客单价从$15.50降至$15.00，进行为期一个月的平价定价复测。保留全部20名员工、每日10:00至23:00的营业时间和现有设备。不进行新的一次性投入。 | 价格 15，开门 10:00，关门 23:00 | - | 通过 | 审核：所有措施均可受理：$15客单价在$5–$60之内；保留20名员工在4–60之内；10:00–23:00共13小时，低于18小时业态上限，且在有供应的时段之内。现有设备予以保留，没有新的投入。价格复测未单独申请促销。 理由：更低的客单价可受理；定价复测不另获促销加成。 | 执行：价格 15 |
| Shake Shack 杜邦环岛店 | 裁减1名全职当量员工，将人手从25人减至24人，作为一次有节制的人工成本测试。客单价维持在$16.50，继续每日从10:00营业至次日02:00。本月不做其他变动。 | 价格 16.5，裁员 1，开门 10:00，关门 02:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：裁减一人在每月五人的限额之内，剩余24名员工，在4–60之内。$16.50客单价在$5–$60之内。跨夜的10:00–02:00营业窗口共16小时，低于20小时上限；其菜单覆盖这些时段。未申请其他变动。 理由：减少一人在限额之内；分时产能、拒客和口碑仍由实际需求决定。 | 执行：价格 16.5，员工 -1 |
| CAVA 康涅狄格大道店 | 将客单价从$14.50降至$14.00，重新测试平价定价。保留全部18名全职当量员工，招聘0人。每日营业时间维持10:00至24:00。保留已安装的设备，本月不进行新的一次性投入。 | 价格 14，招人 0，开门 10:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：$14客单价在$5–$60之内；保留18名员工在4–60之内；10:00–24:00共14小时，低于16小时上限，且在有供应的时段之内。保留已安装的设备不构成新的品质投入。未申请单独的促销或支出。 理由：降价可受理；保留的设备和平价定价复测不产生额外的品质或促销效应。 | 执行：价格 14 |
| 达美乐 K 街店 | 维持$23.50的客单价，保留全部九名员工，继续每日10:00至23:00提供外送和外带服务。继续使用现有的加热出餐保温柜。本月不进行新的可自主支配支出。 | 价格 23.5，开门 10:00，关门 23:00 | - | 通过 | 审核：所有措施均可受理：$23.50客单价在$5–$60之内；保留9名员工在4–60之内；10:00–23:00共13小时，低于18小时上限，且在有供应的时段之内。现有的外送、外带和调度设备继续沿用不变；未申请新的投入。 理由：所有现有设置均可受理；继续使用保温柜不构成新的投入或品质提升。 | 执行：价格 23.5 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 25,530 | 280,830 | 85,745 | 33,050 | 7,425 | 06:00-00:00 | 208.9 | 125,879 | 0 | 0 | +28,731 | 723,239 | 11 | 16 | 18 | 1.03 | 1.000 | 金三角 0.97→0.97 |
| Chipotle 2000 Penn 店 | 18,954 | 284,308 | 80,635 | 13,388 | 7,254 | 10:00-23:00 | 196.4 | 120,524 | 0 | 0 | +62,507 | 903,311 | 15 | 20 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 21,137（拒 487） | 348,756 | 101,861 | 25,359 | 9,408 | 10:00-02:00 | 248.2 | 145,180 | 0 | 0 | +66,948 | 1,052,412 | 16.5 | 24 | 16 | 1.28 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 18,846（拒 16） | 263,839 | 74,229 | 17,429 | 7,602 | 10:00-00:00 | 180.8 | 106,781 | 0 | 0 | +57,798 | 859,939 | 14 | 18 | 14 | 1.21 | 1.000 | 金三角 0.90→0.90 |
| 达美乐 K 街店 | 4,730（拒 152） | 111,159 | 36,286 | 6,881 | 2,129 | 10:00-23:00 | 88.4 | 53,668 | 0 | 0 | +12,195 | 272,762 | 23.5 | 9 | 13 | 0.96 | 0.999 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 30，07时 77，08时 86，09时 47，10时 24，11时 49，12时 87，13时 71，14时 30，15时 22，16时 24，17时 44，18时 82，19时 76，20时 46，21时 27，22时 16，23时 13
- Chipotle 2000 Penn 店：10时 26，11时 52，12时 92，13时 75，14时 32，15时 23，16时 26，17时 46，18时 86，19时 80，20时 49，21时 29，22时 17
- Shake Shack 杜邦环岛店：00时 14，01时 9，10时 28，11时 56，12时 88(11)，13时 81，14时 34，15时 25，16时 28，17时 50，18时 88(5)，19时 87，20时 53，21时 31，22时 19，23时 14
- CAVA 康涅狄格大道店：10时 25，11时 50，12时 89(1)，13时 73，14时 31，15时 22，16时 25，17时 45，18时 84，19时 78，20时 48，21时 28，22时 17，23时 13
- 达美乐 K 街店：10时 7，11时 13，12时 21(3)，13时 19，14时 8，15时 6，16时 7，17时 12，18时 21(2)，19时 21(0)，20时 13，21时 7，22时 4

全镇本月：五店客流合计 89,196 份，收入合计 1,288,892，净利合计 +228,179；居民预算 3,593,892，花在别处 2,305,000。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：维持 $11、16 名员工和 06–24；无广告/投入。餐数 25,530（−4）；销售额 $280,830（−$41）。总成本 $252,099（−$19），工资维持 $85,745 不变；营业/净利 $28,731（−$23），现金 $723,239。口碑维持 1.0；负载 87.49%，零拒客。早餐租金前贡献 $22,198。暂定保留当前人员/营业时段；不构成扩张理由。品质维持在 1.0316，但翻新回收仍未证实。公开报告的对手降价和各片区需求涨跌不一限制了因果比较。
  台账 D01-3：need_more_data（M1 $30,000 翻新带来的品质提升维持在 1.0316，M9 新投入为 $0；口碑维持 1.0。收入 $280,830.03，对比 M8 的 $280,871.51；营业/净利 $28,730.64，对比 $28,753.52。这些账簿确立了品质的持续，但无法分离翻新带来的增量销售，也不能证明回收。）
  改写栏目 market_and_rivals：M9 公开报告/M10 简报：五家店均营业。Chipotle $15.50→$15，20 名员工，10–23；Shake Shack $16.50，员工 25→24，10–02；CAVA $14.50→$14，18 名员工，10–24；达美乐 $23.50，9 名员工，10–23。未报告促销。我们的 $11 仍是最低价；只有我们在 10 点前开门（M10 简报）。M9 公开报告：Shake Shack 拒客约 487 份，CAVA 约 16 份，达美乐约 152 份。经济指数 0.9115→0.9069；各片区人口/顾客当量不变；食材/包装为起始水平的 104%，工资为 103%。对手降价和各片区需求涨跌不一干扰比较；他们的拒客不能证明我们扩张有需求支撑。
  改写栏目 tested_facts：M8→M9 账簿：维持 $11、16 名员工、06–24；无广告/投入。餐数 25,534→25,530；销售额 $280,871.51→$280,830.03；成本 $252,118→$252,099；工资 $85,745 不变。营业/净利 $28,753.52→$28,730.64；现金 $723,238.69。负载 87.49%，无拒客，口碑 1.0；早餐租金前贡献 $21,933→$22,198。M7→M8 账簿：员工 17→16 与工资 −$5,359、餐数 26,106→25,534、利润 +$1,009 同时出现。M5→M6 账簿（M8 台账）：员工 18→17，工资 −$5,223，餐数 27,160→27,192，利润 $32,178.59→$36,681.95，无拒客/口碑损失。M9 公开报告：对手降价/需求涨跌不一使清晰的因果归因无法成立。
  改写栏目 standing_decisions_and_open_questions：M10 意向（M9 账簿/M10 简报）：暂定保留 $11、16 名员工和 06–24；停投广告，无新投入。M9 账簿：早餐租金前贡献 $22,198 支持早间营业；负载 87.49%/零拒客，不构成扩张理由。在进一步人员/价格测试前，监测餐数/时段、工资、负载、服务、口碑、利润和现金。M6–M7 台账：$11 暂定优于 $11.50/$12；因果收益未解决。M9 台账：M1 $30,000 翻新的品质维持在 1.0316；增量销售/回收未证实。M3–M4 台账：广告增量效果/最初 M1 价格效应未解决；00–06 需求未经测量，并非经证实的亏损。只有月度计划才执行变动。
- **Chipotle 2000 Penn 店** 教训：重测 $15（由 $15.50 下调），维持 20 名员工、10-23 和现有设备；无一次性投入。餐数增长 8.5% 至 18,954；销售额 $270,643->$284,308；营业成本 $216,009->$221,801（工资 $80,635 不变）；营业/净利 $54,635->$62,507；现金 $903,311。口碑维持 1.0；负载 87.33%，无拒客。暂定保留 $15，但不视为经证实的最优值：七月的降价曾损及利润，且公开报告的校园复苏和对手变动干扰此次重测。新增的 10:00 这一小时仍未证实。
  台账 D01-2：need_more_data（M09 的 10-11 两小时合并时段供应 2,326.2 份餐，产生 $34,892.40 收入，贡献 $6,632.48，对比 M08 的 $5,666.31 贡献。这无法分离新增 10:00 这一小时的收入或可避免成本。价格也同时变动；没有可比的 11-23 试验。需获取单独小时的证据，或另行测试更短的营业窗口。）
  台账 D07-1：keep（暂定保留 $15。M09 的 $15.50->$15 重测固定了人员、营业时段和设备：餐数 17,461->18,953.9 上升，收入 $270,643->$284,308.43，营业/净利 $54,634.76->$62,506.99。工资维持 $80,635.41；口碑维持 1.0，负载 87.33%，无拒客。证据仍好坏参半：M07 的降价使利润 $66,373->$63,145 下降。公开报告的市场和对手变动使 M09 的改善无法仅归因于价格。）
  改写栏目 goals_and_constraints：M10 官方状态/简报：营业中；现金 $903,310.95；客单价 $15，20 名员工，10-23；品质 1.1043，口碑 1.0。目标是可持续的净利和现金保全；在产能有闲置时避免增加固定成本。M09 账簿：18,953.9 份餐，负载 87.33%，无拒客，营业/净利 $62,506.99。人员配置仍属暂定，视高峰负载和品质证据而定。M09 公开报告：食材/包装为初始成本的 104%，工资为 103%。增加人工、设备或持续广告均需增量利润证据。M10 简报未提供数值化的现金下限或额外的片区规则。工作卡的修改不执行任何操作；只有月度计划才执行。
  改写栏目 market_and_rivals：M09 公开报告/M10 简报：五家店均营业。麦当劳 $11，16 名员工，06-00，品质 1.03，无新支出；Shake Shack $16.50，员工 25->24，10-02，品质 1.28，拒客约 487 份；CAVA $14.50->$14，18 名员工，10-00，品质 1.21，拒客约 16 份；达美乐 $23.50，9 名员工，10-23，品质 0.96，拒客约 152 份。M10 简报：CAVA 保留设备；达美乐保留外送调度柜；其他促销未报告。我们的 $15 高于品质更高的 CAVA 的 $14。M09 报告：人口/顾客当量持平；经济指数 0.9115->0.9069；食材/包装为初始水平的 104%，工资为 103%。市场和对手变动干扰我们的重测；对手的营业窗口并不证明我们的营业时段有利可图。
  改写栏目 tested_facts：M09 对比 M08 账簿：$15.50->$15；维持 20 名员工、10-23 和现有设备，无一次性投入。餐数 17,461->18,953.9（+8.5%）；销售额 $270,643->$284,308；成本 $216,009->$221,801；工资维持 $80,635 不变。营业/净利 $54,634.76->$62,506.99；负载 80.45%->87.33%，无拒客，口碑 1.0。M06 账簿：$16->$15.50 与餐数 17,180->18,451、净利 $60,757->$66,373 同时出现。M07 账簿/M09 台账：$15.50->$15 的降价使净利 $66,373->$63,145 下降。M08 账簿：回调至 $15.50 后净利又降至 $54,635。M09 台账/公开报告：市场和对手变动使价格效应无法分离。暂定保留 $15；此次重测和此前的降价都未能确立最优值。
  改写栏目 standing_decisions_and_open_questions：基于 M09 账簿/台账的 M10 意向：暂定保留 $15、20 名员工、10-23 和已安装的冷藏设备；无证据不增加固定支出。监测高峰、品质和口碑。M09 台账：10-11 合并时段供应 2,326.2 份餐，收入 $34,892.40，贡献 $6,632.48，对比 M08 的 $5,666.31。这无法分离新增的 10:00 一小时或可避免成本；价格也同时变动，且没有可比的 11-23 试验。需获取单独小时的数据，或在固定其他杠杆的前提下另行测试 11-23。M01-M03 账簿：$20k 设备使品质 1.08->1.1043；设备和 $5k 广告的回收仍未证实。待解问题：人员下限、最佳价格/营业时段。仅通过月度计划执行。
- **Shake Shack 杜邦环岛店** 教训：员工 25→24 裁减；维持 $16.50 和 10:00–02:00。餐数下降 1.4% 至 21,137；销售额减少 $5,021 至 $348,756。工资减少 $4,193 至 $101,861；变动成本减少 $2,090 至 $145,180；净利增加 $1,262 至 $66,948。口碑维持 1.0；负载由 95.35% 升至 98.74%，拒客 300→487。午夜–02:00 的租金前贡献 $2,440。人工节省有助于利润，但使产能更加紧张：在进一步裁员前先检查高峰。公开报告的需求疲软/对手降价干扰归因；$16.50 尚未证明其牺牲的利润率是值得的。
  台账 D01-2：need_more_data（M1 的 $30,000 设备投入使品质由 1.25 升至 1.2816。M9 品质维持 1.2816，追加投入为 $0，口碑 1.0，确认了持续性。净利 $66,948.34（对比 M8 的 $65,686.29）包含了裁员的影响，无法分离设备收益或证实回收。）
  台账 D07-1：drop（在 25 名员工和营业时段不变的情况下，M6 在 $17 下售出 21,442.66 份餐，产生 $364,525.28 收入，净利 $75,675.58。M7 在 $16.50 下售出 21,802.65 份（+1.7%），但收入减少 $4,781.59，净利减少 $5,492.11；工资也增加了 $2,687.52。M8 保留 $16.50，净利 $65,686.29。M9 裁员后净利 $66,948.34，负载 98.74%，拒客 486.77。这些比较无法分离价格效应，但在接近产能上限时的小幅销量增长不足以支持将这一折扣保留为常设做法。撤回需通过未来的月度计划。）
  改写栏目 market_and_rivals：M9 公开报告/M10 简报：五家店均营业。麦当劳维持 $11，16 名员工，06:00–24:00；Chipotle 降价 $15.50→$15，20 名员工，10:00–23:00；CAVA 降价 $14.50→$14，18 名员工，10:00–24:00；达美乐维持 $23.50，9 名员工，10:00–23:00。我们的 $16.50 高于 Chipotle/CAVA；02:00 闭店是最晚的；麦当劳保留早餐营业时段。M9 报告：CAVA 拒客约 16 份，达美乐约 152 份；经济指数 .9115→.9069，人口/顾客当量不变；食材/包装为初始水平的 104%，工资为 103%。需求疲软和对手降价干扰我们的结果；对手的销售额/份额和促销未披露。
  改写栏目 tested_facts：M9 对比 M8 账簿/教训：员工 25→24；维持 $16.50 和 10:00–02:00。餐数 21,441→21,137（−1.4%）；销售额 $353,777→$348,756（−$5,021）。工资 $106,054→$101,861；变动成本 $147,270→$145,180。净利 $65,686.29→$66,948.34（+$1,262.05）。负载 95.35%→98.74%；拒客约 300→487，M9 公开报告亦予确认；口碑维持 1.0。午夜–02:00 租金前贡献 $2,348→$2,440。人工节省有助于利润，但使产能更加紧张；月度平均值无法反映高峰的排班覆盖。M10 简报：营业中，24 名员工，现金 $1,052,412.37。对手降价和需求走弱使人员或价格效应无法分离。
  改写栏目 standing_decisions_and_open_questions：仅为 M10 意向——须通过月度计划执行：在维持 24 名员工和 10:00–02:00 的前提下测试 $17，而不是将 $16.50 保留为常设做法。在进一步裁员前先检查逐小时高峰/排班覆盖。M9 账簿：工资节省提高了净利，但负载/拒客恶化；深夜营业贡献为正。M9 台账：M6 $17 的净利 $75,675.58，对比 M7 $16.50 的净利 $70,183.47，而餐数仅多 1.7%；工资变动干扰价格归因。M9 台账/M10 简报：M1 $30k 设备带来的品质提升维持在 1.2816；收益/回收未证实。M1–M3 账簿：未重复投放广告，知名度 .9743→.9670→.9619；$10k 广告活动的回收未解决。不自动进行设备/广告支出。
- **CAVA 康涅狄格大道店** 教训：客单价 $14.50→$14 下调；维持 18 名员工、10–24 及一次性投入 $0。餐数增长 7.9% 至 18,846；销售额增加约 $10,521 至 $263,839。成本增加约 $4,258 至 $206,041；工资维持 $74,229。营业/净利增加 $6,263 至 $57,798；现金达到 $859,939。口碑维持 1.0；负载 87.9%，拒客 16 份。回升支持将 $14 保持暂定，但七月的降价曾与利润下降同时出现。公开报告的市场/对手变动使定价效应无法分离；午夜一小时的增量回报仍未解决。
  台账 D01-3：need_more_data（$30,000 升级带来的品质由 1.18 升至 1.2116，在新投入为 $0、口碑 1.0 的情况下持续至 M9。M9 营业/净利 $57,797.82，对比 M8 的 $51,535.13。品质的持续性已确立，但这些总体利润无法识别设备的增量收益或回收。）
  台账 D03-1：need_more_data（M9 的 22:00–24:00 合并时段供应 893.3 份餐，取得 $12,506.20 收入，扣除 $5,061.51 食材/其他成本、$4,143.02 工资和 $1,086 水电后：租金前贡献 $2,215.67，对比 M8 的 $1,899.79。这从整体上支持晚间后段营业，但无法单独分离 23:00–24:00，也不能证实其目标中的 300–400 份额外餐数和 $500–$1,500 每月增量利润。）
  台账 D07-1：need_more_data（M9 的 $14 重测使餐数由约 17,470 增至 18,845.62，营业/净利由 $51,535.13 增至 $57,797.82，工资维持 $74,229.08 不变。然而，最初的 M7 降价曾与利润由 $65,212.89 降至 $62,452.99 同时出现。M9 口碑维持 1.0，拒客 16.44 份。好坏参半的比较和公开报告的市场/对手变动，使 $14 相对 $14.50 是否具有持久的利润优势仍未解决。）
  改写栏目 market_and_rivals：M9 公开报告/M10 简报：五家店均营业；未列出新促销。麦当劳 $11，06–00，16 名员工；Chipotle $15.50→$15，10–23，20 名；Shake Shack $16.50，10–02，员工 25→24；达美乐 $23.50，10–23，9 名。M9 报告：Shack/达美乐分别拒客约 487/约 152 份；对手品质 1.03/1.10/1.28/0.96，口碑 1/1/1/0.999。我们的 $14 高于麦当劳/低于其他各家，并非同口径餐品组合（M9 账簿/报告）。M9 报告：人口/顾客当量持平；经济指数 0.9115→0.9069；食材/包装为初始水平的 104%，工资为 103%。对手的价格/产能变动和经济走弱干扰我们的价格测试（M9 教训/报告）。
  改写栏目 tested_facts：M2 账簿：员工 19→18，$15.50/10–23；餐数 15,859→16,046，利润 $50,063→$55,748。M3 账簿：闭店 23→00；17,170 份餐/$63,388 利润，效应未能分离。M4–6 账簿：$15/$14.50/$14.50；餐数 18,051/18,784/18,745；利润 $65,393/$66,349/$65,213。M7–9 账簿：$14/$14.50/$14；餐数 19,309/17,470/18,846；利润 $62,453/$51,535/$57,798。M9 对比 M8 账簿/教训：维持 18 名员工/10–00/一次性投入 $0；餐数 +7.9%，销售额 $253,318→$263,839，成本 $201,783→$206,041；工资 $74,229 不变。M9 账簿/报告：负载 87.9%，拒客约 16 份，口碑 1.0。M7 降价曾与利润下降同时出现；$14 的持久优势仍未证实（M9 台账/报告）。
  改写栏目 standing_decisions_and_open_questions：M10 意向（M9 教训）：$14 保持暂定，18 名员工/10–00，一次性投入 $0；只有月度计划才能实施决策。M10 状态/简报：营业中，品质 1.2116，口碑 1.0，现金 $859,939.21。M9 台账：22–24 供应 893.3 份餐/销售额 $12,506.20/租金前贡献 $2,215.67（M8 为 $1,899.79）。这无法单独分离 23–24 或其目标中的 300–400 份额外餐数/$500–$1,500 每月增量利润。在变动营业时段/人员前，先获取逐小时销售额、高峰排队和边际人工/水电数据；总体负载不等于高峰余量（M9 教训/账簿）。M9 台账：$30,000 升级带来的品质持续；收益/回收未能分离。10 点开门与广告回报仍未能分离（M3 台账；M1–3 账簿/台账）。
- **达美乐 K 街店** 教训：维持 $23.50、9 名员工、10:00–23:00 和调度柜；无新支出。餐数下降 0.23% 至 4,730.17；销售额减少 $260.41 至 $111,158.95。变动成本减少 $125.73 至 $53,667.54；工资 $36,285.94、租金 $6,881 和水电 $2,129.40 维持不变。营业/净利减少 $134.68 至 $12,195.07。品质维持 0.9577；口碑 0.999→0.9985，负载 101.01%，拒客 151.98。因延长的一小时连续第三次贡献为正（租金前 $211.63）而保留 23:00 闭店，但这并非经证实的增量利润。价格效应仍未解决；监测高峰压力。
  台账 D04-1：need_more_data（最初的 $25.50→$24.50 降价与 M3→M4 餐数 4,507.46→4,793.08、利润 $13,753.88→$14,690.03 的上升同时出现，但 M5 利润降至 $12,329.52。M9 维持较新的 $23.50 客单价：收入减变动成本为 $57,491.41，较 M8 减少 $134.68；利润 $12,195.07。负载维持 101.01%，口碑降至 0.9985。这没有提供 $24.50 与 $25.50 的新比较，也不能确定撤回最初的降价是否会改善利润。）
  台账 D07-1：keep（22:00–23:00 这一小时在 M7–M9 分别供应 123.2、133.7 和 133.2 份餐，扣除分摊人工、营业成本和水电后的租金前贡献分别为 $164.71、$217.82 和 $211.63。M9 该时段收入 $3,129.03，覆盖了 $1,510.69 营业成本、$1,242.91 工资和 $163.80 水电。多次为正的直接成本贡献支持保留 23:00 闭店。但这些订单并未证实为额外订单：M7 延长营业时段时总餐数和利润均下降，因此对餐厅整体的增量利润仍未证实。）
  改写栏目 market_and_rivals：M9 公开报告/简报：5 家店均营业。麦当劳维持 $11/16 名员工，06:00–00:00；Chipotle 降价 $15.50→$15/20 名员工，10:00–23:00；Shake Shack 维持 $16.50，员工 25→24 裁减，10:00–02:00；CAVA 降价 $14.50→$14/18 名员工，10:00–00:00。对手品质 1.03/1.10/1.28/1.21，对比我们的 0.9577（M9 账簿）：我们的 $23.50 仍是价格最高/品质最低，并非经证实的溢价。M9 报告：Shake/CAVA 分别拒客约 487/约 16 份；人口/顾客当量持平；经济指数 0.9115→0.9069；食材/包装为初始水平的 104%，工资为 103%。对手降价和经济走弱干扰价格推断；对手的排队/更长营业时段不能证明扩张有利可图。
  改写栏目 tested_facts：M9 账簿对比 M8：维持 $23.50、9 名员工、10:00–23:00 和调度柜；无新支出。餐数 4,741.25→4,730.17（−0.23%）；销售额 $111,419.36→$111,158.95；变动成本 $53,793.27→$53,667.54。贡献 $57,626.09→$57,491.41；营业/净利 $12,329.75→$12,195.07（−$134.68）。工资 $36,285.94、租金 $6,881、水电 $2,129.40 维持不变。品质维持 0.9577；口碑 0.999→0.9985；负载 101.4%→101.01%；拒客 159.65→151.98。M10 状态：现金 $272,761.58。M8 账簿：$24.50→$23.50 与餐数 +5.9%、利润 +$560.75 同时出现；M9 台账 D04-1 仍认为价格因果关系/最优价格未解决。
  改写栏目 standing_decisions_and_open_questions：M10 意向（状态/M9 教训）：暂定保留 $23.50、9 名员工、10:00–23:00 和调度柜；无新支出。仅通过月度计划执行。M9 台账 D07-1：M7–M9 延长一小时在扣除分摊人工/营业成本/水电后的租金前贡献分别为 $164.71/$217.82/$211.63；保留 23:00 闭店，但并非经证实的增量利润。M6 账簿/M8 台账 D06-1：员工 10→9 节省工资 $3,795。M9 账簿显示，按当前单位利润率挽回全部 151.98 份拒客，在增加人工前仅约 $1,847 贡献；仅凭这一点不足以支持增聘一名全职员工。监测高峰、排队和口碑；不再进一步裁员。M9 台账 D04-1：价格因果关系、最优值和撤回此前降价均未解决；任何测试都要跟踪经济指数、对手价格和产能。

### 第 10 月

**环境调控**（裁判依据当月简报设定）

- 简报：October 2025（2025-10）
- 全区景气乘数 0.92（景气指数 0.9069 → 0.8343）：整月停摆、新近生效的联邦人员离职和信心疲软使消费相对九月减少。干燥的天气和集会/马拉松游客提供了有限的抵消。既有的安全管控影响不再重复，餐饮业的极端下滑和客流的同比统计也不
- 杜邦环岛：需求乘数 0.98，人口变化 +0：办公到岗人数和联邦相关到访的减少，使本地生意在全区域消费效应之外小幅走弱；居民和晚间需求起到缓冲作用。既有的施工干扰仍已计入。未确立持久的就餐人口变化。
- 金三角：需求乘数 0.9，人口变化 +0：在这个以办公为主的片区，停摆在全区域消费下滑之外，进一步减少了办公到岗、会议和与联邦相关的商务出行。九月的季节性回升不再重复。没有单独量化的持久人口流动。
- 雾谷（GWU）：需求乘数 0.96，人口变化 +0：联邦办公场所的中断和10月9–10日的秋假降低了本地需求；持续的课程和医院活动起到缓冲作用。地铁恢复正常服务部分抵消了九月已结束的中断。美食广场的租约不等于一个在营业的竞争者。
- 西端：需求乘数 0.99，人口变化 +0：办公到岗和与政府相关的酒店活动走弱，导致小幅额外下降；居民需求限制了风险暴露。没有证据确立该片区就餐人口的持久变化。
- 法拉格特广场：需求乘数 0.9，人口变化 +0：密集的办公核心区对停摆导致的到岗和会议流失尤其敏感，且几乎没有居民可以替代白天的客流。既有的安全管控干扰不再重复施加。没有单独确立的迁移流动。
- 成本指数：食材包装 1.04，工资 1.026（environment_model）：保留九月相对一月的水平。十月价格数据尚未发布，餐价的同比比较不足以确立又一次月度投入成本上涨，且未报告新的法定工资变动。
- 裁判公告：十月全区域快餐需求下降8%，联邦政府停摆、新的就业流失和信心疲软削减了消费。干燥的天气、10月18日的集会和海军陆战队马拉松提供了有限的抵消；报告中餐饮业最差情形的下滑不套用到整个区域。本地需求的额外下调为：金三角和法拉格特广场10%，雾谷4%，杜邦环岛2%，西端1%，反映各片区对办公人流流失的不同暴露程度。雾谷的秋假带来短暂中断，九月短暂停运后恢复正常的地铁服务对此有部分抵消。既有的安全管控和施工影响不再重复施加。地铁客流的同比增长不等于月度增长，已签约的餐厅租约也不等于开业。人口流动保持为零，因为无法确立片区就餐人口的持久变化。食材成本相对一月保持在1.04，工资保持在1.026；十月价格数据缺失不能成为凭空上调的理由。五份方案全部可受理。减员和Shake Shack的提价照常执行；营业窗口保持不变。减员并不保证分时产能充足，拒客和口碑规则继续适用。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 减少2名全职当量员工，将人手从16人减至14人，以匹配政府停摆导致的办公客流下滑。维持$11.00的客单价和每日06:00–24:00的营业窗口，保留早餐和晚餐服务。本月不进行一次性投入，也不做其他变动。 | 价格 11，裁员 2，开门 06:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：裁减2名全职当量员工后剩14名员工，在4–60之内；$11客单价获准；06:00–24:00共18小时，在24小时业态之内，且服务于受支持的时段。未申请支出或其他变动。 理由：减员在限额之内；定价和营业时间不变可受理，服务结果仍由分时产能决定。 | 执行：价格 11，员工 -2 |
| Chipotle 2000 Penn 店 | 在联邦政府停摆期间，减少2名全职当量员工，将人手从20人减至18人，作为为期一个月的工资效率试验。保留$15的客单价、每日10:00至23:00的营业时间和现有设备。不进行新的一次性投入。 | 裁员 2，价格 15，开门 10:00，关门 23:00 | - | 通过 | 审核：所有措施均可受理：裁减2名全职当量员工后剩18名员工，在4–60之内；$15客单价获准；10:00–23:00共13小时，在18小时业态之内，且服务于受支持的时段。保留设备不产生投入效应。该试验不会在下月自动恢复人员配置。 理由：所申请的人员配置试验可受理；现有定价、设备和营业时间保持不变，没有新支出。 | 执行：价格 15，员工 -2 |
| Shake Shack 杜邦环岛店 | 通过调整现有菜单价格，将客单价从$16.50上调至$17。预计停摆期间需求走弱，裁减2名全职当量员工，将人手从24人减至22人。继续每日从10:00营业至次日02:00，营业窗口为16小时。本月不做其他变动。 | 价格 17，裁员 2，开门 10:00，关门 02:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：现有菜单重新定价至$17在5–60之内；裁减2名全职当量员工后剩22名员工，在4–60之内；10:00–02:00为16小时的跨夜营业窗口，在20小时业态之内，且服务于受支持的时段。未申请其他变动。 理由：对现有菜单重新定价和减员均符合限额；受支持的跨夜营业窗口保持不变。 | 执行：价格 17，员工 -2 |
| CAVA 康涅狄格大道店 | 客单价维持在$14.00。预计联邦政府停摆期间办公需求走弱，裁减2名全职当量员工，将人手从18人减至16人。每日营业时间维持10:00至24:00，保留午餐、晚餐和晚间后段服务。保留已安装的设备，不进行新的一次性投入。 | 价格 14，裁员 2，开门 10:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：裁减2名全职当量员工后剩16名员工，在4–60之内；$14客单价获准；10:00–24:00共14小时，在16小时业态之内，且服务于受支持的时段。保留已安装的设备不产生投入效应；未申请新支出。 理由：减员符合限额；维持现有设备不产生额外的品质提升。 | 执行：价格 14，员工 -2 |
| 达美乐 K 街店 | 为应对联邦政府停摆，裁减一名全职当量员工，将人手从九人减至八人。维持$23.50的客单价和每日10:00–23:00的外送和外带时间。继续使用现有的加热出餐保温柜。不进行新的可自主支配支出。 | 裁员 1，价格 23.5，开门 10:00，关门 23:00 | - | 通过 | 审核：所有措施均可受理：裁减1名全职当量员工后剩8名员工，在4–60之内；$23.50客单价获准；10:00–23:00共13小时，在18小时的外送加外带业态之内，且服务于受支持的时段。继续使用保温柜不产生新的投入效应；未申请支出。 理由：尽管现有服务压力较大，减员仍获准；实际的分时负载将决定拒客和口碑影响。 | 执行：价格 23.5，员工 -1 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 21,941 | 241,347 | 75,027 | 33,050 | 7,425 | 06:00-00:00 | 182.8 | 108,182 | 0 | 0 | +17,664 | 740,903 | 11 | 14 | 18 | 1.03 | 1.000 | 金三角 0.97→0.97 |
| Chipotle 2000 Penn 店 | 16,517 | 247,755 | 72,572 | 13,388 | 7,254 | 10:00-23:00 | 176.8 | 105,028 | 0 | 0 | +49,513 | 952,824 | 15 | 18 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 17,455 | 296,739 | 93,475 | 25,359 | 9,408 | 10:00-02:00 | 227.7 | 123,526 | 0 | 0 | +44,970 | 1,097,383 | 17 | 22 | 16 | 1.28 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 16,327 | 228,582 | 65,981 | 17,429 | 7,602 | 10:00-00:00 | 160.8 | 92,512 | 0 | 0 | +45,058 | 904,997 | 14 | 16 | 14 | 1.21 | 1.000 | 金三角 0.90→0.90 |
| 达美乐 K 街店 | 4,165（拒 112） | 97,872 | 32,381 | 6,881 | 2,129 | 10:00-23:00 | 78.9 | 47,253 | 0 | 0 | +9,228 | 281,990 | 23.5 | 8 | 13 | 0.96 | 0.999 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 26，07时 66，08时 73，09时 40，10时 21，11时 42，12时 75，13时 61，14时 26，15时 19，16时 21，17时 37，18时 70，19时 66，20时 40，21时 23，22时 14，23时 11
- Chipotle 2000 Penn 店：10时 23，11时 45，12时 80，13时 65，14时 28，15时 20，16时 23，17时 40，18时 75，19时 70，20时 43，21时 25，22时 15
- Shake Shack 杜邦环岛店：00时 11，01时 7，10时 23，11时 45，12时 80，13时 65，14时 28，15时 20，16时 23，17时 40，18时 75，19时 70，20时 43，21时 25，22时 15，23时 12
- CAVA 康涅狄格大道店：10时 22，11时 44，12时 78，13时 63，14时 27，15时 19，16时 22，17时 39，18时 73，19时 68，20时 41，21时 24，22时 15，23时 11
- 达美乐 K 街店：10时 6，11时 12，12时 18(3)，13时 17，14时 7，15时 5，16时 6，17时 10，18时 18(1)，19时 18，20时 11，21时 6，22时 4

全镇本月：五店客流合计 76,405 份，收入合计 1,112,296，净利合计 +166,434；居民预算 3,100,986，花在别处 1,988,690。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：员工 16→14 裁减；维持 $11/06–24，无广告/投入。餐数下降 14.1% 至 21,941；销售额减少 $39,483 至 $241,347。成本减少 $28,416 至 $223,684，其中工资减少约 $10,718 至 $75,027。营业/净利减少 $11,067 至 $17,664；现金达到 $740,903。口碑维持 1.0；负载 85.93%，零拒客。暂定保留 14 名员工和早间营业时段：早餐租金前贡献 $18,427。公开报告的联邦政府停摆导致的需求疲软使人员配置无法清晰归因；翻新回收仍未证实。
  台账 D01-3：need_more_data（M1 $30,000 翻新带来的品质提升维持在 1.0316，M10 新投入为 $0；口碑维持 1.0。收入由 $280,830.03 降至 $241,347.48，营业/净利由 $28,730.64 降至 $17,663.89。品质的持续已确立，但这些账簿无法分离翻新带来的增量销售，也不能证明回收。）
  台账 D08-1：keep（M8 的员工 17→16 裁减与工资减少约 $5,359 至 $85,745、利润增加约 $1,009 至 $28,754 同时出现。M9 保留 16 名员工，负载 87.49%，零拒客，口碑 1.0。M10 仅以 14 名员工供应 21,940.68 份餐，负载 85.93%，零拒客，口碑 1.0。保留从 17 名的裁减；但这并不能证明需求回升后 14 名足够。）
  改写栏目 market_and_rivals：M10 公开报告/M11 简报：五家店均营业。Chipotle $15，员工 20→18，10–23；Shake Shack $16.50→$17，员工 24→22，10–02；CAVA $14，员工 18→16，10–24；达美乐 $23.50，员工 9→8，10–23。未报告促销。我们的 $11 仍是最低价；只有我们在 10 点前开门（M11 简报）。M10 公开报告：达美乐拒客约 112 份；经济指数 0.9069→0.8343；各片区人口/顾客当量不变；食材/包装为起始水平的 104%，工资为 103%。联邦政府停摆导致的需求疲软（M10 教训）、对手裁员和 Shake Shack 提价干扰比较；达美乐的拒客不能证明我们扩张有需求支撑。
  改写栏目 tested_facts：M9→M10 账簿：维持 $11/06–24，无广告/投入；员工 16→14 裁减。餐数 25,530→21,941（−14.1%）；销售额 $280,830→$241,347；成本 $252,099→$223,684；工资约 $85,745→$75,027。营业/净利 $28,730.64→$17,663.89；现金 $740,902.58。负载 87.49%→85.93%，零拒客，口碑 1.0；早餐租金前贡献 $22,198→$18,427。M8 账簿/M10 台账：员工 17→16 与工资 −$5,359、利润 +$1,009 同时出现。M9–M10 的服务结果支持保留该次裁减，但不能证明需求回升后 14 名足够。M10 公开报告/教训：需求疲软使人员配置无法清晰归因。
  改写栏目 standing_decisions_and_open_questions：M11 意向（M10 账簿/教训，M11 简报）：暂定保留 $11、14 名员工、06–24；停投广告，无投入。M10 账簿：早餐租金前贡献 $18,427 支持早间营业；负载 85.93%/零拒客，不构成扩张理由。在进一步人员/价格测试前，监测餐数/时段、工资、负载、服务、口碑、利润和现金；需求回升时重新评估 14 名（M10 台账）。M6–M7 台账：$11 暂定优于 $11.50/$12；因果关系未解决。M10 台账：M1 $30,000 翻新的品质维持在 1.0316；增量销售/回收未证实。M3–M4 台账：广告增量效果/M1 价格效应未解决；00–06 需求未经测量，并非经证实的亏损。只有月度计划才执行变动。
- **Chipotle 2000 Penn 店** 教训：员工 20->18 裁减；维持 $15、10-23 和现有设备；无一次性投入。餐数下降 12.9% 至 16,517；销售额 $284,308->$247,755；成本 $221,801->$198,242，其中工资 $80,635->$72,572。营业/净利 $62,507->$49,513 下降；现金达到 $952,824。口碑维持 1.0，品质 1.1043；负载 84.56%，无拒客。暂定保留 18 名员工：人工成本减少 $8,064，且无拒客或口碑损失。公开报告的联邦政府停摆导致的疲软和对手变动干扰销售额/利润比较。新增的 10:00 这一小时仍未证实。
  台账 D01-2：need_more_data（M10 的 10-11 两小时合并时段供应 2,027.1 份餐，产生 $30,406.35 收入，贡献 $5,283.39，对比 M09 的 $6,632.48 贡献。这无法分离新增 10:00 这一小时的收入或可避免成本。员工也由 20->18 减少；没有可比的 11-23 试验。需获取单独小时的证据，或另行测试更短的营业窗口。）
  台账 D08-1：drop（M08 的 $15.50 试验与餐数 18,930->17,461、收入 $283,947->$270,643、净利 $63,145->$54,635 的下降同时出现。M09 回调至 $15 与 18,954 份餐、$284,308 收入和 $62,507 净利同时出现。M10 保留 $15，以 18 名员工盈利 $49,512.97。这些比较无法分离价格效应，但我不再将 $15.50 保留为常设做法；$15 仍属暂定。）
  改写栏目 goals_and_constraints：M11 官方状态/简报：营业中；现金 $952,823.92；客单价 $15，18 名员工，10-23；品质 1.1043，口碑 1.0。目标是可持续的净利和现金保全；在产能有闲置时避免增加固定成本。M10 账簿：16,517 份餐，负载 84.56%，无拒客，营业/净利 $49,512.97。人员配置保持暂定，待高峰负载和服务证据而定。M10 公开报告：食材/包装为初始成本的 104%，工资为 103%。增加人工、设备或持续广告均需增量利润证据。M11 简报未提供数值化的现金下限或额外的片区规则。工作卡的修改不执行任何操作；只有月度计划才执行。
  改写栏目 market_and_rivals：M10 公开报告/M11 简报：五家店均营业。麦当劳 $11，员工 16->14，06-00，品质 1.03；Shake Shack $16.50->$17，员工 24->22，10-02，品质 1.28；CAVA $14，员工 18->16，10-00，品质 1.21，保留设备；达美乐 $23.50，员工 9->8，10-23，品质 0.96，保留外送调度柜，拒客约 112 份。M11 简报：未报告新促销。我们的 $15 高于品质更高的 CAVA 的 $14。M10 公开报告：人口/顾客当量持平；经济指数 0.9069->0.8343；食材/包装为初始水平的 104%，工资为 103%。需求疲软和对手变动干扰我们的结果；对手的营业窗口不能证明哪些营业时段对我们有利可图。
  改写栏目 tested_facts：M10 对比 M09 账簿：员工 20->18 裁减；维持 $15、10-23 和现有设备；无一次性投入。餐数 18,953.9->16,517（-12.9%）；销售额 $284,308->$247,755；成本 $221,801->$198,242；工资 $80,635->$72,572。营业/净利 $62,506.99->$49,512.97；负载 87.33%->84.56%，无拒客；口碑 1.0 和品质 1.1043 不变。M08-M09 账簿/M10 台账：$15.50 试验净利 $54,635；回调至 $15 净利 $62,507。M10 保留 $15 但净利下降。M10 公开报告：宏观和对手变动使人员/价格效应无法分离。人工成本降低且未观察到服务损失，仅暂定支持 18 名；$15 和 18 名都不是已确立的最优值。
  改写栏目 standing_decisions_and_open_questions：M11 意向（M10 账簿/台账）：暂定保留 $15、18 名员工、10-23 和冷藏设备；没有增量利润证据不进行新支出。监测高峰负载、品质和口碑。M10 台账：10-11 合并时段供应 2,027.1 份餐，收入 $30,406.35，贡献 $5,283.39，对比 M09 的 $6,632.48。这无法分离新增的 10:00 一小时或可避免成本；员工有变，且没有可比的 11-23 试验。需获取单独小时的数据，或在固定其他杠杆的前提下测试 11-23。M01-M03 账簿：$20k 设备使品质 1.08->1.1043；设备和 $5k 广告的回收未证实。M10 台账：$15.50 不再是常设做法；最佳价格、人员下限和营业时段未解决。仅通过月度计划执行。
- **Shake Shack 杜邦环岛店** 教训：客单价从$16.50上调至$17，员工从24人减至22人，维持10:00–02:00营业窗口。份数下降17.4%至17,455；销售额减少约$52,017至$296,739。工资减少约$8,386至$93,475；变动成本减少约$21,654至$123,526；租金$25,359/水电$9,408不变。净利减少$21,977.96至$44,970.38。口碑保持1.0；负载86.86%，无拒客。午夜–02:00时段租金前贡献$1,495。人手覆盖了本月需求；保留深夜营业。公开报告所述的政府停摆导致的需求疲软，以及价格与人手同时变动，使各自的影响无法分离。
  台账 D01-2：need_more_data（M1的$30,000投入使品质从1.25提升至1.2816；M10品质保持1.2816，追加投入$0，口碑1.0。品质提升持续存在，但在客单价$16.50→$17和员工24→22同时发生的情况下，净利$44,970.38对比M9的$66,948.34，无法分离出设备带来的收益，也无法证实回本。）
  改写栏目 market_and_rivals：M10公开报告/M11简报：五家全部营业。麦当劳：$11，员工16→14，06:00–24:00；Chipotle：$15，20→18，10:00–23:00；CAVA：$14，18→16，10:00–24:00；达美乐：$23.50，9→8，10:00–23:00。对手价格/营业窗口不变；促销未披露。我们的$17高于Chipotle/CAVA；我们02:00闭店最晚；麦当劳保留早餐窗口。M10报告：达美乐拒客约112份；经济指数.9069→.8343，人口/顾客当量不变；食材/包装为初始水平的104%，工资为103%。普遍的需求疲软干扰了我们的价格/人手测试；对手销售额/份额未披露。
  改写栏目 tested_facts：M10对比M9账簿/经验：客单价$16.50→$17，员工24→22；10:00–02:00不变。份数21,137→17,455（−17.4%）；销售额约$348,756→$296,739（−$52,017）。工资约$101,861→$93,475；变动成本约$145,180→$123,526；租金$25,359/水电$9,408不变。净利$66,948.34→$44,970.38（−$21,977.96）。负载98.74%→86.86%，拒客487→0；口碑保持1.0。午夜–02:00租金前贡献$2,440→$1,495。人手覆盖了M10需求，但不能证明未来高峰也能覆盖。价格与人手同时变动以及M10报告中更弱的经济形势，使因果归因无法成立。M11简报：营业中，$17，22名员工，现金$1,097,382.75。
  改写栏目 standing_decisions_and_open_questions：仅为M11意向——通过月度计划执行：暂时维持$17、22名员工和10:00–02:00；保留深夜营业（M10账簿：租金前贡献$1,495）。进一步裁员前先检查每小时高峰；监测份数、负载、拒客和利润率。若下一步测试价格，则固定人手/营业时长：M10账簿/公开报告无法将价格影响与裁员及经济疲软分离。M10台账/M11简报：M1的$30,000设备投入带来的品质提升持续存在于1.2816，但收益/回本仍未证实；不自动追加投入。M1–M3账簿：知名度.9743→.9670→.9619，期间未重复投放广告；$10,000广告活动的回本仍未解决。不自动投放广告。
- **CAVA 康涅狄格大道店** 教训：员工从18减至16；维持$14、10–24营业窗口、设备和$0一次性投入。份数和销售额均下降13.4%，至16,327和$228,582。成本约$206,041→$183,524，其中工资$74,229→$65,981；经营利润/净利减少$12,740至$45,058。口碑保持1.0；负载85.6%，零拒客。暂时保留16名员工：在较低需求下服务得以维持，但不能证明需求恢复时产能足够。公开报告提到片区需求下降8%和对手裁员；我们的账簿无法分离定价或设备的回报。
  台账 D01-3：need_more_data（M10品质保持1.2116，高于$30,000升级前的1.18，新增投入$0，口碑1.0。经营利润/净利为$45,058.16，M9为$57,797.82。品质提升持续存在，但在人手和需求都在变化的情况下，总体收益无法证实设备的增量利润或回本。）
  台账 D03-1：need_more_data（M10的22–24合并时段供餐773.8份：收入$10,832.64，扣除食材/其他成本$4,384.19、工资$3,682.68和水电$1,086后，租金前贡献为$1,679.77，M9为$2,215.67。这总体上支持晚间后段营业，但无法单独分离23–24时段，也无法证实其300–400增量份数和$500–$1,500增量利润的目标。）
  台账 D07-1：need_more_data（在$14客单价不变的情况下，M10份数从M9的18,845.62降至16,327.32，利润从$57,797.82降至$45,058.16；员工18→16，工资$74,229.08→$65,981.40。口碑保持1.0，零拒客。此前$14的结果好坏参半：M7利润降至$62,452.99，而M9的复测优于M8。这些账簿无法证实$14相对$14.50有持久优势。）
  台账 D08-1：need_more_data（M8的$14.50客单价带来约17,470份和$51,535.13利润；M9回到$14后为18,845.62份和$57,797.82利润，工资不变为$74,229.08。M10维持$14，但在员工减至16后利润为$45,058.16。相互矛盾的月度对比无法证实恢复$14.50是否能保住利润；其作为常设做法的裁定仍未解决。）
  改写栏目 market_and_rivals：M10报告/M11简报：五家全部营业；未列出促销。麦当劳$11，06–24，员工16→14；Chipotle $15，10–23，20→18；Shake Shack $16.50→$17，10–02，24→22；达美乐$23.50，10–23，9→8，保留外送调度柜。M10报告：达美乐拒客约112份；对手品质1.03/1.10/1.28/0.96，口碑1/1/1/0.999。我们的$14高于麦当劳/低于其他几家，但并非可比的餐品组合（M10账簿/报告）。M10报告：人口/顾客当量不变；经济0.9069→0.8343（下降约8%）；食材/包装为初始水平的104%，工资为103%。需求走弱和对手裁员干扰了价格/人手对比（M10经验/报告）。
  改写栏目 tested_facts：M2账簿：员工19→18，份数15,859→16,046，利润$50,063→$55,748。M3账簿：闭店23→24；17,170份/$63,388利润，效果未分离。M7–10账簿：客单价$14/$14.50/$14/$14；份数19,309/17,470/18,846/16,327；利润$62,453/$51,535/$57,798/$45,058。M10账簿/经验：员工18→16；$14、10–24、设备和$0一次性投入不变。份数/销售额下降13.4%；销售额$263,839→$228,582；成本约$206,041→$183,524；工资$74,229→$65,981。尽管节省了开支，利润仍减少$12,740。M10账簿/经验：负载85.6%，零拒客，口碑1.0；在较低需求下服务得以维持，不能证明需求恢复时产能足够。M10台账：$14相对$14.50的持久优势未证实。
  改写栏目 standing_decisions_and_open_questions：M11意向（M10经验）：暂时保留16名员工、$14、10–24、设备和$0一次性投入；只有月度计划才能落实决策。M11状态/简报：营业中，品质1.2116，口碑1.0，现金$904,997.37。在改变人手/营业时长前，先获取每小时销售额、高峰排队和边际人工/水电数据；总体负载不等于高峰余量（M10经验）。M10账簿/台账：22–24时段供餐773.8份/销售额$10,832.64/租金前贡献$1,679.77（M9为$2,215.67）；23–24时段300–400增量份数/$500–$1,500利润的目标仍未测试。M10台账：$30,000升级带来的品质提升（1.18→1.2116）持续存在；增量收益/回本未分离。10点开门/广告的回报仍未分离（M3台账；M1–3账簿）。
- **达美乐 K 街店** 教训：员工从9减至8；维持$23.50、10:00–23:00和调度柜；无新支出。份数下降12.0%至4,164.79；销售额减少$13,286.48至$97,872.47。变动成本减少$6,414.72至$47,252.82；工资减少$3,905.19至$32,380.75；租金/水电不变，为$6,881/$2,129.40。经营利润/净利减少$2,966.57至$9,228.50。口碑0.9985→0.9989上升；负载101.01%→99.15%有所缓解；拒客151.98→111.70减少。暂时保留8人，但每小时产能约束不支持再次裁员。深夜时段租金前贡献仅$22.35，并非已证实的增量利润。
  台账 D04-1：need_more_data（最初$25.50→$24.50的降价恰逢利润$13,753.88→$14,690.03上升，随后在M5降至$12,329.52。M10维持较新的$23.50价格并减少了人手：收入减变动成本从$57,491.41降至$50,619.65，同时工资减少$3,905.19。这些账簿未提供$24.50与$25.50的新对比，也无法证实撤回最初降价会改善利润。）
  台账 D08-1：need_more_data（$24.50→$23.50的降价最初恰逢份数4,475.78→4,741.25和利润$11,769→$12,329.75上升，当时人手和营业时长不变。M9利润回落至$12,195.07。M10维持$23.50但员工9→8：份数降至4,164.79，利润降至$9,228.50；拒客缓解至111.70，口碑回升至0.9989。另外，片区报告描述了8%的需求下降以及各片区的下调。人手和市场的变化使本月下滑无法归因于价格，也无法确定更优的客单价。）
  改写栏目 market_and_rivals：M10公开报告/简报：5家全部营业。麦当劳维持$11，员工16→14，06:00–00:00；Chipotle维持$15，员工20→18，10:00–23:00；Shake Shack提价$16.50→$17，员工24→22，10:00–02:00；CAVA维持$14，员工18→16，10:00–00:00。对手品质1.03/1.10/1.28/1.21，而我们在$23.50下为0.9577（M11状态）：价格最高/品质最低并非已证实的溢价。M10报告：人口/顾客当量持平；经济0.9069→0.8343；食材/包装为初始水平的104%，工资为103%。M10台账D08-1提到8%的需求下降以及各片区的下调：市场和人手变化干扰了价格推断；对手更长的营业时长不能证明延长营业有利可图。
  改写栏目 tested_facts：M10账簿/经验对比M9：员工9→8；维持$23.50、10:00–23:00和调度柜；无新支出。份数4,730.17→4,164.79（−12.0%）；销售额$111,158.95→$97,872.47；变动成本$53,667.54→$47,252.82；贡献$57,491.41→$50,619.65。工资$36,285.94→$32,380.75；租金/水电不变，为$6,881/$2,129.40。经营利润/净利$12,195.07→$9,228.50（−$2,966.57）。口碑0.9985→0.9989；负载101.01%→99.15%；拒客151.98→111.70。工资节省未能抵消损失的贡献；同期需求下降使销量下滑无法仅归因于人手（M10报告/台账D08-1）。M11状态：现金$281,990.08；品质0.9577。
  改写栏目 standing_decisions_and_open_questions：M11意向（状态/M10经验）：保留$23.50，暂时保留8名员工、10:00–23:00和调度柜；无新支出。仅通过月度计划执行。M10账簿/经验：尽管平均负载为99.15%，每小时产能约束和111.70拒客不支持再次裁员；监测高峰排队、服务和口碑。M10经验：深夜时段租金前贡献仅$22.35，并非已证实的增量利润。暂时保留23:00闭店；在测试提前闭店前，先评估流失的销售额与可避免的人工/水电。M10台账D04-1/D08-1：最优客单价和撤回此前降价的益处均未证实。任何价格测试都必须跟踪经济、对手动向和产能；M10人手与市场同时变化，无法分离价格影响。

### 第 11 月

**环境调控**（裁判依据当月简报设定）

- 简报：November 2025（2025-11）
- 全区景气乘数 1.03（景气指数 0.8343 → 0.8593）：月内部分时间的政府重新开门和补发工资，冲回了十月停摆损失的一部分。信心走弱、天气转凉以及十月集会和马拉松提振的结束限制了复苏。既有的就业流失和安全管控限制仍已计入。
- 杜邦环岛：需求乘数 1.02，人口变化 +0：附近办公活动的部分回升，以及三家餐厅关闭后的小幅客流再分配，改善了本地生意。不假定那些餐厅的顾客会整体转移过来。既有的施工影响延续，不再额外扣减；未确立持久的人口流动。
- 金三角：需求乘数 1.06，人口变化 +0：联邦雇员11月13日返岗，恢复了十月办公到岗损失的一部分而非全部；感恩节限制了反弹。回流的通勤者通过需求体现，而非永久性的人口增加。
- 雾谷（GWU）：需求乘数 0.99，人口变化 +0：联邦政府重新开门和十月秋假结束支持复苏，但11月24–29日感恩节期间的人员缺席略微超过这些本地增益。校园的临时缺席不构成人口迁移。
- 西端：需求乘数 1.005，人口变化 +0：附近办公区重新开门小幅扭转了十月的本地下滑，而居民和酒店客群保持相对稳定。未确立持久的人口变化。
- 法拉格特广场：需求乘数 1.06，人口变化 +0：联邦雇员返岗恢复了十月办公核心区到岗人数骤降的一部分，但受到当月只有部分时间重新开门和感恩节的抑制。持续存在的安全管控影响不再重复施加；未确立永久性的人口变化。
- 成本指数：食材包装 1.04，工资 1.026（environment_model）：保留相对一月的水平。大宗商品的同比比较和餐厅菜单价格通胀不足以确立新的月度食材与包装成本变动；十一月的关税豁免能否立即传导尚不确定。未报告新的最低工资变动。
- 裁判公告：十一月带来部分复苏，而非回到停摆前的状况。联邦雇员于11月13日返岗并获补发工资，但信心走弱、天气转凉，十月重大活动的提振也已结束。全区域需求比十月上升3%。本地额外变化为：金三角和法拉格特广场+6%，杜邦环岛+2%，西端+0.5%，雾谷-1%，后者感恩节期间的人员缺席略微超过本地复苏。杜邦的门店关闭可能使部分食客转向他处，但没有任何餐厅自动获得促销提振。持续的安全管控和施工限制不再重复施加；地铁客流的同比增长不等于月度增长。未确立持久的人口变化，因此流动保持为零。食材成本相对一月保持在1.04，工资保持在1.026：大宗商品的同比比较和关税豁免不足以确立新的月度投入成本水平。所有方案均可受理。Chipotle裁减两个岗位；其他门店保留人员配置。价格、营业窗口和现有设备保持不变，没有新支出或促销。分时产能、拒客和口碑规则仍然适用。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 维持$11.00的客单价，保留全部14名员工，招聘0人，裁员0人。继续每日06:00至24:00营业，保留早餐、午餐和晚餐服务。本月不进行一次性投入，也不做其他变动。 | 价格 11，招人 0，裁员 0，开门 06:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：$11客单价在5–60之内；保留14名员工满足人员配置限额；06:00–24:00共18小时，在24小时业态之内，且服务于受支持的时段。未申请支出或其他变动。 理由：不变的价格、人员配置和营业窗口满足所有限额；复苏并不保证高峰时段有空余产能。 | 执行：价格 11 |
| Chipotle 2000 Penn 店 | 减少2名全职当量员工，将人手从18人减至16人，作为为期一个月的工资效率试验。保留$15的客单价、每日10:00至23:00的营业时间和现有设备。不进行新的一次性投入。在决定是否保留更精简的班组之前，评估高峰时段拒客、口碑和净利。 | 裁员 2，价格 15，开门 10:00，关门 23:00 | - | 通过 | 审核：所有措施均可受理：裁减两人在五人限额之内，剩16名员工，在4–60之内；$15在5–60之内；10:00–23:00共13小时，在18小时业态之内，且服务于受支持的时段。保留设备不产生新的投入效应；支出保持为零。 理由：裁减两个岗位的人员配置试验可受理，但集中的午餐需求可能导致拒客和口碑损失。 | 执行：价格 15，员工 -2 |
| Shake Shack 杜邦环岛店 | 按兵不动（hold） | 无 | - | 通过 | 审核：按兵不动可受理：现有的$17客单价和22名员工满足限额。不变的10:00–02:00跨夜营业窗口共16小时，在20小时业态之内，且服务于受支持的时段。未申请投入、促销或其他变动。 理由：维持当前设置可受理；附近门店关闭和政府重新开门不构成给予方案中未包含效应的理由。 | 执行：无效果（持有） |
| CAVA 康涅狄格大道店 | 客单价维持在$14.00，保留全部16名全职当量员工，不招聘也不裁员，继续每日10:00至24:00营业。保留已安装的设备，不进行新的一次性投入。在评估停摆结束后办公顾客回流情况期间，保持人手不变。 | 价格 14，招人 0，开门 10:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：$14在5–60之内；保留16名员工满足人员配置限额；10:00–24:00共14小时，在16小时业态之内，且服务于受支持的时段。保留已安装的设备不是新的投入；未申请支出。 理由：现有设置满足所有限额；没有新投入，保留设备不带来额外的品质提升。 | 执行：价格 14 |
| 达美乐 K 街店 | 维持$23.50的客单价，保留全部八名全职当量员工，继续每日10:00至23:00提供外送和外带服务。继续使用现有的加热出餐保温柜。本月不进行新的可自主支配支出。 | 价格 23.5，开门 10:00，关门 23:00 | - | 通过 | 审核：所有措施均可受理：$23.50在5–60之内；保留8名员工满足人员配置限额；10:00–23:00共13小时，在18小时业态之内，且服务于受支持的时段。外送和外带是现有能力。继续使用保温柜不产生新的投入效应；支出保持为零。 理由：经营不变可受理；保留调度保温柜不产生新的品质投入或促销加成。 | 执行：价格 23.5 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 23,385 | 257,234 | 75,027 | 33,050 | 7,425 | 06:00-00:00 | 182.8 | 115,303 | 0 | 0 | +26,430 | 767,332 | 11 | 14 | 18 | 1.03 | 1.000 | 金三角 0.97→0.97 |
| Chipotle 2000 Penn 店 | 16,864（拒 464） | 252,953 | 64,508 | 13,388 | 7,254 | 10:00-23:00 | 157.2 | 107,232 | 0 | 0 | +60,571 | 1,013,395 | 15 | 16 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 18,435（拒 136） | 313,391 | 93,475 | 25,359 | 9,408 | 10:00-02:00 | 227.7 | 130,458 | 0 | 0 | +54,691 | 1,152,073 | 17 | 22 | 16 | 1.28 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 17,271（拒 101） | 241,789 | 65,981 | 17,429 | 7,602 | 10:00-00:00 | 160.8 | 97,857 | 0 | 0 | +52,920 | 957,917 | 14 | 16 | 14 | 1.21 | 1.000 | 金三角 0.90→0.90 |
| 达美乐 K 街店 | 4,303（拒 203） | 101,118 | 32,381 | 6,881 | 2,129 | 10:00-23:00 | 78.9 | 48,820 | 0 | 0 | +10,907 | 292,897 | 23.5 | 8 | 13 | 0.96 | 0.996 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 27，07时 70，08时 78，09时 43，10时 22，11时 45，12时 80，13时 65，14时 27，15时 20，16时 22，17时 40，18时 75，19时 70，20时 42，21时 25，22时 15，23时 12
- Chipotle 2000 Penn 店：10时 24，11时 47，12时 74(10)，13时 68，14时 29，15时 21，16时 24，17时 42，18时 74(5)，19时 74，20时 45，21时 26，22时 16
- Shake Shack 杜邦环岛店：00时 12，01时 8，10时 24，11时 48，12时 81(5)，13时 69，14时 29，15时 21，16时 24，17时 43，18时 80，19时 75，20时 45，21时 27，22时 16，23时 12
- CAVA 康涅狄格大道店：10时 23，11时 46，12时 79(3)，13时 67，14时 28，15时 21，16时 23，17时 41，18时 77，19时 72，20时 44，21时 26，22时 15，23时 12
- 达美乐 K 街店：10时 6，11时 12，12时 18(4)，13时 18，14时 8，15时 5，16时 6，17时 11，18时 18(2)，19时 18(1)，20时 12，21时 7，22时 4

全镇本月：五店客流合计 80,257 份，收入合计 1,166,485，净利合计 +205,518；居民预算 3,286,513，花在别处 2,120,028。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：维持$11、14名员工和06–24营业窗口；无广告/投入。份数上升6.6%至23,384.92；销售额增加$15,886.69至$257,234.17。总成本增加$7,121.05至$230,804.64；工资保持$75,026.99。经营利润/净利增加$8,765.64至$26,429.53；现金$767,332.11。口碑保持1.0；负载达到91.58%，零拒客。保留人手/营业时长但监测产能：早餐租金前贡献$20,865.97。公开报告的需求恢复和对手裁员使结果无法清晰归因；翻新回本仍未证实。
  台账 D01-3：need_more_data（M1的$30,000翻新带来的品质提升持续存在于1.0316，M11新增投入$0；口碑保持1.0。收入从$241,347.48增至$257,234.17，经营利润/净利从$17,663.89增至$26,429.53。这些账簿表明品质得以维持，但无法分离翻新带来的增量销售额，也无法证实回本。）
  改写栏目 market_and_rivals：M11公开报告/M12简报：五家全部营业。Chipotle $15，员工18→16，10–23；Shake Shack $17，22，10–02；CAVA $14，16，10–24；达美乐$23.50，8，10–23。未报告促销。我们的$11仍是最低价；只有我们在10点前开门。M11公开报告：对手拒客分别约为464/136/101/203份；经济指数0.8343→0.8593；各片区人口/顾客当量不变；食材/包装为起始水平的104%，工资为103%。需求恢复和对手裁员干扰了我们的增长；仅凭对手的拒客不足以支持我们扩张（M11经验/报告）。
  改写栏目 tested_facts：M10→M11账簿：维持$11、14名员工、06–24；无广告/投入。份数上升6.6%至23,384.92；销售额$241,347.48→$257,234.17；成本$223,683.59→$230,804.64；工资不变为$75,026.99。经营利润/净利$17,663.89→$26,429.53（+$8,765.64）；现金$740,902.58→$767,332.11。负载85.93%→91.58%，零拒客；口碑保持1.0。早餐租金前贡献约$18,427→$20,865.97。M11经验/公开报告：需求恢复和对手裁员使结果无法清晰归因；14名员工应对了本月需求，不能证明在更高需求下足够。M11台账：M1的$30,000翻新保持品质1.0316；增量销售额/回本未证实。
  改写栏目 standing_decisions_and_open_questions：M12意向（M11账簿/经验；M12简报）：保留$11、14名员工、06–24；不投广告，无投入。早餐$20,865.97的租金前贡献支持早间营业；91.58%负载/无拒客要求监测产能，而非立即扩张。跟踪份数/时段、负载、拒客、服务/口碑、工资、利润和现金；若需求恢复使服务吃紧，则重新考虑人手。M6–M7台账：$11暂时优于$11.50/$12；因果关系未解决。M11台账：M1的$30,000翻新保持品质1.0316，但增量销售额/回本仍未证实。M3–M4台账：广告增量效果/M1价格效应未解决；00–06需求未测量，并非已证实的亏损。只有月度计划才能执行变更。
- **Chipotle 2000 Penn 店** 教训：员工18->16；维持$15、10-23和设备；无一次性投入。份数上升2.1%至16,864；销售额$247,755->$252,953。成本$198,242->$192,382下降；工资$72,572->$64,508。经营利润/净利$49,513->$60,571上升；现金达到$1,013,395。口碑保持1.0；负载达到99.8%，拒客464份，上月为零。工资节省助力了利润，但16名员工现已制约服务。暂时维持$15并监测高峰产能。公开报告的需求恢复干扰了对比；新增的10:00营业小时仍未证实。
  台账 D01-2：need_more_data（M11的10-11两小时合并时段供餐2,126.6份，收入$31,898.70，贡献$7,378.34，M10贡献为$5,283.39。这无法分离新增的10:00营业小时的收入或可避免成本。员工同时18->16；也没有可比的11-23试验。需获取单一小时的证据，或单独测试较短的营业窗口。）
  台账 D09-1：keep（M09的$15复测售出18,954份，净利$62,506.99；M08在$15.50下为17,461份，净利约$54,635。M11维持$15，售出16,863.55份，收入$252,953.20，净利$60,570.95，口碑1.0。暂时保留，但不作为已证实的最优值：本月员工18->16，且拒客464.15份，因此当前结果无法分离价格影响。）
  改写栏目 goals_and_constraints：M12官方状态/简报：营业中；现金$1,013,394.87；$15客单价，16名员工，10-23；品质1.1043，口碑1.0。目标是可持续的净利和现金保全。M11账簿：16,863.55份，经营利润/净利$60,570.95，负载99.8%；M11公开报告：拒客约464份。产能已无富余：对工资/产能的变动要求增量利润证据，而非一刀切的支出冻结。M11公开报告：食材/包装为初始成本的104%，工资为103%。M12简报未提供数值化的现金底线或额外的片区规则。修改工作卡本身不执行任何操作；只有月度计划才会执行。
  改写栏目 market_and_rivals：M11公开报告/M12简报：五家全部营业；对手维持价格、人手和营业时长；未报告新支出/促销。麦当劳$11，14名员工，06-00，品质1.03；Shake Shack $17，22名员工，10-02，品质1.28，拒客约136份；CAVA $14，16名员工，10-00，品质1.21，保留设备，拒客约101份；达美乐$23.50，8名员工，10-23，品质0.96，保留调度柜，拒客约203份。我们的$15高于品质更高的CAVA的$14。M11公开报告：人口/顾客当量持平；经济指数0.8343->0.8593。需求恢复干扰了我们的结果；对手的营业窗口不能确定对我们有利可图的营业时长。
  改写栏目 tested_facts：M11对比M10账簿：员工18->16；维持$15、10-23和设备；无一次性投入。份数16,517->16,863.55（+2.1%）；销售额$247,755->$252,953.20；成本$198,242->$192,382；工资$72,572->$64,508。经营利润/净利$49,512.97->$60,570.95；负载84.56%->99.8%；拒客0->464.15份；品质1.1043/口碑1.0不变。工资节省助力了利润，但16名员工现已制约服务。M08-M09账簿/M11台账：$15.50净利约$54,635；$15复测净利$62,506.99。M11台账/公开报告：人手变动、拒客和需求恢复使价格影响无法分离；$15是暂定值，并非已证实的最优值。
  改写栏目 standing_decisions_and_open_questions：M12意向（M11账簿/台账）：暂时维持$15、10-23和冷藏设备；不计划一次性投入。审视16名员工的瓶颈；以增量利润检验增加高峰人手覆盖的效果，并监测拒客、品质和口碑。M11台账：10-11合并时段供餐2,126.6份，收入$31,898.70，贡献$7,378.34，M10为$5,283.39。这无法分离新增10:00营业小时的收入或可避免成本；人手有变动，且不存在可比的11-23试验。需获取单一小时数据，或在固定其他变量的情况下测试11-23。M01-M03账簿：$20k设备使品质1.08->1.1043；设备和$5k广告的回本未证实。最优价格、人手和营业时长仍未解决。只有月度计划才会执行。
- **Shake Shack 杜邦环岛店** 教训：维持$17、22名员工和10:00–02:00；无新支出。份数上升5.6%至18,435；销售额增加约$16,652至$313,391。变动成本增加约$6,932至$130,458；工资$93,475、租金$25,359和水电$9,408不变。净利增加$9,720至$54,691；口碑保持1.0。负载达到92.41%，拒客136份。午夜–02:00租金前贡献$1,839。保留深夜营业，并在进一步裁员前检查高峰。公开报告的需求恢复干扰了归因；这不能证实提价的益处。
  台账 D01-2：need_more_data（M1的$30,000投入使品质从1.25提升至1.2816；M11品质保持1.2816，追加投入$0，口碑1.0。品质提升持续存在。在价格、人手和营业时长不变的情况下，净利从M10的$44,970.38升至M11的$54,690.53，但这些账簿无法分离设备带来的收益，也无法证实回本。）
  台账 D09-1：keep（M8→M9，在价格和营业时长不变的情况下员工25→24，工资从$106,053.60降至$101,860.71，节省$4,192.89；净利$65,686.29→$66,948.34，增加$1,262.05，在预期的$1,000–$3,000区间内。份数减少304.30；拒客299.67→486.77上升，负载95.35%→98.74%，口碑保持1.0。保留这次裁减，但不作为继续裁员的一刀切政策。M11的22名员工、92.41%负载和135.78拒客无法单独识别最初裁减的效果。）
  改写栏目 market_and_rivals：M11公开报告/M12简报：五家全部营业。麦当劳$11，14名员工，06:00–24:00；Chipotle $15，员工18→16，10:00–23:00；CAVA $14，16名员工，10:00–24:00；达美乐$23.50，8名员工，10:00–23:00。对手价格/营业窗口不变；促销未披露。我们的$17高于Chipotle/CAVA；我们02:00闭店仍为最晚；麦当劳供应早餐。M11报告：拒客Chipotle约464、CAVA 101、达美乐203；经济指数.8343→.8593，人口/顾客当量不变；食材/包装为初始水平的104%，工资为103%。需求恢复和对手产能受限干扰了我们的需求增长；对手销售额/份额未披露。
  改写栏目 tested_facts：M11对比M10账簿/经验/台账：维持$17、22名员工、10:00–02:00；无新支出。份数17,455→18,435（+5.6%）；销售额约$296,739→$313,391（+$16,652）；变动成本约$123,526→$130,458（+$6,932）。工资$93,475、租金$25,359、水电$9,408不变。净利$44,970.38→$54,690.53（+$9,720.15）。负载86.86%→92.41%；拒客0→136；口碑保持1.0。午夜–02:00租金前贡献$1,495→$1,839支持深夜营业，但不支持在未检查高峰的情况下进一步裁员。M11公开报告中的需求恢复使增长无法归因于M10的提价。M12简报：营业中，现金$1,152,073.28。
  改写栏目 standing_decisions_and_open_questions：仅为M12意向——通过月度计划执行：维持$17、22名员工和10:00–02:00；不自动新增支出。M11账簿：深夜时段租金前贡献$1,839；92.41%负载/136拒客要求在裁员前检查每小时高峰。若测试价格，则固定人手/营业时长；M11公开报告的需求恢复干扰价格归因。M11台账支持M9的25→24裁减（节省工资$4,192.89；净利+$1,262.05），但不支持一刀切地继续裁员。M11台账/M12简报：M1的$30,000设备投入带来的品质提升持续存在于1.2816；收益/回本未证实。M1–M3账簿：知名度.9743→.9670→.9619，期间未重复投放广告；$10,000广告活动的回本未解决；不自动投放广告。
- **CAVA 康涅狄格大道店** 教训：维持$14、16名员工、10–24和设备；$0一次性投入。份数/销售额上升5.8%至17,270.68/$241,789.48。总成本增加约$5,345至$188,869.44；工资保持$65,981.40。经营利润/净利增加$7,861.88至$52,920.04；现金达到$957,917.41。口碑保持1.0；负载达到91.05%，拒客100.81份，M10为零。人手保持暂定：需求恢复暴露了高峰产能上限。公开报告描述了需求恢复和对手裁员，并不能证明我们的定价、设备或午夜营业有回报。
  台账 D01-3：need_more_data（M11品质保持1.2116，高于$30,000升级前的1.18，新增投入$0，口碑1.0。经营利润/净利从$45,058.16升至$52,920.04。品质提升持续存在，但总体收益无法识别设备的增量利润或回本。）
  台账 D03-1：need_more_data（M11的22–24合并时段供餐822.8份：收入$11,519.34，扣除食材/其他成本$4,662.11、工资$3,682.68和水电$1,086后，租金前贡献为$2,088.55，M10为$1,679.77。这总体上支持晚间后段营业，但无法单独分离23–24时段，也无法证实其300–400增量份数和$500–$1,500增量利润的目标。）
  台账 D07-1：need_more_data（在$14下，M11售出17,270.68份，利润$52,920.04，低于最初19,000–20,000份和$62,000–$69,000利润的条件目标。此前的对比仍好坏参半：降至$14后M7利润从$65,212.89降至$62,452.99，而M9的$14复测使利润回升至$57,797.82。M11未提供新的$14.50对比。）
  台账 D08-1：need_more_data（M8在$14.50下利润$51,535.13；M9在$14下利润$57,797.82，工资不变为$74,229.08。M11在$14下利润$52,920.04，但此时工资为$65,981.40，员工为16名而非18名。这些对比无法证实恢复$14.50是否能保住利润。）
  台账 D09-1：need_more_data（在$14、16名员工和10–24较M10均无变化的情况下，M11份数从16,327.32升至17,270.68，经营利润/净利从$45,058.16升至$52,920.04。口碑保持1.0，但拒客从零升至100.81份。结果仍低于最初18,000–19,500份和$54,000–$63,000利润的条件目标；本月定价不变，无法分离降价的回报。）
  改写栏目 market_and_rivals：M11公开报告/M12简报：五家全部营业；未列出促销。麦当劳$11，06–24，14名员工；Chipotle $15，10–23，18→16；Shake Shack $17，10–02，22；达美乐$23.50，10–23，8，保留外送调度柜。M11报告：Chipotle/Shack/达美乐拒客约464/136/203份；品质1.10/1.28/0.96，口碑1/1/0.996（麦当劳1.03/1）。我们的$14高于麦当劳/低于其他几家，但并非可比的餐品组合（M11账簿/简报）。M11报告：人口/顾客当量不变；经济0.8343→0.8593（+3%）；食材/包装为初始水平的104%，工资为103%。需求恢复和对手裁员干扰了定价、设备和营业时长的回报（M11经验/报告）。
  改写栏目 tested_facts：M3账簿：闭店23→24；17,170份/$63,388利润，效果未分离。M7–11账簿：客单价$14/$14.50/$14/$14/$14；份数19,309/17,470/18,846/16,327/17,271；利润$62,453/$51,535/$57,798/$45,058/$52,920。M10账簿：员工18→16，工资$74,229→$65,981。M11账簿/经验：维持$14、16名员工、10–24、设备、$0一次性投入；份数+5.8%至17,270.68，销售额$241,789.48；成本约$183,524→$188,869.44；工资不变为$65,981.40。经营利润/净利+$7,861.88至$52,920.04。负载85.6%→91.05%，拒客0→100.81份，口碑1.0：需求恢复暴露了高峰产能上限。M11台账：$14相对$14.50的持久优势未证实。
  改写栏目 standing_decisions_and_open_questions：M12意向（M11经验）：维持$14、10–24、设备和$0一次性投入；暂时保留16名员工。在改变人手/营业时长前，先获取每小时销售额、高峰排队和边际人工/水电数据。只有月度计划才能落实决策。M12官方状态：营业中，品质1.2116，口碑1.0，现金$957,917.41。M11台账：22–24时段供餐822.8份/销售额$11,519.34/租金前贡献$2,088.55（M10为$1,679.77）；23–24时段300–400增量份数/$500–$1,500利润的目标仍未测试。M11台账：$30,000升级带来的品质提升（1.18→1.2116）持续存在；增量收益/回本未分离。10点开门/广告的回报仍未分离（M3台账；M1–3账簿）。
- **达美乐 K 街店** 教训：维持$23.50、8名员工、10:00–23:00和调度柜；无新支出。份数+3.3%至4,302.88；销售额+$3,245.26至$101,117.73。变动成本+$1,566.82至$48,819.64；工资/租金/水电不变，为$32,380.75/$6,881/$2,129.40。经营利润/净利+$1,678.44至$10,906.94；现金$292,897.02。品质保持0.9577；口碑0.9989→0.9958，负载104.47%，拒客111.70→203.14。深夜时段租金前贡献$98.43，并非已证实的增量利润。价格保持暂定；服务压力上升不支持再次裁员。
  台账 D04-1：need_more_data（最初$25.50→$24.50的降价恰逢M3→M4利润$13,753.88→$14,690.03上升，随后M5为$12,329.52。M11维持较新的$23.50客单价：销售额$101,117.73，经营利润$10,906.94。没有$24.50与$25.50的新对比，因此这些账簿既无法证实最初降价的持久益处，也无法证实撤回降价的益处。）
  台账 D08-1：need_more_data（在$23.50、8名员工和营业时长不变的情况下，M10→M11份数4,164.79→4,302.88上升；收入减变动成本$50,619.65→$52,298.09上升；利润$9,228.50→$10,906.94上升。然而，拒客111.70→203.14上升，负载达到104.47%，口碑0.9989→0.9958下降。另外，片区公告报告需求恢复3%。有利润的恢复支持暂时保留该客单价，但无法分离降价的效果，也无法在产能受限下确定更优的客单价。）
  改写栏目 market_and_rivals：M11报告/简报：5家全部营业。麦当劳$11/14名员工/06:00–00:00；Chipotle $15/16（18→16）/10:00–23:00；Shake Shack $17/22/10:00–02:00；CAVA $14/16/10:00–00:00。只有Chipotle有变动。对手品质1.03/1.10/1.28/1.21，而我们为0.9577（M12状态）：我们的$23.50价格最高/品质最低，并非已证实的溢价。M11报告：对手拒客≈464 Chipotle/136 Shake Shack/101 CAVA；更长的营业时长不能证明延长营业有利可图。人口/顾客当量持平；经济0.8343→0.8593；食材/包装为初始水平的104%，工资为103%。M11台账D08-1报告片区需求恢复3%；需求恢复和产能约束干扰了价格推断。
  改写栏目 tested_facts：M11账簿/经验对比M10：维持$23.50、8名员工、10:00–23:00和调度柜；无新支出。份数4,164.79→4,302.88（+3.3%）；销售额$97,872.47→$101,117.73；变动成本$47,252.82→$48,819.64；贡献$50,619.65→$52,298.09。工资/租金/水电不变，为$32,380.75/$6,881/$2,129.40。经营利润/净利$9,228.50→$10,906.94（+$1,678.44）。品质保持0.9577；口碑0.9989→0.9958；负载99.15%→104.47%；拒客111.70→203.14。M12状态确认现金$292,897.02。M11台账D08-1：各项设置不变下的有利润恢复支持暂时保留，但不构成关于价格的因果裁定；服务压力上升。
  改写栏目 standing_decisions_and_open_questions：M12意向（M11经验/M12状态）：保留$23.50，暂时保留8名员工、10:00–23:00和调度柜；无新支出。仅通过月度计划执行。M11账簿：104.47%负载、203.14拒客和口碑下滑不支持再次裁员。下一步评估高峰人手覆盖，并用增量贡献对比新增工资开展受控的人员配置测试。M11经验：深夜时段租金前贡献$98.43并非已证实的增量利润；在完成流失销售额与可避免人工/水电的分析前，保留23:00闭店。M11台账D04-1/D08-1：最优客单价和撤回此前降价的益处均未证实。价格保持暂定；任何价格测试都必须区分需求恢复、对手动向和产能的影响。

### 第 12 月

**环境调控**（裁判依据当月简报设定）

- 简报：December 2025（2025-12）
- 全区景气乘数 0.98（景气指数 0.8593 → 0.8421）：十二月的严寒和全国餐饮业温和的月度疲软使需求相对十一月下降。持续的安全管控限制以及就业、旅游和客流的同比比较不再施加新的月度扣减。
- 杜邦环岛：需求乘数 0.99，人口变化 +0：假期办公人员缺席使本地需求小幅走弱，居民和晚间活动起到缓冲作用。全区域的寒冷另行计入；未确立持久的人口变化。
- 金三角：需求乘数 0.97，人口变化 +0：年末办公人员缺席超过了联邦政府重新开门后整月营业带来的剩余利好。到岗人数的临时变化影响需求而非人口。
- 雾谷（GWU）：需求乘数 0.9，人口变化 +0：12月8日课程结束，12月18日考试结束，12月19日寒假开始，使校园客流在十一月感恩节中断的基础上进一步减少。离校是临时性的。
- 西端：需求乘数 0.995，人口变化 +0：居民和酒店客人缓冲了校园人员离校和假期办公人员缺席带来的小幅外溢影响。寒冷已在全区域计入；未确立持久的就餐人口变化。
- 法拉格特广场：需求乘数 0.97，人口变化 +0：假期办公人员缺席使依赖办公人群的核心区走弱，联邦政府全面重新开门部分抵消了这一影响。地铁客流的同比增长不视为月度增长。
- 成本指数：食材包装 1.04，工资 1.026（environment_model）：保留十一月相对一月的水平。菜单价格通胀和大宗商品的同比比较不足以确立新的月度投入成本水平；未报告新的工资要求。
- 裁判公告：十二月的严寒使全区域快餐需求比十一月下降2%。片区额外变化为：金三角和法拉格特广场-3%，假期办公人员缺席部分抵消了联邦政府全面重新开门的利好；雾谷-10%，课程和考试结束；杜邦环岛-1%；西端-0.5%。在办公核心区之外，居民和酒店客人提供了一定支撑。假期的临时离开影响需求而非人口流动，后者保持为零。持续的安全管控限制以及就业、旅游和地铁的同比比较不再作为月度变化重复施加。食材成本相对一月保持在1.04，工资保持在1.026：餐厅菜单价格通胀不足以确立投入成本的同等上涨。

五份方案全部获批。麦当劳和Chipotle各裁减一个岗位；Shake Shack和CAVA各裁减两个。达美乐改为22:00闭店，而非23:00。其他设置保持不变，没有新支出。减员仍受分时产能、拒客和口碑规则约束。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 减少1名全职当量员工，将人手从14人减至13人，以匹配十二月预期中办公和校园客流的下滑。维持$11.00的客单价和每日06:00–24:00的营业窗口，保留早餐、午餐和晚餐服务。本月不进行一次性投入，也不做其他变动。 | 价格 11，裁员 1，开门 06:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：$11在价格区间之内；裁减一人后剩13名员工，在人员配置限额之内；06:00–24:00共18小时，低于24小时业态上限，且所有时段均有供应。未申请支出或其他变动。 理由：裁减一个岗位符合人员配置限额；保留的定价和营业时间可受理，但高峰时段产能无法保证。 | 执行：价格 11，员工 -1 |
| Chipotle 2000 Penn 店 | 减少1名全职当量员工，将人手从16人减至15人，作为十二月的季节性工资效率试验。保留$15的客单价、每日10:00至23:00的营业时间和现有设备。不进行新的一次性投入。在决定十二月之后是否维持这一人手水平之前，评估高峰时段拒客、口碑和利润。 | 裁员 1，价格 15，开门 10:00，关门 23:00 | - | 通过 | 审核：所有措施均可受理：$15在价格区间之内；裁减一人后剩15名员工，在人员配置限额之内；10:00–23:00共13小时，低于18小时业态上限，且服务于受支持的时段。保留设备不产生新的投入效应；未申请支出。 理由：季节性裁减一个岗位在限额之内；保留的设备、定价和营业时间不增加投入或促销效应。 | 执行：价格 15，员工 -1 |
| Shake Shack 杜邦环岛店 | 裁减2名全职当量员工，将人手从22人减至20人，以匹配十二月预期走弱的需求。客单价维持在$17，继续每日从10:00营业至次日02:00，营业窗口为16小时。本月不做其他变动。 | 价格 17，裁员 2，开门 10:00，关门 02:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：所有措施均可受理：$17在价格区间之内；裁减两人后剩20名员工，在人员配置限额之内；10:00–02:00跨越午夜、共16小时，低于20小时业态上限。菜单支持这些时段。未申请其他变动。 理由：裁减两个岗位和保留跨夜营业窗口可受理；减员后仍受分时服务约束。 | 执行：价格 17，员工 -2 |
| CAVA 康涅狄格大道店 | 客单价维持在$14.00。针对十二月校园和办公需求走弱，裁减2名全职当量员工，将人手从16人减至14人。继续每日10:00至24:00营业，保留午餐、晚餐和晚间后段服务。保留已安装的设备，不进行新的一次性投入。 | 价格 14，裁员 2，开门 10:00，关门 24:00 | - | 通过 | 审核：所有措施均可受理：$14在价格区间之内；裁减两人后剩14名员工，在人员配置限额之内；10:00–24:00共14小时，低于16小时业态上限，且服务于受支持的时段。现有设备予以保留，没有新支出或投入效应。 理由：裁减两个岗位符合人员配置限额；不变的设备、定价和营业时间可受理，高峰时段产能风险仍然存在。 | 执行：价格 14，员工 -2 |
| 达美乐 K 街店 | 十二月将每日外送和外带服务缩短为10:00–22:00，提前一小时结束营业，作为可逆的季节性测试。维持$23.50的客单价，保留全部八名全职当量员工。继续使用现有的加热出餐保温柜。不进行新的可自主支配支出。 | 价格 23.5，开门 10:00，关门 22:00 | - | 通过 | 审核：所有措施均可受理：$23.50和8名员工仍在限额之内；10:00–22:00共12小时，低于18小时业态上限，且服务于受支持的时段。明确的营业窗口已记录缩短一小时，无需重复的hours_delta。保留保温柜不产生新的投入效应。 理由：提前闭店在营业窗口限额之内；保留员工和现有设备不增加招聘或投入效应。 | 执行：价格 23.5，时间 -1 小时，营业窗口 10:00-22:00 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 22,096 | 243,055 | 69,702 | 33,050 | 7,425 | 06:00-00:00 | 169.8 | 108,947 | 0 | 0 | +23,930 | 791,263 | 11 | 13 | 18 | 1.03 | 1.000 | 金三角 0.97→0.97 |
| Chipotle 2000 Penn 店 | 15,688（拒 379） | 235,317 | 60,477 | 13,388 | 7,254 | 10:00-23:00 | 147.3 | 99,755 | 0 | 0 | +54,443 | 1,067,837 | 15 | 15 | 13 | 1.10 | 1.000 | 雾谷（GWU） 0.97→0.97 |
| Shake Shack 杜邦环岛店 | 17,321（拒 292） | 294,463 | 85,089 | 25,359 | 9,408 | 10:00-02:00 | 207.3 | 122,579 | 0 | 0 | +52,028 | 1,204,101 | 17 | 20 | 16 | 1.28 | 1.000 | 杜邦环岛 0.95→0.95 |
| CAVA 康涅狄格大道店 | 16,088（拒 388） | 225,232 | 57,734 | 17,429 | 7,602 | 10:00-00:00 | 140.7 | 91,156 | 0 | 0 | +51,311 | 1,009,229 | 14 | 14 | 14 | 1.21 | 1.000 | 金三角 0.90→0.90 |
| 达美乐 K 街店 | 4,028（拒 104） | 94,664 | 31,149 | 6,881 | 1,966 | 10:00-22:00 | 75.9 | 45,704 | 0 | 0 | +8,964 | 301,861 | 23.5 | 8 | 12 | 0.96 | 0.997 | 西端 0.92→0.92 |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 26，07时 66，08时 74，09时 41，10时 21，11时 42，12时 75，13时 61，14时 26，15时 19，16时 21，17时 38，18时 71，19时 66，20时 40，21时 24，22时 15，23时 11
- Chipotle 2000 Penn 店：10时 22，11时 44，12时 69(9)，13时 63，14时 27，15时 19，16时 22，17时 39，18时 69(4)，19时 68，20时 41，21时 24，22时 15
- Shake Shack 杜邦环岛店：00时 11，01时 7，10时 23，11时 46，12时 74(7)，13时 66，14时 28，15时 20，16时 23，17时 40，18时 74(2)，19时 71，20时 43，21时 25，22时 16，23时 12
- CAVA 康涅狄格大道店：10时 22，11时 44，12时 69(9)，13时 63，14时 27，15时 20，16时 22，17时 39，18时 69(4)，19时 68，20时 42，21时 24，22时 15，23时 11
- 达美乐 K 街店：10时 6，11时 12，12时 18(2)，13时 17，14时 7，15时 5，16时 6，17时 10，18时 18(1)，19时 18，20时 11，21时 6

全镇本月：五店客流合计 75,221 份，收入合计 1,092,730，净利合计 +190,676；居民预算 3,094,489，花在别处 2,001,759。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：员工从14减至13；维持$11/06–24，无新支出。份数下降5.5%至22,095.9；销售额减少$14,179.32至$243,054.85。成本减少$11,680.28至$219,124.36；工资减少$5,324.54至$69,702.45。经营利润/净利减少$2,499.04至$23,930.49；现金达到$791,262.60。口碑保持1.0；负载93.15%，零拒客。暂时保留13人并监测产能；早餐租金前贡献$19,863.61。公开报告的寒冷/节假日需求疲软和对手裁员使结果无法清晰归因。
  台账 D01-3：need_more_data（M1的$30,000投入后，M12品质保持1.0316，新增投入$0；口碑保持1.0。收入$243,054.85，经营利润/净利$23,930.49。品质持续已得到证实，但这些账簿无法分离翻新带来的增量销售额，也无法证明回本。）
  台账 D10-1：keep（在14名员工下，M10–M11工资为$75,026.99，而M9在16名员工下约为$85,745，每月节省约$10,718。两个月均零拒客；M11供餐23,384.92份，负载91.58%，口碑1.0。M12进一步减至13人，在93.15%负载下满足了全部22,095.9份需求，口碑保持1.0。保留此前裁减两个岗位的决定，但这些结果无法证实在更强需求下产能足够。）
  改写栏目 market_and_rivals：M12公开报告/M13简报：五家全部营业。Chipotle $15，员工16→15，10–23；Shake Shack $17，22→20，10–02；CAVA $14，16→14，10–24；达美乐$23.50，8，营业时长10–23→10–22。未报告促销。我们的$11仍是最低价；只有我们在10点前开门。M12公开报告：对手拒客分别约为379/292/388/104份；经济指数0.8593→0.8421；各片区人口/顾客当量不变；食材/包装为起始水平的104%，工资为103%。需求走弱和对手削减产能干扰了我们的人手结果；仅凭对手的拒客不足以支持扩张（M12经验/报告）。
  改写栏目 tested_facts：M11→M12账簿：$11，06–24，员工14→13；无广告/新投入。份数23,384.92→22,095.90（-5.5%）；销售额$257,234.17→$243,054.85；成本$230,804.64→$219,124.36；工资$75,026.99→$69,702.45。经营利润/净利$26,429.53→$23,930.49（-$2,499.04）；现金$767,332.11→$791,262.60。负载91.58%→93.15%，零拒客，口碑1.0。早餐租金前贡献$20,865.97→$19,863.61。M12经验：寒冷/节假日需求疲软和对手裁员使结果无法清晰归因；13人应对了观察到的需求，但不能证明能应对需求反弹。M12台账：M1的$30,000翻新后品质保持1.0316；增量销售额/回本未证实。
  改写栏目 standing_decisions_and_open_questions：M13意向（M12账簿/经验；M13简报）：保留$11，暂时保留13名员工，06–24；不投广告，无投入。M12早餐$19,863.61的租金前贡献支持早间营业。在93.15%负载/无拒客的情况下，监测份数/时段、负载、拒客、服务/口碑、工资、利润和现金；若需求反弹则重新考虑人手。M12台账支持此前的16→14裁减，但不支持13人在更强需求下的产能。M6–M7台账：$11暂时优于$11.50/$12；因果关系未解决。M3–M4台账：广告增量效果/M1价格效应未解决；00–06需求未测量，并非已证实的亏损。M12台账：翻新回本未证实。只有月度计划才能执行变更。
- **Chipotle 2000 Penn 店** 教训：员工16->15；维持$15、10-23和设备，无一次性投入。份数下降7.0%至15,688；销售额$252,953->$235,317；成本$192,382->$180,874，其中工资$64,508->$60,477。经营利润/净利$60,571->$54,443下降；现金达到$1,067,837。口碑保持1.0；负载98.71%，拒客464.15->379.36。工资节省并未消除产能约束。公开报告的冬季/校园需求疲软和对手变动干扰了对比。在完成高峰人手覆盖测试前，15人保持暂定；新增的10:00营业小时仍未证实。
  台账 D01-2：need_more_data（M12的10-11两小时合并时段供餐1,969.4份，收入$29,540.70，贡献$6,637.56，M11贡献为$7,378.34。这些数字无法分离新增的10:00营业小时的收入或可避免成本。员工同时16->15；也没有可比的11-23试验。需获取单一小时的证据，或单独测试较短的营业窗口。）
  台账 D10-1：keep（M10最初从20人减至18人，使工资从约$80,635降至$72,572，节省约$8,064，负载84.56%，无拒客，口碑1.0。这支持保留最初的裁减，但不一定支持后续裁减。M12仅以15名员工运营：工资$60,476.55，负载98.71%，拒客379.36份，口碑1.0。之后的人手水平需要单独评估。）
  改写栏目 goals_and_constraints：M13简报/官方状态：营业中；现金$1,067,837.46；$15客单价，15名员工，10-23；品质1.1043，口碑1.0。目标是可持续的净利和现金保全。M12账簿：经营利润/净利$54,443，15,688份，负载98.71%，拒客379.36份。产能仍然紧张：以增量利润评判工资/产能变动，而非一刀切的支出冻结。M12公开报告：食材/包装为初始成本的104%，工资为103%。M13简报未提供数值化的现金底线或额外的片区规则。修改工作卡本身不执行任何操作；只有月度计划才会执行。
  改写栏目 market_and_rivals：M12公开报告/M13简报：五家全部营业。麦当劳$11，员工14->13，06-00，品质1.03；Shake Shack $17，22->20，10-02，品质1.28，拒客约292份；CAVA $14，16->14，10-00，品质1.21，保留设备，拒客约388份；达美乐$23.50，8名员工，10-23->10-22，品质0.96，保留调度柜，拒客约104份。M13简报未列出新促销。我们的$15高于品质更高的CAVA的$14。M12公开报告：人口/顾客当量持平；经济指数0.8593->0.8421。环境走弱和对手同时变动干扰了我们的人手对比；对手的营业窗口不能证明对我们有利可图的营业时长。
  改写栏目 tested_facts：M11->M12账簿：员工16->15；维持$15、10-23和设备；无一次性投入。份数16,863.55->15,688（-7.0%）；销售额$252,953->$235,317；成本$192,382->$180,874；工资$64,508->$60,477；经营利润/净利$60,571->$54,443。负载99.8%->98.71%；拒客464.15->379.36；品质1.1043/口碑1.0不变。工资节省并未消除产能约束。M12台账：M10的20->18裁减在84.56%负载/无拒客下节省约$8,064；这不能验证15人的合理性。M08-M09账簿/M11台账：$15.50净利约$54,635，$15为$62,506.99；人手/需求的干扰意味着$15只是暂定值。
  改写栏目 standing_decisions_and_open_questions：基于M12账簿/台账的M13意向：暂时维持$15、15名员工、10-23和冷藏设备；无一次性投入。测试增加高峰人手覆盖对增量净利的影响；跟踪拒客、负载、品质和口碑。M12台账：10-11合并时段供餐1,969.4份，收入$29,540.70，贡献$6,637.56（M11为$7,378.34）。这无法分离新增10:00营业小时的收入/可避免成本；人手有变动，且不存在可比的11-23试验。需获取单一小时数据，或在固定其他变量的情况下测试11-23。M01-M03账簿：$20k设备使品质1.08->1.1043；设备/$5k广告的回本未证实。价格、人手和营业时长仍未解决。只有月度计划才会执行。
- **Shake Shack 杜邦环岛店** 教训：员工从22减至20；维持$17和10:00–02:00。份数下降6.0%至17,321；销售额减少$18,928至$294,463。工资减少$8,386至$85,089；变动成本减少$7,879至$122,579；租金/水电不变，为$25,359/$9,408。净利减少$2,663至$52,028；口碑保持1.0。负载92.41%→96.28%上升；拒客136→292。午夜–02:00租金前贡献$1,668：保留深夜营业。节省缓冲了销售额走弱，但再裁员前先检查高峰。公开报告的寒冷/节假日需求疲软使人手对销售额的影响无法分离。
  台账 D01-2：need_more_data（M1的$30,000投入使品质1.25→1.2816。M12品质保持1.2816，追加投入$0，口碑1.0，确认提升持续存在。净利$52,027.60对比M11的$54,690.53，加上人手变动，无法分离设备带来的收益，也无法证实回本。）
  台账 D10-1：keep（M6→M7的$17→$16.50测试，在25名员工和营业时长不变的情况下，份数仅增加1.7%（21,442.66→21,802.65）。收入$364,525.28→$359,743.69下降；收入减变动成本$213,808.66→$211,004.07下降。M12在$17下净利$52,027.60，口碑1.0。保留$17而不重复效果微弱的降价；需求变化和M10同时裁员使提价的单独益处无法测量。）
  台账 D10-2：keep（工资支出从M9在24名员工下的约$101,861降至M10–11在22名员工下的$93,475，每月节省约$8,386。M11在22名员工下净利$54,690.53，负载92.41%，拒客135.78份，口碑1.0。这支持保留此前的裁减，但不支持无限制裁员。M12另行减至20人，尽管需求下降，负载仍升至96.28%，拒客升至291.74；该次裁减需要单独复核。）
  改写栏目 market_and_rivals：M12公开报告/M13简报：五家全部营业。麦当劳$11，员工14→13，06:00–24:00；Chipotle $15，员工16→15，10:00–23:00；CAVA $14，员工16→14，10:00–24:00；达美乐$23.50，8名员工，闭店23:00→22:00（10:00开门）。对手价格不变；促销未披露。我们的$17高于Chipotle/CAVA；02:00闭店仍为最晚；麦当劳供应早餐。M12报告：拒客Chipotle约379、CAVA 388、达美乐104；经济指数.8593→.8421，人口/顾客当量不变；食材/包装为初始水平的104%，工资为103%。经济走弱和对手产能变动使需求对比更复杂；对手销售额/份额未披露。
  改写栏目 tested_facts：M12对比M11账簿/经验：员工22→20；维持$17和10:00–02:00。份数18,435→17,321（-6.0%）；销售额$313,391→$294,463（-$18,928）。工资$93,475→$85,089（-$8,386）；变动成本$130,458→$122,579（-$7,879）；租金/水电不变，为$25,359/$9,408。净利$54,690.53→$52,027.60（-$2,662.93）；口碑保持1.0。负载92.41%→96.28%；尽管份数减少，拒客仍136→292。午夜–02:00租金前贡献$1,839→$1,668支持深夜营业。节省缓冲了销售额走弱，但不能证明裁员改善了利润；M12经验中的寒冷/节假日需求疲软使人手对销售额的影响无法分离。M13简报：营业中，20名员工，现金$1,204,100.88。
  改写栏目 standing_decisions_and_open_questions：仅为M13意向——通过月度计划执行：保留$17和10:00–02:00；在完成每小时高峰复核前维持20名员工，不再裁员，也不自动支出。M12账簿：96.28%负载/292拒客要求在固定价格/营业时长的情况下测试针对性的高峰人手覆盖；深夜时段$1,668的贡献支持继续营业。M12台账：此前24→22的工资节省不能验证22→20的合理性。M12台账中M6→M7的$17→$16.50测试使份数提升1.7%，但收入减变动成本减少$2,804.59：不要重复降价。M12台账/M13简报：M1的$30,000设备投入带来的品质提升持续存在，品质1.2816；收益/回本未解决。M1–M3账簿：知名度.9743→.9670→.9619，期间未重复投放广告；$10,000广告活动的回本未解决；不自动投放广告。
- **CAVA 康涅狄格大道店** 教训：员工从16减至14；维持$14、10–24、设备和$0一次性投入。份数/销售额下降6.8%至16,087.99/$225,231.79。成本减少$14,948.90至$173,920.54；工资减少$8,247.67至$57,733.73。经营利润/净利减少$1,608.79至$51,311.25。口碑保持1.0，但负载91.05%→98.7%上升，拒客100.81→388.27。工资节省缓冲了销售额下滑，但14名员工几乎没有高峰余量。公开报告的需求下降和对手变动使销售额下滑无法仅归因于裁员。
  台账 D01-3：need_more_data（M12品质保持1.2116，高于$30,000升级前的1.18，新增投入$0，口碑1.0。经营利润/净利为$51,311.25，M11为$52,920.04。品质提升持续存在，但总体收益无法识别设备的增量利润或回本。）
  台账 D03-1：need_more_data（M12的22–24合并时段供餐797.8份：收入$11,169.90，扣除食材/其他成本$4,520.68、工资$3,222.35和水电$1,086后，租金前贡献为$2,340.87，M11为$2,088.55。这总体上支持晚间后段营业，但无法单独分离23–24时段，也无法证实其300–400增量份数和$500–$1,500增量利润的目标。）
  台账 D07-1：need_more_data（在$14不变的情况下，M12售出16,087.99份，利润$51,311.25，低于最初19,000–20,000份和$62,000–$69,000利润的条件目标。员工16→14。此前的结果仍好坏参半：M7的降价恰逢利润降至$62,452.99，而M9的复测使利润回升至$57,797.82。没有新的$14.50对比。）
  台账 D08-1：need_more_data（M8在$14.50下利润$51,535.13；M9在$14下利润$57,797.82，工资不变为$74,229.08。M12在$14下利润$51,311.25，但工资为$57,733.73，员工为14名而非18名。不同人手和需求下相近的总体利润，无法证实恢复$14.50是否能保住利润。）
  台账 D09-1：need_more_data（M12维持$14但员工16→14；份数从17,270.68降至16,087.99，经营利润/净利从$52,920.04降至$51,311.25。口碑保持1.0，而拒客100.81→388.27上升。结果低于最初18,000–19,500份和$54,000–$63,000利润的条件目标，但定价不变加上人手变动，无法分离降价的回报。）
  台账 D10-1：keep（在16名员工下，M10–M11工资为$65,981.40，而18名员工时为$74,229.08，每月节省$8,247.68。口碑保持1.0；拒客分别为0和100.81，负载分别为85.6%和91.05%。这支持保留最初的18→16裁减。M12进一步减至14人，带来98.7%负载和388.27拒客；保留D10并不意味着认可这次额外裁减。）
  改写栏目 market_and_rivals：M12报告/简报：五家全部营业；未列出促销。麦当劳$11，06–24，员工14→13；Chipotle $15，10–23，16→15；Shake Shack $17，10–02，22→20；达美乐$23.50，10–22（原为23），8名员工，保留外送调度柜。M12报告：Chipotle/Shack/达美乐拒客约379/292/104份；品质1.10/1.28/0.96，口碑1/1/0.997；麦当劳1.03/1。我们的$14高于麦当劳/低于其他几家，但并非可比的餐品组合（M12账簿/简报）。M12报告：人口/顾客当量不变；经济0.8593→0.8421（−2%）；食材/包装为初始水平的104%，工资为103%。经济走弱和对手削减人手/营业时长干扰了我们的销售额变化（M12经验/报告）。
  改写栏目 tested_facts：M11→M12账簿/经验：员工16→14；维持$14、10–24、设备和$0一次性投入。份数17,270.68→16,087.99（−6.8%）；销售额$241,789.48→$225,231.79。成本$188,869.44→$173,920.54；工资$65,981.40→$57,733.73。经营利润/净利$52,920.04→$51,311.25（−$1,608.79）；口碑保持1.0，负载91.05%→98.7%，拒客100.81→388.27。节省缓冲了销售额下滑，但14人几乎没有高峰余量；仅凭裁员无法解释销售额变化（M12经验/报告）。M12台账：M10–11的16名员工相对18名在85.6–91.05%负载下每月节省约$8,248；支持18→16，不支持16→14。M8/M9账簿：$14.50/$14在工资不变下利润$51,535/$57,798；M12台账未发现$14有可分离的持久优势。
  改写栏目 standing_decisions_and_open_questions：M13意向（M12经验/台账）：维持$14、10–24、设备和$0一次性投入；倾向于再次测试16名员工以获得高峰余量。获取每小时销售额/排队和边际人工/水电数据；只有月度计划才能落实变更。M13官方状态：营业中，14名员工，品质1.2116，口碑1.0，现金$1,009,228.66。M12台账：22–24时段供餐797.8份/销售额$11,169.90/租金前贡献$2,340.87（M11为$2,088.55）；支持深夜营业，但未单独验证23–24时段300–400额外份数/$500–$1,500利润的目标。M12台账：$30,000升级带来的1.18→1.2116品质提升持续存在；回本以及$14对比$14.50的回报未分离。10点开门/广告的回报仍未解决（M3台账；M1–3账簿）。
- **达美乐 K 街店** 教训：闭店23:00→22:00；维持$23.50、8名员工和调度柜；无新支出。份数下降6.4%至4,028.27；销售额减少$6,453.50至$94,664.23。变动成本减少$3,115.76，工资减少$1,231.39，水电减少$163.80；租金不变为$6,881。经营利润/净利减少$1,942.55至$8,964.39。口碑0.9958→0.9969上升；负载104.47%→99.58%有所缓解，拒客203.14→103.59。品质保持0.9577。报告的季节性需求疲软干扰了营业时长测试：成本降低不能证实提前闭店改善了利润。
  台账 D04-1：need_more_data（最初的降价恰逢M3→M4利润$13,753.88→$14,690.03上升，随后M5为$12,329.52。十二月维持较新的$23.50客单价并缩短了营业时长：销售额$94,664.23，经营利润$8,964.39。没有新的$24.50与$25.50对比，无法证实最初降价的持久益处或撤回降价的益处。）
  台账 D08-1：need_more_data（在$23.50不变的情况下，M11→M12份数4,302.88→4,028.27下降；收入减变动成本$52,298.09→$48,960.35下降；经营利润$10,906.94→$8,964.39下降。营业时长同时缩短，而负载104.47%→99.58%有所缓解，口碑0.9958→0.9969回升。另外，片区公告报告季节性需求走弱。这些观察无法分离降价的效果，也无法确定更优的客单价。）
  台账 D10-1：need_more_data（在保留8名员工的情况下，M11→M12负载104.47%→99.58%有所缓解，拒客203.14→103.59减少，口碑0.9958→0.9969上升。然而，份数下降6.4%，营业时长缩短一小时。工资支出$32,380.75→$31,149.36下降，并未再次裁员；经营利润$10,906.94→$8,964.39下降。十二月显示在这些条件下服务有所改善，但未解决十一月的服务压力，也无法在季节性需求变化后确定8名员工为常设水平。）
  改写栏目 market_and_rivals：M12公开报告/简报：5家全部营业；对手维持价格/营业窗口但削减了人手。麦当劳$11，14→13，06:00–00:00；Chipotle $15，16→15，10:00–23:00；Shake Shack $17，22→20，10:00–02:00；CAVA $14，16→14，10:00–00:00。对手品质1.03/1.10/1.28/1.21；我们的$23.50/0.9577（M13状态）仍是价格最高/品质最低，并非已证实的溢价。M12报告：Chipotle/Shack/CAVA拒客≈379/292/388；他们的裁员和更长营业时长不能证明人手最优或有利可图。人口/顾客当量持平；经济0.8593→0.8421；食材/包装为初始水平的104%，工资为103%。M12台账D08-1提到季节性需求疲软，干扰了我们的营业时长/价格推断。
  改写栏目 tested_facts：M12账簿/经验对比M11：10:00–23:00→10:00–22:00；维持$23.50、8名员工、调度柜；无新支出。份数4,302.88→4,028.27（−6.4%）；销售额$101,117.73→$94,664.23；变动成本$48,819.64→$45,703.88；贡献$52,298.09→$48,960.35。工资$32,380.75→$31,149.36；水电$2,129.40→$1,965.60；租金不变为$6,881。经营利润/净利$10,906.94→$8,964.39（−$1,942.55）。品质保持0.9577；口碑0.9958→0.9969；负载104.47%→99.58%；拒客203.14→103.59。M13状态：现金$301,861.41。M12经验/台账D08-1/D10-1：季节性疲软干扰了营业时长测试；成本降低和服务改善既不能证明利润益处，也不能证明人手最优。
  改写栏目 standing_decisions_and_open_questions：M13意向（M12经验；M13状态）：暂时保留$23.50、8名员工、10:00–22:00和调度柜；无新支出。仅通过月度计划执行。M12账簿/台账D10-1：负载/拒客下降和口碑上升不足以支持再次裁员，也无法确定需求恢复后的高峰人手覆盖。下一步评估受控的22:00–23:00重新开放测试：增量贡献对比可避免的人工/水电，并考虑季节性和对手裁员（M12报告/台账）。M12经验：仅凭成本节省不能表明提前闭店提高了利润。M12台账D04-1/D08-1：最优客单价和撤回过去降价的益处仍未解决；在得出结论前，先将价格与营业时长、需求和产能分离。

## 三、全程结果

### 3.1 汇总

| 店 | 人格 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 总水电 | 裁判通过 | 裁判拒绝 | 检查器退回 | 仍含糊送审 | 期末价格 | 期末员工 / 小时 | 期末质量 | 持有不动能赚 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | - | +291,263 | 791,263 | 500,000 | 3,331,612 | 35,000 | 5,000 | 89,100 | 12 | 0 | 5 | 0 | 11 | 13 / 18 | 1.03 | 274,254 |
| Chipotle 2000 Penn 店 | - | +667,837 | 1,067,837 | 400,000 | 3,210,729 | 25,000 | 5,000 | 87,048 | 12 | 0 | 3 | 0 | 15 | 15 / 13 | 1.10 | 610,762 |
| Shake Shack 杜邦环岛店 | - | +709,101 | 1,204,101 | 495,000 | 3,995,521 | 40,000 | 10,000 | 110,544 | 12 | 0 | 10 | 0 | 17 | 20 / 16 | 1.28 | 600,791 |
| CAVA 康涅狄格大道店 | - | +649,229 | 1,009,229 | 360,000 | 3,058,694 | 38,000 | 8,000 | 90,138 | 12 | 0 | 6 | 0 | 14 | 14 / 14 | 1.21 | 550,104 |
| 达美乐 K 街店 | - | +129,861 | 301,861 | 172,000 | 1,298,015 | 9,000 | 4,000 | 24,734 | 12 | 0 | 8 | 0 | 23.5 | 8 / 12 | 0.96 | 98,476 |
| **全镇** |  | **+2,447,291** | 4,374,291 | 1,927,000 | 14,894,571 | 147,000 | 32,000 | 401,564 | 60 | 0 | 32 | 0 |  |  |  | 2,134,387 |

"持有不动能赚"是 --hold 文件给出的各店累计净利：同一世界、同样的月数、裁判记录的同样年景与成本指数下，五家店都按兵不动时的重放结果（`hold_same_conditions.py`）。

### 3.2 当月净利逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | -11,159 | +26,668 | +24,400 | +29,242 | +32,179 | +36,682 | +27,744 | +28,754 | +28,731 | +17,664 | +26,430 | +23,930 |
| Chipotle 2000 Penn 店 | +25,105 | +53,484 | +58,581 | +58,724 | +60,757 | +66,373 | +63,145 | +54,635 | +62,507 | +49,513 | +60,571 | +54,443 |
| Shake Shack 杜邦环岛店 | +10,645 | +61,311 | +71,308 | +71,816 | +63,839 | +75,676 | +70,183 | +65,686 | +66,948 | +44,970 | +54,691 | +52,028 |
| CAVA 康涅狄格大道店 | +12,063 | +55,748 | +63,388 | +65,393 | +66,349 | +65,213 | +62,453 | +51,535 | +57,798 | +45,058 | +52,920 | +51,311 |
| 达美乐 K 街店 | -2,322 | +11,648 | +13,754 | +14,690 | +12,330 | +14,368 | +11,769 | +12,330 | +12,195 | +9,228 | +10,907 | +8,964 |

### 3.3 客流（份）逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 24,412 | 24,848 | 23,605 | 25,521 | 27,160 | 27,192 | 26,106 | 25,534 | 25,530 | 21,941 | 23,385 | 22,096 |
| Chipotle 2000 Penn 店 | 15,333 | 15,671 | 16,263 | 15,964 | 17,180 | 18,451 | 18,930 | 17,461 | 18,954 | 16,517 | 16,864 | 15,688 |
| Shake Shack 杜邦环岛店 | 16,340 | 16,572 | 17,888 | 19,791 | 19,039 | 21,443 | 21,803 | 21,441 | 21,137 | 17,455 | 18,435 | 17,321 |
| CAVA 康涅狄格大道店 | 15,859 | 16,046 | 17,170 | 18,051 | 18,784 | 18,745 | 19,309 | 17,470 | 18,846 | 16,327 | 17,271 | 16,088 |
| 达美乐 K 街店 | 3,938 | 4,324 | 4,507 | 4,793 | 4,609 | 4,500 | 4,476 | 4,741 | 4,730 | 4,165 | 4,303 | 4,028 |

### 3.4 月末现金逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 488,841 | 515,508 | 539,908 | 569,150 | 601,328 | 638,010 | 665,755 | 694,508 | 723,239 | 740,903 | 767,332 | 791,263 |
| Chipotle 2000 Penn 店 | 425,105 | 478,589 | 537,170 | 595,894 | 656,651 | 723,024 | 786,169 | 840,804 | 903,311 | 952,824 | 1,013,395 | 1,067,837 |
| Shake Shack 杜邦环岛店 | 505,645 | 566,956 | 638,264 | 710,080 | 773,919 | 849,594 | 919,778 | 985,464 | 1,052,412 | 1,097,383 | 1,152,073 | 1,204,101 |
| CAVA 康涅狄格大道店 | 372,063 | 427,811 | 491,199 | 556,592 | 622,940 | 688,153 | 750,606 | 802,141 | 859,939 | 904,997 | 957,917 | 1,009,229 |
| 达美乐 K 街店 | 169,678 | 181,327 | 195,080 | 209,770 | 222,100 | 236,468 | 248,237 | 260,567 | 272,762 | 281,990 | 292,897 | 301,861 |

### 3.5 质量逐月（上限 1.4）

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 1.03 | 1.03 | 1.03 | 1.03 | 1.03 | 1.03 | 1.03 | 1.03 | 1.03 | 1.03 | 1.03 | 1.03 |
| Chipotle 2000 Penn 店 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 |
| Shake Shack 杜邦环岛店 | 1.28 | 1.28 | 1.28 | 1.28 | 1.28 | 1.28 | 1.28 | 1.28 | 1.28 | 1.28 | 1.28 | 1.28 |
| CAVA 康涅狄格大道店 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 |
| 达美乐 K 街店 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 |

### 3.6 每日营业小时逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 | 第 4 月 | 第 5 月 | 第 6 月 | 第 7 月 | 第 8 月 | 第 9 月 | 第 10 月 | 第 11 月 | 第 12 月 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 |
| Chipotle 2000 Penn 店 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| Shake Shack 杜邦环岛店 | 14 | 14 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| CAVA 康涅狄格大道店 | 13 | 13 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |
| 达美乐 K 街店 | 14 | 12 | 12 | 12 | 12 | 12 | 13 | 13 | 13 | 13 | 13 | 12 |

### 3.7 运行配置

- 命令：`python town.py --mode llm --months 12 --seed 1 --role-model openai/gpt-6.1-sol --role-base-url https://modelhub.renlab.ai/v1 --role-api chat_reasoning --role-reasoning-effort high --role-max-tokens 16000 --role-budget-usd 20.0 --allow-remote-role --json-mode --env-model openai/gpt-6.1-sol --env-api chat_reasoning --env-reasoning-effort high --env-max-output-tokens 16000 --env-fallback abort --role-fallback abort --reflection --memory-mode card --restaurant-profiles profiles/dc_foggy_dupont_2025.json --scenario scenarios/dc_2025.json --brand-stories --plan-detail specific --history-months 6 --timeout 900 --max-retries 2 --api-budget-usd 4.0 --output-dir outputs/v09_dc/run5_card_high_12m`
- 老板模型 openai/gpt-6.1-sol，223 次调用，0 次失败；裁判 openai/gpt-6.1-sol（chat_reasoning，effort high），12 次调用，0 次失败，实际扣费 0.731 美元；用时 127 分钟；状态 complete。
- 规则：plan_detail specific；营业时间模型 dayparts；质量投入 diminishing；区位租金系数 {}；景气 model。
- 真实地点：central Washington, DC, between the George Washington University campus and Dupont Circle；片区 杜邦环岛（Dupont Circle，9,000 人）, 金三角（Golden Triangle，19,000 人）, 雾谷（GWU）（Foggy Bottom，18,600 人）, 西端（West End，14,500 人）, 法拉格特广场（Farragut Square，18,000 人）；简报 12 个月；成本指数 开；合同 关，收购 关。
- 统计：{"proposals": 60, "manual_proposals": 0, "executed": 60, "no_effect": 0, "rejected_by_environment": 0, "rejected_by_engine": 0, "fallback_holds": 0, "environment_fallbacks": 0, "bankruptcies": 0, "entries": 0, "reflections": 60, "reflection_failures": 0, "card_updates": 60, "plans_returned_for_detail": 32, "vague_plans_submitted": 0, "contracts_awarded": 0}

## 四、我的总结（run5：v0.9.2 工作卡 + 独立记录 + 按地址读取，店长与裁判均开 high 推理，华盛顿五家真实店，2025 年 1–12 月全年）

**这轮改了什么**：与 run4 同一个世界、同一份逐月简报、同一个裁判提示词（逐字相同）、同一个店长模型 gpt-6.1-sol、同样的 high 推理强度。只改两件事：v0.9.2 把三处文本上限放宽（计划正文 400→1000 字符、台账证据 300→600、台账条目 240→500），经济规则、提示词、结算一字未动；跑满 12 个月。接口从 OpenRouter 换到 modelhub.renlab.ai（同一个模型，名字写成 openai/gpt-6.1-sol）。前两次启动分别因 OpenRouter 余额不足（HTTP 402）和裁判没走推理接口（HTTP 400，max_tokens 不被接受）而中止，目录 `run5_card_high_12m_aborted_402` / `_aborted_400` 保留；第三次从第 1 月完整跑完。

**费用与调用**：店长 223 次调用（60 份计划、32 次具体性检查器退回后重交、11 次复盘前读记录、60 次复盘、60 次改卡），裁判 12 次；235 次全部成功，零重试、零兜底。按 gpt-6.1-sol 牌价估算 9.65 美元（店长 8.92、裁判 0.73；输入 326 万 token，其中缓存命中 29 万，输出 36.9 万，其中推理 24.8 万）。hub 不回报实际扣费，这只是估算。耗时 2 小时 7 分（店长平均每次 31 秒，裁判 59 秒）。

### 4.1 结果（12 个月，对照同年景持有）

| 店 | 本轮 12 个月净利 | 同年景持有 | 差额 | 上半年差额 | 下半年差额 |
|---|---|---|---|---|---|
| 麦当劳 | +291,263 | 274,254 | +17,009 | −67,777 | +84,786 |
| Chipotle | +667,837 | 610,762 | +57,075 | −39,560 | +96,636 |
| Shake Shack | +709,101 | 600,791 | +108,310 | −16,365 | +124,675 |
| CAVA | +649,229 | 550,104 | +99,125 | +1,400 | +97,724 |
| 达美乐 | +129,861 | 98,476 | +31,385 | −7,062 | +38,447 |
| 全区 | +2,447,291 | 2,134,387 | +312,904（+14.7%） | −129,364（−9.7%） | +442,268（+55.5%） |

逐月全区差额：−171,198 / −9,097 / −12,915 / +3,339 / +20,907 / +39,600 / +48,595 / +45,950 / +56,911 / +87,174 / +91,474 / +112,164。累计到第 9 月才转正（+22,092）；最后三个月贡献 +290,812，占全年差额的 93%。图见 `profit_vs_hold.png`（每店当月净利对持有，月份下方是当月执行的动作）和 `monthly_pnl_vs_real.png`（收入与成本对财报）。

### 4.2 这一年分三段

**第 1 月：开局投入反射，比 run4 更重。** 五家店手里只有估算的参考月、空卡片、空台账，一次性投入 11.5 万美元（麦当劳装修 3 万、Chipotle 冷藏设备 2 万、Shake Shack 烤台 3 万、CAVA 保温设备 3 万、达美乐保温柜 5 千）、广告 3.2 万、招 8 人（Chipotle 3、Shake Shack 2、CAVA 2、达美乐 1）；麦当劳把客单价从 11 提到 11.5 并关掉 00–06。全区当月净利 34,333，持有 205,531，差 −171,198（run4 第 1 月是 −124,867：投入 10.5 万、广告 2.3 万、招 2 人）。五份理由都是同一个模板："参考月负载 85%，先补高峰人手；先修资料里写的弱点（卫生、缺货、出餐一致性、冷披萨）；再小额测广告"。卡片为空时，店长把品牌故事里的"竞争劣势"当成了待办清单。

**第 2–9 月：一步一测的价格阶梯，台账记账，再没花过一分钱一次性投入。** 第 3 月第一批台账到期，8 条 drop 里 5 条是第 1 月的广告（"知名度 0.970→0.9785，三个月后退到 0.974，增量利润无法确认"）、3 条是第 1 月的招人（Chipotle："21 人三个月负载 67–71%，零拒客，不能作为常规"）。随后四家店各自走了一条价格阶梯：Chipotle 17→16→15.5→15，Shake Shack 19→18→17→16.5，CAVA 15.5→15→14.5→14，达美乐 27→25.5→24.5→23.5；麦当劳先往上试 11.5、12，再退回 11.5、11，回到起点。每一步都在下月台账里拿账簿对上一步（份数、收入、工资不变、利润），赢了 keep，输了 drop：Shake Shack 的 16.5 "份数 +1.7%，但收入减可变成本少了 2,805" → drop，回到 17；第 8 月 Chipotle 和 CAVA 各做了一次反向试验（15→15.5、14→14.5），利润分别少了 8,510 和 10,918（里面有 8 月年景 −3% 的成分），第 9 月都退回去并把结论写进台账。10–13% 的降价换来 12–20% 的份数：全年收入比持有高 Chipotle +11.8%、Shake Shack +10.4%、CAVA +16.6%、达美乐 +3.7%，工资也多付了 5–14%，净利仍然高。

**第 10–12 月：联邦政府停摆，集体裁员。** 裁判按简报把 10 月全区需求设为 −8%，金三角和法拉格特再 −10%（停摆加新一轮联邦离职），11 月 +3%（11 月 13 日复工、补发工资），12 月 −2%（严寒，雾谷放假 −10%）。持有线在这三个月掉到接近零（全区持有 79,260 / 114,044 / 78,512；麦当劳持有 −2,947 / +6,514 / −2,081）。五家店在 10 月同时裁员（麦当劳 16→14、Chipotle 20→18、Shake Shack 24→22、CAVA 18→16、达美乐 9→8），11、12 月继续裁，年末人手 70 人，比年初 85 人少 15 人，比第 1 月高峰 93 人少 23 人。工资省下来，负载被推到 93–100%：12 月全区拒客 1,163 份（约 18,500 美元收入），而口碑几乎没动（四家 1.000，达美乐 0.997）。这三个月差额 +290,812，是全年跑赢持有的主体。

### 4.3 店长用了 `read` 吗

11 次、29 个地址：28 个账簿（`books/Mxx`）、1 个台账条目（达美乐第 4 月读 `ledger/D02-1`）。全部在复盘阶段，计划阶段 0 次（run4 有 1 次）。时间点很集中：第 1 月 CAVA 读参考月；第 3 月四家店同时读 M00–M02 对账（第一批台账到期）；第 6 月 Chipotle、第 9 月 Shake Shack 和达美乐、第 11、12 月 Shake Shack 回头读 M06–M11 比较裁员前后。读出来的数字直接进了裁定证据（Shake Shack 第 12 月引用 M9 的 101,861 工资对 M10–11 的 93,475）。每店读取次数：Shake Shack 4、Chipotle 2、CAVA 2、达美乐 2、麦当劳 1。读的仍然只有账簿；教训、往月计划、栏目没有人读过。

### 4.4 台账：116 条裁定

29 keep（25%）、72 need_more_data（62%）、15 drop（13%）；run4 是 11 / 40 / 4（20% / 73% / 7%）。

- **drop 的 15 条**都是能用账簿反驳的：5 笔第 1 月广告、3 次第 1 月招人、6 个被下一步价格试验取代的价位、1 次 Shake Shack 第 2 月的裁员（第 6 月回头看："23 人的产能 20,998 份装不下 17 美元时的 21,735 份需求"）。
- **keep 的 29 条**：价格阶梯里赢了的每一步、营业窗口（麦当劳 06–24、CAVA 10–23、Shake Shack 午夜–02、达美乐 22–23 那一小时和 22 点关门）、10 条裁员（证据都是"工资少 X、份数几乎不变、零拒客"）、两件设备（Chipotle 冷藏、达美乐保温柜）和达美乐第 1 月的那一个人。
- **need_more_data 的 72 条里 55 条来自 6 个条目**，每月重判一次、每次结论一样："品质 +0.03 一直在，但收益分离不出来"（四家店的第 1 月设备，各 10 次）、"10–11 点两个小时的贡献分不出新增的那一小时"（Chipotle，10 次）、"22–24 点的贡献支持深夜营业，但分不出当初写的目标"（CAVA，8 次）。台账没有"现有账目无法判定，结案"这个出口，这些条目会一直滚下去，每月占裁定篇幅的一半。

### 4.5 裁判

- 60 份计划全部可受理，`check` 逐项核对（价位 5–60、人手限额、窗口、能力卡）。32 份计划（53%）先被 v0.7.1 的具体性检查器退回一次（run4 是 30 份里 14 份），我逐条查了触发句：32 次全是误判，店长写的是"本月不做广告、促销或新投入"或"宣传现有菜品、不打折"，检查器看到 advertising / promotion 这个词就按"写了措施没写金额"退回，店长改个措辞再交就过了。这是检查器不识别否定句的老问题，白花 32 次调用（约 1.3 美元），没有改变任何决定。
- 年景逐月跟简报：1 月严寒加就职典礼冷清 −5%（雾谷 −6%），2 月 −1%（联邦返岗，金三角 +3%、法拉格特 +4%，雾谷开学 +5%），3 月 +3%（樱花，食材 1.01），4 月 −1%（食材 1.02），5 月 −2%（雾谷暑期 −8%，杜邦 WorldPride +4%，西端 +2%），6 月 +1%（杜邦再 +1%，食材 1.03），7 月 −1%（WorldPride 退潮：杜邦 −4.8%、西端 −2%；工资指数 1.026，DC 最低工资 7 月 1 日涨到 17.95），8 月 −3%（8 月 11 日联邦安全接管，食材 1.04），9 月 −0.5%，10 月 −8%（停摆；10 月 CPI 未发布），11 月 +3%，12 月 −2%。裁判每月都写"同比不是环比、去年的事不重复扣"，这从 run3 起一直稳定。
- 下半年每条裁员的 reason 都带一句"高峰时段产能不保证、拒客和口碑由小时规则决定"，提醒了但没有替引擎惩罚，这是对的：拒客进了账（revenue_turned_away），口碑由引擎的负载规则给，它几乎没动。

### 4.6 逐月四项（提案 / 环境反馈 / 下月反应 / 环境变化）

| 月 | 提案 | 环境反馈 | 下月反应 | 环境变化 |
|---|---|---|---|---|
| 1 | 五家全投入：一次性 11.5 万、广告 3.2 万、招 8 人；麦当劳 11→11.5 并关 00–06 | 全部可受理；品质增量由引擎按投入额计（+0.0316 / +0.0243 / +0.0316 / +0.0316 / +0.0077），广告记入各自片区 | 第 2 月全部停掉广告和投入；Shake Shack 裁回 23、CAVA 裁回 18；达美乐降到 25.5 并 22 点关门 | 严寒加就职典礼 −5%，雾谷 −6%、法拉格特 −2%；成本基线 1.00 / 1.00 |
| 2 | 麦当劳维持；Chipotle hold；Shake Shack −2；CAVA −1；达美乐 25.5、10–22 | 可受理；提醒 Shake Shack 裁员后午餐可能拥堵 | 第 3 月麦当劳试 12，Shake Shack 延到 02 点，CAVA 延到 00 点；四家读 M00–M02 对账，第一批台账清算 8 条 drop | −1%；金三角 +3%、法拉格特 +4%、雾谷 +5% |
| 3 | 麦当劳 12；Chipotle hold；Shake Shack 10–02；CAVA 10–00；达美乐维持 | 可受理；Shake Shack 过夜"属于其业态支持的夜间服务" | 麦当劳 12 失败（份数 −5%）退回 11.5；Chipotle −1；Shake Shack 降 18 并补回 +2 人；CAVA 降 15；达美乐降 24.5 | +3%（樱花）；金三角 +3%、雾谷 −2%；食材 1.01 |
| 4 | 麦当劳 11.5；Chipotle −1；Shake Shack 18、+2；CAVA 15；达美乐 24.5 | 可受理；对 Chipotle 裁员提午餐拥堵 | 麦当劳再降到 11；Chipotle 降 16；CAVA 降 14.5；Shake Shack、达美乐维持 | −1%；雾谷 +2%；食材 1.02；首次拒客（达美乐 39 份） |
| 5 | 麦当劳 11；Chipotle 16；Shake Shack 维持；CAVA 14.5；达美乐维持 | 可受理；"降价不另算促销效果" | 麦当劳 −1 人；Chipotle 15.5；Shake Shack 17；达美乐 −1 人；CAVA 维持 | −2%；雾谷暑期 −8%，杜邦 WorldPride +4%，西端 +2% |
| 6 | 麦当劳 −1；Chipotle 15.5；Shake Shack 17；CAVA 维持；达美乐 −1 | 可受理；"后果由小时产能规则决定" | Chipotle 15；Shake Shack 16.5；CAVA 14；达美乐延到 23 点；麦当劳维持 | +1%；杜邦再 +1%；食材 1.03；Shake Shack 负载 95%、拒客 293 |
| 7 | Chipotle 15；Shake Shack 16.5；CAVA 14；达美乐 10–23；麦当劳维持 | 可受理；"降价不给促销加成" | 三家降价后利润反降（Chipotle −3.2k、Shake Shack −5.5k、CAVA −2.8k，工资指数同月 +2.6%）→ 第 8 月 Chipotle 回 15.5、CAVA 回 14.5、Shake Shack hold、麦当劳 −1、达美乐降 23.5 | −1%；杜邦 −4.8%、西端 −2%、雾谷 −4%；工资 1.026 |
| 8 | 麦当劳 −1；Chipotle 15.5；Shake Shack hold；CAVA 14.5；达美乐 23.5 | 可受理；达美乐"按现有菜单重定价，不算全国促销" | 反向试验失败（−8.5k、−10.9k）→ 第 9 月 Chipotle、CAVA 退回 15 / 14；Shake Shack −1；Shake Shack 和达美乐读 M06–M08 | −3%（8 月 11 日安全接管）；杜邦 −1%、法拉格特 −2%、雾谷 +6%；食材 1.04 |
| 9 | Chipotle 15；CAVA 14；Shake Shack −1；麦当劳、达美乐维持 | 可受理；"拒客和口碑由实际需求决定" | 简报预告停摆 → 第 10 月五家同时裁员（−2 / −2 / −2 / −2 / −1），Shake Shack 回 17 | −0.5%；金三角、法拉格特 +1%；雾谷 +4%（开学） |
| 10 | 五家裁员；Shake Shack 17 | 可受理；达美乐"已有服务压力下裁员仍允许，拒客和口碑由小时负载决定" | 全区净利 166k 对持有 79k；第 11 月 Chipotle 再 −2，其余维持；Shake Shack 读 M08–M09 | −8%（停摆）；金三角、法拉格特 −10%、雾谷 −4%、杜邦 −2%；10 月 CPI 未发布 |
| 11 | Chipotle −2；其余四家维持 | 可受理；提醒 Chipotle"午餐集中需求可能造成拒客与口碑损失" | Chipotle 负载 99.8%、拒客 464 仍再 −1；麦当劳 −1；Shake Shack −2；CAVA −2；达美乐关回 22 点 | +3%（11 月 13 日复工、补发工资）；金三角、法拉格特 +6%、杜邦 +2%、雾谷 −1% |
| 12 | 麦当劳 −1；Chipotle −1；Shake Shack −2；CAVA −2；达美乐 10–22 | 可受理；四条裁员 reason 都写"高峰产能不保证" | 第 13 月意向（卡片）：五家都"暂时维持当前价格与人手，盯高峰拒客"；Chipotle、CAVA 写"考虑重测增加高峰人手"，达美乐"考虑重开 22–23 点"；没有人打算再投入或广告 | −2%（严寒）；金三角 −3%、雾谷 −10%（放学）、杜邦 −1%；全区拒客 1,163 份 |

### 4.7 和 run4 的前 6 个月比

同一世界、同一提示词、同一模型、同一推理强度：run4 前 6 个月全区 −5,998（−0.4%），run5 前 6 个月 −129,364（−9.7%）。差在第 1 月多花了 4.5 万（投入 +1 万、广告 +0.9 万、多招 6 人）和麦当劳 2–4 月对持有少赚 3 万（提价到 11.5 / 12 加上关掉 00–06，持有是 24 小时 11 美元）。两轮的裁判各自定乘数，持有线不同，所以跨轮只能各比各的持有。方向一致的是：第 1 月都是集体投入反射，之后都一分钱不花；第 3 月都是台账集中清算第 1 月的决定；都没有人跟进 Shake Shack 的深夜（本轮它第 3 月就推到 02 点，全年独占）。

### 4.8 跑赢 14.7% 是什么、不是什么

是三件事：（1）价格阶梯是用账簿一步一步测出来的，输了会退回，这是这轮最像"经营"的行为；（2）停摆月份按简报裁员，持有线没裁；（3）全年没有第二次冲动花钱。不是真实市场的结论，有两个引擎属性在帮忙，必须写明：

- 引擎的价格弹性（吸引力 ∝ (参考价 / 价)^1.35，再按份额分配）让 10–13% 的降价换来 12–20% 的份数，四家店的毛利额都涨了。真实 2025 年这五家连锁的美国同店销售额变化在 −1.7% 到 +4% 之间，没有哪家靠降价把客流拉高两成。
- 口碑规则对拒客的惩罚很弱：12 月 Chipotle 负载 99%、拒客 379 份，CAVA 99%、388 份，口碑仍是 1.000。"裁到 99% 负载"在沙盒里几乎没有代价，店长也就一路裁下去。要让裁员有代价，得重新标定负载→口碑的速度；那是冻结之后的经济规则改动，不在本轮。
- 第 1 月的 11.5 万设备投入全年没被任何台账"证明回本"，但按引擎公式它一直在起作用：品质 +0.02–0.03 抬高同样比例的吸引力，我粗算每店每月 2–4 千美元毛利，8–12 个月回本。店长看不出来，是因为同月还改了价格和人手，账簿里分离不出这一项。

### 4.9 暴露的问题

1. 开局投入反射没有变，而且更重（4.2）。卡片为空时，品牌故事里的"弱点"被当作待办清单。
2. need_more_data 不结案：6 个条目被重判 55 次，占全部裁定的 47%。
3. 读取仍只读账簿，计划阶段零读取；没有人读过教训、往月计划或栏目。
4. 卡片套话：五张卡的 standing_decisions 都以"Only monthly plans execute changes / Card edits execute nothing"收尾；goals_and_constraints 四家店全年为空，只有 Chipotle 写了 11 次。
5. 具体性检查器退回率 53%（32 / 60），全部是把"本月不做广告 / 促销"的否定句误判为没写金额的措施；每次多一次调用（合计约 1.3 美元）。下一版应让 `plan_detail_errors` 识别否定句（no / without / do not repeat / $0）。
6. 年末裁到 99% 负载没有代价（引擎属性，4.8）。
7. 输入长度：裁判平均 16.1k token、店长 13.7k，12 个月没出问题，但按店数外推会（设计见 docs/CONTEXT_MANAGEMENT_DESIGN_zh.md）。这轮就是 v0.10 上下文管理的 full 模式对照基线。

### 4.10 下一步（待安排）

- v0.10 上下文管理：先冻结 v0.9.2 提示词，用同种子 3 个月 low 推理做新旧对照，再决定默认值。
- 台账加"closed"裁定（现有账目无法判定，停止重判），或限制同一条目的重判次数。
- 具体性检查器识别否定句（本轮 32 次退回全是误判）。
- 开局反射消融：第 1 月禁止一次性投入，或给店长一份真实的 M00 账簿而不是估算。
- 负载→口碑的标定（冻结后改）。
- 麦当劳资料里"卫生和深夜安全"那句的来源（上次未定）。
