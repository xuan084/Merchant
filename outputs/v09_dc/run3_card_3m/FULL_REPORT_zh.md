# 华盛顿特区 Foggy Bottom 至 Dupont Circle 片区 五家真实快餐店 3 个月运行完整报告（run3_card_3m）

**地点**：华盛顿特区 Foggy Bottom 至 Dupont Circle 片区，英文 central Washington, DC, between the George Washington University campus and Dupont Circle。真实地点，五个片区：杜邦环岛（Dupont Circle）、金三角（Golden Triangle）、雾谷（GWU）（Foggy Bottom）、西端（West End）、法拉格特广场（Farragut Square）。
**模拟时段**：2025-01 至 2025-03（第 1 月 = January 2025，第 3 月 = March 2025；每月简报给的是该月的真实数据）。
**五家店（真实门店）**：麦当劳 M 街店 McDonald's (1916 M St NW)，1916 M Street NW, Washington, DC 20036 (19th and M, Golden Triangle)；Chipotle 2000 Penn 店 Chipotle Mexican Grill (2000 Pennsylvania Ave NW)，2000 Pennsylvania Avenue NW, Lobby 15, Washington, DC 20006 (The Shops at 2000 Penn / Western Market, at the George Washington University campus)；Shake Shack 杜邦环岛店 Shake Shack (Dupont Circle)，1216 18th Street NW, Washington, DC 20036 (18th Street and Jefferson Place, just south of Dupont Circle)；CAVA 康涅狄格大道店 CAVA (1222 Connecticut Ave NW)，1222 Connecticut Avenue NW, Washington, DC 20036 (Connecticut Avenue between M and N Street, south of Dupont Circle)；达美乐 K 街店 Domino's Pizza (2029 K St NW)，2029 K Street NW, Suite 2, Washington, DC 20006 (K Street between 20th and 21st, at the edge of the West End and the Golden Triangle)。


程序版本 0.9.0；输出目录 `outputs/v09_dc/run3_card_3m`。数据来自 `events.jsonl`、`financial_ledger.csv`、`initial_world.json`。老板的提案和裁判理由原文是英文，本文给中文译文（未翻译的保留英文并在文末列出），原文见同目录 `MONTHLY_REPORT_zh.md`。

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

每月一次调用：一条系统提示（约 11,704 字符）加一个 JSON 包（第 1 月约 31,601 字符，12,400 个输入 token）。JSON 包有 4 个顶层部分：`snapshot`, `proposals`, `env_kind`, `briefing`。原文逐月保存在 `prompts.jsonl`。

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
- 全区景气乘数 0.96（景气指数 1.0 → 0.96）：严寒、降雪和出行受阻压低需求；连锁客流和就业疲弱加强了谨慎。游行活动提供有限抵消。
- 金三角：需求乘数 0.99，人口变化 +0：市中心通行受阻在全区效应之外略微削弱办公区生意；尚不假定返岗令已经落实。
- 雾谷（GWU）：需求乘数 1.03，人口变化 +0：1 月 13 日开学在寒假后恢复了部分校园活动；这是出勤，不是常住人口增长。
- 法拉格特广场：需求乘数 0.98，人口变化 +0：密集的市中心办公核心区尤其受就职典礼期间的通行限制和往年人群缺席的影响。
- 成本指数：食材包装 1.0，工资 1.0（environment_model）：1 月确立本年度的成本基线。年度商品价格比较和现行最低工资不构成相对该基线的额外变化。
- 裁判公告：1 月的严寒、降雪和出行受阻使全区需求下降 4%。人民大游行提供有限抵消，但移至室内的就职典礼没有带来往年的人群。雾谷因 1 月 13 日开学略有提振；市中心办公区面临额外的通行干扰。联邦返岗令不视为立即的出勤激增。不施加人口变动。食品和工资成本指数从 1.0 起步：已报道的年度通胀不是在本年 1 月基线之上的额外涨幅。五份计划全部可受理。质量支出按本区的边际递减规则形成持久改善；广告建立认知度，而不是自动的促销提振。全国品牌的公告不覆盖提交的本地计划。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 客单价定为 12 美元，保持价值定位。每天 06:00–24:00 营业，取消稀薄的夜班，保留早餐和晚间服务。招 1 名全职当量员工，从 18 人增至 19 人，支撑高峰时段服务。投入 15,000 美元翻新餐厅，采用耐用易清洁的台面并更换垃圾（原文到此截断） | 价格 12，开门 06:00，关门 24:00，招人 1，quality_investment_refurbishment 15,000，quality_investment_training 5,000 | - | 通过 | 审核：12 美元客单价、06:00–24:00 窗口、招 1 人和合计 20,000 的翻新/培训投入均可受理。明确给出的窗口可以变动超过四小时。员工变为 19 人；现金满足招人和支出要求。 理由：计划保留早餐、取消夜间服务，并为可受理的清洁和服务改善投入资金。 | 执行：价格 12，支出 20,000，时间 -6 小时，营业窗口 06:00-00:00，员工 +1，质量 +0.0243。引擎备注：quality_delta set to 0.0243 by the town's rule for a spend of 20000 |
| Chipotle 2000 Penn 店 | 客单价保持 17 美元。招 1 名全职当量员工至 19 人，支撑高峰排队服务和清洁。每天 10:00–23:00 营业，抓早到的午餐订单，不做早餐。投入 25,000 美元做持久的质量改善：15,000 美元买食材保温和备餐设备以减少断货，10,000 美元做食品安全、补货（原文到此截断） | 价格 17，招人 1，开门 10:00，关门 23:00，quality_equipment 15,000，quality_training 10,000，广告 5,000 | - | 通过 | 审核：17 美元客单价不变、10:00–23:00 窗口、招 1 人、25,000 质量投入和 5,000 校园片区广告均可受理。13 小时窗口都在已服务的时段内；员工变为 19 人。总支出在现金和月度上限内。 理由：设备、培训和新增员工支撑可靠性；本地广告面向返校的校园顾客。 | 执行：价格 17，支出 25,000，时间 +1 小时，营业窗口 10:00-23:00，员工 +1，质量 +0.0283，广告 5,000 投雾谷（GWU）。实扣 30,000，比参数合计 5,000 多 25,000（裁判补的金额）。引擎备注：quality_delta set to 0.0283 by the town's rule for a spend of 25000 |
| Shake Shack 杜邦环岛店 | 客单价保持 19 美元，营业时间保持 10:00–24:00。招 1 名全职当量员工至 24 人，加强午晚餐覆盖。投入 15,000 美元买厨房订单分流设备，5,000 美元培训员工（点单准确、汉堡一致性、取餐交接）。花 8,000 美元向杜邦环岛居民和附近小型办公室员工做广告，突出（原文到此截断） | 价格 19，开门 10:00，关门 24:00，招人 1，quality_investment_equipment 15,000，quality_investment_training 5,000，广告 8,000 | - | 通过 | 审核：19 美元客单价和 10:00–24:00 窗口不变、招 1 人、20,000 设备/培训投入和 8,000 杜邦环岛广告均可受理。员工变为 24 人；营业时间、现金和合计支出符合上限。 理由：计划做了有限的服务投入，并购买了明确描述的片区宣传，没有改变业态。 | 执行：价格 19，支出 20,000，员工 +1，质量 +0.0243，广告 8,000 投杜邦环岛。实扣 28,000，比参数合计 8,000 多 20,000（裁判补的金额）。引擎备注：quality_delta set to 0.0243 by the town's rule for a spend of 20000 |
| CAVA 康涅狄格大道店 | 客单价保持 15.5 美元。每天 10:00–22:00 营业，增加一个晚上午小时卖碗餐和皮塔，不做早餐。招 2 名全职当量员工至 19 人，支撑高峰服务和线上取餐。投入 20,000 美元买流水线保温设备以保持食材温度和新鲜度。花 8,000 美元向杜邦环岛居民做定向广告 | 价格 15.5，开门 10:00，关门 22:00，招人 2，质量投入 20,000，广告 8,000 | - | 通过 | 审核：15.5 美元客单价不变、10:00–22:00 窗口、招 2 人、20,000 保温设备投入和 8,000 杜邦环岛广告均可受理。晚上午是已服务的时段。员工变为 19 人；现金和支出满足上限。 理由：新增的晚上午一小时与现有菜单相符；人手和设备支撑计划中的本地认知度宣传。 | 执行：价格 15.5，支出 20,000，时间 +1 小时，营业窗口 10:00-22:00，员工 +2，质量 +0.0243，广告 8,000 投杜邦环岛。引擎备注：quality_delta set to 0.0243 by the town's rule for a spend of 20000 |
| 达美乐 K 街店 | 客单价保持 27 美元，每天 10:00–24:00 营业。招 1 名全职当量员工，团队增至 10 人，用于午晚高峰备餐和配送。投入 12,000 美元更换保温配送袋并购置恒温保温设备，解决披萨送到时变凉的投诉。 | 价格 27，招人 1，开门 10:00，关门 24:00，质量投入 12,000 | 退回 1 次（广告有名无金额），改了参数后送审 | 通过 | 审核：27 美元客单价和 10:00–24:00 窗口不变、招 1 人和 12,000 配送袋/保温设备投入均可受理。员工变为 10 人；招人现金门槛、质量支出下限和月支出上限均满足。 理由：温控设备直接针对所述的服务弱点，新增员工在人手上限之内。 | 执行：价格 27，支出 12,000，员工 +1，质量 +0.0165。引擎备注：quality_delta set to 0.0165 by the town's rule for a spend of 12000 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 22,698 | 272,377 | 99,242 | 33,050 | 7,425 | 06:00-00:00 | 248.1 | 118,756 | 20,000 | 0 | -6,096 | 493,904 | 12 | 19 | 18 | 1.02 | 1.000 | - |
| Chipotle 2000 Penn 店 | 16,324 | 277,509 | 74,662 | 13,388 | 7,254 | 10:00-23:00 | 186.6 | 114,334 | 30,000 | 5,000 | +37,871 | 437,871 | 17 | 19 | 13 | 1.11 | 1.000 | 雾谷（GWU） 0.97→0.98 |
| Shake Shack 杜邦环岛店 | 16,803 | 319,263 | 96,464 | 25,359 | 8,232 | 10:00-00:00 | 241.1 | 129,301 | 28,000 | 8,000 | +31,906 | 526,906 | 19 | 24 | 14 | 1.27 | 1.000 | 杜邦环岛 0.95→0.97 |
| CAVA 康涅狄格大道店 | 15,735 | 243,885 | 72,105 | 17,429 | 6,516 | 10:00-22:00 | 180.2 | 95,847 | 28,000 | 8,000 | +23,988 | 383,988 | 15.5 | 19 | 12 | 1.20 | 1.000 | 杜邦环岛 0.95→0.97 |
| 达美乐 K 街店 | 4,115 | 111,111 | 40,496 | 6,881 | 2,293 | 10:00-00:00 | 101.2 | 52,222 | 12,000 | 0 | -2,782 | 169,218 | 27 | 10 | 14 | 0.97 | 1.000 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 26，07时 66，08时 73，09时 40，10时 22，11时 44，12时 78，13时 64，14时 27，15时 20，16时 22，17时 39，18时 73，19时 69，20时 42，21时 24，22时 16，23时 12
- Chipotle 2000 Penn 店：10时 22，11时 44，12时 79，13时 64，14时 27，15时 20，16时 22，17时 39，18时 74，19时 69，20时 42，21时 25，22时 16
- Shake Shack 杜邦环岛店：10时 22，11时 45，12时 79，13时 65，14时 27，15时 20，16时 22，17时 40，18时 75，19时 70，20时 42，21时 25，22时 16，23时 12
- CAVA 康涅狄格大道店：10时 22，11时 44，12时 78，13时 64，14时 27，15时 20，16时 22，17时 39，18时 74，19时 69，20时 42，21时 25
- 达美乐 K 街店：10时 5，11时 11，12时 19，13时 16，14时 7，15时 5，16时 5，17时 10，18时 18，19时 17，20时 10，21时 6，22时 4，23时 3

全镇本月：五店客流合计 75,675 份，收入合计 1,224,145，净利合计 +84,888；居民预算 3,773,888，花在别处 2,549,743。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：客单价 11→12，营业 06:00–24:00，加 1 人（19 人），翻新/培训支出 20,000。售出 22,698 份、收入 272,377；没有此前的销售基线可证明增长。食材等成本 118,756，工资 99,242，租金 33,050。经营利润 13,904；净亏 6,096，现金 493,904。质量升至 1.0243；口碑 1.0。负载 65.5%，无拒客。所有营业时段贡献为正；关闭的夜间不能证明没有需求。加人和投入的回报未证实。
  改写栏目 tested_facts：M1, own books: Raised check $11→$12; opened 06:00–24:00; added one employee to 19. Sold 22,698 meals for $272,377; no prior sales baseline proves growth. Food/other costs $118,756, wages $99,242, rent $33,050; operating profit $13,904. Refurbishment/training spend $20,000 left net loss $6,096 and cash $493,904. Load 65.5%, no turnaways; every open daypart contributed positively. Closed nights reveal nothing about overnight demand. M1 outcome, official state for M2: quality 1.0243, reputation 1.0. Incremental returns from extra staffing and investment remain unproven.
  改写栏目 standing_decisions_and_open_questions：M2 intent: retain the $12 check and 06:00–24:00 hours provisionally; all open dayparts contributed positively in M1 (own books). Official M2 state has 19 employees; hold provisionally while testing whether staffing can better match demand at M1's 65.5% load and zero turnaways (own books). Track meals, contribution by daypart, labor cost and quality before further expansion or investment. M1 books do not establish sales growth, price elasticity, the added employee's return or payback on $20,000 refurbishment/training. Overnight demand is untested, not absent. These are planning intentions only; implementation requires the M2 monthly plan.
- **Chipotle 2000 Penn 店** 教训：保持 17 美元，加 1 人（19 人），营业 10–23，质量支出 25,000 加广告 5,000。售出 16,324 份、收入 277,509；食材等成本 114,334，工资 74,662。经营利润 67,871；净利 37,871。质量 1.08→1.1083；口碑 1.0。负载 79.17%，无拒客。雾谷认知度 .97→.9785。晚上午贡献 7,426，但无法分离新增小时的效果。总体盈利；各项改动对销量的效果未证实。
  改写栏目 tested_facts：M1, own books: at a $17 average check, 19 employees (+1) and 10:00–23:00 hours, sold 16,324 meals for $277,509. Food/other costs were $114,334; wages $74,662; operating profit $67,871 and net profit $37,871 after $25,000 quality and $5,000 advertising spending. Load was 79.17%, with no customers turned away. M1 briefing: quality rose 1.08→1.1083, reputation held at 1.0, and Foggy Bottom awareness rose .97→.9785. Late morning contributed $7,426 (M1 books), but this does not isolate the added hour. Individual changes' sales effects remain unproven (M1 briefing).
  改写栏目 standing_decisions_and_open_questions：M2 intention: retain the $17 check, 19 employees and 10:00–23:00 window as the baseline, not as proven optima (M1 books: profitable, 79.17% load, no turnaways; M2 official state confirms settings). Next test should vary one lever at a time to distinguish demand gains from added costs. Prioritize testing the added morning hour's incremental profit; M1 late-morning contribution of $7,426 does not establish its effect (M1 books/briefing). Whether another $25,000 quality spend or $5,000 advertising spend pays back is unresolved; quality and awareness rose but reputation did not (M1 briefing). These are intentions only; implementation requires the M2 monthly plan.
- **Shake Shack 杜邦环岛店** 教训：保持 19 美元和 10:00–24:00；加 1 人至 24 人，质量支出 20,000、广告 8,000。售出 16,803 份、收入 319,263；无此前基线。食材等成本 129,301，工资 96,464，租金 25,359。经营利润 59,906；净利 31,906。质量 1.25→1.2743；口碑 1.0。全部需求得到服务，负载 79%。杜邦认知度 .95→.9707，该片区销售 53,513，但广告回报未证实。每个营业时段贡献为正；暂时保留营业时间，测试支出回报。
  改写栏目 tested_facts：M1, own books: at $19 and 10:00–24:00, sold 16,803 meals for $319,263; no prior sales baseline. With 24 employees (+1), served all demand at 79% load. Food/other costs $129,301, wages $96,464, rent $25,359; operating profit $59,906, net $31,906 after $20,000 quality and $8,000 ads. Quality rose 1.25→1.2743; reputation stayed 1.0. Dupont awareness rose .95→.9707 and sales were $53,513, but ad causality/payback is unproven. Every open daypart contributed positively (M1 books, per briefing).
  改写栏目 standing_decisions_and_open_questions：M2 intent: provisionally retain $19, 24 employees and 10:00–24:00; M1 books show positive contribution in every open daypart and all demand served at 79% load, not proof that the added employee was necessary. Test returns before repeating M1's $20,000 quality and $8,000 ad spending: quality improved but reputation did not, and Dupont awareness gains do not establish incremental profit (M1 books/briefing). Track comparable sales, daypart contribution, load and spending payback. M2 official state: quality 1.2743, reputation 1.0, cash $526,906.18. These are intentions only; actions require the monthly plan.
- **CAVA 康涅狄格大道店** 教训：保持 15.5 美元，营业 10–22，加 2 人至 19 人，设备支出 20,000、杜邦广告 8,000。售出 15,734.55 份、收入 243,885.45；无此前对比。变动成本 95,846.99，工资 72,105，租金 17,429；经营利润 51,988.46，净利 23,988.46。质量升至 1.2043；口碑 1.0。负载 73.56%，无拒客。杜邦认知度升至 0.9707。晚上午贡献 6,154.41，但无法分离新增小时；人手和广告回报未证实。
  改写栏目 tested_facts：M1, own books: At $15.50 and 10:00–22:00 with 19 staff (+2), sold 15,734.55 meals; revenue $243,885.45. Variable costs $95,846.99, wages $72,105, rent $17,429; operating profit $51,988.46, net $23,988.46 after $20,000 equipment and $8,000 Dupont ads. Load 73.56%; no customers turned away. Quality reached 1.2043; reputation held at 1.0; Dupont awareness reached 0.9707. Late-morning contribution was $6,154.41, not a causal estimate of the extra hour. No prior sales comparison; incremental staffing and ad returns remain unproven.
  改写栏目 standing_decisions_and_open_questions：M2 intent: retain $15.50, 10:00–22:00 and 19 staff as the baseline, not as proven optima (M1 books; M2 official state). Do not assume equipment or ad spending should recur. Next test: assess the added morning hour using matched-period contribution after incremental labor; track demand and load by hour before changing staffing. Evaluate Dupont ads against incremental contribution, not awareness alone. M1 briefing/books leave staffing, advertising and added-hour returns unresolved. M2 official state: cash $383,988.46, quality 1.2043, reputation 1.0. These are working intentions only; implementation requires the monthly plan.
- **达美乐 K 街店** 教训：保持 27 美元和 10:00–24:00，加 1 人（共 10 人），温控设备支出 12,000。售出 4,115.22 份、收入 111,110.88；变动成本 52,222.12，工资 40,496.20，租金 6,881。经营利润 9,218.36；净亏 2,781.64，现金 169,218.36。质量 0.95→0.9665；口碑 1.0。负载 74.36%，无拒客。加人的收益未证实；深夜时段在租金和投入之前只贡献 119.99。扩张前先复查覆盖。
  改写栏目 tested_facts：M1 books: At $27 and 10:00–24:00, sold 4,115.22 meals for $111,110.88. Variable costs $52,222.12, wages $40,496.20, rent $6,881; operating profit $9,218.36. The $12,000 temperature-control investment produced a net loss of $2,781.64; closing cash $169,218.36. Staffing rose to 10; load was 74.36%, with no demand turned away. Quality rose 0.95→0.9665; reputation stayed 1.0. Late evening contributed only $119.99 before rent and investment. These results do not establish the extra employee's payoff.
  改写栏目 standing_decisions_and_open_questions：M2 official state: Open, $27 average check, 10 employees, 10:00–00:00 hours, quality 0.9665, reputation 1.0 and cash $169,218.36. M1 books/lesson support reviewing coverage before expanding, not assuming extra staffing paid off. Intend to retain $27 as the baseline while testing whether late-evening hours and coverage justify their costs; unresolved whether shorter hours or different staffing would improve profit without losing worthwhile sales. Any changes require the monthly plan; this card implements none.

### 第 2 月

**环境调控**（裁判依据当月简报设定）

- 简报：February 2025（2025-02）
- 全区景气乘数 0.99（景气指数 0.96 → 0.9504）：情绪疲弱、就业减少和 2 月降雪超过了 1 月异常扰动部分消退带来的缓解；年度客流增长不再被当作月度增长。
- 金三角：需求乘数 1.03，人口变化 +0：1 月的通行受阻结束，月末办公返岗小幅支撑工作日生意；空置和就业不确定性限制了增幅。
- 雾谷（GWU）：需求乘数 1.01，人口变化 +0：完整的教学月比 1 月的部分返校略有改善，被 2 月 17 日停课和 2 月 15–17 日地铁施工抵消。
- 法拉格特广场：需求乘数 1.04，人口变化 +0：1 月通行受阻的消退和月末联邦办公返岗支撑办公核心区，被裁员和持续空置所抑制。
- 成本指数：食材包装 1.01，工资 1.0（environment_model）：温和的食品包装压力使水平高于 1 月 1%；年度商品价格变化不是月度涨幅。没有新的工资变动。
- 裁判公告：2 月消费者信心走弱、就业减少，又一场暴雪扰动。全区需求定为低于 1 月 1%：1 月的通行限制减少带来一些缓解，但支出仍然谨慎。金三角和法拉格特广场随着通行恢复和月末办公出勤上升获得小幅本地提升；持续的空置限制了涨幅。雾谷的完整教学月部分被大学假日和地铁施工抵消。不施加人口流动：出勤变化体现在需求上，不视为迁移。食品和包装成本定为高于 1 月基线 1%，反映成本压力，但不把年度价格变化当作月度涨幅。工资保持基线，没有新的强制上调。五份计划全部可受理。麦当劳减员，达美乐提高客单价，其余餐厅保持设置。现有设备和广告不重复支出，也不产生新效果。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 裁 1 名全职当量员工，从 19 人减至 18 人，提高人工效率。保持 12 美元客单价和每天 06:00–24:00 的营业窗口。 | 裁员 1，价格 12，开门 06:00，关门 24:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：减 1 人后 18 人，在人手上限内；12 美元客单价允许；保留的 06:00–24:00 窗口符合其 24 小时业态。 理由：减员在上限内；保留的价格和营业时间可受理。服务结果仍受每小时产能约束。 | 执行：价格 12，员工 -1 |
| Chipotle 2000 Penn 店 | 按兵不动 | 无 | - | 通过 | 审核：可受理的按兵不动：现有 17 美元客单价、19 名员工和 10:00–23:00 窗口符合目录；未申请新支出。 理由：保持现状可受理；此前的投入和广告不会被再次购买。 | 执行：无效果（持有） |
| Shake Shack 杜邦环岛店 | 按兵不动 | 无 | - | 通过 | 审核：可受理的按兵不动：现有 19 美元客单价、24 名员工和 10:00–24:00 窗口符合目录；未申请额外措施。 理由：现有设置仍在上限内；暂停自主支出不产生新的投入或促销效果。 | 执行：无效果（持有） |
| CAVA 康涅狄格大道店 | 按兵不动 | 无 | - | 通过 | 审核：可受理的按兵不动：现有 15.5 美元客单价、19 名员工和 10:00–22:00 窗口符合目录；未申请新的自主支出。 理由：维持现有设置可受理；观察此前的广告不等于授权新一轮宣传。 | 执行：无效果（持有） |
| 达美乐 K 街店 | 客单价从 27 美元提到 28 美元。保持现有 10 名员工和 10:00–24:00 的营业窗口。继续使用 1 月购置的温控设备。 | 价格 28，开门 10:00，关门 24:00 | 退回 1 次（促销有名无金额），只改了措辞后送审 | 通过 | 审核：可受理：28 美元客单价在上限内；保留的 10 名员工和 10:00–24:00 窗口符合业态。使用现有设备不需要新投入。 理由：提价在许可范围内；人手和营业时间不变，现有设备不会重复计入质量效果。 | 执行：价格 28 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 22,986 | 275,832 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 121,107 | 0 | 0 | +20,231 | 514,135 | 12 | 18 | 18 | 1.02 | 1.000 | - |
| Chipotle 2000 Penn 店 | 16,455 | 279,742 | 74,662 | 13,388 | 7,254 | 10:00-23:00 | 186.6 | 116,087 | 0 | 0 | +68,350 | 506,221 | 17 | 19 | 13 | 1.11 | 1.000 | 雾谷（GWU） 0.98→0.98 |
| Shake Shack 杜邦环岛店 | 16,977 | 322,554 | 96,464 | 25,359 | 8,232 | 10:00-00:00 | 241.1 | 131,544 | 0 | 0 | +60,955 | 587,861 | 19 | 24 | 14 | 1.27 | 1.000 | 杜邦环岛 0.97→0.96 |
| CAVA 康涅狄格大道店 | 15,898 | 246,416 | 72,105 | 17,429 | 6,516 | 10:00-22:00 | 180.2 | 97,563 | 0 | 0 | +52,803 | 436,791 | 15.5 | 19 | 12 | 1.20 | 1.000 | 杜邦环岛 0.97→0.96 |
| 达美乐 K 街店 | 3,806 | 106,562 | 40,496 | 6,881 | 2,293 | 10:00-00:00 | 101.2 | 50,425 | 0 | 0 | +6,466 | 175,685 | 28 | 10 | 14 | 0.97 | 1.000 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 26，07时 66，08时 74，09时 41，10时 22，11时 45，12时 79，13时 65，14时 27，15时 20，16时 22，17时 40，18时 74，19时 69，20时 42，21时 25，22时 16，23时 12
- Chipotle 2000 Penn 店：10时 22，11时 45，12时 80，13时 65，14时 27，15时 20，16时 22，17时 40，18时 75，19时 70，20时 42，21时 25，22时 16
- Shake Shack 杜邦环岛店：10时 23，11时 45，12时 80，13时 65，14时 28，15时 20，16时 23，17时 40，18时 75，19时 70，20时 43，21时 25，22时 17，23时 12
- CAVA 康涅狄格大道店：10时 22，11时 45，12时 79，13时 64，14时 27，15时 20，16时 22，17时 40，18时 74，19时 69，20时 42，21时 25
- 达美乐 K 街店：10时 5，11时 10，12时 18，13时 15，14时 6，15时 5，16时 5，17时 9，18时 17，19时 16，20时 10，21时 6，22时 4，23时 3

全镇本月：五店客流合计 76,121 份，收入合计 1,231,105，净利合计 +208,805；居民预算 3,806,079，花在别处 2,574,974。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：裁员 19→18；保持 12 美元客单价和 06:00–24:00。份数 22,698→22,986，销售 272,377→275,832。工资 99,242→94,019；食材等成本 118,756→121,107。经营利润 13,904→20,231；无新投入，净利 20,231。口碑 1.0，质量 1.0243；负载 70.0%，无拒客。每个营业时段贡献为正（891–18,416）。暂时保持 18 人：服务顶住了，但销售增长不能全归于裁员。
  改写栏目 tested_facts：M2 own books: staff cut 19→18; $12 check and 06:00–24:00 hours unchanged. Meals rose from M1's 22,698 to 22,986; sales $272,377→$275,832. Wages fell $99,242→$94,019; food/other costs rose $118,756→$121,107. Operating profit rose $13,904→$20,231; M2 net profit $20,231, with no new investment. Load rose 65.5%→70.0%; no turnaways; all open dayparts contributed positively ($891–$18,416). M3 official state: 18 staff, quality 1.0243, reputation 1.0, cash $514,135.09. M2 briefing: service held up, but sales growth cannot be attributed solely to the staff cut. M1 books: $20,000 refurbishment/training spend; its incremental return remains unproven. Overnight demand remains untested.
  改写栏目 standing_decisions_and_open_questions：M3 intent: provisionally retain 18 staff, $12 check and 06:00–24:00 hours, matching M3 official state. M2 books support caution rather than expansion: 70.0% load, no turnaways, positive contribution in every open daypart, and lower wages after the cut. Track meals, daypart contribution, labor cost, quality and turnaways before further staffing changes or investment. M2 briefing: service held up, but the cut alone does not explain sales growth. Unresolved after M2: price elasticity, overnight demand and incremental payback on M1's $20,000 refurbishment/training spend (own books). These are intentions only; execution requires the M3 monthly plan.
- **Chipotle 2000 Penn 店** 教训：保持 17 美元、19 人和 10–23；无新支出。售出 16,455 份，多 131 份；收入 279,742 对 277,509。变动成本 114,334→116,087；工资 74,662，租金 13,388 不变。经营/净利 68,350，对比 67,871/37,871；净利改善主要来自没有重复投入。口碑 1.0；负载 79.81%，无拒客。现金 506,221。晚上午贡献 7,485，但新增小时的增量回报未证实。基线仍盈利，但未证明是最优。
  改写栏目 market_and_rivals：M2 briefing supplies no public report or rival-specific prices, windows, staffing or promotions for the other four restaurants. Their current moves and relative performance are unknown; do not infer them from our sales increase. Obtain a public report before drawing competitive conclusions.
  改写栏目 tested_facts：M2 books: held $17, 19 staff and 10:00–23:00; sold 16,455 meals vs 16,324 in M1. Revenue $279,742 vs $277,509; variable costs $116,087 vs $114,334; wages $74,662 and rent $13,388. Operating/net profit $68,350/$68,350 vs M1 $67,871/$37,871; no repeat of M1's $30,000 investment, so the net jump is not evidence of a comparable operating gain. M2 books: load 79.81%, no turnaways; late-morning contribution $7,485 vs $7,426, not an isolated added-hour return. M3 official state: cash $506,221.24, quality 1.1083, reputation 1.0. M2 briefing: baseline profitable, not proven optimal.
  改写栏目 standing_decisions_and_open_questions：M3 intention: retain $17, 19 staff and 10:00–23:00 as a profitable baseline, not proven optima (M2 books; M3 official state). No new spending is the default pending evidence: M2 operating profit rose only $479, while most net-profit growth reflects no repeat investment (M2 books/briefing). Test one lever at a time, prioritizing the added morning hour's incremental profit; $7,485 late-morning contribution does not isolate its benefit (M2 books/briefing). Further quality or advertising payback remains unresolved; reputation stayed 1.0 (M2 briefing). This card implements nothing; changes require the M3 monthly plan.
- **Shake Shack 杜邦环岛店** 教训：保持 19 美元、24 人和 10:00–24:00；无新支出。销售增 1.0% 至 322,554，16,977 份。食材等成本 131,544，工资 96,464，水电 8,232，租金 25,359。经营/净利 60,955，对比第 1 月 59,906/31,906；净利改善主要因为省下 28,000 投入。口碑 1.0；全部需求得到服务，负载 79.78%。每个营业时段贡献为正（3,183–35,907）。暂时保留营业时间；人手必要性和过去支出的回报未证实。没有广告，杜邦认知度滑到 .9645。
  改写栏目 tested_facts：M2 books: held $19, 24 staff and 10:00–24:00, with no new spending. Sold 16,977 meals for $322,554, up 1.0% from M1's $319,263. All demand served at 79.78% load; staffing necessity remains unproven. Food/other $131,544, wages $96,464, utilities $8,232, rent $25,359; operating/net profit $60,955 versus M1 $59,906/$31,906. Forgoing M1's $28,000 investment explains most net improvement, not proven spending payback. Every open daypart contributed $3,183–$35,907 (M2 books/briefing). Reputation stayed 1.0; Dupont awareness slipped to .9645 without ads (M2 briefing). M1 books: $20,000 quality and $8,000 ads raised quality and awareness, but causal profit returns remain unproven.
  改写栏目 standing_decisions_and_open_questions：M3 intent: provisionally retain $19, 24 staff and 10:00–24:00; M2 books show all demand served at 79.78% load and positive contribution in every open daypart, not proof that 24 staff are necessary. Avoid repeating quality/ad spending until returns are better supported: M2 briefing shows reputation unchanged and Dupont awareness down to .9645 without ads; neither proves M1 spending payback. Track comparable sales, daypart contribution, staffing/load and incremental spending returns. M3 official state: quality 1.2743, reputation 1.0, cash $587,860.99. Card entries are intentions only; actions require the monthly plan.
- **CAVA 康涅狄格大道店** 教训：保持 15.5 美元、19 人和 10–22；无新支出。份数增 1.04% 至 15,897.81；销售增 2,530.55 至 246,416。变动成本增 1,716.50 至 97,563.49；工资/租金 72,105/17,429 不变。经营和净利 52,802.51，经营利润增 814.05；现金 436,790.97。口碑 1.0；负载 74.32%，无拒客。杜邦认知度降至 0.9645。晚上午贡献 6,257.13，但新增小时、人手和广告的回报未证实；保留基线，等待定向测试。
  改写栏目 market_and_rivals：M2 briefing supplies no public report or figures on the other four restaurants' hours, prices, staffing or promotions. Rival actions and their effects are therefore unknown; our 1.04% meal growth (M2 books) does not establish a competitive gain. Obtain the public report before drawing rival comparisons.
  改写栏目 tested_facts：M2 books/briefing: Held $15.50, 19 staff and 10:00–22:00; no new spending. Meals 15,897.81 (+1.04%); sales $246,416 (+$2,530.55). Variable costs $97,563.49 (+$1,716.50); wages $72,105 and rent $17,429 unchanged. Operating/net profit $52,802.51; operating profit rose $814.05. Cash $436,790.97. Load 74.32%, none turned away; reputation 1.0. Dupont awareness fell from 0.9707 (M1 books) to 0.9645. Late-morning contribution $6,257.13 versus $6,154.41 (M1 books), not causal proof of the extra hour. Added-hour, staffing and ad returns remain unproven (M2 briefing).
  改写栏目 standing_decisions_and_open_questions：M3 intent: retain $15.50, 19 staff and 10:00–22:00 as a baseline, not proven optima (M2 books/briefing; M3 official state). Do not automatically repeat equipment or ad spending. Test the added morning hour using matched-period contribution net of incremental labor; track hourly demand/load before staffing changes. Assess Dupont ads by incremental contribution, not awareness alone; M2 awareness fell despite meal growth (M2 books/briefing). Staffing, added-hour and ad returns remain unresolved. M3 official state: cash $436,790.97, quality 1.2043, reputation 1.0. These intentions change nothing until implemented through the monthly plan.
- **达美乐 K 街店** 教训：客单价 27→28；保持 10 人、10:00–24:00 和设备。份数 4,115.22→3,805.77；销售 111,110.88→106,561.55。变动成本 50,424.93，工资 40,496.20，租金 6,881；经营利润 9,218.36→6,466.22，无投入，净利相同。口碑 1.0；负载 68.77%，无拒客。深夜时段租金前贡献 −19.16。复查深夜覆盖；提价没有提高利润，但报告中的需求转弱和成本上涨使其效果无法分离。
  改写栏目 market_and_rivals：M2 briefing/lesson reports weaker demand and input inflation, so the effect of our price rise cannot be isolated. No rival-specific prices, opening windows, staffing or promotions, and no public-report figures, were supplied for this update. Do not infer what the other four restaurants changed or attribute our lost meals to them; obtain comparable public-report evidence before drawing competitive conclusions.
  改写栏目 tested_facts：M1→M2 books/lesson: Check rose $27→$28; meals fell 4,115.22→3,805.77, sales $111,110.88→$106,561.55 and operating profit $9,218.36→$6,466.22. M2 variable costs $50,424.93, wages $40,496.20, rent $6,881; no investment, so net profit also $6,466.22. Both months: 10 staff, 10:00–24:00; load fell 74.36%→68.77%, none turned away. Late-evening contribution before rent fell $119.99→-$19.16. M1's $12,000 investment made net profit -$2,781.64. M2 reputation stayed 1.0. The price rise did not lift profit; M2 briefing's weaker demand and input inflation confound causality. Neither month establishes the extra employee's payoff.
  改写栏目 standing_decisions_and_open_questions：M3 official state: Open, $28 check, 10 employees, 10:00–00:00, quality 0.9665, reputation 1.0, cash $175,684.58. Keep current settings as the planning baseline, not a proven optimum. M2 books/lesson favor reviewing late coverage before expansion: late evening lost $19.16 before rent, load was 68.77%, and none were turned away. Next test whether shorter late hours or leaner coverage improve profit without sacrificing worthwhile sales; check which wage costs are actually avoidable. Whether to retain $28 remains unresolved because M2 demand and input-cost changes confound the price result. Changes require the monthly plan; this card implements none.

### 第 3 月

**环境调控**（裁判依据当月简报设定）

- 简报：March 2025（2025-03）
- 全区景气乘数 1.03（景气指数 0.9504 → 0.9789）：回暖、2 月降雪扰动结束和赏樱游客支撑回升；情绪疲弱和连锁客流疲软有所抑制。
- 杜邦环岛：需求乘数 1.01，人口变化 +0：小幅的额外本地提升反映晚间和周末的游客活动；没有证据支持常住人口变化。
- 金三角：需求乘数 1.02，人口变化 +0：联邦办公进一步返岗在 2 月部分返岗之外支撑工作日客流；写字楼市场持续疲弱限制了增幅。
- 雾谷（GWU）：需求乘数 0.99，人口变化 +0：春假和新开的 Panda Express 略微超过国务院办公返岗的利好；临时的出勤变化不是迁移。
- 西端：需求乘数 1.01，人口变化 +0：面向酒店和游客的生意在全区回升之外获得樱花季的小幅本地提升。
- 法拉格特广场：需求乘数 1.03，人口变化 +0：3 月联邦办公返岗支撑密集办公核心区额外的工作日午餐需求，不意味着常住人口增长。
- 成本指数：食材包装 1.02，工资 1.0（environment_model）：鸡蛋、牛肉、咖啡和包装的压力下，食品包装指数从 1.01 升到 1.02；豁免缓和了关税。没有新的工资法令，基线工资不变。
- 裁判公告：3 月回暖、2 月暴雪扰动消退以及月末赏樱游客支撑全区需求回升 3%，但消费者情绪疲弱有所抑制。办公返岗小幅提升金三角和法拉格特广场的需求。雾谷的春假和新开的竞争餐厅略微超过办公返岗的利好。杜邦环岛和西端获得小幅游客提升。出勤和旅游变化影响需求而非常住人口，因此不施加人口流动。食品和包装成本升至高于起始基线 2%；工资保持基线，没有新的强制上调。年度通胀和客流同比不视为月度涨幅。五份计划全部可受理：麦当劳提价，Chipotle 投入培训，Shake Shack 按兵不动，CAVA 增加一个晚间小时，达美乐降价。现有投入不重复产生效果，全国的菜单或定价公告不覆盖本地计划。

**提案与裁判**

| 店 | 提出的 action（中文摘要） | 参数（老板写的） | 具体性检查 | 裁判决定 | 裁判理由 | 引擎执行 |
|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 通过调整常规菜单价格把客单价从 12 美元提到 12.5 美元。保持现有 18 名全职当量员工和每天 06:00–24:00 的营业窗口。 | 价格 12.5，开门 06:00，关门 24:00 | 退回 1 次（促销有名无金额），只改了措辞后送审 | 通过 | 审核：12.5 美元客单价在上限内。保留 18 名员工和 06:00–24:00 窗口可受理；18 小时的营业日符合其业态。 理由：价格调整在许可范围内；人手和现有营业窗口不变。 | 执行：价格 12.5 |
| Chipotle 2000 Penn 店 | 客单价保持 17 美元，保留全部 19 名员工，继续每天 10:00–23:00 营业。花 15,000 美元培训员工：高峰期食材补货、点单准确、食品安全和餐厅清洁，解决反复出现的服务投诉。 | 价格 17，开门 10:00，关门 23:00，quality_training 15,000 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：保留 17 美元客单价、19 名员工和 10:00–23:00 窗口可受理。培训支出达到投入下限，并在现金和支出上限内。 理由：明确说明的服务培训属于持久的质量投入；增益由本区的投资规则决定。 | 执行：价格 17，支出 15,000，质量 +0.0197 |
| Shake Shack 杜邦环岛店 | 按兵不动 | 无 | - | 通过 | 审核：保持现有价格、人手和营业时间可受理。未申请新的投入、广告或促销措施。 理由：按兵不动的计划保持现有经营，不产生新的自主效果。 | 执行：无效果（持有） |
| CAVA 康涅狄格大道店 | 客单价保持 15.5 美元，保留全部 19 名员工。每天营业从 10:00–22:00 延长到 10:00–23:00，用现有的碗餐和皮塔测试晚间需求，包括自取和外送。 | 价格 15.5，开门 10:00，关门 23:00 | 退回 1 次（广告有名无金额），只改了措辞后送审 | 通过 | 审核：15.5 美元客单价和 19 名员工不变，可受理。申请的 10:00–23:00 窗口为 13 小时，在其 16 小时上限和已服务时段内。 理由：新增的晚间一小时与现有菜单和业态相符；常规人工和水电成本自动随之变化。 | 执行：价格 15.5，时间 +1 小时，营业窗口 10:00-23:00 |
| 达美乐 K 街店 | 客单价从 28 美元降回 27 美元，测试订单回升能否改善经营利润。保留全部 10 名员工和每天 10:00–24:00 的营业窗口。继续使用 1 月的保温配送袋和保温设备，不再新增支出。 | 价格 27，开门 10:00，关门 24:00 | - | 通过 | 审核：27 美元客单价在上限内。保留 10 名员工和 10:00–24:00 可受理，在其 18 小时上限内。现有设备不需要新投入。 理由：降价在许可范围内；保留现有设备不会产生另一次质量增益或费用。 | 执行：价格 27 |

**经营数字**

| 店 | 客流（份） | 收入 | 工资 | 租金 | 水电 | 营业窗口 | 在岗人时/天 | 变动成本 | 投入 | 其中广告 | 当月净利 | 月末现金 | 价格 | 员工 | 营业小时 | 质量 | 口碑 | 知名度变化 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | 21,822 | 272,780 | 94,019 | 33,050 | 7,425 | 06:00-00:00 | 235.0 | 120,601 | 0 | 0 | +17,685 | 531,820 | 12.5 | 18 | 18 | 1.02 | 1.000 | - |
| Chipotle 2000 Penn 店 | 17,303 | 294,148 | 74,662 | 13,388 | 7,254 | 10:00-23:00 | 186.6 | 122,942 | 15,000 | 0 | +60,901 | 567,123 | 17 | 19 | 13 | 1.13 | 1.000 | 雾谷（GWU） 0.98→0.97 |
| Shake Shack 杜邦环岛店 | 17,689 | 336,087 | 96,464 | 25,359 | 8,232 | 10:00-00:00 | 241.1 | 138,011 | 0 | 0 | +68,021 | 655,882 | 19 | 24 | 14 | 1.27 | 1.000 | 杜邦环岛 0.96→0.96 |
| CAVA 康涅狄格大道店 | 17,077 | 264,689 | 74,662 | 17,429 | 7,059 | 10:00-23:00 | 186.6 | 105,574 | 0 | 0 | +59,964 | 496,755 | 15.5 | 19 | 13 | 1.20 | 1.000 | 杜邦环岛 0.96→0.96 |
| 达美乐 K 街店 | 4,304 | 116,219 | 40,496 | 6,881 | 2,293 | 10:00-00:00 | 101.2 | 55,367 | 0 | 0 | +11,182 | 186,866 | 27 | 10 | 14 | 0.97 | 1.000 | - |

每小时客流（份/天，只列开门时段；括号 = 被拒）：

- 麦当劳 M 街店：06时 25，07时 63，08时 70，09时 39，10时 21，11时 42，12时 75，13时 61，14时 26，15时 19，16时 21，17时 38，18时 71，19时 66，20时 40，21时 24，22时 14，23时 12
- Chipotle 2000 Penn 店：10时 24，11时 47，12时 84，13时 68，14时 29，15时 21，16时 24，17时 42，18时 79，19时 73，20时 45，21时 26，22时 16
- Shake Shack 杜邦环岛店：10时 24，11时 47，12时 84，13时 68，14时 29，15时 21，16时 24，17时 42，18时 79，19时 73，20时 45，21时 26，22时 16，23时 13
- CAVA 康涅狄格大道店：10时 23，11时 47，12时 83，13时 67，14时 28，15时 21，16时 23，17时 41，18时 78，19时 72，20时 44，21时 26，22时 16
- 达美乐 K 街店：10时 6，11时 11，12时 20，13时 17，14时 7，15时 5，16时 6，17时 10，18时 19，19时 18，20时 11，21时 6，22时 4，23时 3

全镇本月：五店客流合计 78,195 份，收入合计 1,283,921，净利合计 +217,753；居民预算 3,967,687，花在别处 2,683,765。

**老板的月末复盘**（只有本人下月能看到；lesson = 这个月学到了什么；台账裁定 = 对到期决策的 keep / drop / need_more_data；改写栏目 = 工作卡里本月重写的栏目；有译文的给译文，其余保留原文）

- **麦当劳 M 街店** 教训：客单价 12→12.5；保持 18 人和 06:00–24:00。份数 22,986→21,822；销售 275,832→272,780。变动成本 120,601，工资 94,019，租金 33,050，水电 7,425。净/经营利润 20,231→17,685；现金 531,820。口碑 1.0，质量 1.0243；负载 66.47%，无拒客。所有营业时段贡献为正（511–17,953）。本月提价没有改善利润；价格效应仍与需求和成本的变化混在一起。
  台账 D01-1：need_more_data（没有可比的 11 美元经营月份来证明提到 12 美元的回报。第 2 月 12 美元：销售 275,832、经营利润 20,231；第 3 月 12.5 美元：272,779.62 和 17,684.51，份数从 22,986 降到 21,822.37。这无法分离最初提价的效果。）
  台账 D01-2：drop（18 人而不是 19 人，工资 94,018.79，对比第 1 月 99,242。第 3 月负载 66.47%，无拒客，质量 1.0243 和口碑 1.0 不变。当前的服务需求不支持多出的那名员工。）
  台账 D01-3：keep（06:00–24:00 的窗口在每个营业时段都有正贡献：从深夜的 510.89 到早餐的 17,952.53。经营利润 17,684.51，无拒客。保留这个窗口；关闭的夜间小时不能提供夜间需求或盈利的证据。）
  台账 D01-4：need_more_data（第 1 月 20,000 的投入使质量从 1.0 升到 1.0243 并持续到第 3 月，但口碑仍是 1.0。第 3 月经营利润 17,684.51 不能识别投入的增量收益，也不能证明回本。）
  改写栏目 market_and_rivals：M3 briefing and supplied ledger contain no observations of the other four restaurants' hours, prices, staffing or promotions; no public report was supplied. Rival positioning and changes are therefore unknown. Do not attribute M3's lower meals or profit to competitors without evidence; seek a dated public report before drawing comparisons.
  改写栏目 tested_facts：M2 books: cutting staff 19→18 reduced wages $99,242→$94,019; meals rose 22,698→22,986 at $12, but causation is unproven. M3 books/briefing: check $12→$12.50; 18 staff and 06:00–24:00 unchanged. Meals fell to 21,822; sales $275,832→$272,780; operating/net profit $20,231→$17,685. Variable costs $120,601, wages $94,019, rent $33,050, utilities $7,425. Load 66.47%, no turnaways; every open daypart contributed positively ($511–$17,953). M4 official state: cash $531,819.60, quality 1.0243, reputation 1.0. M3 ledger: price effects remain confounded; M1's $20,000 investment payback is unproven despite persistent quality gains.
  改写栏目 standing_decisions_and_open_questions：M4 intent: retain 18 staff and 06:00–24:00; provisionally hold the official $12.50 check while reviewing price options. M3 books/ledger: 66.47% load, no turnaways and positive contribution in every open daypart support neither a 19th employee nor shorter hours. M3 briefing: the higher check did not improve profit; changing demand and costs prevent a causal price conclusion. Next seek comparable price-test evidence and track meals, contribution, costs, quality and turnaways. M3 ledger: overnight demand, the original rise to $12, and incremental payback on M1's $20,000 investment remain unresolved. No new investment intended without evidence. These are intentions only; execution requires the M4 monthly plan.
- **Chipotle 2000 Penn 店** 教训：保持 17 美元、19 人和 10–23；培训支出 15,000。销售从 16,455 份/279,742 升到 17,303 份/294,148。变动成本 122,942；工资 74,662，租金 13,388。经营利润从 68,350 升至 75,901，但扣培训后净利降到 60,901。质量 1.1083→1.128；口碑 1.0。负载 83.92%，无拒客。培训回报未证实：公开报告也描述了需求回升。继续测试增量回报，不要把全部增长归功于培训。
  台账 D01-1：need_more_data（19 人时工资 74,662.42，产能 20,618.04 份，负载 83.92%，零拒客。这些结果支持服务充足，但无法分离第 19 名员工的回报或高峰时段的必要性。）
  台账 D01-2：need_more_data（10–11 时段贡献 8,458.21，对比第 2 月 7,485，但包含两个小时，无法分离新增的 10 点一小时。没有可比的 11 点开门测试来证明增量利润。）
  台账 D01-3：need_more_data（最初的 25,000 使质量从 1.08 升到 1.1083。第 3 月再投 15,000 升到 1.128。口碑仍为 1.0；经营利润达 75,901.37，但后续培训和需求变化使最初投入的回报无法分离。）
  台账 D01-4：need_more_data（第 1 月 5,000 广告使雾谷认知度从 .97 升到 .9785；第 3 月没有广告，退到 .9741。第 3 月雾谷收入 131,902.64，但可归因的增量销售和广告回报没有证实。）
  改写栏目 market_and_rivals：M3 briefing says the public report describes demand recovery, so our sales growth cannot all be credited to training. No rival-specific prices, opening windows, staffing, promotions or results are supplied here for the other four restaurants; their moves and relative performance remain unknown. Review the public report's rival details before drawing competitive conclusions (M3 briefing).
  改写栏目 tested_facts：M3 books: held $17, 19 staff and 10:00–23:00; spent $15,000 on training. Meals rose to 17,303 from M2's 16,455; revenue $294,148 vs $279,742. Variable costs $122,942, wages $74,662, rent $13,388. Operating profit $75,901 vs $68,350; net $60,901 vs $68,350 after training. Load 83.92%, no turnaways (M3 books). Quality rose 1.1083→1.128; reputation stayed 1.0 (M3 briefing). M4 official state: cash $567,122.61, quality 1.128, reputation 1.0. M3 ledger: 10–11 contribution $8,458.21 vs M2 $7,485 covers two hours, not the added hour alone; staff adequacy does not establish the nineteenth employee's return.
  改写栏目 standing_decisions_and_open_questions：M4 intention: retain $17, 19 staff and 10:00–23:00 as a profitable baseline, not proven optima (M3 books; M4 official state). Default to no further discretionary spending pending incremental-return evidence. Test one lever at a time: compare 11:00 opening to isolate the added hour; assess peak staffing before cutting staff (M3 ledger). Training lifted quality, but payback remains unproven amid demand recovery; do not attribute all sales growth to it (M3 briefing; public report as described there). Advertising payback is also unresolved: awareness faded to .9741 without M3 ads (M3 ledger). This card implements nothing; actions require the M4 monthly plan.
- **Shake Shack 杜邦环岛店** 教训：保持 19 美元、24 人和 10:00–24:00，无新支出。售出 17,689 份；收入增 4.2% 至 336,087。食材等成本 138,011，工资 96,464，水电 8,232，租金 25,359。净/经营利润从 60,955 升至 68,021；现金 655,882。口碑 1.0；全部需求得到服务，负载 83.13%。每个营业时段贡献为正（3,030–38,774）。保留营业时间；多招的人手和过去质量/广告支出的回报未证实。杜邦认知度退到 .9602。
  台账 D01-1：need_more_data（24 人工资 96,464.04；售出 17,688.77 份，零拒客，负载 83.13%，第 2 月 79.78%。口碑 1.0。没有可比的 23 人结果或高峰产能测试来证明多一名员工的增量收益。）
  台账 D01-2：need_more_data（第 1 月 20,000 使质量从 1.25 升到 1.2743；第 3 月质量仍为 1.2743，口碑 1.0。收入 336,086.61，利润 68,020.97，但质量不变的月度观察无法分离投入回报。）
  台账 D01-3：need_more_data（第 1 月 8,000 广告使杜邦认知度从 .95 升到 .9707；没有续投，第 2 月降到 .9645，第 3 月 .9602。杜邦收入 54,725.45，对比第 1 月 53,513，但可归于广告的增量销售和利润无法识别。）
  改写栏目 market_and_rivals：M3 supplied briefing contains no rival-specific prices, hours, staffing or promotions, and no public rival report was supplied. The other four restaurants' current actions and their effects on our demand are therefore unknown. Our M3 sales growth does not establish a competitive gain (M3 books). Seek a dated public report before drawing rival comparisons.
  改写栏目 tested_facts：M3 books: held $19, 24 staff and 10:00–24:00; no new spending. Served 17,689 meals, none turned away, at 83.13% load versus M2's 79.78%. Revenue $336,087, up 4.2% from M2's $322,554. Food/other $138,011, wages $96,464, utilities $8,232, rent $25,359; operating/net profit $68,021 versus M2 $60,955. Every open daypart contributed positively, $3,030–$38,774 (M3 books/briefing). M3 ledger: no 23-person comparison proves the 24th worker's benefit. M1's $20,000 quality and $8,000 ads raised quality/awareness, but payback remains unidentified; M3 quality 1.2743, reputation 1.0, Dupont awareness .9602 versus M2 .9645 (M3 ledger/briefing).
  改写栏目 standing_decisions_and_open_questions：M4 intent: retain $19, 24 staff and 10:00–24:00 provisionally; M3 books show all demand served at 83.13% load and positive contribution in every open daypart. Retain hours; staffing necessity remains unresolved without comparable 23-person or peak-capacity evidence (M3 ledger). Avoid fresh quality/ad spending until incremental returns are better supported; prior payback remains unproven despite sales growth, and Dupont awareness faded to .9602 (M3 ledger/briefing). Track comparable sales, daypart contribution, peak load and spending returns. M4 official state: quality 1.2743, reputation 1.0, cash $655,881.96. Card intentions change nothing; actions require the monthly plan.
- **CAVA 康涅狄格大道店** 教训：保持 15.5 美元和 19 人；打烊延到 23:00。份数增 7.42% 至 17,076.69；销售增 18,272.62 至 264,688.62。食材等成本 105,573.70；工资增 2,557.42 至 74,662.42；租金 17,429 不变。净利增 7,161.99 至 59,964.50。口碑 1.0；负载 77.09%，无拒客。新增的晚间一小时售出 465.7 份，租金前贡献 1,239.10：暂时保留，但不要把全部增长归于它。公开报告也描述了全区需求回升 3%。
  台账 D01-1：need_more_data（19 人时产能 22,150.24 份，负载 77.09%，无拒客。延长营业后工资 74,662.42。没有可比的 17 人经营期或高峰产能证据来证明多两人的增量回报。）
  台账 D01-2：need_more_data（10–11 晚上午时段贡献 7,004.35，对比第 2 月 6,257.13，本月 2,095.8 份。这合并了 10 点和 11 点；无法分离新增的 10 点一小时，也无法分离从其他小时挪来的部分。）
  台账 D01-3：need_more_data（第 1 月 20,000 的投入使质量从 1.18 升到 1.2043，没有追加支出也持续到第 3 月。口碑 1.0，第 3 月净利 59,964.50，但账目无法分离可归于质量的增量销售或利润，也不能证明回本。）
  台账 D01-4：need_more_data（第 1 月 8,000 的宣传之后，没有新广告，杜邦认知度从 0.9707 降到第 2 月 0.9645、第 3 月 0.9602。第 3 月杜邦收入 42,960.44，但没有增量贡献估计或未投放的对照来证明宣传回报。）
  改写栏目 market_and_rivals：M3 public report, as described in the briefing: area demand recovered 3%. M3 books show our meals rose 7.42%, but this does not establish a competitive gain or isolate the longer evening window's effect. Supplied M3 material gives no rival-specific hours, prices, staffing or promotions for the other four restaurants; their actions remain unknown. Obtain those details before making rival comparisons.
  改写栏目 tested_facts：M3 books/briefing: $15.50, 19 staff; closing extended to 23:00 (10:00 opening). Meals 17,076.69 (+7.42%); sales $264,688.62 (+$18,272.62). Food/other costs $105,573.70; wages $74,662.42 (+$2,557.42); rent $17,429. Net profit $59,964.50 (+$7,161.99). Load 77.09%; none turned away; reputation 1.0. M3 briefing: added evening hour served 465.7 meals, contributing $1,239.10 before rent; not all growth is attributable to it. M3 ledger: 10–11 band contributed $7,004.35 on 2,095.8 meals, versus $6,257.13 in M2; does not isolate 10:00. M4 official state: cash $496,755.47, quality 1.2043.
  改写栏目 standing_decisions_and_open_questions：M4 intent: retain $15.50, 19 staff and 10:00–23:00 for now, not as proven optima (M3 briefing; M4 official state). Track evening contribution and hourly demand; isolate 10:00 returns and displacement. M3 ledger: staffing return needs a comparable 17-person period or peak-load evidence; spare aggregate capacity alone is insufficient. Do not automatically repeat equipment or ads: M1 $20,000 quality investment's payback remains unproven; M1 $8,000 campaign lacks incremental contribution evidence. Dupont awareness fell to 0.9602 in M3 from 0.9645 in M2 despite M3 revenue of $42,960.44 (M3 ledger). Seek matched comparisons for staffing, hours, quality and ads. Card intentions take effect only through the monthly plan.
- **达美乐 K 街店** 教训：客单价 28→27；保持 10 人、10:00–24:00 和设备，无新支出。份数 3,805.77→4,304.4；销售 106,561.55→116,218.76。变动成本升至 55,366.62；工资 40,496.20、租金 6,881 不变。经营/净利 6,466.22→11,181.74。口碑 1.0；负载 77.78%，无拒客。深夜时段租金前只贡献 80.31。暂时保留 27 美元：公开报告中全区需求回升 3%，无法分离价格效应；加人的收益未证实。
  台账 D01-1：need_more_data（10 人时 4,304.4 份用了 5,534.37 产能的 77.78%；无拒客。工资 40,496.20 不变。口碑 1.0，但没有可比的 9 人试验或高峰负载证据证明多一人的收益。）
  台账 D01-2：keep（保留已装设备：12,000 的投入在第 1 月使质量从 0.95 升到 0.9665；第 3 月质量仍 0.9665、口碑 1.0，没有再投入。第 3 月净利 11,181.74，现金 186,866.32。这些数字支持继续使用，但不证明投入已回本或需要追加（原文到此截断））
  改写栏目 market_and_rivals：M3 public report (as cited in the lesson): area demand recovered 3%, so our volume/profit rebound cannot be attributed solely to cutting the check. No rival-specific prices, hours, staffing or promotions were supplied for the other four restaurants. Do not infer their changes or claim a competitive gain from our books alone; seek comparable rival evidence before drawing conclusions.
  改写栏目 tested_facts：M2→M3 books/lesson: check $28→$27; meals 3,805.77→4,304.4; sales $106,561.55→$116,218.76; operating/net profit $6,466.22→$11,181.74. M3 variable costs $55,366.62; wages $40,496.20 and rent $6,881 unchanged; no new spend. Both months: 10 staff, 10:00–24:00; load 68.77%→77.78%, none turned away; late contribution before rent -$19.16→$80.31. M3 ledger: capacity 5,534.37 meals; no nine-person comparison establishes extra staff's payoff. M3 quality 0.9665/reputation 1.0 held without investment; ledger supports retaining equipment, not proven payback. M3 public report's 3% area recovery confounds price causality.
  改写栏目 standing_decisions_and_open_questions：M4 official state: open, $27 check, 10 staff, 10:00–00:00, quality 0.9665, reputation 1.0, cash $186,866.32. Retain $27 provisionally (M3 lesson); keep installed equipment (M3 ledger), with no case yet for further investment. Treat staffing/hours as a baseline, not an optimum: M3 books show 77.78% load, no turnaways and only $80.31 late contribution before rent. Test whether leaner coverage or shorter late hours save avoidable wages without losing worthwhile sales; obtain peak-load and nine-person comparison evidence. M3 ledger leaves extra staff's benefit unproven; M3 public report's 3% demand recovery leaves price effects unresolved. Only the monthly plan implements changes.

## 三、全程结果

### 3.1 汇总

| 店 | 人格 | 累计净利 | 期末现金 | 期初现金 | 总收入 | 总投入 | 其中广告 | 总水电 | 裁判通过 | 裁判拒绝 | 检查器退回 | 仍含糊送审 | 期末价格 | 期末员工 / 小时 | 期末质量 | 持有不动能赚 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 麦当劳 M 街店 | - | +31,820 | 531,820 | 500,000 | 820,989 | 20,000 | 0 | 22,275 | 3 | 0 | 2 | 0 | 12.5 | 18 / 18 | 1.02 | 111,948 |
| Chipotle 2000 Penn 店 | - | +167,123 | 567,123 | 400,000 | 851,399 | 45,000 | 5,000 | 21,762 | 3 | 0 | 1 | 0 | 17 | 19 / 13 | 1.13 | 200,779 |
| Shake Shack 杜邦环岛店 | - | +160,882 | 655,882 | 495,000 | 977,903 | 28,000 | 8,000 | 24,696 | 3 | 0 | 0 | 0 | 19 | 24 / 14 | 1.27 | 193,850 |
| CAVA 康涅狄格大道店 | - | +136,755 | 496,755 | 360,000 | 754,990 | 28,000 | 8,000 | 20,091 | 3 | 0 | 1 | 0 | 15.5 | 19 / 13 | 1.20 | 169,517 |
| 达美乐 K 街店 | - | +14,866 | 186,866 | 172,000 | 333,891 | 12,000 | 0 | 6,880 | 3 | 0 | 2 | 0 | 27 | 10 / 14 | 0.97 | 40,002 |
| **全镇** |  | **+511,446** | 2,438,446 | 1,927,000 | 3,739,172 | 133,000 | 21,000 | 95,704 | 15 | 0 | 6 | 0 |  |  |  | 716,096 |

"持有不动能赚"是同一世界里五家店都不采取任何行动时各自的累计净利（见 `outputs/v07_baselines_*/BASELINES.md`，注意基线是 12 个月）。

### 3.2 当月净利逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 |
|---|---|---|---|
| 麦当劳 M 街店 | -6,096 | +20,231 | +17,685 |
| Chipotle 2000 Penn 店 | +37,871 | +68,350 | +60,901 |
| Shake Shack 杜邦环岛店 | +31,906 | +60,955 | +68,021 |
| CAVA 康涅狄格大道店 | +23,988 | +52,803 | +59,964 |
| 达美乐 K 街店 | -2,782 | +6,466 | +11,182 |

### 3.3 客流（份）逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 |
|---|---|---|---|
| 麦当劳 M 街店 | 22,698 | 22,986 | 21,822 |
| Chipotle 2000 Penn 店 | 16,324 | 16,455 | 17,303 |
| Shake Shack 杜邦环岛店 | 16,803 | 16,977 | 17,689 |
| CAVA 康涅狄格大道店 | 15,735 | 15,898 | 17,077 |
| 达美乐 K 街店 | 4,115 | 3,806 | 4,304 |

### 3.4 月末现金逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 |
|---|---|---|---|
| 麦当劳 M 街店 | 493,904 | 514,135 | 531,820 |
| Chipotle 2000 Penn 店 | 437,871 | 506,221 | 567,123 |
| Shake Shack 杜邦环岛店 | 526,906 | 587,861 | 655,882 |
| CAVA 康涅狄格大道店 | 383,988 | 436,791 | 496,755 |
| 达美乐 K 街店 | 169,218 | 175,685 | 186,866 |

### 3.5 质量逐月（上限 1.4）

| 店 | 第 1 月 | 第 2 月 | 第 3 月 |
|---|---|---|---|
| 麦当劳 M 街店 | 1.02 | 1.02 | 1.02 |
| Chipotle 2000 Penn 店 | 1.11 | 1.11 | 1.13 |
| Shake Shack 杜邦环岛店 | 1.27 | 1.27 | 1.27 |
| CAVA 康涅狄格大道店 | 1.20 | 1.20 | 1.20 |
| 达美乐 K 街店 | 0.97 | 0.97 | 0.97 |

### 3.6 每日营业小时逐月

| 店 | 第 1 月 | 第 2 月 | 第 3 月 |
|---|---|---|---|
| 麦当劳 M 街店 | 18 | 18 | 18 |
| Chipotle 2000 Penn 店 | 13 | 13 | 13 |
| Shake Shack 杜邦环岛店 | 14 | 14 | 14 |
| CAVA 康涅狄格大道店 | 12 | 12 | 13 |
| 达美乐 K 街店 | 14 | 14 | 14 |

### 3.7 运行配置

- 命令：`python town.py --mode llm --months 3 --seed 1 --role-model openai/gpt-6.1-sol --role-base-url https://openrouter.ai/api/v1 --role-api chat_reasoning --role-reasoning-effort low --role-max-tokens 4000 --role-budget-usd 2.5 --allow-remote-role --json-mode --env-model openai/gpt-6.1-sol --env-fallback abort --role-fallback abort --reflection --memory-mode card --restaurant-profiles profiles/dc_foggy_dupont_2025.json --scenario scenarios/dc_2025.json --brand-stories --plan-detail specific --history-months 6 --timeout 600 --max-retries 2 --api-budget-usd 0.5 --output-dir outputs/v09_dc/run3_card_3m`
- 老板模型 openai/gpt-6.1-sol，51 次调用，0 次失败；裁判 openai/gpt-6.1-sol（chat_reasoning，effort low），3 次调用，0 次失败，实际扣费 0.142 美元；用时 8 分钟；状态 complete。
- 规则：plan_detail specific；营业时间模型 dayparts；质量投入 diminishing；区位租金系数 {}；景气 model。
- 真实地点：central Washington, DC, between the George Washington University campus and Dupont Circle；片区 杜邦环岛（Dupont Circle，9,000 人）, 金三角（Golden Triangle，19,000 人）, 雾谷（GWU）（Foggy Bottom，18,600 人）, 西端（West End，14,500 人）, 法拉格特广场（Farragut Square，18,000 人）；简报 3 个月；成本指数 开；合同 关，收购 关。
- 统计：{"proposals": 15, "manual_proposals": 0, "executed": 15, "no_effect": 0, "rejected_by_environment": 0, "rejected_by_engine": 0, "fallback_holds": 0, "environment_fallbacks": 0, "bankruptcies": 0, "entries": 0, "reflections": 15, "reflection_failures": 0, "card_updates": 15, "plans_returned_for_detail": 6, "vague_plans_submitted": 0, "contracts_awarded": 0}

## 四、我的总结（v0.9 验证跑：工作卡 + 决策台账 + 能力目录，大模型店长，华盛顿五家真实店，2025 年 1–3 月）

**这轮改了什么**：与 `run2` 同一个世界、同一个裁判模型、同样的简报，店长仍是 gpt-6.1-sol（推理强度 low，无人格），只换 v0.9 的四件事：每家店的能力卡与报告里的目录（菜单覆盖的时段、最长营业小时、外送、座位；非服务时段只保留 0.2 的吸引力）；裁判先审"可受理性"再翻译成效果，审核写进 `check` 字段；店长月报多一张分时损益表，第 1 月给持有预演的参考月；店长的记忆从一份手册改成五栏工作卡、程序写的决策台账和只读的 system_sync，月末复盘分两段（教训加台账裁定，再改写受影响的栏目）。只跑 3 个月，目的是看第 1 月的关键决定和第 3 月第一批台账裁定。费用：店长 51 次调用（15 份计划、6 次检查器退回后重交、15 次复盘、15 次改卡）扣费 1.15 美元，裁判 3 次 0.14 美元，本轮 1.29 美元，用时 8 分钟，零失败、零拒绝。开发阶段累计约 9.8 美元。

### 4.1 结果（3 个月，对照同年景持有）

| 店 | 本轮 3 个月净利 | 同年景持有 | 差额 | run2 前 3 个月的差额 |
|---|---|---|---|---|
| 麦当劳 | +31,820 | 111,948 | −80,129 | −99,373 |
| Chipotle | +167,123 | 200,779 | −33,656 | −53,183 |
| Shake Shack | +160,882 | 193,850 | −32,968 | −17,718 |
| CAVA | +136,755 | 169,517 | −32,761 | −41,781 |
| 达美乐 | +14,866 | 40,002 | −25,135 | −49,926 |
| **全区** | **+511,446** | 716,096 | −204,650（−29%） | −261,982（−36%） |

同年景持有由 `hold_same_conditions.py` 重放（裁判记录的乘数和成本指数不变，五家全部按兵不动）。两轮的裁判给的条件略有差别，3 个月也太短，看不出投入的回本，所以这张表只能说明：差额几乎全是第 1 月的集体支出（质量投入 9.7 万、广告 2.1 万、第 3 月培训 1.5 万，合计 13.3 万）加上 6 名新员工的工资（每人每月约 5 千）。持有基线不花一分钱，所以前几个月必然领先；要判断投入值不值，得跑到年底。

### 4.2 四项改动各自起了什么作用

- **能力目录起作用了**。没有一家在 10 点前开门。Chipotle 第 1 月计划原文"每天 10:00–23:00 营业，抓早到的午餐订单，不做早餐"；CAVA"增加一个晚上午小时卖碗餐和皮塔，不做早餐"；第 3 月 CAVA 延长到 23 点时写的是"用现有的碗餐和皮塔测试晚间需求"。run2 里三家 6 点开门把全区早餐做到三倍的情况没有出现。裁判 15 次审核全部"可受理"，`check` 逐项核对（CAVA 第 3 月："申请的 10:00–23:00 窗口为 13 小时，在其 16 小时上限和已服务时段内"；麦当劳第 1 月："明确给出的窗口可以变动超过四小时"，这条和引擎规则一致）。
- **分时损益改变了麦当劳的决定方式，也纠正了我自己的一个说法**。参考月表里"夜间 00–05：6 小时、1,546 份、贡献 −99 美元"，"深夜 22–23：贡献 +1,662"。麦当劳第 1 月据此关掉 0–5 点、保留 23 点那一小时（06:00–24:00），理由原文"开业估算显示夜间贡献略为负值"。run2 是按档案里"夜间生意稀薄"一句话关到 23 点；这一轮是看数字关到 24 点。我此前说"夜间每月值 +4 到 5 千"，那是把 23 点那一小时和 1 月份的条件算在一起的；只看 0–5 点，参考月的贡献是 −0.1 千，所以这一轮的决定在引擎里是对的。它保留的 22–23 时段这三个月贡献 +621、+891、+511。第 3 月台账裁定 D01-3（窗口）keep，证据"每个营业时段贡献为正，从深夜的 510.89 到早餐的 17,952.53"。
- **决策台账第一次到期，17 条全部作答，每条引用账目**。裁定分布：14 条 need_more_data、2 条 keep（麦当劳的窗口、达美乐的温控设备）、1 条 drop（麦当劳第 1 月多招的一人："18 人工资 94,019 对 99,242，负载 66%，无拒客，当前服务需求不支持多出的那名员工"；它第 2 月已经把这个人裁掉）。need_more_data 的理由基本一个意思："没有可比的对照月份，无法分离效应"，这是诚实的，但也说明台账需要配一个对照估计，否则大多数条目会一直挂着。
- **工作卡写进了带月份和来源的数字，但"市场与对手"栏全是空话**。五家店的 `market_and_rivals` 都写"没有提供对手的价格、窗口、人手或促销信息"。这是我的实现漏洞：复盘的两个阶段只收到了裁判公告，没有收到公开状态报告和对手现状。跑完后已经修正（两个阶段都传入 `public_status_report` 和 `competitors_now`，加了测试），下一轮生效。本轮的卡片因此只能证明"自己的账"这一半。

### 4.3 店长行为和上一轮的差别

- 第 1 月仍然集体投入和招人（5 店质量投入 9.7 万、广告 2.1 万、招 6 人），和 run2 一样，是"开局投入反射"：参考月已经显示基础盈利，它们还是先花钱。不同的是第 2 月四家 hold、第 3 月只有 Chipotle 再投 1.5 万培训，复盘里反复写"回报未证实"。
- 价格：麦当劳 11 → 12 → 12 → 12.5；达美乐 27 → 28 → 27（提价后份数 −7.5%，第 3 月撤回，理由"需求和成本干扰了价格结果，先撤回提价再谈扩大支出"）；其余三家不动。和 run2 一样是个位数的小步。
- 窗口：除麦当劳外只有 CAVA 第 3 月延长到 23 点（新增那一小时 465.7 份、租金前贡献 1,239）。没有人碰早餐。
- 对手：计划文字里仍然没有一句提到对手的价格或动作；卡片的对手栏是空的（见上一条的漏洞）。这一轮不能评价竞争推理。

### 4.4 下一步

1. 用修正后的复盘输入跑满 12 个月（约 5 美元），看台账裁定会不会改变行为（麦当劳会不会重开 0–5 点、各家会不会撤回第 1 月的投入），以及对手栏有了素材后店长会不会用。
2. 给台账配对照估计：到期条目附上"持有不变的估计"（引擎能算），否则 need_more_data 会成为默认答案。
3. "开局投入反射"值得单独测：把参考月的回本估计写进目录，或要求计划里给出投入的预期数字。
4. 这一轮没有触发能力卡的拒绝和"部分可受理"路径，这两条逻辑只在单元测试里验证过。
