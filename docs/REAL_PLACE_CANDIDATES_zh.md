# 真实地点候选评估（2026-11-19）

用途：为"让 LLM 扮演真实地点里的五家真实快餐店、经营 12 个月"的实验选场地。本文只做候选筛选，不含任何实验结果。所有数字都来自公开网页，标注了来源；标 **未核实** 的条目是只在二手页面见到、官方页面抓取失败（多数连锁官网对自动抓取返回 403）的内容，开工前要人工再核一次。

## 1. 选区标准

用户给的标准：

1. 整个区域要有足够的公开信息：人流、人口画像分布。
2. 在区域内能定位到五家有具体地址的快餐店。

我补充的可操作条件：

3. 区域直径约 1 英里，五家店两两步行可达，才能当作一个局部市场。
4. 五家店优先取已经有单店经济数据来源的连锁（10-K 直营店口径或 FDD 第 19 项）：麦当劳、Chipotle、Shake Shack、CAVA、达美乐，与 `docs/V0.7_FINANCIAL_KPI_REFERENCE.md` 直接衔接；缺位时用同样有公开披露的替代连锁（Wendy's、Five Guys、sweetgreen、Potbelly、Wingstop 等）。
5. 每一项数据都要能引用到官方或准官方来源：ACS 五年数据（Census Reporter / data.census.gov）、交通机构客流、商业改善区（BID）或规划部门报告、大学在校生数、州或市最低工资。

## 2. 方法

五个候选区域各派一个并行检索任务，按同一模板回报：区域边界与普查区、公开数据可用性表、五家店地址与来源、同区其他竞争者、风险、评分。回报后我对排名第一的区域五家店地址做了独立抽查（配送平台、本地媒体、目录站三类来源交叉），并单独核了两条关键状态（华盛顿 CAVA Dupont 是否仍在营业、费城 Chestnut 街麦当劳是否已开业）。

## 3. 候选对比

| 区域 | 五家目标连锁 | 五店最远距离 | 常住人口（口径） | 人流数据 | 人口画像 | 数据丰富度 | 五店完整度 |
|---|---|---|---|---|---|---|---|
| **华盛顿 Foggy Bottom–West End–Dupont**（GWU 到 Dupont Circle，ZIP 20036/20037） | 5/5 全部核实 | 约 0.8 英里 | 约 19,100（三个 ZCTA） | Golden Triangle BID 每日 75,000+ 访客；Foggy Bottom–GWU 地铁站工作日 15,761 进站；GWU 在校生 24,500 | 中位年龄 30–35，18–34 岁占 49–58%，家庭中位收入 10–11 万美元，本科以上约 90%，租户 62–68% | 4/5 | 5/5 |
| **费城 Center City West**（Rittenhouse–Market West，ZIP 19102/19103） | 3/5：麦当劳在建未开，达美乐在区界外一街区 | 核心三店 0.5 英里；含达美乐约 1.1 英里 | 32,095 | **最好**：CCD 行人计数全区日均 343,540，Rittenhouse Row 日均 46,129（2025） | 中位年龄 31–35，18–34 岁占 47%，收入约 10 万，本科以上 83–89%，租户 72% | 5/5 | 3/5 |
| **Bethesda 市中心**（马里兰，ZIP 20814） | 4/5：无麦当劳；Shake Shack 2026-10-02 刚开业 | 约 0.8 英里 | 核心三普查区 11,936；规划区 >17,000 | 地铁工作日 5,954 进站；规划区 33,000+ 岗位；无行人计数 | 市中心 18–34 岁 30%，65+ 17%，收入 9–13.5 万，三分之二租户 | 4/5 | 3/5 |
| **奥斯汀 West Campus / The Drag**（UT 旁，ZIP 78705） | 4/5：无 Shake Shack（可用 sweetgreen 2234 Guadalupe 替代） | 约 0.45 英里（最紧凑） | 四普查区 15,025；规划口径 >28,000 | UT 在校生 55,000；快速公交 801+803 工作日 11,476 人次；2017 走廊研究高峰每小时约 7,500 行人 | 中位年龄 21，18–34 岁占 86%，收入 3.2 万（学生），租户 87–90% | 4/5 | 3/5 |
| **波士顿 Fenway / Kenmore**（BU 旁，ZIP 02215） | 4/5：无 Shake Shack，且区内无任何有披露的替代连锁 | 约 0.55 英里 | 24,581 | BU 在校生 36,977；Fenway Park 2025 年 277 万观众；地铁站级客流只有 2019 年前口径 | 中位年龄 21.6，18–34 岁占 81%，收入 7.2 万（学生），租户 91% | 4/5 | 3/5 |

## 4. 各候选详情

### 4.1 华盛顿 Foggy Bottom / West End / Dupont Circle（推荐）

**边界**：西 23rd St NW（Foggy Bottom–GWU 地铁站），北 Dupont Circle / Q St，东 17th St NW，南 F St NW（GWU 校园南缘）。约 0.6–0.7 平方英里。ZCTA 20036、20037 及 20006 西北角；普查区 108（GWU 校园）、107、55.01。

**人口画像**（ACS 2020–2024 五年，Census Reporter）：

| 指标 | ZCTA 20036 | ZCTA 20037 | 备注 |
|---|---|---|---|
| 常住人口 | 4,605 | 13,156 | 20006 另 1,362 |
| 中位年龄 | 35.1 | 30.4 | 20006 为 24.5（学生） |
| 18 岁以下 / 18–34 / 65+ | 0.9% / 48.7% / 11.2% | 3.5% / 58.0% / 14.9% | |
| 家庭中位收入 | $99,832 | $111,153 | 20006 $35,011，学生区，误差大 |
| 本科及以上 | 94.3% | 89.6% | 25 岁以上 |
| 非西裔白人 / 黑人 / 亚裔 / 西裔 | 64.0 / 6.3 / 16.4 / 9.6% | 62.6 / 8.4 / 10.9 / 12.0% | |
| 户数，租户比 | 3,885，61.8% | 7,579，68.3% | |

**人流与日间人口**：Golden Triangle BID 零售资料（2024-05）与 2024 年报：每日 75,000+ 访客，2024 年新开 24 家零售餐饮；WDCEP 0.5 英里半径日间人口 Golden Triangle 137,854、West End/Foggy Bottom 96,867、Dupont 73,971（年份未标）；Golden Triangle 89,000 上班人口为 2018 年值；WMATA 2025 年平均工作日进站 Foggy Bottom–GWU 15,761、Farragut North 13,594、Farragut West 12,028、Dupont Circle 12,021（经维基百科转引 WMATA 客流摘要，二手）；GWU 2025 秋在校生 24,500；Kennedy Center 年访客 200 万以上。无 DDOT 官方行人计数。

**成本侧**：DC 最低工资 2025-07-01 起 $17.95，2026-07-01 起 $18.40（DOES 官方通告）；零售租金只有单一挂牌 1666 Connecticut Ave $75 NNN/平方英尺和全市均值 $34（CoStar，2025 Q3）。

**五家店**（地址均在官方定位器核实，我另用配送平台或本地媒体交叉确认）：

| 品牌 | 地址 | 来源 | 营业时间 | 备注 |
|---|---|---|---|---|
| McDonald's | 1916 M St NW, 20036 | mcdonalds.com 店页 6763；Uber Eats、Postmates 同址 | Yelp 称 24 小时，**未核实** | 无 drive-thru；Uber Eats 4.7 分 6,000+ 评 |
| Chipotle（GW 店） | 2000 Pennsylvania Ave NW, Lbby 15, 20006 | locations.chipotle.com；RAMW、foodboss 同址 | 未取得 | The Shops at 2000 Penn 内 |
| Shake Shack（Dupont Circle） | 1216 18th St NW, 20036 | shakeshack.com/location/dupont-circle-dc；Washingtonian 开业报道 | 周日至周四 10:00–24:00，周五六至 02:00 | 与 CAVA 相距 45 米 |
| CAVA（Dupont） | 1222 Connecticut Ave NW, 20036 | cava.com/locations；Washingtonian 2016 开业报道；Apple Maps 2026 仍列营业 | 10:30–22:30（目录站，**未核实**） | 2019 年起兼作 CAVA 测试厨房；区内另有 CAVA 2221 I St |
| Domino's | 2029 K St NW, 20006 | pizza.dominos.com 店页；ezCater、Uber Eats 同址 | 周日至周四 10:00–24:00，周五六至 01:00 | 外送为主 |

店间步行距离（OSRM 步行路网）：Shake Shack–CAVA 45 米；麦当劳到 Shake Shack 0.45 公里、到 CAVA 0.55、到达美乐 0.6、到 Chipotle 0.65；Chipotle–达美乐 0.4；Shake Shack/CAVA 到达美乐 0.8–0.9，到 Chipotle 1.1–1.4 公里。

**同区其他竞争者**：第二家 Chipotle（1300 Connecticut）、第二家 CAVA（2221 I St）、sweetgreen 两家、Chick-fil-A（GWU 514 19th St）、Potbelly 四家、Subway、Starbucks、BIBIBOP、Z Burger、Tropical Smoothie、Western Market 美食广场 12 家、&pizza。Dupont BID 目录列 73 家餐饮点，Golden Triangle 自称 220 家以上餐厅。

**风险**：联邦裁员使 DC 2024-12 到 2025-12 联邦就业减少 20,806 人（BLS），日间人口基准是 2018 年值；Dupont Connecticut Ave 街景工程与 Penn West 4,700 万美元街景工程（2025 夏到 2027 秋）正好覆盖 2000 Penn 一带；走廊内 Panera（2026-11-17）、Taim（2026-07）关店；GWU 在校生比上年少 3.4%；同品牌双店会稀释"一品牌一店"的设定；麦当劳与 Chipotle 官方营业时间未抓到。

### 4.2 费城 Center City West

**边界**：北 Vine St，南 Pine St，东 Broad St，西 Schuylkill 河，约 0.8 平方英里；ZCTA 19102 + 19103。

**人口画像**（ACS 2020–2024，两 ZCTA 合计）：人口 32,095；中位年龄 35 / 31；18 岁以下 4.9%，18–34 岁 47.0%，65+ 20.2%；家庭中位收入 $99,644 / $102,093；本科以上 82.6% / 89.4%；非西裔白人 67.8%，亚裔 13.1%，黑人 6.1%，西裔 5.9%；21,924 户，租户 71.5%。

**人流**：Center City District 2025 年零售报告（Placer.ai 加传感器）：全区日均行人 343,540（+3.4%），Rittenhouse Row 日均 46,129（+9%，二手转引）；Greater Center City 30.9 万个岗位，West Market 办公出勤为 2019 年的 56%；Comcast 9,355 名员工；Kimmel 年访客 100 万以上，Dilworth Park 1,150 万。地铁站级客流只有 2017–2018 年口径（15th St/City Hall 两线合计约 6.5 万工作日）。

**成本侧**：宾州最低工资 $7.25（2009 年起未变）；走廊级租金无权威数，CBRE 大都会区 in-line 要价 $19.64 NNN，Walnut 街优质铺位传言 $100–150（未核实）。

**五家店**：Chipotle 1512 Walnut St（周二至周日 10:45–23:00，页面显示周一关）；Shake Shack 2000 Sansom St（2012 年费城首店）；CAVA 1713 Chestnut St（2019 年开业，2,300 平方英尺，29 座）；**McDonald's 1604 Chestnut St 尚未开业**（20 年租约 2026-02-19 起租，2025-07 施工许可，2026-08 物业报告仍未提开业，官方定位器无此店）；**Domino's 区内无店**，最近 401 N 21st St（Vine 以北一街区，外送型）。区内已核实的替代：Wendy's 1515 Chestnut（6:30–02:00）、Five Guys 1527 Chestnut、sweetgreen 1821 Chestnut。

**同区竞争者**：Wendy's、Five Guys、Taco Bell Cantina（2025-08 开业）、Dave's Hot Chicken、sweetgreen 两家、honeygrow、Wawa 三家、Wonder、Popeyes 两家，无 Chick-fil-A。

**风险**：麦当劳未开业是硬伤；达美乐需扩界；站级客流过时；Market West 店面占用率 62% 为全区最低；业态更迭快。

### 4.3 Bethesda 市中心（马里兰）

**边界**：Bethesda Downtown Plan Area，约 450 英亩；核心普查区 7048.03、7048.05、7048.06 合计 0.5 平方英里、11,936 人；规划区 17,000 以上居民、33,000 以上岗位（Montgomery Planning 2024-10 修正案）。

**人口画像**：市中心 18–34 岁 30%、45–64 岁 23%、65+ 17%（2022）；三普查区中位年龄 34.7–39.0，家庭中位收入 $91,366–$135,114，本科以上 80–90%，约三分之二租户；ZCTA 20814 整体中位年龄 41.3、收入 $150,401，与市中心差别大，建模须用普查区口径。

**人流**：Bethesda 红线站 2025 年工作日 5,954 进站；Taste of Bethesda 2024 年 25,000 人以上；NIH（区外约 1 英里）2026 年约 17,100 人；无行人计数。

**成本侧**：Montgomery 县最低工资 2025-07-01 起 $17.65（51 人以上企业）/ $16.00 / $15.50；Federal Realty 10-K：Bethesda Row 平均基础租金 $60.65/平方英尺，出租率 99%；周边 $40–45。

**五家店**：Chipotle 7600 Old Georgetown Rd（10:45–23:00）；Shake Shack 7535 Old Georgetown Rd（**2026-10-02 开业**，无历史数据）；CAVA 4832 Bethesda Ave（CAVA 2011 年全球首店）；Domino's 4817 St Elmo Ave（周日至周四 10:00–24:00）；**无麦当劳**，最近 5214 River Rd 距 1.9 公里；替代 Five Guys 4829 Bethesda Ave 或 sweetgreen 4831 Bethesda Ave。CAVA 到达美乐约 1.28 公里为最远。

**同区竞争者**：BUP 餐饮指南约 169 条；sweetgreen、Five Guys、DIG、Potbelly、Panera、Subway、&pizza、Papa John's、Tatte、Call Your Mother、California Tortilla、Halal Guys 等；无 Chick-fil-A、Taco Bell、Wendy's。

**风险**：无麦当劳；Shake Shack 新店；Purple Line 施工 2024–2027；租金分化大。

### 4.4 奥斯汀 West Campus / The Drag

**边界**：北 W 29th St，南 MLK Blvd，东 UT 校园西缘，西 N Lamar Blvd，约 0.53 平方英里；普查区 6.05–6.08；ZCTA 78705（更大）。

**人口画像**：四普查区 15,025 人，市规划部称 West Campus 居民 28,000 以上（口径冲突）；ZCTA 中位年龄 21.2，18–34 岁 86.4%，家庭中位收入 $32,380，贫困率 47.2%（学生效应）；非西裔白人 43.8%，亚裔 19.0%，西裔 24.1%，黑人 7.6%；租户 87–90%。

**人流**：UT 2025 秋在校生 55,000，教师 4,760；CapMetro 快速公交 801+803 工作日 11,476 人次；UT 校车满课日 8,000 人次；2017 走廊研究高峰每小时约 7,500 行人、每日 14,000 班公交；DKR 体育场 100,119 座，Moody Center 15,000 座。

**成本侧**：德州最低工资 $7.25；The Drag 基础租金 $40–60/平方英尺加 NNN（Transwestern 2024-11）。

**五家店**：McDonald's 2300 Guadalupe（2026-05 至 09 翻修，75 万美元）；Chipotle 2230 Guadalupe（10:45–23:00）；CAVA 2426 Guadalupe（2018 年开业）；Domino's 1900 Guadalupe（至 02:00/03:00，Yelp 1.9 分）；**无 Shake Shack**（奥斯汀只有 South Lamar 和 Domain 两店），替代 sweetgreen 2234 Guadalupe 或 Wingstop 2316 Guadalupe。五店全部落在 Guadalupe 街 19th–25th 之间 0.45 英里同侧带内，是五个候选里最紧凑的。

**同区竞争者**：In-N-Out 2700 Guadalupe、Whataburger 2800 Guadalupe（24 小时）、Taco Bell 2000 Guadalupe、Wingstop、Chick-fil-A（校内，周一至周四 10–16）、Texas Toast、Halal Bros、K-Bop 等，另加校园餐厅。

**风险**：学期季节性极强（暑期客流接近零）；人口口径冲突；Torchy's 2024-11 关店、达美乐 26th St 店关闭、UNO 改区允许 600 英尺高楼，拆迁重建风险；Shake Shack 缺位。

### 4.5 波士顿 Fenway / Kenmore

**边界**：约等于 ZCTA 02215（0.9 平方英里，人口密度 27,794/平方英里）。

**人口画像**：24,581 人；中位年龄 21.6，18–34 岁 80.7%，65+ 4.5%；家庭中位收入 $72,095，贫困率 28.4%（学生）；非西裔白人 52.6%，亚裔 23.7%，西裔 11.7%，黑人 6.0%；8,016 户，租户 91.1%，43.6% 一年内迁入。

**人流**：BU 2025 秋在校生 36,977（CDS），雇员 11,532；Fenway Park 2025 年 81 场主场 2,776,496 人，场均 34,277；MGM Music Hall 5,009 座；地铁站级只有 2019 年前口径（Kenmore 7,655，Hynes 7,041），2024–25 需自行处理 75 MB 的进站 CSV；无行人计数。

**成本侧**：马萨诸塞州最低工资 $15.00；Fenway 专项租金无数据，大波士顿零售要价 $24.93；ZIP 02215 有效餐饮许可 272 张（市开放数据）。

**五家店**：McDonald's 540 Commonwealth Ave（Kenmore，官方页 403，营业时间未核实）；Chipotle 148 Brookline Ave（10:45–23:00）；CAVA 1346 Boylston St（2018-01 开业）；Domino's 508 Park Dr（10:30–02:00，从 1260 Boylston 迁来）；**无 Shake Shack**，最近在 Prudential Center 美食广场 1.3 公里外，且候选替代连锁在 02215 均无店（sweetgreen Fenway 2026 年夏关闭）。

**风险**：五店不全且无替代；双重季节性（学年与棒球季）；学生主导的收入指标不能当消费力；官方站点大面积 403。

## 5. 推荐

**首选华盛顿 Foggy Bottom–Dupont**。理由：五家目标连锁全部在官方定位器核实到，最远相距不到 1 英里；人口画像、租户比、地铁客流、最低工资都有官方或准官方来源；GWU 学生、Golden Triangle 上班族、Dupont 居民三种客群并存，比纯学生区（奥斯汀、波士顿）更接近一般市场；有大学加办公加居住三类客流，正好对应引擎里的时段需求模型。要补的是 2025 年口径的日间人口（LEHD OnTheMap 需交互查询）和行人计数（只有 BID 自报的 75,000）。

**备选费城 Center City West**。它的人流数据是五个候选里唯一有逐年行人计数的，但麦当劳未开业、达美乐在区界外，五店只能凑成 Chipotle、Shake Shack、CAVA 加 Wendy's、Five Guys 这样的组合，与现有财务参考文档的衔接差一些。如果用户更看重真实人流数字而不是五家连锁的对应关系，选费城。

其余三个各有一家目标连锁缺位，且奥斯汀、波士顿的人口画像被学生主导，Bethesda 的 Shake Shack 刚开业，都排在后面。

## 6. 定了地点之后要做的事

1. 人工复核五家店的营业时间与现状（官网 403 的部分在浏览器里看一次）。
2. 建"地区背景包"：区域边界图、ACS 人口画像表、日间人口与客流来源表、最低工资与租金区间、同区竞争者清单。背景包只写世界内信息，供老板提示词和裁判提示词引用。
3. 建五家店的起点档案：价格带与菜单来自各店官网，单店年销售额与成本结构来自 10-K 直营店口径（Chipotle、Shake Shack、CAVA）和 FDD 第 19 项（麦当劳 2024 年传统店均 400 万美元左右，达美乐 2025 年周均约 27,000 美元），按区域人口和收入调整到单店；现金、员工数等未披露项用明确标注的估算。
4. 把引擎的人口、预算、价格、工资、租金、水电重标定到真实尺度，持有基线要复现各品牌披露的单店销售额与利润率量级。
5. 冻结旧提示词，写新的世界背景与老板身份提示词，然后跑 12 个月。

## 7. 数据来源索引（按区域）

- 华盛顿：Census Reporter ZCTA 20036/20037/20006；goldentriangledc.com 零售资料与年报；wdcep.com 各社区页；WMATA Metrorail Ridership Summary（经维基百科转引）；GWU Faculty Senate 2025 秋在校生更新；DOES 最低工资通告；mcdonalds.com、locations.chipotle.com、shakeshack.com、cava.com、pizza.dominos.com 店页；BLS TED 2026 DC 就业报告。
- 费城：Census Reporter ZCTA 19102/19103；centercityphila.org State of Center City 与 2025 零售报告新闻稿；Inquirer 2024-12-16、2025-11-24；PA L&I 最低工资页；locations.chipotle.com、shakeshack.com、cava.com、pizza.dominos.com、locations.wendys.com、restaurants.fiveguys.com。
- Bethesda：Montgomery Planning Bethesda Downtown Plan MMPA 2024-10；bethesda.org 2025 年报与 Eat Here 指南；Census Reporter 普查区 7048.03/05/06；Federal Realty FY2025 10-K；Montgomery County 最低工资公告；各连锁店页。
- 奥斯汀：Census Reporter ZCTA 78705 与普查区 6.05–6.08；UT News 2025-09-18 在校生；CapMetro FY2026 预算书客流表；Austin Chronicle 2022、Streetsblog 2017 走廊研究；Reporting Texas 2024-11 租金；各连锁店页。
- 波士顿：Census Reporter ZCTA 02215；BU CDS 2025–26；ESPN 2025 MLB 上座；MBTA 开放数据门户；data.boston.gov 餐饮许可；DOL 州最低工资表；各连锁店页。
