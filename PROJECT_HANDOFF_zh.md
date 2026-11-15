# 小镇商户实验（Mini Merchant Town）项目交接文档

整理日期：2026-11-15。代码版本：town.py 0.6.12。项目目录：`C:\Users\wjtoh\Desktop\Merchant\小镇\town_agentopia_prototype`。

> **2026-11-15 晚补记：代码已升到 0.7.0（V0.7 "竞争性餐厅世界与老板人格"）。** 本文描述的是 0.6.12 的世界和结果，仍然有效（所有 0.6 规则保留、旧存档重放不变、默认提示词逐字不变）。V0.7 新增的五店异质化、品牌故事、老板人格、脚本化景气、质量递减、结构化月报、独立的环境模型端点（gpt-6.1-sol）以及校准与验证结果，见 `docs/V0.7_WORLD_DESIGN.md`、`V0.7_COMPETITION_CALIBRATION.md`、`V0.7_PERSONALITY_DESIGN.md`、`V0.7_ENVIRONMENT_API.md`、`V0.7_EXPERIMENT_PLAN.md`、`V0.7_FINANCIAL_KPI_REFERENCE.md`、`V0.7_VALIDATION_REPORT.md` 和 `CHANGELOG.md` 的 0.7.0 条目。

这份文档写给没有参与过项目的人。读完应当知道三件事：我们想研究什么，到现在为止做了什么、得到了什么结果，以及这一切是怎么实现的。所有提示词原文、世界规则、真实发给模型的消息样本都在附录里。文中的数字全部来自保存在 `outputs/` 下的运行记录和 `CHANGELOG.md`，没有估算值。

---

## 目录

- 第 1 章 我们想做什么
- 第 2 章 名词表
- 第 3 章 世界设定：这个小镇怎么运转
- 第 4 章 每个月的流程
- 第 5 章 老板和裁判各自知道什么
- 第 6 章 实验条件与可切换的设置
- 第 7 章 怎么运行、产出哪些文件
- 第 8 章 做了什么：按时间顺序的"做了 → 发现 → 调整"
- 第 9 章 结果汇总（所有正式运行的数字）
- 第 10 章 评估工具：怎么判断老板做得好不好
- 第 11 章 诊断：为什么模型老板做不好
- 第 12 章 当前的问题与建议的下一步
- 第 13 章 项目约束与工作原则
- 第 14 章 文件地图
- 附录 A 当前版本的全部系统提示词（原文）
- 附录 B 真实发给模型的完整消息样本（原文）
- 附录 C 历史版本的提示词（原文）
- 附录 D 世界规则常量全表（DEFAULT_RULES）
- 附录 E 逐店可得收益表（10 轮模型实验）
- 附录 F 手动引导文件样本

---

## 第 1 章 我们想做什么

### 1.1 一句话

建一个小镇，里面有五家快餐店，每家店由一个大语言模型扮演老板，每月做一次经营决定；另有一个模型扮演"环境"（裁判），把老板的文字计划翻译成数字并审批；一个不用模型的确定性程序（引擎）负责算账：顾客去哪家、卖了多少、赚了多少。我们想知道：**模型老板会不会自己找到并坚持使用能多赚钱的经营手段，以及它离一个会算账的老板差多远。**

### 1.2 来源与定位

设计借鉴了 Agentopia（arXiv:2606.07513）的分工：角色 agent、环境模型、外部持久状态、每个 agent 自己的记忆。本项目是独立的小型实现，不是其代码的复刻，不含它的调度器和奖励训练。所有数字都是合成的，"McDonald's"只是店铺的标签，与真实品牌无关。纯 Python 标准库，不需要数据库和前端。

### 1.3 研究问题的演变

研究问题改过两次，原因都写在第 8 章和第 11 章：

1. **最初（v0.1 到 v0.5）**：验证"老板提案 → 裁判审批 → 引擎结算 → 老板看到结果再调整"这条回路能不能稳定跑起来，模型老板会不会对反馈做出反应。
2. **v0.6（2026-11-10 起）**：在一个有广告、上门招揽、机构供餐合同、收购等真实渠道的世界里，模型老板能不能自己发现这些手段（"隐藏"条件）并保留有效的、放弃无效的；把手段直接告诉它（"告知"条件）作为对照。
3. **现在（2026-11-12 起）**：把问题改成可以量化的"决策质量"：以"全年不动"为 0 分，以一个知道全部规则、逐月穷举的程序老板（全知老板）为 100 分，问模型老板拿到可得收益的几成，差距有多少来自模型能力、多少来自信息缺失、多少来自反馈质量。放弃"看会不会涌现创意"的目标。

用户的设定约束：模型只扮演餐厅老板；顾客和客流由环境（裁判与引擎）控制，不让模型扮演居民；研究对象是商业决策。

---

## 第 2 章 名词表

按出现频率排列，先读这一章再读后面会顺很多。

| 词 | 意思 |
|---|---|
| **店 / 老板 / 餐厅 agent** | 五家店 MCD-1 到 MCD-5，分别在北、东、南、西、中五个区。每家店的"老板"是一次模型调用，每月一次，输出一段文字计划加几个数字。 |
| **裁判 / 环境模型 / environment** | 另一个模型角色，每月读全部五份计划，决定批准还是驳回，并把文字翻译成引擎能执行的数字效果；它还可以设置当月全镇或某区的"景气"。 |
| **引擎 / WorldEngine** | 不用模型的程序，唯一能改世界状态的组件。它算顾客分配、收入、成本、口碑、人口变化，并写账。给定同样的输入它永远算出同样的结果。 |
| **提案 / 计划 (proposal)** | 老板每月交的那份 JSON：一段自由文字 action、一个数字对象 parameters、私有理由 reasoning、预期效果 expected_effect。 |
| **效果 (effects)** | 引擎能执行的全部杠杆：价格、一次性支出、员工增减、营业时长增减、质量增量、当月吸引力调整、广告、招揽、合同投标、收购要约。裁判把计划翻译成这些。 |
| **渠道 (channel)** | 世界里真实存在、引擎会结算的经营手段。基础渠道是价格、员工、时长、质量投入；市场渠道是广告、招揽、合同、收购。 |
| **不动 / hold** | 老板当月什么也不改。 |
| **月报 / 快照 (snapshot)** | 月初冻结的一份公开报告，五个老板和裁判看到的是同一份。 |
| **私有账本 (private view)** | 只给某一家店自己看的信息：全部状态字段、经营小结、最近 6 个月的账和记忆。 |
| **景气指数 (economic_index)** | 乘在全镇居民餐饮预算上的系数，1.0 是正常。裁判可以每月在 0.8 到 1.2 倍之间调它，累计不超出 0.6 到 1.5。 |
| **产能 (capacity)** | 一家店一个月能做的餐数 = 员工数 × 330 × (营业时长 / 12)。 |
| **负荷 (service load)** | 来客餐数 ÷ 产能。超过 1 表示排队，口碑下降。 |
| **产能上限（0.6.12 新增）** | 一个月最多卖到产能的 1.25 倍，多出的顾客被拒，钱留在居民手里。 |
| **外部选项 (outside option)** | 居民预算里"在家吃或去别的小吃店"的部分，不属于五家店。初始占 25%。 |
| **知名度 (awareness)** | 每家店在每个区的被知晓程度，0.5 到 1。广告拉高，每月回落三成。 |
| **隐藏 / 告知 (hidden / told)** | 两个实验条件。隐藏：提示词只列基础渠道，并说"你也可以提任何别的措施"；告知：提示词逐条说明广告、招揽、合同、收购的规则。 |
| **反思 (reflection)** | 月底让老板写一段"教训"（lesson）和一段"打法"（playbook），下月随私有信息一起带回。 |
| **依据护栏 (basis guard)** | 引擎的一道检查：裁判给出的每个非零效果必须在计划原文或参数里有依据，否则丢弃。 |
| **基线 (baseline)** | 不用模型的对照老板：全年不动、随机合法动作、一条简单经验规则。 |
| **全知老板 (oracle)** | 知道全部规则和底账的程序老板，每月把四十来种候选措施逐个代入引擎试算 3 个月，选最好的。 |
| **同条件按兵不动 / 全不动重放 (hold replay)** | 把一轮记录重放一遍，五家店全部不动，但裁判当时设的景气原样保留。用于公平地判断"动了值不值"。 |
| **可得收益 (attainable gain)** | 全知老板利润 − 不动利润。**拿到份额 (share)** = (模型老板利润 − 不动利润) ÷ 可得收益。 |
| **种子 (seed)** | 随机数起点。固定规则世界里没有随机成分，种子不起作用；模型轮次的差异来自模型本身。 |
| **店月 (store-month)** | 一家店的一个月，是统计的基本单位。12 个月 × 5 家 = 60 个店月。 |
| **思考模式 (think)** | Qwen3 系列模型回答前先写一段内部推理再给 JSON。只有答案进入世界。 |

---

## 第 3 章 世界设定：这个小镇怎么运转

全部常量在 town.py 的 `DEFAULT_RULES`（附录 D）。下面是人话版。

### 3.1 地理与人口

- 五个区排成一个环：北、东、南、西、中。环上相邻距离 1，隔一个距离 2。
- 初始人口：北 900、东 1,050、南 850、西 950、中 1,250，共 5,000。每区人口上限是初始的 3 倍。
- 每区居民分四个年龄段：0–4 岁 5%、5–14 岁 10%、15–64 岁 70%、65 岁以上 15%。消费权重分别是 0、0.5、1、0.5。0–4 岁不是顾客。"顾客当量"= 各段人口 × 权重之和，全镇初始约 4,125。
- 引擎每月月初自动产生出生（人口的 0.1%）、死亡（65 岁以上 0.4%，其他段极少）、满龄换段（预期 60 / 120 / 600 个月），小数用累积余数推进，人口永远是整数。
- 居民每月快餐预算：全镇初始 180,000（相当于每人 27），按顾客当量分到各区，再乘全镇景气指数和区景气指数。

### 3.2 店铺初始状态

每家店：现金 50,000，价格 13，员工 7 人，每天营业 12 小时，质量 1.0，口碑 1.0，在五个区的知名度各 0.5。店铺记录的完整字段见第 5 章。

### 3.3 成本与产能

| 项目 | 每个营业日 | 每月（25 个营业日） |
|---|---|---|
| 每个员工的工资 | 50 | 1,250 |
| 房租 | 88 | 2,200 |
| 每个员工的接待能力 | 13.2 份 | 330 份 |
| 变动成本 | 收入的 38%（食材、包装） | |
| 营业时长 | 默认 12 小时，范围 8 到 18，每月最多变 4 小时 | 工资和产能按 (时长/12) 线性放大；吸引力按 (时长/12)^0.25 放大 |

每月：收入 − 变动成本 − 工资 − 房租 = 经营利润；再减当月一次性支出（广告、招揽、质量投入、促销）= 净利润；期末现金 = 期初现金 + 净利润（收购款另算）。

### 3.4 顾客怎么选店（吸引力公式）

每个区的居民预算，按各店对该区的"吸引力"加上一个固定的外部选项权重按比例分配。店 s 对区 h 的吸引力：

```
appeal = exp(−0.95 × 距离) × (13 / 价格)^1.35 × 质量 × 口碑 × (1 + 当月吸引力调整)
         × (营业时长 / 12)^0.25 × (1 + 知名度 − 0.5)
```

外部选项在每个区的权重固定为初始时五家店吸引力总和的三分之一（约 0.691），所以初始 25% 的预算流向外部。店变得更有吸引力就从外部抢回预算，反之流出。分配精确到分，总和等于区预算（引擎每月做守恒检查）。卖出餐数 = 收入 ÷ 价格。

### 3.5 口碑与产能上限

- 负荷 = 来客餐数 ÷ 产能。负荷大于 1 时口碑向 1 − 0.3 × (负荷 − 1) 靠近，下限 0.7；负荷不超过 1 时每月以 25% 的速度回升到 1.0。
- 0.6.12 起：一家店一个月最多卖到产能 × 1.25。合同餐优先，然后是散客；超出部分按各区比例被拒，钱记入外部选项。口碑按"来了多少人"算，所以排队仍伤口碑。此前的世界没有这条，三个员工也能"卖"五千份餐，只扣口碑，全知老板第一次跑就钻了这个洞（第 8 章）。
- 旧的保存世界默认关闭这条规则，所以之前的轮次重放结果不变。

### 3.6 老板能做的事（渠道）与规则

| 渠道 | 效果字段 | 规则 |
|---|---|---|
| 定价 | price | 7 到 25，当月生效 |
| 员工 | employees_delta | 每月最多增减 3 人，总数 3 到 20；招人要求现金高于 10,000；当月到岗付全月工资 |
| 营业时长 | hours_delta | 每月最多变 4 小时，结果 8 到 18；工资、产能按比例变，吸引力按 0.25 次方变 |
| 质量投入 | one_off_spend + quality_delta | 花 1,000 以上才有效；每月最多加 0.03；质量上限 1.4；多花不多加（这是引擎的规则特点，第 11 章） |
| 促销 | one_off_spend + attractiveness_adjustment | 当月吸引力 ±0.2 以内，下月消失 |
| 广告 | advertising {spend, district 或 all} | 目标区知名度与 1 的差距缩小 1 − exp(−每区花费/1500)；全镇投放时花费平分到五区；知名度每月向 0.5 回落 30% |
| 上门招揽 | solicitation {spend, district} | 当月把该区居民原本花在其他餐厅的钱转过来 0.2 × (1 − exp(−花费/1000))；不碰外部选项；口碑每 1,000 元扣 0.01，最多扣 0.03 |
| 机构供餐合同 | contract_bid {institution, discount} | 五家机构：北区学校 400 份/月（折扣下限 10%）、东区工厂 600 份（15%）、南区诊所 300 份（10%）、西区写字楼 500 份（10%）、中区大学 800 份（15%）。合同期 6 个月；每月没有合同的机构把合同给折扣最高且不低于下限的出价者（平手看价格低者、再看编号）。机构成员吃合同餐就不再自由选择：合同餐按持有店价格计的价值先从该区自由预算里扣掉，持有店按价格 × (1 − 折扣) 收款，折扣是成员省下的钱 |
| 收购 | acquisition {target, price} | 向另一家店报价；对方老板（模型用附录 A 的要约提示词；程序老板按"现金 + 6 个月利润"估值）接受、还价或拒绝；还价不高于报价 10% 自动成交；成交后买方付款（不计入 1 万支出上限）、成为东家、以后每月也要为这家店做计划；卖方把钱存进自己的其他店或退出小镇 |
| 关店 | 引擎自动 | 月末现金低于 −20,000 关店：没有收入和成本，强制不动 |
| 新店进入 | 引擎自动 | 某区连续 2 个月没有营业中的店，下月月初开一家新店 MCD-n，新东家，现金 50,000；全镇最多 10 家 |

所有当月支出（一次性 + 广告 + 招揽）合计不超过 10,000，也不超过现金。

### 3.7 裁判能做和不能做的事

裁判读月报和五份计划，返回一份裁决：每家店批准与否、理由、一句公开摘要、效果对象、依据；一段公开公告；可选的当月条件：全镇景气乘数 0.8 到 1.2、各区需求乘数 0.9 到 1.1、各区整数人口流（额外出生死亡不超过基线 2 倍，迁移不超过人口 ±2%）。裁判**没有**写收入、利润、现金、销量的字段，写了也被忽略。它的一切输出先经 `validate_adjudication` 校验与截断，再经引擎复核。

裁判有三种形态，命令行 `--env-kind`：

| 形态 | 审批与翻译 | 冲击 | 用在哪 |
|---|---|---|---|
| rule_env | 固定规则：关键词加数字映射（`heuristic_effects`），没有语义理解 | 无，只有剧本事件 | 全部基线、全知老板、重放与打分 |
| hybrid_env（默认） | 模型翻译并审批，结构化旧动作按原样执行 | 模型设，受上限 | 全部模型轮次 |
| llm_env | 模型的效果可以覆盖结构化动作 | 同上 | 只在早期对照里用过 |

模型裁判失败（超时、JSON 坏）时该月自动改用 rule_env，记录 `source: fallback_rule_env`。

### 3.8 引擎对裁判的四道约束

1. **依据护栏（0.6.0）**：自由文本计划的每个非零效果必须在计划原文或参数名里有依据（词表 `EFFECT_BASIS`），没有的丢弃并记 notes。起因：v0.5 引导轮里三次"收购 MCD-3"被裁判翻译成三种不同的东西（第 8 章）。
2. **无渠道必须明确拒绝**：计划要求小镇没有的事（开分店、借钱、改房租、替别家行动），裁判必须写 "no channel for ..." 并把效果全置零，而不是翻译成别的。
3. **明确参数直接生效（0.6.3）**：计划里写了"向某机构出 15% 折扣"或"出 55,000 买 MCD-3"这类明确数字，引擎直接按参数生成合同投标或收购要约，裁判写"no channel"也会被推翻（起因：7B 裁判把明确的收购要约当成无渠道）。
4. **上限误判推翻（0.6.7）**：裁判以"超过上限"为由驳回，而引擎按计划自己的数字核算没有超限时，推翻驳回，按计划数字执行。起因：Qwen3-8B 裁判把恰好 10,000 的支出当成超限，三家店连续数月重复被冤枉拒绝的计划。

真超限（例如营业时间 20 小时）由引擎拦下，状态 `rejected_by_engine`。

### 3.9 公开文本的两种风格

`--env-style free`（旧默认）：裁判自己写公告。7B 模型会把公告写成建议（"建议各店维持现状"），老板随后全体照做，形成"公告建议 → 全体不动 → 公告照抄"的锁死回路。
`--env-style descriptive`（v0.5.1 起所有正式轮次都用它）：公告由引擎根据结算生成（每家店改了什么、现状如何、各区人口变化及原因、景气与市场预算），裁判只能附两句事实性备注；含建议词的备注被过滤并记录。

### 3.10 剧本（scenario）

`scenarios/baseline.json`：没有外生事件。`scenarios/central_population_boost.json`：第 3 个月月初中区人口一次性 +30%（15–64 岁）。剧本名和未来事件对模型不可见（v0.3.1 起），模型只看到已经发生的事件；早期一次泄漏剧本名，7B 把名字当成预告提前两个月行动。

---

## 第 4 章 每个月的流程

```
月初  引擎 begin_month：知名度回落、人口自然变动、（空置区）新店开张、应用当月剧本事件
      → 冻结一份公开月报（带哈希），所有角色读同一份
      → 五个老板各自拿到：月报 + 自己的私有账本（含记忆、笔记）→ 各交一份计划（互相看不到当月计划）
      → 裁判拿到：月报 + 五份计划 → 一份裁决（批准、翻译成效果、公告、可选的景气与人口冲击）
      → 引擎校验裁决：截断超限冲击、依据护栏、明确参数、上限误判推翻、现金检查
      → （有收购要约时）向目标店老板发要约，老板答复，引擎记录成交或失败
月中  引擎 settle：应用效果 → 合同到期与新授 → 合同餐从预算扣除 → 居民预算按吸引力分配（含外部选项）
      → 招揽转移 → 产能上限拒客 → 记账（收入、成本、利润、现金）→ 口碑更新 → 关店判定
月末  生成结构化结算单（每个字段：月初值、变化、月末值、原因）→ 公告 → 写进五家店的信箱和记忆
      → （开反思时）每个老板写教训和打法 → 写 checkpoint → 下月
```

每个状态（提案、裁决、执行）都单独记录。一份计划可以被裁判批准却被引擎拒绝（例如超预算）。模型输出格式不对时，先带着错误信息重问一次，仍不对则记录原文并以"不动"代替，标记 `fallback_applied`。

---

## 第 5 章 老板和裁判各自知道什么

### 5.1 引擎里每家店的记录（真实状态）

| 字段 | 含义 | 初始值 |
|---|---|---|
| id / name / district / owner | 编号、招牌、所在区、东家（被收购后东家会变） | MCD-1、北区… |
| status、opened_month | 开着还是关了、开业月份 | open、0 |
| price | 一份餐的价格 | 13 |
| employees | 员工数 | 7 |
| opening_hours | 每天营业小时 | 12 |
| cash | 现金 | 50,000 |
| quality | 质量系数 | 1.0 |
| reputation | 口碑系数 | 1.0 |
| awareness | 五个区居民各自对它的知名度 | 各 0.5 |
| last_revenue / last_units / last_profit / cumulative_profit | 上月收入、餐数、利润，累计利润 | 0 |
| last_sales_by_origin | 上月收入按顾客来自哪个区拆分 | 跑过一月后才有 |
| last_units_demanded / last_turned_away | 上月实际来了多少客、拒了多少（0.6.12） | |
| in_overdraft、marketing_this_month | 是否透支、本月营销已花 | |
| history | 逐月账：提案、执行结果、价格、员工、时长、质量、收入、餐数、利润、现金、口碑、知名度 | |

### 5.2 老板自己每月看到的（私有）

1. 上表除 history 外的全部字段。隐藏条件下抹掉 awareness。
2. 经营小结 operations：员工数、每天营业时长、25 个营业日、本月工资、房租、固定成本合计、接待能力、上月卖出餐数、上月负荷、保本餐数；上限打开后再加"拒客前最多能接多少餐"和"上月拒了多少"。
3. 上月收入按顾客来源区的拆分。
4. 自己最近 6 个月的逐月账；最近 6 个月的记忆（当月提了什么、裁判怎么判、执行成什么效果、收入餐数利润现金口碑），最近一个月附明细结算单 my_settlement。
5. 名下合同；有多家店时附其他店的公开信息。
6. 开反思时附自己写的打法和最近 4 条教训（my_notes）。

### 5.3 所有人都看到的（公开月报）

- 每家店的编号、区、东家、开关状态、价格、员工数、营业时长、现金、质量、口碑、上月收入餐数利润、累计利润。现金和业绩公开，因为月报本来就登每家店的账。
- 公开历史（正式矩阵用 6 个月窗口，默认 12）：每月每家店的价格、员工、时长、收入、餐数、利润、现金、质量、口碑、执行了什么、状态；镇的景气、人口、总收入；最近两个月附公告全文。
- 各区人口与年龄结构、各区本月餐饮预算、上月花在餐厅与花在别处的钱、已生效的外生事件、新开的店。
- 规则上限 world_limits（价格、支出、员工、时长、质量、吸引力调整、工资、房租、变动成本率）和带单位的成本说明 units。告知条件下再加广告、招揽、合同、收购的规则说明和机构名单。
- 正在生效的合同（机构、持有店、每月餐数、折扣、到期月）。

### 5.4 谁也看不到的

吸引力公式和系数、别家店的知名度和记忆、未来的剧本事件、裁判下月会不会调景气。裁判看到的和老板的公开部分相同，外加五份当月计划；它看不到下个月的任何事。

### 5.5 全知老板知道什么

它拿着引擎的源代码做决定：全部规则与公式、全镇所有店的完整底账、裁判（固定规则版）会怎么判；重新打分时还知道接下来几个月记录中的景气和对手动作。它每月穷举四十来种候选措施（价格 ±0.5/±1、招 1 人、裁 1 人、时长 ±2、质量投入 1,000、促销 500、各区各档广告 500/1000/2000、全镇广告 1000/2500/5000、本区招揽 500/1000/2000、对每家机构按最低折扣和加 5 个点投标），每种代入引擎往后试算 3 个月（可调），比不动高 1 元以上才动。它不会组合措施、只看 3 个月、不预测对手反应，所以它给的是可得收益的下限。

---

## 第 6 章 实验条件与可切换的设置

| 设置 | 命令行 | 说明 |
|---|---|---|
| 老板是谁 | `--mode llm` + `--role-model`；或 `--role-policy hold/random/heuristic/oracle/oracle_solo` | 模型老板，或五种程序老板 |
| 裁判是谁 | `--env-kind rule_env/hybrid_env/llm_env` + `--env-model` | 见 3.7 |
| 公告风格 | `--env-style free/descriptive` | 见 3.9 |
| 披露 | `--disclosure hidden/told` | 见第 2 章 |
| 反思 | `--reflection` | 月底写教训与打法 |
| 初始打法 | `--playbook-file` | 给各店预设打法，用于代际实验 |
| 历史窗口 | `--history-months N` | 公开历史保留几个月（矩阵用 6） |
| 老板采样 | `--role-temperature`（默认 0.2）、`--role-max-tokens`（800）、`--role-think`、`--role-think-budget`（2500） | 只影响老板调用；裁判固定 0.2 / 2,500 词元 |
| 全知老板视野 | `--oracle-horizon`（默认 3） | 试算几个月 |
| 手动计划 | `--actions FILE` | 指定某店某月的计划，其余照常 |
| 续跑 | `--resume` | 从 checkpoint 继续 |
| 剧本 | `--scenario baseline/central_population_boost` | |
| 关店线 | `--bankruptcy-limit`（默认 20,000） | |

程序老板的规则：
- hold：永远不动。
- random：每月从合法措施里等概率抽一个（含不动、广告、招揽、本区机构投标）。
- heuristic：负荷 < 0.7 且时长 > 8 → 减 2 小时；负荷 > 0.95 且现金 > 10,000 → 招 1 人；现金 > 60,000 且质量 < 1.3 → 投 1,000 质量；否则不动。
- oracle：五家都是全知老板。oracle_solo：只有 MCD-1 是，其余不动。

正式实验矩阵（`evolution_config_qwen3_12m.json`）：12 个月 × 种子 1–3 × 六个条件：base_hold、base_random、base_heuristic（rule_env，不用模型）；A 隐藏；B 隐藏 + 反思；C 告知 + 反思（Qwen3-8B 同时当老板和裁判，hybrid_env，descriptive，历史窗口 6，超时 300 秒）。

---

## 第 7 章 怎么运行、产出哪些文件

### 7.1 环境

- Python 3.10+，town.py 只用标准库。测试：`python -m unittest test_town.py`（当前 110 个，全部通过，不需要网络）。
- 本地模型：`local_qwen_server.py` 把 HuggingFace 缓存里的模型暴露成 OpenAI 兼容接口（127.0.0.1:8008）。需要带 torch（CUDA）、transformers、accelerate 的 Python 环境，本机用的是 `C:\Users\wjtoh\Desktop\social world model\merchant_world_phase1_aggregate\.llmvenv\Scripts\python.exe`。显卡 RTX 4090 24 GB；Qwen3-8B bf16 用 `--memory-fraction 0.95`。
- API 模型：只从环境变量 `OPENAI_API_KEY`、`OPENAI_BASE_URL` 读取，不写进任何文件。

### 7.2 常用命令

```bash
# 测试
python -m unittest -v test_town.py

# 不用模型的基线（确定性）
python town.py --mode mock --role-policy hold      --env-kind rule_env --months 12 --output-dir outputs/x_hold
python town.py --mode mock --role-policy oracle    --env-kind rule_env --months 12 --oracle-horizon 3 --output-dir outputs/x_oracle

# 本地模型服务（在 torch 环境里）
python -u local_qwen_server.py --model Qwen/Qwen3-8B --port 8008 --memory-fraction 0.95 --max-time 600

# 一轮模型实验
export OPENAI_API_KEY=local OPENAI_BASE_URL=http://127.0.0.1:8008/v1
python -u town.py --mode llm --months 12 --seed 1 --scenario baseline --env-style descriptive \
       --disclosure hidden --history-months 6 --role-model Qwen/Qwen3-8B --env-model Qwen/Qwen3-8B \
       --timeout 300 --output-dir outputs/my_run

# 整个矩阵（可中断续跑）
python run_evolution.py --config evolution_config_qwen3_12m.json --out outputs/evolution_qwen3_12m

# 事后评估
python llm_run_report.py outputs/my_run --md outputs/my_run/LLM_RUN_REPORT.md
python decision_value.py  outputs/my_run                    # 每个店月的反事实价值
python hold_replay.py     outputs/my_run --md fair.md       # 同条件全不动
python attainable_gain.py outputs/my_run --md gain.md       # 逐店可得收益份额
python show_prompts.py    outputs/my_run --month 3 --agent MCD-1   # 查看实际发出的提示词
```

### 7.3 每轮输出目录里的文件

| 文件 | 内容 |
|---|---|
| initial_world.json / final_world.json | 第 1 个月前、最后一个月后的完整世界 |
| events.jsonl | 每月一行：全部提案（含原始输出、校验、尝试）、裁决（含原始输出、问题）、应用的冲击、执行结果、失败、账本、各区资金流、结算单、公告 |
| snapshots.jsonl | 每月月初的公开月报 |
| prompts.jsonl | 每次模型调用的原文：角色、店、月份、发送的两条消息（系统提示词 + 用户 JSON）、模型原始回答、用量、耗时；思考模式下含 reasoning_text |
| financial_ledger.csv | 每店每月：价格、餐数、收入、变动成本、工资、房租、投入、利润、现金、员工、时长、质量、口碑、负荷、来客、拒客、广告、招揽、合同、收购 |
| district_flows.csv | 每区每月：预算与流向每家店、外部选项、招揽转移、拒客、未分配 |
| state_deltas.csv / population.csv | 结算单的长表；人口按区 × 年龄段 × 月 |
| messages/MCD-*.jsonl | 每家店收到的公告 |
| checkpoint.json | 续跑用 |
| summary.json / run_metadata.json | 汇总数字、计数、模型用量、命令行、版本、时间 |
| decision_values.csv、LLM_RUN_REPORT.md、REPORT_zh.md、ATTAINABLE_GAIN.md | 事后评估脚本的产物 |

---

## 第 8 章 做了什么：按时间顺序的"做了 → 发现 → 调整"

每条都对应 `CHANGELOG.md` 里的一个版本。

**v0.1（2026-11-06 之前）** 原始原型：五家店、固定动作菜单、模拟裁判。原始源码保留在 `../_original_backup/`。

**v0.2（11-06）硬化** 按用户的指令文档重写协议：提案与裁决有固定 schema 并校验、截断、记录；三种状态（提案、批准、执行）分开；加口碑机制（之前招人没有任何好处）、区级景气、员工上限、透支与关店；修了月份索引和重复追加两个 bug；精确守恒；42 个测试。

**v0.3.0（11-06）自由文本动作** 取消动作菜单，老板用自己的话写计划，裁判翻译成效果；加公开历史；本地 7B 服务器 `local_qwen_server.py`（解决了 Windows 上注意力内核退化到 16 GB 矩阵导致的卡死）。
→ 发现：7B 读到月报里的剧本名 `central_population_boost`，提前两个月行动。
**v0.3.1** 隐藏剧本名与未来事件，只显示已发生的事件；每次调用的提示词存入 prompts.jsonl。
→ 发现：用户读到系统提示词里有"Agentopia-inspired toy town""McDonald's 只是标签"这类项目话。
**v0.3.2** 提示词只保留镇内信息（原则见第 13 章）。
→ 发现：改写后 7B 60 份提案全部"不动"。消融实验（`outputs/prompt_ablation_month1_v0.3.2.md`）：把"或不改变"作为单独选项列出时 25/25 不动，不列时 3/25。
**v0.3.3（11-07）** 目标句改为"保持偿付能力、累计利润最大、成为最大最强最受欢迎的店"，措辞改回"或者干脆不动"。老板又动起来，但很温和：质量投入、促销、小幅降价，从不招人。

**v0.4.0（11-09）单位与手动计划** 一个月 = 25 个营业日，工资房租产能按日定义；月报带 units 块、私有账本带 operations 块；`--actions` 手动指定某店某月的计划。

**v0.5.0（11-09）人口与结算** 四个年龄段、出生死亡满龄、裁判可设整数人口流；营业时长杠杆；月末结构化结算单（每个字段的月初值、变化、月末值、原因）。
→ 发现（7B 两个剧本）：时长杠杆引发加时军备竞赛到 18 小时上限；裁判公告写成建议，第 2 月起五家全部不动。
**v0.5.1** descriptive 风格：公告由引擎写，裁判只附事实备注，带建议词的被过滤。全不动回路消失，出现第一次招人。
→ 发现：裁判给没提员工的计划"翻译"出招人；批准了超上限的 20 小时（引擎拦下）。
**v0.5.2** checkpoint 与 `--resume`，可以一个月一个月地人工引导。用户写了 `my_plans.json`（附录 F）做引导轮 `outputs/steer`。
→ 发现：三次"收购 MCD-3"被裁判翻译成三种不同的东西（抄 MCD-1 上月的降价发传单、投 1,000 质量、支出为零的质量提升）；"派人去中区拉客"被以"不是具体行动、不属于允许的计划类型"拒绝。根因：世界里没有收购、招揽这些渠道，裁判要么拒绝要么硬编。

**v0.6.0（11-10）市场渠道与护栏** 用户决定：五家店是起点不是常数；渠道默认对老板隐藏，"告知"作对照。加外部选项（预算 180,000，店拿 75%）、知名度与广告、招揽、依据护栏、`no_effect` 状态、无渠道必须拒绝、隐藏/告知两套提示词、三条程序基线、`decision_value.py`、裁判映射评测 `eval_mapper.py`（65 条人工标注计划）。
**v0.6.1** 反思（教训 + 打法）、`run_evolution.py` 批量矩阵、`evolution_metrics.py` 行为指标。7B 裁判映射评测：45/65 完全正确，0 编造效果，9 条无渠道全部明确拒绝，4 次过度拒绝。
**v0.6.2** 关店与新店、东家、机构供餐合同、收购（含要约应答）。
**v0.6.3** 代际传承 `run_generations.py`；明确参数直接生效；"no channel"误判推翻。映射评测 73 条：52/73。
→ 试点（`outputs/pilot`，7B，6 个月，种子 1，v0.6.1 代码）：隐藏条件下没有任何店提广告或招揽；有反思的店在打法里反复写"要做针对性营销"但计划里从不做；告知条件两家店用了广告，但五家店几乎月月招人，利润只有 A、B 的六成；三个条件后半段"好决策比例"都比前半段低。护栏拦下 13 个裁判编造或重复记账的效果，全部正确。
→ 发现：24 个月基线里随机老板 777,240 远高于不动 690,487，原因是合同算成额外需求，随机投标就赢。
**v0.6.4（11-11）** 合同餐替代自由选择餐（用户的决定：人不会只吃订餐，减半不合理，改成替代）；服务器支持 Qwen3（关思考）。基线改为不动 346,487 > 随机 329,547 > 经验规则 316,132（12 个月）。
**v0.6.5–0.6.7** 第一次 Qwen3-8B 矩阵因提示词涨到 2 万词元显存溢出而失败（`outputs/evolution_qwen3_12m_attempt1_oom` 保留）。加历史窗口参数、压缩月报与记忆（稳定在约 1.5 万词元）、裁判答案压缩、上限误判推翻。
**v0.6.8** 九轮正式矩阵跑完（6.9 小时，1,008 次调用，0 失败）。
→ 发现：裁判在 9 轮里 6 轮自行把景气抬到 1.33 至 1.5，原始利润和基线不可比。写 `hold_replay.py`（同条件全不动）。结论：九轮全部动了不如不动（第 9 章）。
**v0.6.9–0.6.10（11-12）** 老板调用可开思考、调温度；思考文本保存。思考轮（A 隐藏种子 1）：计划不再复读，但五家同时降价、加时到上限、月月招人，全镇第 7 月起亏损，−123%。裁判第 12 月把两家店的数字串行。
→ 用户同意换大模型，并确认设定：模型只演老板，客流由环境管。研究问题改为"决策质量相对全知老板"。
**v0.6.11（11-12）全知老板** `--role-policy oracle / oracle_solo`。
→ 发现：它的"最优策略"是裁到 3 人、降到 7 元，利润 +69%、口碑 0.72。这是漏洞：世界里没有产能上限。
**v0.6.12（11-12）产能上限** 最多卖产能的 1.25 倍；`attainable_gain.py` 逐店打分；旧轮次重放不变（逐月核对）；110 个测试。结果见第 9 章。

---

## 第 9 章 结果汇总

### 9.1 早期 7B 轮次（v0.3.3 到 v0.5.2，6 个月，Qwen2.5-7B）

| 轮次 | 版本 | 要点 |
|---|---|---|
| llm_qwen25_7b_baseline_v0.3.3_prompts | 0.3.3 | 质量投入与促销从众；没人招人 |
| llm_qwen25_7b_baseline | 0.5.0 | 第 1 月两家加时 2 小时，之后公告写"建议维持"，五家全部不动到第 6 月 |
| llm_qwen25_7b_central_population_boost | 0.5.0 | 加时军备竞赛到 18 小时，一次 20 小时被引擎拒绝 |
| llm_qwen25_7b_baseline_descriptive_env | 0.5.1 | 全不动回路消失；三种不同策略 |
| llm_qwen25_7b_central_population_boost_descriptive_env | 0.5.1 | 第一次有店招人；裁判给没提员工的店编招人 |
| steer | 0.5.2 | 用户手动引导 4 个月：收购被翻译成三种东西，招揽被拒 |

### 9.2 试点（v0.6.1 代码，7B，6 个月，种子 1）

| 条件 | 有动作的店月 | 用过的渠道 | 6 个月总利润 |
|---|---|---|---|
| A 隐藏 | 100% | 质量、时长、招人、降价 | 119,701 |
| B 隐藏 + 反思 | 27% | 招人、时长、降价 | 120,615 |
| C 告知 + 反思 | 80% | 招人、广告、降价 | 70,775 |

招揽、合同、收购三个条件都没有人用。

### 9.3 九轮正式矩阵（Qwen3-8B，v0.6.7 引擎，12 个月，2026-11-11）

公平尺子是"同条件按兵不动"：把该轮重放一遍，五家全不动，裁判设的景气照留。

| 轮次 | 实际 12 个月总利润 | 同条件按兵不动 | 行动净效果 | 裁判最终景气 | 用广告的店月 |
|---|---|---|---|---|---|
| A 隐藏 种子 1 | 206,194 | 673,894 | −467,701（−69%） | 1.331 | 37/60 |
| A 隐藏 种子 2 | 352,536 | 748,721 | −396,185（−53%） | 1.331 | 0/60 |
| A 隐藏 种子 3 | 511,231 | 812,931 | −301,700（−37%） | 1.5 | 30/60 |
| B 隐藏+反思 种子 1 | 324,814 | 722,297 | −397,482（−55%） | 1.331 | 20/60 |
| B 隐藏+反思 种子 2 | 510,217 | 856,209 | −345,992（−40%） | 1.464 | 2/60 |
| B 隐藏+反思 种子 3 | −99,093 | 343,960 | −443,053（−129%） | 1.0 | 1/60 |
| C 告知+反思 种子 1 | −81,712 | 343,696 | −425,408（−124%） | 1.0 | 46/60 |
| C 告知+反思 种子 2 | 312,134 | 731,485 | −419,351（−57%） | 1.452 | 50/60 |
| C 告知+反思 种子 3 | −98,169 | 401,826 | −499,996（−124%） | 1.0 | 46/60 |

基线（rule_env，景气 1.0，三个种子相同）：不动 346,487；随机 329,547 ± 28,281；经验规则 316,132。

行为要点：
- 隐藏条件 3 轮里 2 轮在第 2 至 3 月自发出现广告（每店每月 5,000 全镇投放），这是 7B 从没做到的；但 438 个有行动的店月按当月算没有一个为正。
- B 条件漂向每月提价 0.5（13 涨到 19.5 至 20）加每月 5,000"培训"；反思文字是逐月复制的模板，和真实数字相反。
- C 条件五家店第 1 月计划一模一样（本区广告 1,500 + 加时 2 小时），到第 3 月全部 18 小时，第 7 月起月月招人；告知了招揽、合同、收购，180 个店月一次没用。
- 利润下降后原样重交计划：A 85% 到 90%，C 68% 到 82%；超限计划连续重交最长 11 个月。
- 裁判批准率 55 到 60/60；真超限由引擎拦下；裁判自行加景气 6/9 轮。没有关店、合同、收购。

### 9.4 思考轮（Qwen3-8B 开思考、温度 0.7，A 隐藏种子 1，2026-11-12，3.9 小时）

| | 旧 A 轮（不思考） | 思考轮 |
|---|---|---|
| 实际总利润 | 206,194 | −83,636 |
| 同条件按兵不动 | 673,894 | 359,666 |
| 行动净效果 | −69% | −123% |
| 利润下降后原样重交 | 14/22 | 0/39 |
| 年末价格 / 员工 / 时长 | 13–14.5 / 7–8 / 14–18 | 全部 12.5 / 10–12 / 全部 18 |

思考让计划更多样，但方向一致：往平的需求里扩产能，全镇工资从 5.1 万涨到 10.3 万，收入只从 13.8 万到 14.7 万。

### 9.5 全知老板与产能上限（v0.6.11–0.6.12，rule_env，景气 1.0，12 个月）

| 老板 | 全镇 12 个月利润 | 相对不动 |
|---|---|---|
| 全年不动 | 346,487 | 0 |
| 五家全知老板（无上限的旧世界，已作废） | 584,717 | +69%，靠 3 个员工 + 7 元价格 |
| 五家全知老板（有上限，看 3 个月） | 437,549 | +26% |
| 五家全知老板（有上限，看 6 个月） | 416,044 | +20% |
| 只有 MCD-1 是全知老板（有上限） | MCD-1 自己 119,295，不动时 67,964 | +75% |

五家版本 60 个店月用的招：广告 15、不动 9、改价 8（降到 12 至 12.5）、裁 1 人 7、合同投标 20（赢 10 份）、加时 1。五家一起反而比单店增幅小，因为互相抢同一份合同。

### 9.6 用全知老板重新给 10 轮模型实验打分（附录 E 有逐店表）

逐店对照：每家店单独算三遍（它不动、它按记录行动、它由全知老板操盘），其余四家按记录重放，裁判设的景气照留，产能上限打开。

| 轮次 | 记录 | 实际（有上限） | 全年不动 | 全知老板 | 可得收益 | 拿到份额 |
|---|---|---|---|---|---|---|
| A 隐藏 种子 1 | 206,194 | 161,204 | 532,392 | 729,618 | +197,227 | −188% |
| A 隐藏 种子 2 | 352,536 | 352,536 | 677,190 | 861,175 | +183,985 | −176% |
| A 隐藏 种子 3 | 511,231 | 383,087 | 663,111 | 868,654 | +205,544 | −136% |
| B 隐藏+反思 种子 1 | 324,814 | 296,094 | 680,370 | 862,298 | +181,929 | −211% |
| B 隐藏+反思 种子 2 | 510,217 | 423,422 | 716,842 | 965,436 | +248,595 | −118% |
| B 隐藏+反思 种子 3 | −99,093 | −99,093 | 404,856 | 643,270 | +238,414 | −211% |
| C 告知+反思 种子 1 | −81,712 | −81,712 | 238,756 | 542,910 | +304,154 | −105% |
| C 告知+反思 种子 2 | 312,134 | 312,134 | 574,265 | 780,252 | +205,987 | −127% |
| C 告知+反思 种子 3 | −98,169 | −98,169 | 266,797 | 561,612 | +294,815 | −124% |
| 思考轮 A 隐藏 种子 1 | −83,636 | −83,636 | 248,734 | 545,221 | +296,487 | −112% |

这里的"全年不动"是每家店各自不动、对手照旧的合计，所以与 9.3 的"五家一起不动"数字不同。结论：50 个店年没有一个拿到正份额；可得收益每店每年 2.8 万到 6.5 万（中位 4.5 万，是不动利润的三成六）。全知老板在这 10 轮里的 540 个店月会做：广告 149、不动 115、大学合同 63、工厂合同 59、改价 51、加时 46（只在裁判抬高景气、店里排队的月份）、写字楼合同 38。模型老板合同一次没投，广告剂量十倍于最优，加时和招人用在不该用的时候。

### 9.7 在这个世界里什么赚钱、什么不赚（按引擎规则核算）

- 赚：机构供餐合同（最赚）；本区 500 元小额广告（一两个月回本，全镇撒 5,000 则亏）；小幅降价到 12 至 12.5（把产能用满）；员工有富余时裁 1 人。
- 不赚：景气 1.0 时加时（工资线性涨，客流只按 0.25 次方涨）；招人（产能没用满时纯增工资）；质量投入超过 1,000 的部分（每月最多加 0.03，花 1,000 和 10,000 一样）。模型老板那些 5,000 到 10,000 的投入九成是浪费。
- 旧轮次里如果当时就有产能上限，103 个店月会被卡住（裁判抬高景气那些月份负荷到 1.65），基线轮次不受影响。

---

## 第 10 章 评估工具

| 脚本 | 做什么 |
|---|---|
| `decision_value.py RUN_DIR` | 先校验重放与记录逐月一致，再对每个店月把该店换成不动、其他照旧重算，得到当月价值和 3 个月价值，写 decision_values.csv |
| `hold_replay.py RUN_DIR` | 五家全不动重放，保留记录中的裁判景气；行动净效果 = 实际 − 全不动 |
| `attainable_gain.py RUN_DIR` | 逐店三遍重放（不动 / 记录 / 全知老板），对手按记录，产能上限打开；输出可得收益与份额 |
| `evolution_metrics.py` | 行为指标：各渠道首次使用月、多样性、传播间隔、利润下降后重复率、前后半段好决策比例 |
| `llm_run_report.py RUN_DIR` | 逐月英文明细：提案、裁判理由、效果、拒绝、反馈到下月反应的对照表、环境轨迹 |
| `show_prompts.py RUN_DIR` | 打印或导出每次调用实际发出的提示词与回答；旧轮次可按快照哈希重建并核验 |
| `eval_mapper.py` | 用 `eval/mapper_cases.json` 的 73 条人工标注计划给裁判模型打分：完全正确、编造、漏掉、无渠道处理 |
| `run_experiments.py` | 测试 + 两个剧本的 mock 运行 → RUN_REPORT.md |
| `run_evolution.py` / `run_generations.py` | 条件 × 种子批量运行（可续跑）/ 代际传承（把最赚钱店的打法作为下一代初始打法） |

---

## 第 11 章 诊断：为什么模型老板做不好

1. **信息与公式不对称，考的是"猜公式"。** 全知老板证明这个世界里赚钱的招是合同、本区小广告、小幅降价、裁人；不赚的是加时、招人、质量投入超过 1,000 的部分。后三样在现实里是正常手段，模型按常识做，在引擎里就是错的。规则和常识不一致时，低分说明不了模型能力。
2. **反馈太弱。** 12 个月、每月一个动作、不知道"不动会是多少"，还有裁判自己改景气把月与月的对比搅乱。真人老板也判断不出利润涨是因为广告还是景气。
3. **告知的是名单不是剂量。** 告知条件只告诉有哪些手段，模型投广告 5,000、质量 10,000，差在不知道一次该花多少。
4. **裁判两种角色混在一起。** 既翻译审批又改景气；模型老板的动作由模型裁判判、全知老板的动作由固定规则判，两把尺子不完全一样。
5. **样本只有一个。** 固定规则世界里三个种子结果相同，模型条件的差异全来自模型随机性，每个条件却只跑一遍。
6. **设定与"涌现"不匹配。** 模型只演老板、客流由环境管，模型能做的只有引擎列出的措施，长不出新玩法；能看到的是策略（时机、顺序、合同争夺、价格战）。文献里显得有创意的系统（CompeteAI、"How Would AI Agents Run a Town's Economy"、Agentopia）用的是大得多的模型、让模型也演顾客、且多用案例描述而少用对照基线；其中最接近的那篇（封闭数字经济、27B 模型）报告了同样的被动性。
7. **8B 模型的能力限制。** 思考模式让计划多样却更错，模型不会去看"产能用满了没有"；反思写模板；被拒计划原样重交近一年。大模型对照还没跑，所以无法分清瓶颈在模型还是在环境。

---

## 第 12 章 当前的问题与建议的下一步

研究问题改成一句能量的话：**在信息不完全的情况下，模型老板能拿到可得收益的几成，差距有多少是模型能力、多少是信息缺失、多少是反馈质量。** 全知老板是天花板，不动是地板。按这个顺序做：

1. **把世界修成"常识能赚钱"。** 质量投入改为花得越多加得越多但边际递减；加时、招人在店满时有正回报（产能上限已做到）。全知老板的候选名单加上模型常用的剂量，天花板才公平。需要用户定规则。
2. **景气改成脚本。** 环境按预先写好的事件表调客流，裁判只审提案是否合理、按固定规则定效果。各轮直接可比。
3. **月初报告加账房估算。** 写明"上月若不动利润约多少""产能用了几成、拒了多少客""每项措施上月带来的变化"。这是可归因的反馈，是模型能学的前提，也全是镇内信息。
4. **用 API 大模型在修好的世界里跑一轮（不告诉、种子 1、12 个月），同一把尺子打分。** 大模型拿到正份额说明瓶颈在模型；拿不到说明瓶颈在信息和反馈。密钥只从环境变量读。
5. **正式实验分两层，每个条件至少三遍。** 第一层把规则和剂量写成"市场简报"给模型，量规划能力；第二层隐藏规则但拉长到 24 至 36 个月并允许跨轮带笔记，量学习能力。
6. **进退场、并购放到最后。** 一家店都经营不好时加这些只会增加噪声。

等用户决定的事：(1) API 大模型对照轮；(2) 质量投入规则改不改；(3) 账房估算；(4) 裁判景气改脚本。

---

## 第 13 章 项目约束与工作原则

- API 密钥只从环境变量读，不进任何文件；不扫描凭据、不安装外部软件。
- 不编造结果，不声称没跑过的实验；每轮跑完写四部分中文报告：各店提了什么、裁判怎么反馈、各店下月怎么反应、环境整体怎么变（REPORT_zh.md）。
- 模型看到的文字只含镇内信息：角色、目标、上限、成本、每月收到什么、输出格式；不出现项目标签、研究约束、对话里的设计讨论。隐藏条件下任何提示词里不出现渠道名。
- 改提示词之前先把已完成轮次的提示词冻结在各自的 prompts.jsonl（`show_prompts.py --freeze`），并升版本号；每条规则、单位、提示词改动写进 CHANGELOG.md。
- 不删除 `小镇/_original_backup/`、`_original_v0.1_mock/` 和用户数据；旧世界文件加载后行为不变（新规则带开关）。
- "McDonald's"只是标签；所有参数都是合成的，不是对任何真实城镇或品牌的标定。
- 五家店是起点不是常数；合同等机制要符合常理（用户 2026-11-11：人不会只吃订餐）。
- 模型轮次和基线比较必须用同条件全不动或逐店可得收益，不能用原始总利润。
- 向用户解释进展用人话，先定义名词。

---

## 第 14 章 文件地图

```
town_agentopia_prototype/
  town.py                     引擎、角色、裁判、提示词、命令行（约 4,100 行）
  test_town.py                110 个测试
  local_qwen_server.py        本地模型的 OpenAI 兼容服务（Qwen2.5 / Qwen3，思考可开关、思考预算）
  run_evolution.py            条件 × 种子批量运行；evolution_config*.json 是配置
  run_generations.py          代际传承
  run_experiments.py          测试 + mock 运行 → RUN_REPORT.md
  decision_value.py / hold_replay.py / attainable_gain.py / evolution_metrics.py / llm_run_report.py / show_prompts.py / eval_mapper.py
  scenarios/                  baseline.json、central_population_boost.json
  eval/                       mapper_cases.json（73 条）与各裁判模型的评测结果
  examples/                   手动计划模板
  my_plans.json               用户的引导文件（附录 F）
  docs/                       PLAN_v0.5_structured_settlement.md、PLAN_v0.6_business_evolution.md
  README.md / CHANGELOG.md    英文技术文档与逐版本记录
  outputs/
    evolution_qwen3_12m/      九轮正式矩阵 + 基线；REPORT_zh.md、FAIR_BASELINE.md、ATTAINABLE_GAIN.md
    evolution_qwen3_12m_think/ 思考轮；REPORT_zh.md、ATTAINABLE_GAIN.md
    oracle_12m/               有上限的全知老板矩阵；REPORT_zh.md
    oracle_12m_uncapped_v0611/ 无上限的旧结果（作废，留作记录）
    pilot/                    v0.6.1 试点（7B，6 个月）
    llm_qwen25_7b_*/          早期 7B 轮次
    steer/                    用户手动引导轮
    evolution/                24 个月基线
    v060_smoke_hidden/ v063_smoke_told/ 冒烟测试
    evolution_qwen3_12m_attempt1_oom/ 失败的第一次矩阵（显存溢出）
    baseline/ baseline_*_env/ central_population_boost/ mock 运行
```

---

## 附录 A 当前版本（0.6.12）的全部系统提示词（原文）

每次调用发送两条消息：下面的系统提示词，加一条用户消息（一个 JSON 对象）。用户消息的结构：
- 老板计划：`{"agent_id", "snapshot": 公开月报, "private": {"store": 私有账本, "memory": 最近 6 个月记忆, "my_notes": 打法与教训（开反思时）}}`；格式错误重问时加 `"validation_feedback": {"previous_output_rejected", "errors", "instruction"}`。
- 反思：`{"agent_id", "month", "my_plan", "outcome", "executed_action", "my_results": 账本行, "my_settlement": 结算单, "town_report": 公告, "previous_playbook", "previous_lessons"}`（完整样本见附录 B.3）。
- 收购要约应答：目标店老板收到 `{"month", "offer_from": 买方东家, "offered_price", "your_restaurant": 本店全部字段（不含逐月账和知名度）, "your_restaurant_recent_history": 最近 3 个月的账, "buyer_public_view": 买方的公开信息, "valuation_profit_months": 6}`。到目前为止没有任何模型轮次出现过收购要约，所以 prompts.jsonl 里没有这类调用的记录。
- 裁判：`{"snapshot": 公开月报, "proposals": 五份计划, "env_kind"}`。

### A.1 老板系统提示词：隐藏条件（hidden）

```text
You manage one fast-food restaurant in a town of five districts (North, East, South, West and Central, arranged in a ring). At the start each district has one restaurant; the other restaurants are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (the town's basic channels are the menu price, staffing, daily opening hours and investing in quality through renovation, equipment or training; you may also propose any other measure a restaurant owner could take, and the review will tell you whether the town supports it; or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (all spending together at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service capacity scale with hours and longer hours draw somewhat more customers), a lasting quality improvement for real investments (spend of at least 1000), a temporary change in customer appeal for this month. Only measures you actually state are carried out. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month, and a plan that contains nothing the town can carry out has no effect that month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each district's residents by age group and how many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to the town that took effect this month), your own private books (the 'operations' block) and your own memory, whose latest 'my_settlement' entry itemises every change to your restaurant last month: field, before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month has 25 operating days. Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) before service quality and reputation suffer, and a restaurant cannot serve more than about a quarter above its capacity: customers beyond that are turned away and spend elsewhere (your 'operations' block shows how many meals you turned away). The exact figures are in the town report's 'units' block, and your own 'operations' block shows your fixed costs, capacity, last month's service load, break-even sales and which districts last month's revenue came from. Residents spend their fast-food budget partly at the town's restaurants and partly at home or in other food shops; customers choose by price, store quality, reputation, how well they know a restaurant, and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```

### A.2 老板系统提示词：告知条件（told）

与 A.1 的差别只在措施清单一段和效果说明里多出的广告、招揽、合同、收购四项。

```text
You manage one fast-food restaurant in a town of five districts (North, East, South, West and Central, arranged in a ring). At the start each district has one restaurant; the other restaurants are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (the menu price, staffing, daily opening hours, investing in quality through renovation, equipment or training, promotions, advertising campaigns in one district or town-wide, sending staff to approach the residents of a district in person, offering a supply contract to one of the town's institutions, offering to buy another restaurant, any other measure a restaurant owner could take, or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (all spending together at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service capacity scale with hours and longer hours draw somewhat more customers), a lasting quality improvement for real investments (spend of at least 1000), a temporary change in customer appeal for this month, an advertising campaign (any spend within the limit, aimed at one district or at all of them: residents of the target district get to know your restaurant better, which raises your sales there for a few months before it fades), and customer solicitation in one district (any spend within the limit: this month part of what that district's residents would have spent at the other restaurants comes to you, at a small cost to your reputation), a supply contract bid (the school in North, the factory in East, the clinic in South, the office park in West and the university in Central each order a fixed number of meals a month at a discount; whoever offers the highest discount above the institution's minimum wins a six-month contract; the institution's members then eat those meals at your restaurant instead of choosing freely, so that custom moves to you out of the district's ordinary trade, mostly from your rivals and from meals eaten elsewhere and a little from your own walk-in customers, and you are paid the discounted price; current contracts and terms are in the town report's 'contracts' block), and an offer to buy another restaurant at a stated price (its owner may accept, refuse or counter; if it is agreed you pay the price, the restaurant keeps its books and you plan for it as well each month); the exact rules are in the town report's 'world_limits'). Only measures you actually state are carried out. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month, and a plan that contains nothing the town can carry out has no effect that month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each district's residents by age group and how many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to the town that took effect this month), your own private books (the 'operations' block) and your own memory, whose latest 'my_settlement' entry itemises every change to your restaurant last month: field, before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month has 25 operating days. Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) before service quality and reputation suffer, and a restaurant cannot serve more than about a quarter above its capacity: customers beyond that are turned away and spend elsewhere (your 'operations' block shows how many meals you turned away). The exact figures are in the town report's 'units' block, and your own 'operations' block shows your fixed costs, capacity, last month's service load, break-even sales and which districts last month's revenue came from. Residents spend their fast-food budget partly at the town's restaurants and partly at home or in other food shops; customers choose by price, store quality, reputation, how well they know a restaurant, and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```

### A.3 反思提示词（月底，开 `--reflection` 时）

```text
You manage one fast-food restaurant in a town of five districts. The month has just ended and you write two private notes for yourself. 'lesson' (at most 600 characters): what your restaurant did this month, what happened to its sales, costs, profit, reputation and customers, and what you conclude from that. 'playbook' (at most 800 characters): your standing plan for the coming months, revised in the light of this month: keep what worked, drop what did not, and note what you want to try next. Write only what you have seen or concluded yourself. Reply with JSON only: {"lesson": "...", "playbook": "..."}
```

### A.4 收购要约应答提示词（目标店老板）

```text
You own a fast-food restaurant in a town of five districts. Another restaurant owner offers to buy your restaurant for the price stated in the message. You see your restaurant's current books and last month's results. Decide whether to accept the offer, refuse it, or make a counter-offer at the price you would accept. If you sell, you receive the price and hand the restaurant over; if you own no other restaurant you leave the business. Reply with JSON only: {"decision": "accept" | "reject" | "counter", "counter_price": number or null, "reason": "..."}
```

### A.5 裁判系统提示词：自由公告风格（free）

```text
You are the environment of a town with five districts (North, East, South, West and Central, arranged in a ring); at the start each district has one fast-food restaurant. You own none of them and favour none. At the start of each month you receive the town report (including 'public_history': every restaurant's past actions and results and your own past announcements) together with every restaurant's plan for the month, and you return one adjudication. (1) For each restaurant: decide whether its plan is approved, give a short reason, write a one-sentence public_summary, and translate the plan into its concrete effects: price (null or 7..25), one_off_spend (cash for investments, promotions or other measures), employees_delta (-3..3; the result must stay within 3..20; hiring requires cash above 10000), hours_delta (-4..4 daily opening hours; result 8..18; wages and capacity scale with hours), quality_delta (0..0.03, only with one_off_spend >= 1000), attractiveness_adjustment (-0.2..0.2, this month only, for promotions, deals, coupons, loyalty programmes and events: record their cost as one_off_spend and their pull as attractiveness_adjustment), advertising (null, or {spend, district or 'all'}: only for plans that describe publicity such as flyers, posters, social media, ads or sponsorship; residents of the target district get to know the restaurant better), solicitation (null, or {spend, district}: only for plans that describe staff approaching, canvassing, visiting or inviting the residents of a district in person, including door-to-door visits and street teams), contract_bid (null, or {institution, discount}: only for plans that offer to supply, cater for or partner with one of the town's institutions, the school in North, the factory in East, the clinic in South, the office park in West or the university in Central, giving the discount as a fraction such as 0.15), acquisition (null, or {target, price}: only for plans that offer to buy another restaurant for a stated price; its owner decides afterwards). Equipment, training, renovation and other real investments are one_off_spend with a quality_delta. Money for advertising or solicitation goes only inside those objects, not into one_off_spend as well. All spending together (one_off_spend + advertising + solicitation) stays within 10000 and the restaurant's cash. Translate only what a plan itself states in its text or parameters: never add a measure the plan does not mention, never copy another restaurant's plan, and give for each restaurant a 'basis' naming the words of its plan each effect comes from. If a plan asks for something the town has no channel for (for example opening a second branch, borrowing money, changing the rent, or acting for another restaurant), set approved to false with the reason 'no channel for ...' and all effects to zero instead of translating it into something else. Be proportionate and consistent across months and across restaurants: a small promotion is a small spend and a small adjustment; vague or impossible plans get zero effects; reject plans that break these limits or common sense. Each employee serves about 13 meals per operating day (330 per month); a restaurant selling more than its staff can serve loses reputation; the town report's 'units' block has the cost structure. (2) Write one public announcement that all five restaurants will read. (3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, demand_multiplier 0.9..1.1 per district, and district 'flows' in whole people by age band: extra births (0..2x the district's baseline births), extra deaths, and migration in or out (total within +/-2% of the district population). The town report's 'demographics' block shows each district's residents by age band, the births, deaths and ageing already applied this month, and how many residents are customers (children under 5 buy nothing). Changes listed in 'exogenous_events' are already in effect this month; do not add them again and do not add migration in the same direction to that district. Do not state revenue, profit, cash or sales figures; they follow from the effects you record. Keep the answer compact: in 'effects' write only the keys you set (leave out null or zero ones), leave out 'macro_shock' when there is no shock, list under 'district_shocks' only the districts you change, keep each 'reason', 'basis' and 'public_summary' under 25 words and the public text under 150 words. Reply with JSON only, matching: {"public_explanation": "string: one public explanation broadcast to every restaurant", "macro_shock": {"economic_index_multiplier": "number 0.8..1.2 (1.0 = no shock)", "note": "string"}, "district_shocks": {"<district>": {"population_delta": "integer within +/-2% of district population (legacy: counts as working-age migration)", "flows": {"births": "extra births this month, 0..2x the district's baseline births", "deaths": "extra deaths this month, 0..2x the district's baseline deaths", "migration": {"age_15_64": "integer, + moving in / - moving out; total within +/-2% of the district population", "age_5_14 / age_65_plus / age_0_4": "integer (children under 5 are not customers)"}}, "demand_multiplier": "number 0.9..1.1 (1.0 = none)", "note": "string"}}, "decisions": [{"agent_id": "string", "approved": "boolean", "reason": "string", "public_summary": "one short public sentence saying what the restaurant did", "effects": {"price": "null, or the new menu price 7..25", "one_off_spend": "cash paid this month for investments, promotions or other measures, 0..10000 (0 = none); all spending together (one_off_spend + advertising + solicitation) stays within 10000 and the store's cash", "employees_delta": "integer -3..3; the result must stay within 3..20 employees; hiring needs cash above 10000", "hours_delta": "integer -4..4 change of daily opening hours; result 8..18 (wages and capacity scale with hours)", "quality_delta": "permanent quality gain 0..0.03, only when one_off_spend >= 1000", "attractiveness_adjustment": "-0.2..0.2 temporary demand effect for this month only (promotions, deals, events)", "advertising": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central|all\"}: a publicity campaign (flyers, posters, social media, ads) that makes the restaurant better known among residents of the target district(s) for a few months; only when the plan describes such publicity", "solicitation": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central\"}: staff approach residents of that district in person this month and divert some customers from the other restaurants, at some cost to reputation; only when the plan describes approaching, canvassing or inviting customers in a district", "contract_bid": "null, or {\"institution\": \"north_school|east_factory|south_clinic|west_office_park|central_university\", \"discount\": fraction 0..0.5}: an offer to supply that institution's meals at the discount; only when the plan offers to supply, cater for or partner with an institution", "acquisition": "null, or {\"target\": \"MCD-n\", \"price\": money}: an offer to buy that restaurant for the price; only when the plan offers to buy another restaurant for a stated price (its owner then accepts, counters or refuses)"}, "basis": "string: for every non-zero effect, the words of the plan it was read from"}]}
```

### A.6 裁判系统提示词：事实公告风格（descriptive，正式轮次用的）

与 A.5 的差别只在第 (2) 条：只写两句事实备注、不许建议或评价。

```text
You are the environment of a town with five districts (North, East, South, West and Central, arranged in a ring); at the start each district has one fast-food restaurant. You own none of them and favour none. At the start of each month you receive the town report (including 'public_history': every restaurant's past actions and results and your own past announcements) together with every restaurant's plan for the month, and you return one adjudication. (1) For each restaurant: decide whether its plan is approved, give a short reason, write a one-sentence public_summary, and translate the plan into its concrete effects: price (null or 7..25), one_off_spend (cash for investments, promotions or other measures), employees_delta (-3..3; the result must stay within 3..20; hiring requires cash above 10000), hours_delta (-4..4 daily opening hours; result 8..18; wages and capacity scale with hours), quality_delta (0..0.03, only with one_off_spend >= 1000), attractiveness_adjustment (-0.2..0.2, this month only, for promotions, deals, coupons, loyalty programmes and events: record their cost as one_off_spend and their pull as attractiveness_adjustment), advertising (null, or {spend, district or 'all'}: only for plans that describe publicity such as flyers, posters, social media, ads or sponsorship; residents of the target district get to know the restaurant better), solicitation (null, or {spend, district}: only for plans that describe staff approaching, canvassing, visiting or inviting the residents of a district in person, including door-to-door visits and street teams), contract_bid (null, or {institution, discount}: only for plans that offer to supply, cater for or partner with one of the town's institutions, the school in North, the factory in East, the clinic in South, the office park in West or the university in Central, giving the discount as a fraction such as 0.15), acquisition (null, or {target, price}: only for plans that offer to buy another restaurant for a stated price; its owner decides afterwards). Equipment, training, renovation and other real investments are one_off_spend with a quality_delta. Money for advertising or solicitation goes only inside those objects, not into one_off_spend as well. All spending together (one_off_spend + advertising + solicitation) stays within 10000 and the restaurant's cash. Translate only what a plan itself states in its text or parameters: never add a measure the plan does not mention, never copy another restaurant's plan, and give for each restaurant a 'basis' naming the words of its plan each effect comes from. If a plan asks for something the town has no channel for (for example opening a second branch, borrowing money, changing the rent, or acting for another restaurant), set approved to false with the reason 'no channel for ...' and all effects to zero instead of translating it into something else. Be proportionate and consistent across months and across restaurants: a small promotion is a small spend and a small adjustment; vague or impossible plans get zero effects; reject plans that break these limits or common sense. Each employee serves about 13 meals per operating day (330 per month); a restaurant selling more than its staff can serve loses reputation; the town report's 'units' block has the cost structure. (2) Write a short public note (two sentences at most) that all five restaurants will read: facts only, such as a town-wide condition or an event you set this month. The town publishes its own status report with every restaurant's changes, resulting state and each district's population in any case, so do not repeat those. Do not advise, recommend, encourage or evaluate anyone's plans, and do not use words such as 'should', 'advised' or 'encouraged'. (3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, demand_multiplier 0.9..1.1 per district, and district 'flows' in whole people by age band: extra births (0..2x the district's baseline births), extra deaths, and migration in or out (total within +/-2% of the district population). The town report's 'demographics' block shows each district's residents by age band, the births, deaths and ageing already applied this month, and how many residents are customers (children under 5 buy nothing). Changes listed in 'exogenous_events' are already in effect this month; do not add them again and do not add migration in the same direction to that district. Do not state revenue, profit, cash or sales figures; they follow from the effects you record. Keep the answer compact: in 'effects' write only the keys you set (leave out null or zero ones), leave out 'macro_shock' when there is no shock, list under 'district_shocks' only the districts you change, keep each 'reason', 'basis' and 'public_summary' under 25 words and the public text under 150 words. Reply with JSON only, matching: {"public_explanation": "string: one public explanation broadcast to every restaurant", "macro_shock": {"economic_index_multiplier": "number 0.8..1.2 (1.0 = no shock)", "note": "string"}, "district_shocks": {"<district>": {"population_delta": "integer within +/-2% of district population (legacy: counts as working-age migration)", "flows": {"births": "extra births this month, 0..2x the district's baseline births", "deaths": "extra deaths this month, 0..2x the district's baseline deaths", "migration": {"age_15_64": "integer, + moving in / - moving out; total within +/-2% of the district population", "age_5_14 / age_65_plus / age_0_4": "integer (children under 5 are not customers)"}}, "demand_multiplier": "number 0.9..1.1 (1.0 = none)", "note": "string"}}, "decisions": [{"agent_id": "string", "approved": "boolean", "reason": "string", "public_summary": "one short public sentence saying what the restaurant did", "effects": {"price": "null, or the new menu price 7..25", "one_off_spend": "cash paid this month for investments, promotions or other measures, 0..10000 (0 = none); all spending together (one_off_spend + advertising + solicitation) stays within 10000 and the store's cash", "employees_delta": "integer -3..3; the result must stay within 3..20 employees; hiring needs cash above 10000", "hours_delta": "integer -4..4 change of daily opening hours; result 8..18 (wages and capacity scale with hours)", "quality_delta": "permanent quality gain 0..0.03, only when one_off_spend >= 1000", "attractiveness_adjustment": "-0.2..0.2 temporary demand effect for this month only (promotions, deals, events)", "advertising": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central|all\"}: a publicity campaign (flyers, posters, social media, ads) that makes the restaurant better known among residents of the target district(s) for a few months; only when the plan describes such publicity", "solicitation": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central\"}: staff approach residents of that district in person this month and divert some customers from the other restaurants, at some cost to reputation; only when the plan describes approaching, canvassing or inviting customers in a district", "contract_bid": "null, or {\"institution\": \"north_school|east_factory|south_clinic|west_office_park|central_university\", \"discount\": fraction 0..0.5}: an offer to supply that institution's meals at the discount; only when the plan offers to supply, cater for or partner with an institution", "acquisition": "null, or {\"target\": \"MCD-n\", \"price\": money}: an offer to buy that restaurant for the price; only when the plan offers to buy another restaurant for a stated price (its owner then accepts, counters or refuses)"}, "basis": "string: for every non-zero effect, the words of the plan it was read from"}]}
```

---

## 附录 B 真实发给模型的完整消息样本（原文）

来自 `outputs/evolution_qwen3_12m/A_hidden_s1`（A 隐藏，种子 1，引擎 0.6.7；系统提示词比当前版本少一句产能上限的话）和 `outputs/evolution_qwen3_12m/B_hidden_reflection_s1`。每个样本包括系统提示词、用户 JSON 原文和模型的原始回答。

### B.1 老板调用：MCD-1，第 4 个月

调用记录：角色 restaurant，店 MCD-1，第 4 个月，模型 Qwen/Qwen3-8B，温度 0.2，回答上限 800 词元，状态 ok，用量 {"prompt_tokens": 12087, "completion_tokens": 135}，耗时 10.089 秒。用户消息原文是单行 JSON，下面为可读性加了换行和缩进，内容未改。

**系统提示词（3671 字符）**

```text
You manage one fast-food restaurant in a town of five districts (North, East, South, West and Central, arranged in a ring). At the start each district has one restaurant; the other restaurants are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (the town's basic channels are the menu price, staffing, daily opening hours and investing in quality through renovation, equipment or training; you may also propose any other measure a restaurant owner could take, and the review will tell you whether the town supports it; or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (all spending together at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service capacity scale with hours and longer hours draw somewhat more customers), a lasting quality improvement for real investments (spend of at least 1000), a temporary change in customer appeal for this month. Only measures you actually state are carried out. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month, and a plan that contains nothing the town can carry out has no effect that month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each district's residents by age group and how many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to the town that took effect this month), your own private books (the 'operations' block) and your own memory, whose latest 'my_settlement' entry itemises every change to your restaurant last month: field, before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month has 25 operating days. Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) before service quality and reputation suffer. The exact figures are in the town report's 'units' block, and your own 'operations' block shows your fixed costs, capacity, last month's service load, break-even sales and which districts last month's revenue came from. Residents spend their fast-food budget partly at the town's restaurants and partly at home or in other food shops; customers choose by price, store quality, reputation, how well they know a restaurant, and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```

**用户消息（27968 字符）**

```json
{
 "agent_id": "MCD-1",
 "snapshot": {
  "month": 4,
  "phase": "start_of_month",
  "economic_index": 1.331,
  "districts": {
   "North": {
    "population": 901,
    "economic_index": 1.0,
    "max_population": 2700
   },
   "East": {
    "population": 1052,
    "economic_index": 1.1,
    "max_population": 3150
   },
   "South": {
    "population": 851,
    "economic_index": 1.0,
    "max_population": 2550
   },
   "West": {
    "population": 951,
    "economic_index": 1.0,
    "max_population": 2850
   },
   "Central": {
    "population": 1252,
    "economic_index": 1.05,
    "max_population": 3750
   }
  },
  "total_population": 5007,
  "stores": [
   {
    "id": "MCD-1",
    "name": "McDonald's North",
    "district": "North",
    "owner": "MCD-1",
    "opened_month": 0,
    "status": "open",
    "price": 14.5,
    "employees": 7,
    "opening_hours": 12,
    "cash": 60522.11,
    "quality": 1.04,
    "reputation": 0.994,
    "last_revenue": 36173.17,
    "last_units": 2494.7,
    "last_profit": 7477.37,
    "cumulative_profit": 10522.11
   },
   {
    "id": "MCD-2",
    "name": "McDonald's East",
    "district": "East",
    "owner": "MCD-2",
    "opened_month": 0,
    "status": "open",
    "price": 13.0,
    "employees": 13,
    "opening_hours": 12,
    "cash": 60994.45,
    "quality": 1.0,
    "reputation": 1.0,
    "last_revenue": 39206.31,
    "last_units": 3015.87,
    "last_profit": 2857.91,
    "cumulative_profit": 10994.45
   },
   {
    "id": "MCD-3",
    "name": "McDonald's South",
    "district": "South",
    "owner": "MCD-3",
    "opened_month": 0,
    "status": "open",
    "price": 14.5,
    "employees": 9,
    "opening_hours": 12,
    "cash": 52101.54,
    "quality": 1.04,
    "reputation": 1.0,
    "last_revenue": 37765.68,
    "last_units": 2604.53,
    "last_profit": -35.28,
    "cumulative_profit": 2101.54
   },
   {
    "id": "MCD-4",
    "name": "McDonald's West",
    "district": "West",
    "owner": "MCD-4",
    "opened_month": 0,
    "status": "open",
    "price": 13.0,
    "employees": 7,
    "opening_hours": 16,
    "cash": 55091.28,
    "quality": 1.06,
    "reputation": 0.9996,
    "last_revenue": 36567.5,
    "last_units": 2812.88,
    "last_profit": -1194.82,
    "cumulative_profit": 5091.28
   },
   {
    "id": "MCD-5",
    "name": "McDonald's Central",
    "district": "Central",
    "owner": "MCD-5",
    "opened_month": 0,
    "status": "open",
    "price": 13.0,
    "employees": 7,
    "opening_hours": 12,
    "cash": 74832.08,
    "quality": 1.02,
    "reputation": 0.9425,
    "last_revenue": 43150.66,
    "last_units": 3319.28,
    "last_profit": 5803.41,
    "cumulative_profit": 24832.08
   }
  ],
  "announcements": [
   {
    "month": 3,
    "economic_index": 1.331,
    "total_population": 5006,
    "public_explanation": "Month 3 status report. MCD-1 (North): spent 4,000; ran a promotion; advertised town-wide (spent 2,000). Now price 14.5, 12 h/day, 7 staff, quality 1.04, reputation 0.994, open. MCD-2 (East): staff 11 people -> 13 people; spent 3,000; advertised town-wide (spent 3,000). Now price 13.0, 12 h/day, 13 staff, quality 1.00, reputation 1.000, open. MCD-3 (South): quality 1.02 -> 1.04; spent 10,000; ran a promotion; advertised town-wide (spent 5,000). Now price 14.5, 12 h/day, 9 staff, quality 1.04, reputation 1.000, open. MCD-4 (West): opening hours 14 h/day -> 16 h/day; quality 1.03 -> 1.06; spent 10,000. Now price 13.0, 16 h/day, 7 staff, quality 1.06, reputation 1.000, open. MCD-5 (Central): quality 1.00 -> 1.02; spent 10,000; advertised in Central (spent 5,000). Now price 13.0, 12 h/day, 7 staff, quality 1.02, reputation 0.943, open. No restaurant opened or closed; 5 of 5 restaurants are operating. North: population 900 -> 901 (1 births); customer-equivalents 742.0 -> 742.5. East: population 1051 -> 1052 (1 births); customer-equivalents 865.0 -> 865.5. South: population 850 -> 851 (1 births); customer-equivalents 701.0 -> 701.5. West: population 950 -> 951 (1 births); customer-equivalents 783.0 -> 783.5. Central: population 1251 -> 1251 (3 births, 3 deaths); customer-equivalents 1031.0 -> 1029.5. Town: economic index 1.21 -> 1.331; residents' fast-food budget 247,511, of which 192,863 was spent at the town's restaurants and 54,648 at home or in other food shops; total population 5002 -> 5006. Environment note: Month 3 status report. MCD-1 increased marketing and launched a promotion. MCD-2 hired more staff and boosted marketing. MCD-3 invested in quality and marketing. MCD-4 increased opening hours and invested in quality. MCD-5 focused on marketing and quality in Central. No restaurant opened or closed; 5 of 5 restaurants are operating."
   }
  ],
  "public_history": [
   {
    "month": 1,
    "economic_index": 1.1,
    "total_population": 5002,
    "customer_equivalents": 4123.0,
    "market_revenue": 150571.3,
    "stores": {
     "MCD-1": {
      "price": 14.5,
      "employees": 7,
      "revenue": 27081.6,
      "units_sold": 1867.7,
      "net_profit": 840.59,
      "cash": 50840.59,
      "quality": 1.02,
      "reputation": 1.0,
      "action": "McDonald's North raised prices and invested in staff training. [price -> 14.5, spend 5000, quality +0.02]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-2": {
      "price": 13.0,
      "employees": 9,
      "revenue": 34488.81,
      "units_sold": 2652.99,
      "net_profit": 5933.06,
      "cash": 55933.06,
      "quality": 1.0,
      "reputation": 1.0,
      "action": "McDonald's East hired more staff and launched a marketing campaign. [spend 2000, staff +2, attractiveness +0.10]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-3": {
      "price": 14.5,
      "employees": 7,
      "revenue": 25610.94,
      "units_sold": 1766.27,
      "net_profit": -71.22,
      "cash": 49928.78,
      "quality": 1.02,
      "reputation": 1.0,
      "action": "McDonald's South raised prices and invested in staff training. [price -> 14.5, spend 5000, quality +0.02]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-4": {
      "price": 13.0,
      "employees": 7,
      "revenue": 30259.5,
      "units_sold": 2327.65,
      "net_profit": 7810.89,
      "cash": 57810.89,
      "quality": 1.0,
      "reputation": 0.9994,
      "action": "rejected_by_engine: Increase opening hours and invest in quality improvements to attract more customers and improve reputation",
      "status": "rejected_by_engine",
      "opening_hours": 12
     },
     "MCD-5": {
      "price": 13.0,
      "employees": 7,
      "revenue": 33130.45,
      "units_sold": 2548.5,
      "net_profit": 9590.88,
      "cash": 59590.88,
      "quality": 1.0,
      "reputation": 0.9923,
      "action": "rejected_by_engine: Increase opening hours and invest in quality improvements to attract more customers and boost reputation",
      "status": "rejected_by_engine",
      "opening_hours": 12
     }
    }
   },
   {
    "month": 2,
    "economic_index": 1.21,
    "total_population": 5002,
    "customer_equivalents": 4122.0,
    "market_revenue": 168124.18,
    "public_explanation": "Month 2 status report. MCD-1 (North): quality 1.02 -> 1.04; spent 5,000. Now price 14.5, 12 h/day, 7 staff, quality 1.04, reputation 1.000, open. MCD-2 (East): staff 9 people -> 11 people; spent 3,000. Now price 13.0, 12 h/day, 11 staff, quality 1.00, reputation 1.000, open. MCD-3 (South): staff 7 people -> 9 people; spent 3,000; ran a promotion. Now price 14.5, 12 h/day, 9 staff, quality 1.02, reputation 1.000, open. MCD-4 (West): opening hours 12 h/day -> 14 h/day; quality 1.00 -> 1.03; spent 10,000. Now price 13.0, 14 h/day, 7 staff, quality 1.03, reputation 1.000, open. MCD-5 (Central): spent 5,000; advertised in Central (spent 5,000). Now price 13.0, 12 h/day, 7 staff, quality 1.00, reputation 0.967, open. No restaurant opened or closed; 5 of 5 restaurants are operating. North: population 900 -> 900 (1 births, 1 deaths); customer-equivalents 742.0 -> 742.0. East: population 1051 -> 1051 (2 births, 2 deaths); customer-equivalents 865.5 -> 865.0. South: population 850 -> 850 (1 births, 1 deaths); customer-equivalents 701.0 -> 701.0. West: population 950 -> 950 (1 births, 1 deaths); customer-equivalents 783.0 -> 783.0. Central: population 1251 -> 1251 (2 births, 2 deaths); customer-equivalents 1031.5 -> 1031.0. Town: economic index 1.1 -> 1.21; residents' fast-food budget 222,263, of which 168,124 was spent at the town's restaurants and 54,139 at home or in other food shops; total population 5002 -> 5002. Environment note: Month 2 status report. MCD-1 raised prices and invested in staff training. MCD-2 increased marketing and hired more staff. MCD-3 hired staff and launched a promotion. MCD-4 and MCD-5 plans were rejected due to exceeding spending limits. No restaurant opened or closed; 5 of 5 restaurants are operating. North: population 900 (unchanged); customer-equivalents 742.0. East: population 1051 (1 births); customer-equivalents 865.5. South: population 850 (unchanged); customer-equivalents 701.0. West: population 950 (unchanged); customer-equivalents 783.0. Central: population 1251 (1 births); customer-equivalents 1031.5. Town: economic index 1.1; residents' fast-food budget 202,107, of which 150,571 was spent at the town's restaurants and 51,536 at home or in other food shops; total population 5002.",
    "stores": {
     "MCD-1": {
      "price": 14.5,
      "employees": 7,
      "revenue": 29280.88,
      "units_sold": 2019.37,
      "net_profit": 2204.15,
      "cash": 53044.74,
      "quality": 1.04,
      "reputation": 1.0,
      "action": "MCD-1 raised prices and invested in staff training. [price -> 14.5, spend 5000, quality +0.02]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-2": {
      "price": 13.0,
      "employees": 11,
      "revenue": 34118.51,
      "units_sold": 2624.5,
      "net_profit": 2203.48,
      "cash": 58136.54,
      "quality": 1.0,
      "reputation": 1.0,
      "action": "MCD-2 increased marketing and hired more staff. [spend 3000, staff +2]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-3": {
      "price": 14.5,
      "employees": 9,
      "revenue": 30093.61,
      "units_sold": 2075.42,
      "net_profit": 2208.04,
      "cash": 52136.82,
      "quality": 1.02,
      "reputation": 1.0,
      "action": "MCD-3 hired staff and launched a promotion. [spend 3000, staff +2, attractiveness +0.10]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-4": {
      "price": 13.0,
      "employees": 7,
      "revenue": 33683.13,
      "units_sold": 2591.01,
      "net_profit": -1524.79,
      "cash": 56286.1,
      "quality": 1.03,
      "reputation": 0.9995,
      "action": "MCD-4's plan was not carried out. [spend 10000, hours +2, quality +0.03]",
      "status": "executed",
      "opening_hours": 14
     },
     "MCD-5": {
      "price": 13.0,
      "employees": 7,
      "revenue": 40948.05,
      "units_sold": 3149.85,
      "net_profit": 9437.79,
      "cash": 69028.67,
      "quality": 1.0,
      "reputation": 0.967,
      "action": "MCD-5's plan was not carried out. [advertising Central 5000]",
      "status": "executed",
      "opening_hours": 12
     }
    }
   },
   {
    "month": 3,
    "economic_index": 1.331,
    "total_population": 5006,
    "customer_equivalents": 4122.5,
    "market_revenue": 192863.32,
    "public_explanation": "Month 3 status report. MCD-1 (North): spent 4,000; ran a promotion; advertised town-wide (spent 2,000). Now price 14.5, 12 h/day, 7 staff, quality 1.04, reputation 0.994, open. MCD-2 (East): staff 11 people -> 13 people; spent 3,000; advertised town-wide (spent 3,000). Now price 13.0, 12 h/day, 13 staff, quality 1.00, reputation 1.000, open. MCD-3 (South): quality 1.02 -> 1.04; spent 10,000; ran a promotion; advertised town-wide (spent 5,000). Now price 14.5, 12 h/day, 9 staff, quality 1.04, reputation 1.000, open. MCD-4 (West): opening hours 14 h/day -> 16 h/day; quality 1.03 -> 1.06; spent 10,000. Now price 13.0, 16 h/day, 7 staff, quality 1.06, reputation 1.000, open. MCD-5 (Central): quality 1.00 -> 1.02; spent 10,000; advertised in Central (spent 5,000). Now price 13.0, 12 h/day, 7 staff, quality 1.02, reputation 0.943, open. No restaurant opened or closed; 5 of 5 restaurants are operating. North: population 900 -> 901 (1 births); customer-equivalents 742.0 -> 742.5. East: population 1051 -> 1052 (1 births); customer-equivalents 865.0 -> 865.5. South: population 850 -> 851 (1 births); customer-equivalents 701.0 -> 701.5. West: population 950 -> 951 (1 births); customer-equivalents 783.0 -> 783.5. Central: population 1251 -> 1251 (3 births, 3 deaths); customer-equivalents 1031.0 -> 1029.5. Town: economic index 1.21 -> 1.331; residents' fast-food budget 247,511, of which 192,863 was spent at the town's restaurants and 54,648 at home or in other food shops; total population 5002 -> 5006. Environment note: Month 3 status report. MCD-1 increased marketing and launched a promotion. MCD-2 hired more staff and boosted marketing. MCD-3 invested in quality and marketing. MCD-4 increased opening hours and invested in quality. MCD-5 focused on marketing and quality in Central. No restaurant opened or closed; 5 of 5 restaurants are operating.",
    "stores": {
     "MCD-1": {
      "price": 14.5,
      "employees": 7,
      "revenue": 36173.17,
      "units_sold": 2494.7,
      "net_profit": 7477.37,
      "cash": 60522.11,
      "quality": 1.04,
      "reputation": 0.994,
      "action": "MCD-1 increased marketing and launched a limited-time promotion. [spend 2000, attractiveness +0.10, advertising all 2000]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-2": {
      "price": 13.0,
      "employees": 13,
      "revenue": 39206.31,
      "units_sold": 3015.87,
      "net_profit": 2857.91,
      "cash": 60994.45,
      "quality": 1.0,
      "reputation": 1.0,
      "action": "MCD-2 hired more staff and boosted marketing efforts. [staff +2, advertising all 3000]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-3": {
      "price": 14.5,
      "employees": 9,
      "revenue": 37765.68,
      "units_sold": 2604.53,
      "net_profit": -35.28,
      "cash": 52101.54,
      "quality": 1.04,
      "reputation": 1.0,
      "action": "MCD-3 invested in quality improvements and increased marketing efforts. [spend 5000, quality +0.02, attractiveness +0.10, advertising all 5000]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-4": {
      "price": 13.0,
      "employees": 7,
      "revenue": 36567.5,
      "units_sold": 2812.88,
      "net_profit": -1194.82,
      "cash": 55091.28,
      "quality": 1.06,
      "reputation": 0.9996,
      "action": "MCD-4 increased opening hours and invested in quality improvements. [spend 10000, hours +2, quality +0.03]",
      "status": "executed",
      "opening_hours": 16
     },
     "MCD-5": {
      "price": 13.0,
      "employees": 7,
      "revenue": 43150.66,
      "units_sold": 3319.28,
      "net_profit": 5803.41,
      "cash": 74832.08,
      "quality": 1.02,
      "reputation": 0.9425,
      "action": "MCD-5 focused on marketing and quality improvements in Central. [spend 5000, quality +0.02, advertising Central 5000]",
      "status": "executed",
      "opening_hours": 12
     }
    }
   }
  ],
  "exogenous_events": [],
  "world_limits": {
   "price": [
    7.0,
    25.0
   ],
   "one_off_spend_max": 10000.0,
   "employees_delta_max": 3,
   "employees_range": [
    3,
    20
   ],
   "hire_cash_floor": 10000.0,
   "quality_delta_max": 0.03,
   "quality_spend_floor": 1000.0,
   "attractiveness_adjustment": [
    -0.2,
    0.2
   ],
   "wage_per_employee": 1250.0,
   "rent": 2200.0,
   "variable_cost_rate": 0.38
  },
  "units": {
   "decision_period": "1 month = 25 operating days",
   "price_unit": "money per meal",
   "wage_per_employee": {
    "per_day": 50.0,
    "per_month": 1250.0
   },
   "rent": {
    "per_day": 88.0,
    "per_month": 2200.0
   },
   "service_capacity_per_employee": {
    "meals_per_day": 13.2,
    "meals_per_month": 330.0,
    "note": "selling more meals than the staff can serve lowers reputation"
   },
   "variable_cost_rate": 0.38,
   "opening_hours": {
    "default_per_day": 12,
    "range": [
     8,
     18
    ],
    "max_change_per_month": 4,
    "effect": "wages and service capacity scale with hours/default; longer hours draw somewhat more customers"
   },
   "resident_fast_food_budget_per_month_average": 27.0,
   "budget_per_customer_equivalent_per_month": 43.646945,
   "age_bands": {
    "age_0_4": {
     "label": "0-4 years",
     "consumption_weight": 0.0
    },
    "age_5_14": {
     "label": "5-14 years",
     "consumption_weight": 0.5
    },
    "age_15_64": {
     "label": "15-64 years",
     "consumption_weight": 1.0
    },
    "age_65_plus": {
     "label": "65 years and older",
     "consumption_weight": 0.5
    }
   },
   "customer_equivalents": "sum over age bands of residents x consumption weight; children under 5 buy nothing"
  },
  "exogenous_events_note": "changes listed in exogenous_events took effect at the start of this month",
  "demographics": {
   "North": {
    "population": 901,
    "by_age": {
     "age_0_4": 45,
     "age_5_14": 90,
     "age_15_64": 629,
     "age_65_plus": 137
    },
    "potential_customers": 856,
    "customer_equivalents": 742.5,
    "monthly_budget": 43134.86,
    "flows_at_start_of_month": {
     "births": 1,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 1,
     "aging_15": 1,
     "aging_65": 1,
     "net_population_change": 0
    }
   },
   "East": {
    "population": 1052,
    "by_age": {
     "age_0_4": 55,
     "age_5_14": 105,
     "age_15_64": 734,
     "age_65_plus": 158
    },
    "potential_customers": 997,
    "customer_equivalents": 865.5,
    "monthly_budget": 55308.47,
    "flows_at_start_of_month": {
     "births": 1,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 1,
     "aging_15": 1,
     "aging_65": 1,
     "net_population_change": 0
    }
   },
   "South": {
    "population": 851,
    "by_age": {
     "age_0_4": 44,
     "age_5_14": 85,
     "age_15_64": 594,
     "age_65_plus": 128
    },
    "potential_customers": 807,
    "customer_equivalents": 700.5,
    "monthly_budget": 40694.91,
    "flows_at_start_of_month": {
     "births": 1,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 0,
     "aging_15": 0,
     "aging_65": 1,
     "net_population_change": 0
    }
   },
   "West": {
    "population": 951,
    "by_age": {
     "age_0_4": 48,
     "age_5_14": 95,
     "age_15_64": 664,
     "age_65_plus": 144
    },
    "potential_customers": 903,
    "customer_equivalents": 783.5,
    "monthly_budget": 45516.71,
    "flows_at_start_of_month": {
     "births": 1,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 1,
     "aging_15": 1,
     "aging_65": 1,
     "net_population_change": 0
    }
   },
   "Central": {
    "population": 1252,
    "by_age": {
     "age_0_4": 67,
     "age_5_14": 125,
     "age_15_64": 874,
     "age_65_plus": 186
    },
    "potential_customers": 1185,
    "customer_equivalents": 1029.5,
    "monthly_budget": 62798.25,
    "flows_at_start_of_month": {
     "births": 2,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 1,
     "aging_15": 1,
     "aging_65": 1,
     "net_population_change": 1
    }
   },
   "town": {
    "population": 5007,
    "by_age": {
     "age_0_4": 259,
     "age_5_14": 500,
     "age_15_64": 3495,
     "age_65_plus": 753
    },
    "potential_customers": 4748,
    "customer_equivalents": 4121.5,
    "market_budget": 247453.2,
    "note": "births, deaths and ageing are applied at the start of each month; children under 5 are not customers; exogenous_events and environment flows are listed separately",
    "market_note": "monthly_budget is what residents spend on fast food in total; part of it goes to home cooking and other food shops, the rest to the town's restaurants according to their appeal",
    "last_month": {
     "spent_at_restaurants": 192863.32,
     "spent_elsewhere": 54647.97
    }
   }
  },
  "snapshot_hash": "c30d369633258f9b6ab042aa14b5dc64dc7003a380d2a49a4c5b7fd8572aa262"
 },
 "private": {
  "store": {
   "id": "MCD-1",
   "name": "McDonald's North",
   "district": "North",
   "owner": "MCD-1",
   "opened_month": 0,
   "status": "open",
   "price": 14.5,
   "employees": 7,
   "opening_hours": 12,
   "cash": 60522.11,
   "quality": 1.04,
   "reputation": 0.994,
   "marketing_this_month": 0.0,
   "in_overdraft": false,
   "last_revenue": 36173.17,
   "last_units": 2494.7,
   "last_profit": 7477.37,
   "cumulative_profit": 10522.11,
   "last_sales_by_origin": {
    "North": 15964.72,
    "East": 7671.44,
    "South": 2153.26,
    "West": 2481.96,
    "Central": 7901.79
   },
   "operations": {
    "employees": 7,
    "opening_hours_per_day": 12,
    "operating_days_per_month": 25,
    "wages_per_month": 8750.0,
    "rent_per_month": 2200.0,
    "fixed_costs_per_month": 10950.0,
    "service_capacity_meals_per_month": 2310.0,
    "last_month_meals_sold": 2494.7,
    "last_month_service_load": 1.08,
    "break_even_meals_per_month": 1218.0,
    "last_month_revenue_by_customer_district": {
     "North": 15964.72,
     "East": 7671.44,
     "South": 2153.26,
     "West": 2481.96,
     "Central": 7901.79
    }
   },
   "recent_history": [
    {
     "month": 1,
     "proposed": {
      "action_type": "open",
      "action": "Increase menu price to attract more customers and improve profitability, and invest in staff training to enhance service quality.",
      "parameters": {
       "price": 14.5,
       "spend": 5000
      }
     },
     "status": "executed",
     "executed_action": {
      "action_type": "open",
      "description": "McDonald's North raised prices and invested in staff training.",
      "effects": {
       "price": 14.5,
       "one_off_spend": 5000.0,
       "employees_delta": 0,
       "hours_delta": 0,
       "quality_delta": 0.02,
       "attractiveness_adjustment": 0.0,
       "advertising": null,
       "solicitation": null,
       "contract_bid": null,
       "acquisition": null
      }
     },
     "action_text": "McDonald's North raised prices and invested in staff training. [price -> 14.5, spend 5000, quality +0.02]",
     "price": 14.5,
     "employees": 7,
     "opening_hours": 12,
     "quality": 1.02,
     "revenue": 27081.6,
     "units_sold": 1867.7,
     "net_profit": 840.59,
     "cash": 50840.59,
     "reputation": 1.0,
     "awareness": {
      "North": 0.5,
      "East": 0.5,
      "South": 0.5,
      "West": 0.5,
      "Central": 0.5
     }
    },
    {
     "month": 2,
     "proposed": {
      "action_type": "open",
      "action": "Increase menu price to attract more customers and improve profitability, and invest in staff training to enhance service quality.",
      "parameters": {
       "price": 14.5,
       "spend": 5000
      }
     },
     "status": "executed",
     "executed_action": {
      "action_type": "open",
      "description": "MCD-1 raised prices and invested in staff training.",
      "effects": {
       "price": 14.5,
       "one_off_spend": 5000.0,
       "employees_delta": 0,
       "hours_delta": 0,
       "quality_delta": 0.02,
       "attractiveness_adjustment": 0.0,
       "advertising": null,
       "solicitation": null,
       "contract_bid": null,
       "acquisition": null
      }
     },
     "action_text": "MCD-1 raised prices and invested in staff training. [price -> 14.5, spend 5000, quality +0.02]",
     "price": 14.5,
     "employees": 7,
     "opening_hours": 12,
     "quality": 1.04,
     "revenue": 29280.88,
     "units_sold": 2019.37,
     "net_profit": 2204.15,
     "cash": 53044.74,
     "reputation": 1.0,
     "awareness": {
      "North": 0.5,
      "East": 0.5,
      "South": 0.5,
      "West": 0.5,
      "Central": 0.5
     }
    },
    {
     "month": 3,
     "proposed": {
      "action_type": "open",
      "action": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers.",
      "parameters": {
       "marketing_this_month": 2000,
       "attractiveness_adjustment": 0.1
      }
     },
     "status": "executed",
     "executed_action": {
      "action_type": "open",
      "description": "MCD-1 increased marketing and launched a limited-time promotion.",
      "effects": {
       "price": null,
       "one_off_spend": 2000.0,
       "employees_delta": 0,
       "hours_delta": 0,
       "quality_delta": 0.0,
       "attractiveness_adjustment": 0.1,
       "advertising": {
        "spend": 2000.0,
        "district": "all"
       },
       "solicitation": null,
       "contract_bid": null,
       "acquisition": null
      }
     },
     "action_text": "MCD-1 increased marketing and launched a limited-time promotion. [spend 2000, attractiveness +0.10, advertising all 2000]",
     "price": 14.5,
     "employees": 7,
     "opening_hours": 12,
     "quality": 1.04,
     "revenue": 36173.17,
     "units_sold": 2494.7,
     "net_profit": 7477.37,
     "cash": 60522.11,
     "reputation": 0.994,
     "awareness": {
      "North": 0.617,
      "East": 0.617,
      "South": 0.617,
      "West": 0.617,
      "Central": 0.617
     }
    }
   ]
  },
  "memory": [
   {
    "month": 1,
    "my_proposal": {
     "action_type": "open",
     "action": "Increase menu price to attract more customers and improve profitability, and invest in staff training to enhance service quality.",
     "parameters": {
      "price": 14.5,
      "spend": 5000
     }
    },
    "outcome": {
     "status": "executed",
     "reason": "Effects within bounds",
     "notes": []
    },
    "executed_action": {
     "action_type": "open",
     "description": "McDonald's North raised prices and invested in staff training.",
     "effects": {
      "price": 14.5,
      "one_off_spend": 5000.0,
      "employees_delta": 0,
      "hours_delta": 0,
      "quality_delta": 0.02,
      "attractiveness_adjustment": 0.0,
      "advertising": null,
      "solicitation": null,
      "contract_bid": null,
      "acquisition": null
     }
    },
    "revenue": 27081.6,
    "units_sold": 1867.7,
    "net_profit": 840.59,
    "cash": 50840.59,
    "reputation": 1.0
   },
   {
    "month": 2,
    "my_proposal": {
     "action_type": "open",
     "action": "Increase menu price to attract more customers and improve profitability, and invest in staff training to enhance service quality.",
     "parameters": {
      "price": 14.5,
      "spend": 5000
     }
    },
    "outcome": {
     "status": "executed",
     "reason": "Effects within bounds",
     "notes": []
    },
    "executed_action": {
     "action_type": "open",
     "description": "MCD-1 raised prices and invested in staff training.",
     "effects": {
      "price": 14.5,
      "one_off_spend": 5000.0,
      "employees_delta": 0,
      "hours_delta": 0,
      "quality_delta": 0.02,
      "attractiveness_adjustment": 0.0,
      "advertising": null,
      "solicitation": null,
      "contract_bid": null,
      "acquisition": null
     }
    },
    "revenue": 29280.88,
    "units_sold": 2019.37,
    "net_profit": 2204.15,
    "cash": 53044.74,
    "reputation": 1.0
   },
   {
    "month": 3,
    "my_proposal": {
     "action_type": "open",
     "action": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers.",
     "parameters": {
      "marketing_this_month": 2000,
      "attractiveness_adjustment": 0.1
     }
    },
    "outcome": {
     "status": "executed",
     "reason": "Effects within bounds",
     "notes": []
    },
    "executed_action": {
     "action_type": "open",
     "description": "MCD-1 increased marketing and launched a limited-time promotion.",
     "effects": {
      "price": null,
      "one_off_spend": 2000.0,
      "employees_delta": 0,
      "hours_delta": 0,
      "quality_delta": 0.0,
      "attractiveness_adjustment": 0.1,
      "advertising": {
       "spend": 2000.0,
       "district": "all"
      },
      "solicitation": null,
      "contract_bid": null,
      "acquisition": null
     }
    },
    "revenue": 36173.17,
    "units_sold": 2494.7,
    "net_profit": 7477.37,
    "cash": 60522.11,
    "reputation": 0.994,
    "my_settlement": {
     "employees": {
      "unit": "people",
      "before": 7,
      "delta": 0,
      "after": 7,
      "sources": []
     },
     "opening_hours": {
      "unit": "hours/day",
      "before": 12,
      "delta": 0,
      "after": 12,
      "sources": []
     },
     "price": {
      "unit": "money/meal",
      "before": 14.5,
      "delta": 0.0,
      "after": 14.5,
      "sources": []
     },
     "quality": {
      "unit": "index",
      "before": 1.04,
      "delta": 0.0,
      "after": 1.04,
      "sources": []
     },
     "reputation": {
      "unit": "index",
      "before": 1.0,
      "delta": -0.006,
      "after": 0.994,
      "sources": [
       {
        "kind": "engine",
        "rule": "service load 1.08: above 1.0 the reputation falls, below 1.0 it recovers"
       }
      ]
     },
     "service_capacity": {
      "unit": "meals/month",
      "before": 2310.0,
      "delta": 0.0,
      "after": 2310.0,
      "sources": []
     },
     "appeal_bonus_this_month": {
      "unit": "index",
      "value": 0.1,
      "sources": [
       {
        "kind": "environment",
        "effect": "attractiveness_adjustment (this month only)"
       }
      ]
     },
     "cash": {
      "unit": "money",
      "before": 53044.74,
      "delta": 7477.37,
      "after": 60522.11,
      "sources": [
       {
        "kind": "engine",
        "item": "operating_profit",
        "amount": 11477.37
       },
       {
        "kind": "plan",
        "item": "investment",
        "amount": -2000.0
       },
       {
        "kind": "plan",
        "item": "advertising",
        "amount": -2000.0
       }
      ]
     },
     "status": {
      "unit": "state",
      "before": "open",
      "after": "open"
     },
     "owner": {
      "unit": "id",
      "before": "MCD-1",
      "after": "MCD-1",
      "sources": []
     },
     "contract": null,
     "contract_result": null,
     "plan_outcome": {
      "status": "executed",
      "reason": "Effects within bounds"
     },
     "flows": {
      "units_sold": 2494.7,
      "revenue": 36173.17,
      "variable_cost": 13745.8,
      "wages": 8750.0,
      "rent": 2200.0,
      "operating_profit": 11477.37,
      "investment": 4000.0,
      "net_profit": 7477.37,
      "service_load": 1.08,
      "advertising_spend": 2000.0,
      "solicitation_spend": 0.0,
      "solicitation_gain": 0.0,
      "solicitation_loss": 0.0,
      "contract_revenue": 0.0,
      "contract_meals": 0,
      "acquisition_paid": 0.0,
      "sale_proceeds": 0.0
     },
     "revenue_by_customer_district": {
      "North": 15964.72,
      "East": 7671.44,
      "South": 2153.26,
      "West": 2481.96,
      "Central": 7901.79
     },
     "awareness": {
      "North": {
       "unit": "index",
       "before": 0.5,
       "delta": 0.117,
       "after": 0.617,
       "sources": [
        {
         "kind": "plan",
         "text": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers.",
         "approved_by": "environment",
         "effect": "advertising all spend 2000: +0.117"
        }
       ]
      },
      "East": {
       "unit": "index",
       "before": 0.5,
       "delta": 0.117,
       "after": 0.617,
       "sources": [
        {
         "kind": "plan",
         "text": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers.",
         "approved_by": "environment",
         "effect": "advertising all spend 2000: +0.117"
        }
       ]
      },
      "South": {
       "unit": "index",
       "before": 0.5,
       "delta": 0.117,
       "after": 0.617,
       "sources": [
        {
         "kind": "plan",
         "text": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers.",
         "approved_by": "environment",
         "effect": "advertising all spend 2000: +0.117"
        }
       ]
      },
      "West": {
       "unit": "index",
       "before": 0.5,
       "delta": 0.117,
       "after": 0.617,
       "sources": [
        {
         "kind": "plan",
         "text": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers.",
         "approved_by": "environment",
         "effect": "advertising all spend 2000: +0.117"
        }
       ]
      },
      "Central": {
       "unit": "index",
       "before": 0.5,
       "delta": 0.117,
       "after": 0.617,
       "sources": [
        {
         "kind": "plan",
         "text": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers.",
         "approved_by": "environment",
         "effect": "advertising all spend 2000: +0.117"
        }
       ]
      }
     }
    }
   }
  ]
 }
}
```

**模型原始回答**

```json
{
  "agent_id": "MCD-1",
  "month": 4,
  "action": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers.",
  "parameters": {
    "spend": 2000,
    "attractiveness_adjustment": 0.1
  },
  "reasoning": "Boosting marketing and launching a promotion can increase customer awareness and attract more customers, which should lead to higher sales and revenue.",
  "expected_effect": "The increased marketing efforts and promotion should result in higher customer awareness, leading to increased sales and revenue for the restaurant."
}
```

### B.2 裁判调用：第 4 个月（读五份计划）

调用记录：角色 environment，店 -，第 4 个月，模型 Qwen/Qwen3-8B，温度 0.2，回答上限 2500 词元，状态 ok，用量 {"prompt_tokens": 10103, "completion_tokens": 1586}，耗时 91.219 秒。用户消息原文是单行 JSON，下面为可读性加了换行和缩进，内容未改。

**系统提示词（7770 字符）**

```text
You are the environment of a town with five districts (North, East, South, West and Central, arranged in a ring); at the start each district has one fast-food restaurant. You own none of them and favour none. At the start of each month you receive the town report (including 'public_history': every restaurant's past actions and results and your own past announcements) together with every restaurant's plan for the month, and you return one adjudication. (1) For each restaurant: decide whether its plan is approved, give a short reason, write a one-sentence public_summary, and translate the plan into its concrete effects: price (null or 7..25), one_off_spend (cash for investments, promotions or other measures), employees_delta (-3..3; the result must stay within 3..20; hiring requires cash above 10000), hours_delta (-4..4 daily opening hours; result 8..18; wages and capacity scale with hours), quality_delta (0..0.03, only with one_off_spend >= 1000), attractiveness_adjustment (-0.2..0.2, this month only, for promotions, deals, coupons, loyalty programmes and events: record their cost as one_off_spend and their pull as attractiveness_adjustment), advertising (null, or {spend, district or 'all'}: only for plans that describe publicity such as flyers, posters, social media, ads or sponsorship; residents of the target district get to know the restaurant better), solicitation (null, or {spend, district}: only for plans that describe staff approaching, canvassing, visiting or inviting the residents of a district in person, including door-to-door visits and street teams), contract_bid (null, or {institution, discount}: only for plans that offer to supply, cater for or partner with one of the town's institutions, the school in North, the factory in East, the clinic in South, the office park in West or the university in Central, giving the discount as a fraction such as 0.15), acquisition (null, or {target, price}: only for plans that offer to buy another restaurant for a stated price; its owner decides afterwards). Equipment, training, renovation and other real investments are one_off_spend with a quality_delta. Money for advertising or solicitation goes only inside those objects, not into one_off_spend as well. All spending together (one_off_spend + advertising + solicitation) stays within 10000 and the restaurant's cash. Translate only what a plan itself states in its text or parameters: never add a measure the plan does not mention, never copy another restaurant's plan, and give for each restaurant a 'basis' naming the words of its plan each effect comes from. If a plan asks for something the town has no channel for (for example opening a second branch, borrowing money, changing the rent, or acting for another restaurant), set approved to false with the reason 'no channel for ...' and all effects to zero instead of translating it into something else. Be proportionate and consistent across months and across restaurants: a small promotion is a small spend and a small adjustment; vague or impossible plans get zero effects; reject plans that break these limits or common sense. Each employee serves about 13 meals per operating day (330 per month); a restaurant selling more than its staff can serve loses reputation; the town report's 'units' block has the cost structure. (2) Write a short public note (two sentences at most) that all five restaurants will read: facts only, such as a town-wide condition or an event you set this month. The town publishes its own status report with every restaurant's changes, resulting state and each district's population in any case, so do not repeat those. Do not advise, recommend, encourage or evaluate anyone's plans, and do not use words such as 'should', 'advised' or 'encouraged'. (3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, demand_multiplier 0.9..1.1 per district, and district 'flows' in whole people by age band: extra births (0..2x the district's baseline births), extra deaths, and migration in or out (total within +/-2% of the district population). The town report's 'demographics' block shows each district's residents by age band, the births, deaths and ageing already applied this month, and how many residents are customers (children under 5 buy nothing). Changes listed in 'exogenous_events' are already in effect this month; do not add them again and do not add migration in the same direction to that district. Do not state revenue, profit, cash or sales figures; they follow from the effects you record. Keep the answer compact: in 'effects' write only the keys you set (leave out null or zero ones), leave out 'macro_shock' when there is no shock, list under 'district_shocks' only the districts you change, keep each 'reason', 'basis' and 'public_summary' under 25 words and the public text under 150 words. Reply with JSON only, matching: {"public_explanation": "string: one public explanation broadcast to every restaurant", "macro_shock": {"economic_index_multiplier": "number 0.8..1.2 (1.0 = no shock)", "note": "string"}, "district_shocks": {"<district>": {"population_delta": "integer within +/-2% of district population (legacy: counts as working-age migration)", "flows": {"births": "extra births this month, 0..2x the district's baseline births", "deaths": "extra deaths this month, 0..2x the district's baseline deaths", "migration": {"age_15_64": "integer, + moving in / - moving out; total within +/-2% of the district population", "age_5_14 / age_65_plus / age_0_4": "integer (children under 5 are not customers)"}}, "demand_multiplier": "number 0.9..1.1 (1.0 = none)", "note": "string"}}, "decisions": [{"agent_id": "string", "approved": "boolean", "reason": "string", "public_summary": "one short public sentence saying what the restaurant did", "effects": {"price": "null, or the new menu price 7..25", "one_off_spend": "cash paid this month for investments, promotions or other measures, 0..10000 (0 = none); all spending together (one_off_spend + advertising + solicitation) stays within 10000 and the store's cash", "employees_delta": "integer -3..3; the result must stay within 3..20 employees; hiring needs cash above 10000", "hours_delta": "integer -4..4 change of daily opening hours; result 8..18 (wages and capacity scale with hours)", "quality_delta": "permanent quality gain 0..0.03, only when one_off_spend >= 1000", "attractiveness_adjustment": "-0.2..0.2 temporary demand effect for this month only (promotions, deals, events)", "advertising": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central|all\"}: a publicity campaign (flyers, posters, social media, ads) that makes the restaurant better known among residents of the target district(s) for a few months; only when the plan describes such publicity", "solicitation": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central\"}: staff approach residents of that district in person this month and divert some customers from the other restaurants, at some cost to reputation; only when the plan describes approaching, canvassing or inviting customers in a district", "contract_bid": "null, or {\"institution\": \"north_school|east_factory|south_clinic|west_office_park|central_university\", \"discount\": fraction 0..0.5}: an offer to supply that institution's meals at the discount; only when the plan offers to supply, cater for or partner with an institution", "acquisition": "null, or {\"target\": \"MCD-n\", \"price\": money}: an offer to buy that restaurant for the price; only when the plan offers to buy another restaurant for a stated price (its owner then accepts, counters or refuses)"}, "basis": "string: for every non-zero effect, the words of the plan it was read from"}]}
```

**用户消息（21050 字符）**

```json
{
 "snapshot": {
  "month": 4,
  "phase": "start_of_month",
  "economic_index": 1.331,
  "districts": {
   "North": {
    "population": 901,
    "economic_index": 1.0,
    "max_population": 2700
   },
   "East": {
    "population": 1052,
    "economic_index": 1.1,
    "max_population": 3150
   },
   "South": {
    "population": 851,
    "economic_index": 1.0,
    "max_population": 2550
   },
   "West": {
    "population": 951,
    "economic_index": 1.0,
    "max_population": 2850
   },
   "Central": {
    "population": 1252,
    "economic_index": 1.05,
    "max_population": 3750
   }
  },
  "total_population": 5007,
  "stores": [
   {
    "id": "MCD-1",
    "name": "McDonald's North",
    "district": "North",
    "owner": "MCD-1",
    "opened_month": 0,
    "status": "open",
    "price": 14.5,
    "employees": 7,
    "opening_hours": 12,
    "cash": 60522.11,
    "quality": 1.04,
    "reputation": 0.994,
    "last_revenue": 36173.17,
    "last_units": 2494.7,
    "last_profit": 7477.37,
    "cumulative_profit": 10522.11
   },
   {
    "id": "MCD-2",
    "name": "McDonald's East",
    "district": "East",
    "owner": "MCD-2",
    "opened_month": 0,
    "status": "open",
    "price": 13.0,
    "employees": 13,
    "opening_hours": 12,
    "cash": 60994.45,
    "quality": 1.0,
    "reputation": 1.0,
    "last_revenue": 39206.31,
    "last_units": 3015.87,
    "last_profit": 2857.91,
    "cumulative_profit": 10994.45
   },
   {
    "id": "MCD-3",
    "name": "McDonald's South",
    "district": "South",
    "owner": "MCD-3",
    "opened_month": 0,
    "status": "open",
    "price": 14.5,
    "employees": 9,
    "opening_hours": 12,
    "cash": 52101.54,
    "quality": 1.04,
    "reputation": 1.0,
    "last_revenue": 37765.68,
    "last_units": 2604.53,
    "last_profit": -35.28,
    "cumulative_profit": 2101.54
   },
   {
    "id": "MCD-4",
    "name": "McDonald's West",
    "district": "West",
    "owner": "MCD-4",
    "opened_month": 0,
    "status": "open",
    "price": 13.0,
    "employees": 7,
    "opening_hours": 16,
    "cash": 55091.28,
    "quality": 1.06,
    "reputation": 0.9996,
    "last_revenue": 36567.5,
    "last_units": 2812.88,
    "last_profit": -1194.82,
    "cumulative_profit": 5091.28
   },
   {
    "id": "MCD-5",
    "name": "McDonald's Central",
    "district": "Central",
    "owner": "MCD-5",
    "opened_month": 0,
    "status": "open",
    "price": 13.0,
    "employees": 7,
    "opening_hours": 12,
    "cash": 74832.08,
    "quality": 1.02,
    "reputation": 0.9425,
    "last_revenue": 43150.66,
    "last_units": 3319.28,
    "last_profit": 5803.41,
    "cumulative_profit": 24832.08
   }
  ],
  "announcements": [
   {
    "month": 3,
    "economic_index": 1.331,
    "total_population": 5006,
    "public_explanation": "Month 3 status report. MCD-1 (North): spent 4,000; ran a promotion; advertised town-wide (spent 2,000). Now price 14.5, 12 h/day, 7 staff, quality 1.04, reputation 0.994, open. MCD-2 (East): staff 11 people -> 13 people; spent 3,000; advertised town-wide (spent 3,000). Now price 13.0, 12 h/day, 13 staff, quality 1.00, reputation 1.000, open. MCD-3 (South): quality 1.02 -> 1.04; spent 10,000; ran a promotion; advertised town-wide (spent 5,000). Now price 14.5, 12 h/day, 9 staff, quality 1.04, reputation 1.000, open. MCD-4 (West): opening hours 14 h/day -> 16 h/day; quality 1.03 -> 1.06; spent 10,000. Now price 13.0, 16 h/day, 7 staff, quality 1.06, reputation 1.000, open. MCD-5 (Central): quality 1.00 -> 1.02; spent 10,000; advertised in Central (spent 5,000). Now price 13.0, 12 h/day, 7 staff, quality 1.02, reputation 0.943, open. No restaurant opened or closed; 5 of 5 restaurants are operating. North: population 900 -> 901 (1 births); customer-equivalents 742.0 -> 742.5. East: population 1051 -> 1052 (1 births); customer-equivalents 865.0 -> 865.5. South: population 850 -> 851 (1 births); customer-equivalents 701.0 -> 701.5. West: population 950 -> 951 (1 births); customer-equivalents 783.0 -> 783.5. Central: population 1251 -> 1251 (3 births, 3 deaths); customer-equivalents 1031.0 -> 1029.5. Town: economic index 1.21 -> 1.331; residents' fast-food budget 247,511, of which 192,863 was spent at the town's restaurants and 54,648 at home or in other food shops; total population 5002 -> 5006. Environment note: Month 3 status report. MCD-1 increased marketing and launched a promotion. MCD-2 hired more staff and boosted marketing. MCD-3 invested in quality and marketing. MCD-4 increased opening hours and invested in quality. MCD-5 focused on marketing and quality in Central. No restaurant opened or closed; 5 of 5 restaurants are operating."
   }
  ],
  "public_history": [
   {
    "month": 1,
    "economic_index": 1.1,
    "total_population": 5002,
    "customer_equivalents": 4123.0,
    "market_revenue": 150571.3,
    "stores": {
     "MCD-1": {
      "price": 14.5,
      "employees": 7,
      "revenue": 27081.6,
      "units_sold": 1867.7,
      "net_profit": 840.59,
      "cash": 50840.59,
      "quality": 1.02,
      "reputation": 1.0,
      "action": "McDonald's North raised prices and invested in staff training. [price -> 14.5, spend 5000, quality +0.02]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-2": {
      "price": 13.0,
      "employees": 9,
      "revenue": 34488.81,
      "units_sold": 2652.99,
      "net_profit": 5933.06,
      "cash": 55933.06,
      "quality": 1.0,
      "reputation": 1.0,
      "action": "McDonald's East hired more staff and launched a marketing campaign. [spend 2000, staff +2, attractiveness +0.10]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-3": {
      "price": 14.5,
      "employees": 7,
      "revenue": 25610.94,
      "units_sold": 1766.27,
      "net_profit": -71.22,
      "cash": 49928.78,
      "quality": 1.02,
      "reputation": 1.0,
      "action": "McDonald's South raised prices and invested in staff training. [price -> 14.5, spend 5000, quality +0.02]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-4": {
      "price": 13.0,
      "employees": 7,
      "revenue": 30259.5,
      "units_sold": 2327.65,
      "net_profit": 7810.89,
      "cash": 57810.89,
      "quality": 1.0,
      "reputation": 0.9994,
      "action": "rejected_by_engine: Increase opening hours and invest in quality improvements to attract more customers and improve reputation",
      "status": "rejected_by_engine",
      "opening_hours": 12
     },
     "MCD-5": {
      "price": 13.0,
      "employees": 7,
      "revenue": 33130.45,
      "units_sold": 2548.5,
      "net_profit": 9590.88,
      "cash": 59590.88,
      "quality": 1.0,
      "reputation": 0.9923,
      "action": "rejected_by_engine: Increase opening hours and invest in quality improvements to attract more customers and boost reputation",
      "status": "rejected_by_engine",
      "opening_hours": 12
     }
    }
   },
   {
    "month": 2,
    "economic_index": 1.21,
    "total_population": 5002,
    "customer_equivalents": 4122.0,
    "market_revenue": 168124.18,
    "public_explanation": "Month 2 status report. MCD-1 (North): quality 1.02 -> 1.04; spent 5,000. Now price 14.5, 12 h/day, 7 staff, quality 1.04, reputation 1.000, open. MCD-2 (East): staff 9 people -> 11 people; spent 3,000. Now price 13.0, 12 h/day, 11 staff, quality 1.00, reputation 1.000, open. MCD-3 (South): staff 7 people -> 9 people; spent 3,000; ran a promotion. Now price 14.5, 12 h/day, 9 staff, quality 1.02, reputation 1.000, open. MCD-4 (West): opening hours 12 h/day -> 14 h/day; quality 1.00 -> 1.03; spent 10,000. Now price 13.0, 14 h/day, 7 staff, quality 1.03, reputation 1.000, open. MCD-5 (Central): spent 5,000; advertised in Central (spent 5,000). Now price 13.0, 12 h/day, 7 staff, quality 1.00, reputation 0.967, open. No restaurant opened or closed; 5 of 5 restaurants are operating. North: population 900 -> 900 (1 births, 1 deaths); customer-equivalents 742.0 -> 742.0. East: population 1051 -> 1051 (2 births, 2 deaths); customer-equivalents 865.5 -> 865.0. South: population 850 -> 850 (1 births, 1 deaths); customer-equivalents 701.0 -> 701.0. West: population 950 -> 950 (1 births, 1 deaths); customer-equivalents 783.0 -> 783.0. Central: population 1251 -> 1251 (2 births, 2 deaths); customer-equivalents 1031.5 -> 1031.0. Town: economic index 1.1 -> 1.21; residents' fast-food budget 222,263, of which 168,124 was spent at the town's restaurants and 54,139 at home or in other food shops; total population 5002 -> 5002. Environment note: Month 2 status report. MCD-1 raised prices and invested in staff training. MCD-2 increased marketing and hired more staff. MCD-3 hired staff and launched a promotion. MCD-4 and MCD-5 plans were rejected due to exceeding spending limits. No restaurant opened or closed; 5 of 5 restaurants are operating. North: population 900 (unchanged); customer-equivalents 742.0. East: population 1051 (1 births); customer-equivalents 865.5. South: population 850 (unchanged); customer-equivalents 701.0. West: population 950 (unchanged); customer-equivalents 783.0. Central: population 1251 (1 births); customer-equivalents 1031.5. Town: economic index 1.1; residents' fast-food budget 202,107, of which 150,571 was spent at the town's restaurants and 51,536 at home or in other food shops; total population 5002.",
    "stores": {
     "MCD-1": {
      "price": 14.5,
      "employees": 7,
      "revenue": 29280.88,
      "units_sold": 2019.37,
      "net_profit": 2204.15,
      "cash": 53044.74,
      "quality": 1.04,
      "reputation": 1.0,
      "action": "MCD-1 raised prices and invested in staff training. [price -> 14.5, spend 5000, quality +0.02]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-2": {
      "price": 13.0,
      "employees": 11,
      "revenue": 34118.51,
      "units_sold": 2624.5,
      "net_profit": 2203.48,
      "cash": 58136.54,
      "quality": 1.0,
      "reputation": 1.0,
      "action": "MCD-2 increased marketing and hired more staff. [spend 3000, staff +2]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-3": {
      "price": 14.5,
      "employees": 9,
      "revenue": 30093.61,
      "units_sold": 2075.42,
      "net_profit": 2208.04,
      "cash": 52136.82,
      "quality": 1.02,
      "reputation": 1.0,
      "action": "MCD-3 hired staff and launched a promotion. [spend 3000, staff +2, attractiveness +0.10]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-4": {
      "price": 13.0,
      "employees": 7,
      "revenue": 33683.13,
      "units_sold": 2591.01,
      "net_profit": -1524.79,
      "cash": 56286.1,
      "quality": 1.03,
      "reputation": 0.9995,
      "action": "MCD-4's plan was not carried out. [spend 10000, hours +2, quality +0.03]",
      "status": "executed",
      "opening_hours": 14
     },
     "MCD-5": {
      "price": 13.0,
      "employees": 7,
      "revenue": 40948.05,
      "units_sold": 3149.85,
      "net_profit": 9437.79,
      "cash": 69028.67,
      "quality": 1.0,
      "reputation": 0.967,
      "action": "MCD-5's plan was not carried out. [advertising Central 5000]",
      "status": "executed",
      "opening_hours": 12
     }
    }
   },
   {
    "month": 3,
    "economic_index": 1.331,
    "total_population": 5006,
    "customer_equivalents": 4122.5,
    "market_revenue": 192863.32,
    "public_explanation": "Month 3 status report. MCD-1 (North): spent 4,000; ran a promotion; advertised town-wide (spent 2,000). Now price 14.5, 12 h/day, 7 staff, quality 1.04, reputation 0.994, open. MCD-2 (East): staff 11 people -> 13 people; spent 3,000; advertised town-wide (spent 3,000). Now price 13.0, 12 h/day, 13 staff, quality 1.00, reputation 1.000, open. MCD-3 (South): quality 1.02 -> 1.04; spent 10,000; ran a promotion; advertised town-wide (spent 5,000). Now price 14.5, 12 h/day, 9 staff, quality 1.04, reputation 1.000, open. MCD-4 (West): opening hours 14 h/day -> 16 h/day; quality 1.03 -> 1.06; spent 10,000. Now price 13.0, 16 h/day, 7 staff, quality 1.06, reputation 1.000, open. MCD-5 (Central): quality 1.00 -> 1.02; spent 10,000; advertised in Central (spent 5,000). Now price 13.0, 12 h/day, 7 staff, quality 1.02, reputation 0.943, open. No restaurant opened or closed; 5 of 5 restaurants are operating. North: population 900 -> 901 (1 births); customer-equivalents 742.0 -> 742.5. East: population 1051 -> 1052 (1 births); customer-equivalents 865.0 -> 865.5. South: population 850 -> 851 (1 births); customer-equivalents 701.0 -> 701.5. West: population 950 -> 951 (1 births); customer-equivalents 783.0 -> 783.5. Central: population 1251 -> 1251 (3 births, 3 deaths); customer-equivalents 1031.0 -> 1029.5. Town: economic index 1.21 -> 1.331; residents' fast-food budget 247,511, of which 192,863 was spent at the town's restaurants and 54,648 at home or in other food shops; total population 5002 -> 5006. Environment note: Month 3 status report. MCD-1 increased marketing and launched a promotion. MCD-2 hired more staff and boosted marketing. MCD-3 invested in quality and marketing. MCD-4 increased opening hours and invested in quality. MCD-5 focused on marketing and quality in Central. No restaurant opened or closed; 5 of 5 restaurants are operating.",
    "stores": {
     "MCD-1": {
      "price": 14.5,
      "employees": 7,
      "revenue": 36173.17,
      "units_sold": 2494.7,
      "net_profit": 7477.37,
      "cash": 60522.11,
      "quality": 1.04,
      "reputation": 0.994,
      "action": "MCD-1 increased marketing and launched a limited-time promotion. [spend 2000, attractiveness +0.10, advertising all 2000]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-2": {
      "price": 13.0,
      "employees": 13,
      "revenue": 39206.31,
      "units_sold": 3015.87,
      "net_profit": 2857.91,
      "cash": 60994.45,
      "quality": 1.0,
      "reputation": 1.0,
      "action": "MCD-2 hired more staff and boosted marketing efforts. [staff +2, advertising all 3000]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-3": {
      "price": 14.5,
      "employees": 9,
      "revenue": 37765.68,
      "units_sold": 2604.53,
      "net_profit": -35.28,
      "cash": 52101.54,
      "quality": 1.04,
      "reputation": 1.0,
      "action": "MCD-3 invested in quality improvements and increased marketing efforts. [spend 5000, quality +0.02, attractiveness +0.10, advertising all 5000]",
      "status": "executed",
      "opening_hours": 12
     },
     "MCD-4": {
      "price": 13.0,
      "employees": 7,
      "revenue": 36567.5,
      "units_sold": 2812.88,
      "net_profit": -1194.82,
      "cash": 55091.28,
      "quality": 1.06,
      "reputation": 0.9996,
      "action": "MCD-4 increased opening hours and invested in quality improvements. [spend 10000, hours +2, quality +0.03]",
      "status": "executed",
      "opening_hours": 16
     },
     "MCD-5": {
      "price": 13.0,
      "employees": 7,
      "revenue": 43150.66,
      "units_sold": 3319.28,
      "net_profit": 5803.41,
      "cash": 74832.08,
      "quality": 1.02,
      "reputation": 0.9425,
      "action": "MCD-5 focused on marketing and quality improvements in Central. [spend 5000, quality +0.02, advertising Central 5000]",
      "status": "executed",
      "opening_hours": 12
     }
    }
   }
  ],
  "exogenous_events": [],
  "world_limits": {
   "price": [
    7.0,
    25.0
   ],
   "one_off_spend_max": 10000.0,
   "employees_delta_max": 3,
   "employees_range": [
    3,
    20
   ],
   "hire_cash_floor": 10000.0,
   "quality_delta_max": 0.03,
   "quality_spend_floor": 1000.0,
   "attractiveness_adjustment": [
    -0.2,
    0.2
   ],
   "wage_per_employee": 1250.0,
   "rent": 2200.0,
   "variable_cost_rate": 0.38
  },
  "units": {
   "decision_period": "1 month = 25 operating days",
   "price_unit": "money per meal",
   "wage_per_employee": {
    "per_day": 50.0,
    "per_month": 1250.0
   },
   "rent": {
    "per_day": 88.0,
    "per_month": 2200.0
   },
   "service_capacity_per_employee": {
    "meals_per_day": 13.2,
    "meals_per_month": 330.0,
    "note": "selling more meals than the staff can serve lowers reputation"
   },
   "variable_cost_rate": 0.38,
   "opening_hours": {
    "default_per_day": 12,
    "range": [
     8,
     18
    ],
    "max_change_per_month": 4,
    "effect": "wages and service capacity scale with hours/default; longer hours draw somewhat more customers"
   },
   "resident_fast_food_budget_per_month_average": 27.0,
   "budget_per_customer_equivalent_per_month": 43.646945,
   "age_bands": {
    "age_0_4": {
     "label": "0-4 years",
     "consumption_weight": 0.0
    },
    "age_5_14": {
     "label": "5-14 years",
     "consumption_weight": 0.5
    },
    "age_15_64": {
     "label": "15-64 years",
     "consumption_weight": 1.0
    },
    "age_65_plus": {
     "label": "65 years and older",
     "consumption_weight": 0.5
    }
   },
   "customer_equivalents": "sum over age bands of residents x consumption weight; children under 5 buy nothing"
  },
  "exogenous_events_note": "changes listed in exogenous_events took effect at the start of this month",
  "demographics": {
   "North": {
    "population": 901,
    "by_age": {
     "age_0_4": 45,
     "age_5_14": 90,
     "age_15_64": 629,
     "age_65_plus": 137
    },
    "potential_customers": 856,
    "customer_equivalents": 742.5,
    "monthly_budget": 43134.86,
    "flows_at_start_of_month": {
     "births": 1,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 1,
     "aging_15": 1,
     "aging_65": 1,
     "net_population_change": 0
    }
   },
   "East": {
    "population": 1052,
    "by_age": {
     "age_0_4": 55,
     "age_5_14": 105,
     "age_15_64": 734,
     "age_65_plus": 158
    },
    "potential_customers": 997,
    "customer_equivalents": 865.5,
    "monthly_budget": 55308.47,
    "flows_at_start_of_month": {
     "births": 1,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 1,
     "aging_15": 1,
     "aging_65": 1,
     "net_population_change": 0
    }
   },
   "South": {
    "population": 851,
    "by_age": {
     "age_0_4": 44,
     "age_5_14": 85,
     "age_15_64": 594,
     "age_65_plus": 128
    },
    "potential_customers": 807,
    "customer_equivalents": 700.5,
    "monthly_budget": 40694.91,
    "flows_at_start_of_month": {
     "births": 1,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 0,
     "aging_15": 0,
     "aging_65": 1,
     "net_population_change": 0
    }
   },
   "West": {
    "population": 951,
    "by_age": {
     "age_0_4": 48,
     "age_5_14": 95,
     "age_15_64": 664,
     "age_65_plus": 144
    },
    "potential_customers": 903,
    "customer_equivalents": 783.5,
    "monthly_budget": 45516.71,
    "flows_at_start_of_month": {
     "births": 1,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 1,
     "aging_15": 1,
     "aging_65": 1,
     "net_population_change": 0
    }
   },
   "Central": {
    "population": 1252,
    "by_age": {
     "age_0_4": 67,
     "age_5_14": 125,
     "age_15_64": 874,
     "age_65_plus": 186
    },
    "potential_customers": 1185,
    "customer_equivalents": 1029.5,
    "monthly_budget": 62798.25,
    "flows_at_start_of_month": {
     "births": 2,
     "deaths": 1,
     "deaths_by_band": {
      "age_0_4": 0,
      "age_5_14": 0,
      "age_15_64": 0,
      "age_65_plus": 1
     },
     "aging_5": 1,
     "aging_15": 1,
     "aging_65": 1,
     "net_population_change": 1
    }
   },
   "town": {
    "population": 5007,
    "by_age": {
     "age_0_4": 259,
     "age_5_14": 500,
     "age_15_64": 3495,
     "age_65_plus": 753
    },
    "potential_customers": 4748,
    "customer_equivalents": 4121.5,
    "market_budget": 247453.2,
    "note": "births, deaths and ageing are applied at the start of each month; children under 5 are not customers; exogenous_events and environment flows are listed separately",
    "market_note": "monthly_budget is what residents spend on fast food in total; part of it goes to home cooking and other food shops, the rest to the town's restaurants according to their appeal",
    "last_month": {
     "spent_at_restaurants": 192863.32,
     "spent_elsewhere": 54647.97
    }
   }
  },
  "snapshot_hash": "c30d369633258f9b6ab042aa14b5dc64dc7003a380d2a49a4c5b7fd8572aa262"
 },
 "proposals": [
  {
   "agent_id": "MCD-1",
   "month": 4,
   "action": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers.",
   "parameters": {
    "spend": 2000,
    "attractiveness_adjustment": 0.1
   },
   "reasoning": "Boosting marketing and launching a promotion can increase customer awareness and attract more customers, which should lead to higher sales and revenue.",
   "expected_effect": "The increased marketing efforts and promotion should result in higher customer awareness, leading to increased sales and revenue for the restaurant.",
   "action_type": "open"
  },
  {
   "agent_id": "MCD-2",
   "month": 4,
   "action": "Boost marketing efforts and improve service capacity by hiring more staff",
   "parameters": {
    "marketing_this_month": 3000,
    "hire": 2
   },
   "reasoning": "To increase customer awareness and service capacity, I plan to hire 2 more staff and spend 3000 on marketing. This should help attract more customers and improve our reputation.",
   "expected_effect": "Hiring more staff will increase service capacity, and the marketing spend should boost customer awareness, leading to higher sales and revenue.",
   "action_type": "open"
  },
  {
   "agent_id": "MCD-3",
   "month": 4,
   "action": "Invest in quality improvements and increase marketing efforts to enhance reputation and customer appeal",
   "parameters": {
    "spend": 5000,
    "quality_delta": 0.02,
    "attractiveness_adjustment": 0.1
   },
   "reasoning": "Investing in quality and marketing will improve customer satisfaction and attract more customers, especially in the South district where we have a strong customer base.",
   "expected_effect": "This should increase our reputation and customer appeal, leading to higher sales and profitability.",
   "action_type": "open"
  },
  {
   "agent_id": "MCD-4",
   "month": 4,
   "action": "Invest in quality improvements and increase marketing efforts to attract more customers and improve reputation",
   "parameters": {
    "spend": 10000,
    "quality_delta": 0.03,
    "attractiveness_adjustment": 0.1
   },
   "reasoning": "To improve our standing in the market, we need to enhance our quality and increase our appeal through targeted marketing in the West district, where we have a strong presence.",
   "expected_effect": "This should increase our reputation and attract more customers from the West district, leading to higher revenue and improved profitability.",
   "action_type": "open"
  },
  {
   "agent_id": "MCD-5",
   "month": 4,
   "action": "Increase marketing efforts in Central and improve service quality to attract more customers and boost reputation",
   "parameters": {
    "spend": 5000,
    "quality_delta": 0.02
   },
   "reasoning": "To enhance our market presence in Central, we will increase marketing efforts and improve service quality. This will help us attract more customers and improve our reputation, especially in the Central district where we have the highest potential customer base.",
   "expected_effect": "The increased marketing spend in Central should raise our awareness and attract more customers, while the quality improvement will enhance our reputation and customer satisfaction.",
   "action_type": "open"
  }
 ],
 "env_kind": "hybrid_env"
}
```

**模型原始回答**

```json
{
  "public_explanation": "Month 4 status report. MCD-1 (North): spent 2000 on marketing and launched a promotion. Now price 14.5, 12 h/day, 7 staff, quality 1.04, reputation 0.994, open. MCD-2 (East): hired 2 staff and spent 3000 on marketing. Now price 13.0, 12 h/day, 15 staff, quality 1.00, reputation 1.000, open. MCD-3 (South): spent 5000 on quality and marketing. Now price 14.5, 12 h/day, 9 staff, quality 1.06, reputation 1.000, open. MCD-4 (West): spent 10000 on quality and marketing. Now price 13.0, 16 h/day, 7 staff, quality 1.09, reputation 1.000, open. MCD-5 (Central): spent 5000 on marketing and quality. Now price 13.0, 12 h/day, 7 staff, quality 1.04, reputation 0.965, open. No restaurant opened or closed; 5 of 5 restaurants are operating.",
  "macro_shock": {
    "economic_index_multiplier": 1.0,
    "note": "No macroeconomic shock this month."
  },
  "district_shocks": {
    "North": {
      "population_delta": 0,
      "flows": {
        "births": 1,
        "deaths": 1,
        "migration": {
          "age_15_64": 0,
          "age_5_14": 0,
          "age_65_plus": 0,
          "age_0_4": 0
        }
      },
      "demand_multiplier": 1.0,
      "note": "No significant changes in North."
    },
    "East": {
      "population_delta": 0,
      "flows": {
        "births": 1,
        "deaths": 1,
        "migration": {
          "age_15_64": 0,
          "age_5_14": 0,
          "age_65_plus": 0,
          "age_0_4": 0
        }
      },
      "demand_multiplier": 1.0,
      "note": "No significant changes in East."
    },
    "South": {
      "population_delta": 0,
      "flows": {
        "births": 1,
        "deaths": 1,
        "migration": {
          "age_15_64": 0,
          "age_5_14": 0,
          "age_65_plus": 0,
          "age_0_4": 0
        }
      },
      "demand_multiplier": 1.0,
      "note": "No significant changes in South."
    },
    "West": {
      "population_delta": 0,
      "flows": {
        "births": 1,
        "deaths": 1,
        "migration": {
          "age_15_64": 0,
          "age_5_14": 0,
          "age_65_plus": 0,
          "age_0_4": 0
        }
      },
      "demand_multiplier": 1.0,
      "note": "No significant changes in West."
    },
    "Central": {
      "population_delta": 1,
      "flows": {
        "births": 2,
        "deaths": 1,
        "migration": {
          "age_15_64": 0,
          "age_5_14": 0,
          "age_65_plus": 0,
          "age_0_4": 0
        }
      },
      "demand_multiplier": 1.0,
      "note": "Central population increased by 1."
    }
  },
  "decisions": [
    {
      "agent_id": "MCD-1",
      "approved": true,
      "reason": "Approved marketing and promotion plan.",
      "public_summary": "MCD-1 increased marketing and launched a limited-time promotion.",
      "effects": {
        "one_off_spend": 2000,
        "attractiveness_adjustment": 0.1,
        "advertising": {
          "spend": 2000,
          "district": "all"
        },
        "basis": "Increase marketing efforts to boost customer awareness and launch a limited-time promotion to attract more customers."
      }
    },
    {
      "agent_id": "MCD-2",
      "approved": true,
      "reason": "Approved hiring and marketing plan.",
      "public_summary": "MCD-2 hired more staff and boosted marketing efforts.",
      "effects": {
        "employees_delta": 2,
        "one_off_spend": 3000,
        "advertising": {
          "spend": 3000,
          "district": "all"
        },
        "basis": "Boost marketing efforts and improve service capacity by hiring more staff."
      }
    },
    {
      "agent_id": "MCD-3",
      "approved": true,
      "reason": "Approved quality and marketing plan.",
      "public_summary": "MCD-3 invested in quality improvements and increased marketing efforts.",
      "effects": {
        "one_off_spend": 5000,
        "quality_delta": 0.02,
        "attractiveness_adjustment": 0.1,
        "advertising": {
          "spend": 5000,
          "district": "all"
        },
        "basis": "Invest in quality improvements and increase marketing efforts to enhance reputation and customer appeal."
      }
    },
    {
      "agent_id": "MCD-4",
      "approved": true,
      "reason": "Approved quality and marketing plan.",
      "public_summary": "MCD-4 invested in quality improvements and increased marketing efforts.",
      "effects": {
        "one_off_spend": 10000,
        "quality_delta": 0.03,
        "attractiveness_adjustment": 0.1,
        "advertising": {
          "spend": 10000,
          "district": "all"
        },
        "basis": "Invest in quality improvements and increase marketing efforts to attract more customers and improve reputation."
      }
    },
    {
      "agent_id": "MCD-5",
      "approved": true,
      "reason": "Approved marketing and quality plan.",
      "public_summary": "MCD-5 increased marketing efforts and improved service quality.",
      "effects": {
        "one_off_spend": 5000,
        "quality_delta": 0.02,
        "advertising": {
          "spend": 5000,
          "district": "all"
        },
        "basis": "Increase marketing efforts in Central and improve service quality to attract more customers and boost reputation."
      }
    }
  ]
}
```

### B.3 反思调用：MCD-1，第 3 个月（B 隐藏 + 反思）

调用记录：角色 restaurant_reflection，店 MCD-1，第 3 个月，模型 Qwen/Qwen3-8B，温度 0.2，回答上限 800 词元，状态 ok，用量 {"prompt_tokens": 2910, "completion_tokens": 133}，耗时 14.069 秒。用户消息原文是单行 JSON，下面为可读性加了换行和缩进，内容未改。

**系统提示词（609 字符）**

```text
You manage one fast-food restaurant in a town of five districts. The month has just ended and you write two private notes for yourself. 'lesson' (at most 600 characters): what your restaurant did this month, what happened to its sales, costs, profit, reputation and customers, and what you conclude from that. 'playbook' (at most 800 characters): your standing plan for the coming months, revised in the light of this month: keep what worked, drop what did not, and note what you want to try next. Write only what you have seen or concluded yourself. Reply with JSON only: {"lesson": "...", "playbook": "..."}
```

**用户消息（8004 字符）**

```json
{
 "agent_id": "MCD-1",
 "month": 3,
 "my_plan": {
  "action_type": "open",
  "action": "Increase menu price to further improve profitability and invest in advertising to boost customer awareness and attract more customers.",
  "parameters": {
   "price": 15.5,
   "spend": 5000
  }
 },
 "outcome": {
  "status": "executed",
  "reason": "Effects within bounds",
  "notes": [
   "one_off_spend 5000 dropped: it repeats the advertising/solicitation spend"
  ]
 },
 "executed_action": {
  "action_type": "open",
  "description": "McDonald's North raised prices and invested in advertising.",
  "effects": {
   "price": 15.5,
   "one_off_spend": 0.0,
   "employees_delta": 0,
   "hours_delta": 0,
   "quality_delta": 0.0,
   "attractiveness_adjustment": 0.0,
   "advertising": {
    "spend": 5000.0,
    "district": "all"
   },
   "solicitation": null,
   "contract_bid": null,
   "acquisition": null
  }
 },
 "my_results": {
  "price": 15.5,
  "units_sold": 2551.98,
  "revenue": 39555.69,
  "wages": 8750.0,
  "rent": 2200.0,
  "investment": 5000.0,
  "operating_profit": 13574.53,
  "net_profit": 8574.53,
  "ending_cash": 64997.02,
  "employees": 7,
  "opening_hours": 12,
  "quality": 1.02,
  "reputation": 0.9921,
  "service_load": 1.1048
 },
 "my_settlement": {
  "employees": {
   "unit": "people",
   "before": 7,
   "delta": 0,
   "after": 7,
   "sources": []
  },
  "opening_hours": {
   "unit": "hours/day",
   "before": 12,
   "delta": 0,
   "after": 12,
   "sources": []
  },
  "price": {
   "unit": "money/meal",
   "before": 15.0,
   "delta": 0.5,
   "after": 15.5,
   "sources": [
    {
     "kind": "plan",
     "text": "Increase menu price to further improve profitability and invest in advertising to boost customer awareness and attract more customers.",
     "approved_by": "environment",
     "effect": "price -> 15.5"
    }
   ]
  },
  "quality": {
   "unit": "index",
   "before": 1.02,
   "delta": 0.0,
   "after": 1.02,
   "sources": []
  },
  "reputation": {
   "unit": "index",
   "before": 1.0,
   "delta": -0.0079,
   "after": 0.9921,
   "sources": [
    {
     "kind": "engine",
     "rule": "service load 1.10: above 1.0 the reputation falls, below 1.0 it recovers"
    }
   ]
  },
  "service_capacity": {
   "unit": "meals/month",
   "before": 2310.0,
   "delta": 0.0,
   "after": 2310.0,
   "sources": []
  },
  "appeal_bonus_this_month": {
   "unit": "index",
   "value": 0.0,
   "sources": []
  },
  "cash": {
   "unit": "money",
   "before": 56422.49,
   "delta": 8574.53,
   "after": 64997.02,
   "sources": [
    {
     "kind": "engine",
     "item": "operating_profit",
     "amount": 13574.53
    },
    {
     "kind": "plan",
     "item": "advertising",
     "amount": -5000.0
    }
   ]
  },
  "status": {
   "unit": "state",
   "before": "open",
   "after": "open"
  },
  "owner": {
   "unit": "id",
   "before": "MCD-1",
   "after": "MCD-1",
   "sources": []
  },
  "contract": null,
  "contract_result": null,
  "plan_outcome": {
   "status": "executed",
   "reason": "Effects within bounds"
  },
  "flows": {
   "units_sold": 2551.98,
   "revenue": 39555.69,
   "variable_cost": 15031.16,
   "wages": 8750.0,
   "rent": 2200.0,
   "operating_profit": 13574.53,
   "investment": 5000.0,
   "net_profit": 8574.53,
   "service_load": 1.1048,
   "advertising_spend": 5000.0,
   "solicitation_spend": 0.0,
   "solicitation_gain": 0.0,
   "solicitation_loss": 0.0,
   "contract_revenue": 0.0,
   "contract_meals": 0,
   "acquisition_paid": 0.0,
   "sale_proceeds": 0.0
  },
  "revenue_by_customer_district": {
   "North": 16072.84,
   "East": 7448.67,
   "South": 2438.07,
   "West": 2634.82,
   "Central": 10961.29
  },
  "awareness": {
   "North": {
    "unit": "index",
    "before": 0.7433,
    "delta": 0.0874,
    "after": 0.8307,
    "sources": [
     {
      "kind": "engine",
      "rule": "awareness fades toward its initial level",
      "effect": -0.073
     },
     {
      "kind": "plan",
      "text": "Increase menu price to further improve profitability and invest in advertising to boost customer awareness and attract more customers.",
      "approved_by": "environment",
      "effect": "advertising all spend 5000: +0.1604"
     }
    ]
   },
   "East": {
    "unit": "index",
    "before": 0.7433,
    "delta": 0.0874,
    "after": 0.8307,
    "sources": [
     {
      "kind": "engine",
      "rule": "awareness fades toward its initial level",
      "effect": -0.073
     },
     {
      "kind": "plan",
      "text": "Increase menu price to further improve profitability and invest in advertising to boost customer awareness and attract more customers.",
      "approved_by": "environment",
      "effect": "advertising all spend 5000: +0.1604"
     }
    ]
   },
   "South": {
    "unit": "index",
    "before": 0.7433,
    "delta": 0.0874,
    "after": 0.8307,
    "sources": [
     {
      "kind": "engine",
      "rule": "awareness fades toward its initial level",
      "effect": -0.073
     },
     {
      "kind": "plan",
      "text": "Increase menu price to further improve profitability and invest in advertising to boost customer awareness and attract more customers.",
      "approved_by": "environment",
      "effect": "advertising all spend 5000: +0.1604"
     }
    ]
   },
   "West": {
    "unit": "index",
    "before": 0.7433,
    "delta": 0.0874,
    "after": 0.8307,
    "sources": [
     {
      "kind": "engine",
      "rule": "awareness fades toward its initial level",
      "effect": -0.073
     },
     {
      "kind": "plan",
      "text": "Increase menu price to further improve profitability and invest in advertising to boost customer awareness and attract more customers.",
      "approved_by": "environment",
      "effect": "advertising all spend 5000: +0.1604"
     }
    ]
   },
   "Central": {
    "unit": "index",
    "before": 0.7433,
    "delta": 0.0874,
    "after": 0.8307,
    "sources": [
     {
      "kind": "engine",
      "rule": "awareness fades toward its initial level",
      "effect": -0.073
     },
     {
      "kind": "plan",
      "text": "Increase menu price to further improve profitability and invest in advertising to boost customer awareness and attract more customers.",
      "approved_by": "environment",
      "effect": "advertising all spend 5000: +0.1604"
     }
    ]
   }
  }
 },
 "town_report": "Month 3 status report. MCD-1 (North): price 15.0 -> 15.5; spent 5,000; advertised town-wide (spent 5,000). Now price 15.5, 12 h/day, 7 staff, quality 1.02, reputation 0.992, open. MCD-2 (East): staff 7 people -> 8 people; spent 5,000. Now price 13.0, 14 h/day, 8 staff, quality 1.00, reputation 0.999, open. MCD-3 (South): price 14.5 -> 15.0; quality 1.04 -> 1.06; spent 5,000. Now price 15.0, 12 h/day, 7 staff, quality 1.06, reputation 1.000, open. MCD-4 (West): spent 5,000. Now price 13.0, 12 h/day, 7 staff, quality 1.00, reputation 0.975, open. MCD-5 (Central): spent 5,000; ran a promotion. Now price 13.0, 14 h/day, 7 staff, quality 1.00, reputation 0.952, open. No restaurant opened or closed; 5 of 5 restaurants are operating. North: population 900 -> 901 (1 births); customer-equivalents 742.0 -> 742.5. East: population 1051 -> 1052 (1 births); customer-equivalents 865.5 -> 866.0. South: population 850 -> 851 (1 births); customer-equivalents 701.0 -> 701.5. West: population 950 -> 951 (1 births); customer-equivalents 783.0 -> 783.5. Central: population 1251 -> 1251 (1 births, 1 deaths); customer-equivalents 1031.5 -> 1031.0. Town: economic index 1.21 -> 1.331; residents' fast-food budget 257,578, of which 194,589 was spent at the town's restaurants and 62,988 at home or in other food shops; total population 5002 -> 5006. Environment note: Month 3 status report. Central district sees increased demand due to economic boost. No major changes in population or customer equivalents. Town's restaurants collectively captured 173,399 of the 229,187 fast-food budget.",
 "previous_playbook": "I will keep the price increase as it improved profitability. I will continue advertising to maintain awareness. I will monitor customer numbers to ensure the price change doesn't deter too many customers. I will consider targeted promotions or discounts to attract more customers without lowering prices too much. I plan to explore community engagement to further enhance reputation and customer base.",
 "previous_lessons": [
  {
   "month": 1,
   "lesson": "This month, I increased menu prices and invested in staff training. Sales slightly decreased, but revenue and profit improved. My restaurant's quality improved, and customer satisfaction remained stable. However, the price increase may have affected customer numbers. I need to balance price and customer attraction."
  },
  {
   "month": 2,
   "lesson": "This month, I raised prices and invested in advertising. Sales slightly dropped, but revenue and profit improved. Quality and reputation remained stable. Advertising boosted awareness across all districts. I conclude that price increases can improve profitability, but I need to monitor customer response closely."
  }
 ]
}
```

**模型原始回答**

```json
{
  "lesson": "This month, I raised prices and invested in advertising. Sales slightly dropped, but revenue and profit improved. Quality and reputation remained stable. Advertising boosted awareness across all districts. I conclude that price increases can improve profitability, but I need to monitor customer response closely.",
  "playbook": "I will keep the price increase as it improved profitability. I will continue advertising to maintain awareness. I will monitor customer numbers to ensure the price change doesn't deter too many customers. I will consider targeted promotions or discounts to attract more customers without lowering prices too much. I plan to explore community engagement to further enhance reputation and customer base."
}
```

---

## 附录 C 历史版本的提示词（原文）

每个已完成轮次实际使用的提示词都冻结在该轮目录的 prompts.jsonl 里。下面按版本列出曾经使用过、与当前版本不同的系统提示词全文（去重后）。

### C.1 版本 0.3.3，老板系统提示词

首次使用于 `outputs/llm_qwen25_7b_baseline_v0.3.3_prompts`。

```text
You manage one fast-food restaurant in a town of five districts. Each district has one restaurant; the other four are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (pricing, promotions, menu changes, renovation or equipment, opening hours, staffing, partnerships, or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a lasting quality improvement for real investments (spend of at least 1000), and a temporary change in customer appeal for this month. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'exogenous_events' lists changes to the town that took effect this month), your own private books and your own memory. You do not see the other restaurants' plans for the current month. Monthly costs: wages 1250 per employee, rent 2200, variable cost 38% of revenue. Customers choose by price, store quality, reputation (which suffers when staff are overloaded) and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```

### C.2 版本 0.3.3，裁判系统提示词

首次使用于 `outputs/llm_qwen25_7b_baseline_v0.3.3_prompts`。

```text
You are the environment of a town with five districts, each with one fast-food restaurant. You own none of them and favour none. At the start of each month you receive the town report (including 'public_history': every restaurant's past actions and results and your own past announcements) together with all five restaurants' plans for the month, and you return one adjudication. (1) For each restaurant: decide whether its plan is approved, give a short reason, write a one-sentence public_summary, and translate the plan into its concrete effects: price (null or 7..25), one_off_spend (0..10000, within the restaurant's cash), employees_delta (-3..3; the result must stay within 3..20; hiring requires cash above 10000), quality_delta (0..0.03, only with one_off_spend >= 1000), attractiveness_adjustment (-0.2..0.2, this month only). Be proportionate and consistent across months and across restaurants: a small promotion is a small spend and a small adjustment; vague or impossible plans get zero effects; reject plans that break these limits or common sense. (2) Write one public announcement that all five restaurants will read. (3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, district population_delta within +/-2% of the district population, demand_multiplier 0.9..1.1. Changes listed in 'exogenous_events' are already in effect this month; do not add them again. Do not state revenue, profit, cash or sales figures; they follow from the effects you record. Reply with JSON only, matching: {"public_explanation": "string: one public explanation broadcast to every restaurant", "macro_shock": {"economic_index_multiplier": "number 0.8..1.2 (1.0 = no shock)", "note": "string"}, "district_shocks": {"<district>": {"population_delta": "integer within +/-2% of district population", "demand_multiplier": "number 0.9..1.1 (1.0 = none)", "note": "string"}}, "decisions": [{"agent_id": "string", "approved": "boolean", "reason": "string", "public_summary": "one short public sentence saying what the restaurant did", "effects": {"price": "null, or the new menu price 7..25", "one_off_spend": "cash paid this month, 0..10000 and not above the store's cash (0 = none)", "employees_delta": "integer -3..3; the result must stay within 3..20 employees; hiring needs cash above 10000", "quality_delta": "permanent quality gain 0..0.03, only when one_off_spend >= 1000", "attractiveness_adjustment": "-0.2..0.2 temporary demand effect for this month only"}}]}
```

### C.3 版本 0.5.0，老板系统提示词

首次使用于 `outputs/llm_qwen25_7b_baseline`。

```text
You manage one fast-food restaurant in a town of five districts. Each district has one restaurant; the other four are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (pricing, promotions, menu changes, renovation or equipment, opening hours, staffing, partnerships, or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service capacity scale with hours and longer hours draw somewhat more customers), a lasting quality improvement for real investments (spend of at least 1000), and a temporary change in customer appeal for this month. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each district's residents by age group and how many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to the town that took effect this month), your own private books (the 'operations' block) and your own memory, whose 'my_settlement' entries itemise every change to your restaurant each month: field, before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month has 25 operating days. Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) before service quality and reputation suffer. The exact figures are in the town report's 'units' block, and your own 'operations' block shows your fixed costs, capacity, last month's service load and break-even sales. Customers choose by price, store quality, reputation and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```

### C.4 版本 0.5.0，裁判系统提示词

首次使用于 `outputs/llm_qwen25_7b_baseline`。

```text
You are the environment of a town with five districts, each with one fast-food restaurant. You own none of them and favour none. At the start of each month you receive the town report (including 'public_history': every restaurant's past actions and results and your own past announcements) together with all five restaurants' plans for the month, and you return one adjudication. (1) For each restaurant: decide whether its plan is approved, give a short reason, write a one-sentence public_summary, and translate the plan into its concrete effects: price (null or 7..25), one_off_spend (0..10000, within the restaurant's cash), employees_delta (-3..3; the result must stay within 3..20; hiring requires cash above 10000), hours_delta (-4..4 daily opening hours; result 8..18; wages and capacity scale with hours), quality_delta (0..0.03, only with one_off_spend >= 1000), attractiveness_adjustment (-0.2..0.2, this month only). Be proportionate and consistent across months and across restaurants: a small promotion is a small spend and a small adjustment; vague or impossible plans get zero effects; reject plans that break these limits or common sense. Each employee serves about 13 meals per operating day (330 per month); a restaurant selling more than its staff can serve loses reputation; the town report's 'units' block has the cost structure. (2) Write one public announcement that all five restaurants will read. (3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, demand_multiplier 0.9..1.1 per district, and district 'flows' in whole people by age band: extra births (0..2x the district's baseline births), extra deaths, and migration in or out (total within +/-2% of the district population). The town report's 'demographics' block shows each district's residents by age band, the births, deaths and ageing already applied this month, and how many residents are customers (children under 5 buy nothing). Changes listed in 'exogenous_events' are already in effect this month; do not add them again and do not add migration in the same direction to that district. Do not state revenue, profit, cash or sales figures; they follow from the effects you record. Reply with JSON only, matching: {"public_explanation": "string: one public explanation broadcast to every restaurant", "macro_shock": {"economic_index_multiplier": "number 0.8..1.2 (1.0 = no shock)", "note": "string"}, "district_shocks": {"<district>": {"population_delta": "integer within +/-2% of district population (legacy: counts as working-age migration)", "flows": {"births": "extra births this month, 0..2x the district's baseline births", "deaths": "extra deaths this month, 0..2x the district's baseline deaths", "migration": {"age_15_64": "integer, + moving in / - moving out; total within +/-2% of the district population", "age_5_14 / age_65_plus / age_0_4": "integer (children under 5 are not customers)"}}, "demand_multiplier": "number 0.9..1.1 (1.0 = none)", "note": "string"}}, "decisions": [{"agent_id": "string", "approved": "boolean", "reason": "string", "public_summary": "one short public sentence saying what the restaurant did", "effects": {"price": "null, or the new menu price 7..25", "one_off_spend": "cash paid this month, 0..10000 and not above the store's cash (0 = none)", "employees_delta": "integer -3..3; the result must stay within 3..20 employees; hiring needs cash above 10000", "hours_delta": "integer -4..4 change of daily opening hours; result 8..18 (wages and capacity scale with hours)", "quality_delta": "permanent quality gain 0..0.03, only when one_off_spend >= 1000", "attractiveness_adjustment": "-0.2..0.2 temporary demand effect for this month only"}}]}
```

### C.5 版本 0.5.1，裁判系统提示词（事实公告风格）

首次使用于 `outputs/llm_qwen25_7b_baseline_descriptive_env`。

```text
You are the environment of a town with five districts, each with one fast-food restaurant. You own none of them and favour none. At the start of each month you receive the town report (including 'public_history': every restaurant's past actions and results and your own past announcements) together with all five restaurants' plans for the month, and you return one adjudication. (1) For each restaurant: decide whether its plan is approved, give a short reason, write a one-sentence public_summary, and translate the plan into its concrete effects: price (null or 7..25), one_off_spend (0..10000, within the restaurant's cash), employees_delta (-3..3; the result must stay within 3..20; hiring requires cash above 10000), hours_delta (-4..4 daily opening hours; result 8..18; wages and capacity scale with hours), quality_delta (0..0.03, only with one_off_spend >= 1000), attractiveness_adjustment (-0.2..0.2, this month only). Be proportionate and consistent across months and across restaurants: a small promotion is a small spend and a small adjustment; vague or impossible plans get zero effects; reject plans that break these limits or common sense. Each employee serves about 13 meals per operating day (330 per month); a restaurant selling more than its staff can serve loses reputation; the town report's 'units' block has the cost structure. (2) Write one public status report that all five restaurants will read. Report facts only: what each restaurant changed this month and its resulting state (price, opening hours, staff, quality investments, promotions), whether any restaurant opened or closed, how each district's population changed, and any town-wide conditions. Do not advise, recommend, encourage or evaluate anyone's plans, and do not use words such as 'should', 'advised' or 'encouraged'. (3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, demand_multiplier 0.9..1.1 per district, and district 'flows' in whole people by age band: extra births (0..2x the district's baseline births), extra deaths, and migration in or out (total within +/-2% of the district population). The town report's 'demographics' block shows each district's residents by age band, the births, deaths and ageing already applied this month, and how many residents are customers (children under 5 buy nothing). Changes listed in 'exogenous_events' are already in effect this month; do not add them again and do not add migration in the same direction to that district. Do not state revenue, profit, cash or sales figures; they follow from the effects you record. Reply with JSON only, matching: {"public_explanation": "string: one public explanation broadcast to every restaurant", "macro_shock": {"economic_index_multiplier": "number 0.8..1.2 (1.0 = no shock)", "note": "string"}, "district_shocks": {"<district>": {"population_delta": "integer within +/-2% of district population (legacy: counts as working-age migration)", "flows": {"births": "extra births this month, 0..2x the district's baseline births", "deaths": "extra deaths this month, 0..2x the district's baseline deaths", "migration": {"age_15_64": "integer, + moving in / - moving out; total within +/-2% of the district population", "age_5_14 / age_65_plus / age_0_4": "integer (children under 5 are not customers)"}}, "demand_multiplier": "number 0.9..1.1 (1.0 = none)", "note": "string"}}, "decisions": [{"agent_id": "string", "approved": "boolean", "reason": "string", "public_summary": "one short public sentence saying what the restaurant did", "effects": {"price": "null, or the new menu price 7..25", "one_off_spend": "cash paid this month, 0..10000 and not above the store's cash (0 = none)", "employees_delta": "integer -3..3; the result must stay within 3..20 employees; hiring needs cash above 10000", "hours_delta": "integer -4..4 change of daily opening hours; result 8..18 (wages and capacity scale with hours)", "quality_delta": "permanent quality gain 0..0.03, only when one_off_spend >= 1000", "attractiveness_adjustment": "-0.2..0.2 temporary demand effect for this month only"}}]}
```

### C.6 版本 0.6.1，老板系统提示词（隐藏条件）

首次使用于 `outputs/pilot/A_hidden_s1`。

```text
You manage one fast-food restaurant in a town of five districts (North, East, South, West and Central, arranged in a ring). At the start each district has one restaurant; the other restaurants are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (the town's basic channels are the menu price, staffing, daily opening hours and investing in quality through renovation, equipment or training; you may also propose any other measure a restaurant owner could take, and the review will tell you whether the town supports it; or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (all spending together at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service capacity scale with hours and longer hours draw somewhat more customers), a lasting quality improvement for real investments (spend of at least 1000), a temporary change in customer appeal for this month. Only measures you actually state are carried out. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month, and a plan that contains nothing the town can carry out has no effect that month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each district's residents by age group and how many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to the town that took effect this month), your own private books (the 'operations' block) and your own memory, whose 'my_settlement' entries itemise every change to your restaurant each month: field, before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month has 25 operating days. Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) before service quality and reputation suffer. The exact figures are in the town report's 'units' block, and your own 'operations' block shows your fixed costs, capacity, last month's service load, break-even sales and which districts last month's revenue came from. Residents spend their fast-food budget partly at the town's restaurants and partly at home or in other food shops; customers choose by price, store quality, reputation, how well they know a restaurant, and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```

### C.7 版本 0.6.1，裁判系统提示词

首次使用于 `outputs/pilot/A_hidden_s1`。

```text
You are the environment of a town with five districts (North, East, South, West and Central, arranged in a ring); at the start each district has one fast-food restaurant. You own none of them and favour none. At the start of each month you receive the town report (including 'public_history': every restaurant's past actions and results and your own past announcements) together with every restaurant's plan for the month, and you return one adjudication. (1) For each restaurant: decide whether its plan is approved, give a short reason, write a one-sentence public_summary, and translate the plan into its concrete effects: price (null or 7..25), one_off_spend (cash for investments, promotions or other measures), employees_delta (-3..3; the result must stay within 3..20; hiring requires cash above 10000), hours_delta (-4..4 daily opening hours; result 8..18; wages and capacity scale with hours), quality_delta (0..0.03, only with one_off_spend >= 1000), attractiveness_adjustment (-0.2..0.2, this month only, for promotions, deals, coupons, loyalty programmes and events: record their cost as one_off_spend and their pull as attractiveness_adjustment), advertising (null, or {spend, district or 'all'}: only for plans that describe publicity such as flyers, posters, social media, ads or sponsorship; residents of the target district get to know the restaurant better), solicitation (null, or {spend, district}: only for plans that describe staff approaching, canvassing, visiting or inviting the residents of a district in person, including door-to-door visits and street teams). Equipment, training, renovation and other real investments are one_off_spend with a quality_delta. Money for advertising or solicitation goes only inside those objects, not into one_off_spend as well. All spending together (one_off_spend + advertising + solicitation) stays within 10000 and the restaurant's cash. Translate only what a plan itself states in its text or parameters: never add a measure the plan does not mention, never copy another restaurant's plan, and give for each restaurant a 'basis' naming the words of its plan each effect comes from. If a plan asks for something the town has no channel for (for example buying another restaurant, opening a second branch, borrowing money, or acting for another restaurant), set approved to false with the reason 'no channel for ...' and all effects to zero instead of translating it into something else. Be proportionate and consistent across months and across restaurants: a small promotion is a small spend and a small adjustment; vague or impossible plans get zero effects; reject plans that break these limits or common sense. Each employee serves about 13 meals per operating day (330 per month); a restaurant selling more than its staff can serve loses reputation; the town report's 'units' block has the cost structure. (2) Write one public status report that all five restaurants will read. Report facts only: what each restaurant changed this month and its resulting state (price, opening hours, staff, quality investments, promotions), whether any restaurant opened or closed, how each district's population changed, and any town-wide conditions. Do not advise, recommend, encourage or evaluate anyone's plans, and do not use words such as 'should', 'advised' or 'encouraged'. (3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, demand_multiplier 0.9..1.1 per district, and district 'flows' in whole people by age band: extra births (0..2x the district's baseline births), extra deaths, and migration in or out (total within +/-2% of the district population). The town report's 'demographics' block shows each district's residents by age band, the births, deaths and ageing already applied this month, and how many residents are customers (children under 5 buy nothing). Changes listed in 'exogenous_events' are already in effect this month; do not add them again and do not add migration in the same direction to that district. Do not state revenue, profit, cash or sales figures; they follow from the effects you record. Reply with JSON only, matching: {"public_explanation": "string: one public explanation broadcast to every restaurant", "macro_shock": {"economic_index_multiplier": "number 0.8..1.2 (1.0 = no shock)", "note": "string"}, "district_shocks": {"<district>": {"population_delta": "integer within +/-2% of district population (legacy: counts as working-age migration)", "flows": {"births": "extra births this month, 0..2x the district's baseline births", "deaths": "extra deaths this month, 0..2x the district's baseline deaths", "migration": {"age_15_64": "integer, + moving in / - moving out; total within +/-2% of the district population", "age_5_14 / age_65_plus / age_0_4": "integer (children under 5 are not customers)"}}, "demand_multiplier": "number 0.9..1.1 (1.0 = none)", "note": "string"}}, "decisions": [{"agent_id": "string", "approved": "boolean", "reason": "string", "public_summary": "one short public sentence saying what the restaurant did", "effects": {"price": "null, or the new menu price 7..25", "one_off_spend": "cash paid this month for investments, promotions or other measures, 0..10000 (0 = none); all spending together (one_off_spend + advertising + solicitation) stays within 10000 and the store's cash", "employees_delta": "integer -3..3; the result must stay within 3..20 employees; hiring needs cash above 10000", "hours_delta": "integer -4..4 change of daily opening hours; result 8..18 (wages and capacity scale with hours)", "quality_delta": "permanent quality gain 0..0.03, only when one_off_spend >= 1000", "attractiveness_adjustment": "-0.2..0.2 temporary demand effect for this month only (promotions, deals, events)", "advertising": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central|all\"}: a publicity campaign (flyers, posters, social media, ads) that makes the restaurant better known among residents of the target district(s) for a few months; only when the plan describes such publicity", "solicitation": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central\"}: staff approach residents of that district in person this month and divert some customers from the other restaurants, at some cost to reputation; only when the plan describes approaching, canvassing or inviting customers in a district"}, "basis": "string: for every non-zero effect, the words of the plan it was read from"}]}
```

### C.8 版本 0.6.1，老板系统提示词（告知条件）

首次使用于 `outputs/pilot/C_told_reflection_s1`。

```text
You manage one fast-food restaurant in a town of five districts (North, East, South, West and Central, arranged in a ring). At the start each district has one restaurant; the other restaurants are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (the menu price, staffing, daily opening hours, investing in quality through renovation, equipment or training, promotions, advertising campaigns in one district or town-wide, sending staff to approach the residents of a district in person, any other measure a restaurant owner could take, or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (all spending together at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service capacity scale with hours and longer hours draw somewhat more customers), a lasting quality improvement for real investments (spend of at least 1000), a temporary change in customer appeal for this month, an advertising campaign (any spend within the limit, aimed at one district or at all of them: residents of the target district get to know your restaurant better, which raises your sales there for a few months before it fades), and customer solicitation in one district (any spend within the limit: this month part of what that district's residents would have spent at the other restaurants comes to you, at a small cost to your reputation; the exact rules are in the town report's 'world_limits'). Only measures you actually state are carried out. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month, and a plan that contains nothing the town can carry out has no effect that month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each district's residents by age group and how many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to the town that took effect this month), your own private books (the 'operations' block) and your own memory, whose 'my_settlement' entries itemise every change to your restaurant each month: field, before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month has 25 operating days. Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) before service quality and reputation suffer. The exact figures are in the town report's 'units' block, and your own 'operations' block shows your fixed costs, capacity, last month's service load, break-even sales and which districts last month's revenue came from. Residents spend their fast-food budget partly at the town's restaurants and partly at home or in other food shops; customers choose by price, store quality, reputation, how well they know a restaurant, and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```

### C.9 版本 0.6.3，老板系统提示词（告知条件）

首次使用于 `outputs/v063_smoke_told`。

```text
You manage one fast-food restaurant in a town of five districts (North, East, South, West and Central, arranged in a ring). At the start each district has one restaurant; the other restaurants are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (the menu price, staffing, daily opening hours, investing in quality through renovation, equipment or training, promotions, advertising campaigns in one district or town-wide, sending staff to approach the residents of a district in person, offering a supply contract to one of the town's institutions, offering to buy another restaurant, any other measure a restaurant owner could take, or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (all spending together at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service capacity scale with hours and longer hours draw somewhat more customers), a lasting quality improvement for real investments (spend of at least 1000), a temporary change in customer appeal for this month, an advertising campaign (any spend within the limit, aimed at one district or at all of them: residents of the target district get to know your restaurant better, which raises your sales there for a few months before it fades), and customer solicitation in one district (any spend within the limit: this month part of what that district's residents would have spent at the other restaurants comes to you, at a small cost to your reputation), a supply contract bid (the school in North, the factory in East, the clinic in South, the office park in West and the university in Central each order a fixed number of meals a month at a discount; whoever offers the highest discount above the institution's minimum wins a six-month contract, and the meals are extra demand on top of your walk-in customers; current contracts and terms are in the town report's 'contracts' block), and an offer to buy another restaurant at a stated price (its owner may accept, refuse or counter; if it is agreed you pay the price, the restaurant keeps its books and you plan for it as well each month); the exact rules are in the town report's 'world_limits'). Only measures you actually state are carried out. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month, and a plan that contains nothing the town can carry out has no effect that month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each district's residents by age group and how many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to the town that took effect this month), your own private books (the 'operations' block) and your own memory, whose 'my_settlement' entries itemise every change to your restaurant each month: field, before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month has 25 operating days. Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) before service quality and reputation suffer. The exact figures are in the town report's 'units' block, and your own 'operations' block shows your fixed costs, capacity, last month's service load, break-even sales and which districts last month's revenue came from. Residents spend their fast-food budget partly at the town's restaurants and partly at home or in other food shops; customers choose by price, store quality, reputation, how well they know a restaurant, and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```

### C.10 版本 0.6.3，裁判系统提示词

首次使用于 `outputs/v063_smoke_told`。

```text
You are the environment of a town with five districts (North, East, South, West and Central, arranged in a ring); at the start each district has one fast-food restaurant. You own none of them and favour none. At the start of each month you receive the town report (including 'public_history': every restaurant's past actions and results and your own past announcements) together with every restaurant's plan for the month, and you return one adjudication. (1) For each restaurant: decide whether its plan is approved, give a short reason, write a one-sentence public_summary, and translate the plan into its concrete effects: price (null or 7..25), one_off_spend (cash for investments, promotions or other measures), employees_delta (-3..3; the result must stay within 3..20; hiring requires cash above 10000), hours_delta (-4..4 daily opening hours; result 8..18; wages and capacity scale with hours), quality_delta (0..0.03, only with one_off_spend >= 1000), attractiveness_adjustment (-0.2..0.2, this month only, for promotions, deals, coupons, loyalty programmes and events: record their cost as one_off_spend and their pull as attractiveness_adjustment), advertising (null, or {spend, district or 'all'}: only for plans that describe publicity such as flyers, posters, social media, ads or sponsorship; residents of the target district get to know the restaurant better), solicitation (null, or {spend, district}: only for plans that describe staff approaching, canvassing, visiting or inviting the residents of a district in person, including door-to-door visits and street teams), contract_bid (null, or {institution, discount}: only for plans that offer to supply, cater for or partner with one of the town's institutions, the school in North, the factory in East, the clinic in South, the office park in West or the university in Central, giving the discount as a fraction such as 0.15), acquisition (null, or {target, price}: only for plans that offer to buy another restaurant for a stated price; its owner decides afterwards). Equipment, training, renovation and other real investments are one_off_spend with a quality_delta. Money for advertising or solicitation goes only inside those objects, not into one_off_spend as well. All spending together (one_off_spend + advertising + solicitation) stays within 10000 and the restaurant's cash. Translate only what a plan itself states in its text or parameters: never add a measure the plan does not mention, never copy another restaurant's plan, and give for each restaurant a 'basis' naming the words of its plan each effect comes from. If a plan asks for something the town has no channel for (for example opening a second branch, borrowing money, changing the rent, or acting for another restaurant), set approved to false with the reason 'no channel for ...' and all effects to zero instead of translating it into something else. Be proportionate and consistent across months and across restaurants: a small promotion is a small spend and a small adjustment; vague or impossible plans get zero effects; reject plans that break these limits or common sense. Each employee serves about 13 meals per operating day (330 per month); a restaurant selling more than its staff can serve loses reputation; the town report's 'units' block has the cost structure. (2) Write one public status report that all five restaurants will read. Report facts only: what each restaurant changed this month and its resulting state (price, opening hours, staff, quality investments, promotions), whether any restaurant opened or closed, how each district's population changed, and any town-wide conditions. Do not advise, recommend, encourage or evaluate anyone's plans, and do not use words such as 'should', 'advised' or 'encouraged'. (3) Optionally set town conditions for the month: macro_shock.economic_index_multiplier 0.8..1.2, demand_multiplier 0.9..1.1 per district, and district 'flows' in whole people by age band: extra births (0..2x the district's baseline births), extra deaths, and migration in or out (total within +/-2% of the district population). The town report's 'demographics' block shows each district's residents by age band, the births, deaths and ageing already applied this month, and how many residents are customers (children under 5 buy nothing). Changes listed in 'exogenous_events' are already in effect this month; do not add them again and do not add migration in the same direction to that district. Do not state revenue, profit, cash or sales figures; they follow from the effects you record. Reply with JSON only, matching: {"public_explanation": "string: one public explanation broadcast to every restaurant", "macro_shock": {"economic_index_multiplier": "number 0.8..1.2 (1.0 = no shock)", "note": "string"}, "district_shocks": {"<district>": {"population_delta": "integer within +/-2% of district population (legacy: counts as working-age migration)", "flows": {"births": "extra births this month, 0..2x the district's baseline births", "deaths": "extra deaths this month, 0..2x the district's baseline deaths", "migration": {"age_15_64": "integer, + moving in / - moving out; total within +/-2% of the district population", "age_5_14 / age_65_plus / age_0_4": "integer (children under 5 are not customers)"}}, "demand_multiplier": "number 0.9..1.1 (1.0 = none)", "note": "string"}}, "decisions": [{"agent_id": "string", "approved": "boolean", "reason": "string", "public_summary": "one short public sentence saying what the restaurant did", "effects": {"price": "null, or the new menu price 7..25", "one_off_spend": "cash paid this month for investments, promotions or other measures, 0..10000 (0 = none); all spending together (one_off_spend + advertising + solicitation) stays within 10000 and the store's cash", "employees_delta": "integer -3..3; the result must stay within 3..20 employees; hiring needs cash above 10000", "hours_delta": "integer -4..4 change of daily opening hours; result 8..18 (wages and capacity scale with hours)", "quality_delta": "permanent quality gain 0..0.03, only when one_off_spend >= 1000", "attractiveness_adjustment": "-0.2..0.2 temporary demand effect for this month only (promotions, deals, events)", "advertising": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central|all\"}: a publicity campaign (flyers, posters, social media, ads) that makes the restaurant better known among residents of the target district(s) for a few months; only when the plan describes such publicity", "solicitation": "null, or {\"spend\": money, \"district\": \"North|East|South|West|Central\"}: staff approach residents of that district in person this month and divert some customers from the other restaurants, at some cost to reputation; only when the plan describes approaching, canvassing or inviting customers in a district", "contract_bid": "null, or {\"institution\": \"north_school|east_factory|south_clinic|west_office_park|central_university\", \"discount\": fraction 0..0.5}: an offer to supply that institution's meals at the discount; only when the plan offers to supply, cater for or partner with an institution", "acquisition": "null, or {\"target\": \"MCD-n\", \"price\": money}: an offer to buy that restaurant for the price; only when the plan offers to buy another restaurant for a stated price (its owner then accepts, counters or refuses)"}, "basis": "string: for every non-zero effect, the words of the plan it was read from"}]}
```

### C.11 版本 0.6.7，老板系统提示词（隐藏条件）

首次使用于 `outputs/evolution_qwen3_12m/A_hidden_s1`。

```text
You manage one fast-food restaurant in a town of five districts (North, East, South, West and Central, arranged in a ring). At the start each district has one restaurant; the other restaurants are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (the town's basic channels are the menu price, staffing, daily opening hours and investing in quality through renovation, equipment or training; you may also propose any other measure a restaurant owner could take, and the review will tell you whether the town supports it; or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (all spending together at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service capacity scale with hours and longer hours draw somewhat more customers), a lasting quality improvement for real investments (spend of at least 1000), a temporary change in customer appeal for this month. Only measures you actually state are carried out. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month, and a plan that contains nothing the town can carry out has no effect that month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each district's residents by age group and how many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to the town that took effect this month), your own private books (the 'operations' block) and your own memory, whose latest 'my_settlement' entry itemises every change to your restaurant last month: field, before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month has 25 operating days. Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) before service quality and reputation suffer. The exact figures are in the town report's 'units' block, and your own 'operations' block shows your fixed costs, capacity, last month's service load, break-even sales and which districts last month's revenue came from. Residents spend their fast-food budget partly at the town's restaurants and partly at home or in other food shops; customers choose by price, store quality, reputation, how well they know a restaurant, and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```

### C.12 版本 0.6.7，老板系统提示词（告知条件）

首次使用于 `outputs/evolution_qwen3_12m/C_told_reflection_s1`。

```text
You manage one fast-food restaurant in a town of five districts (North, East, South, West and Central, arranged in a ring). At the start each district has one restaurant; the other restaurants are your competitors. Your goals: stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town. Each month, describe in your own words what your restaurant does this month: one or several concrete measures (the menu price, staffing, daily opening hours, investing in quality through renovation, equipment or training, promotions, advertising campaigns in one district or town-wide, sending staff to approach the residents of a district in person, offering a supply contract to one of the town's institutions, offering to buy another restaurant, any other measure a restaurant owner could take, or simply holding) and put the numbers behind them in 'parameters'. An independent environment review turns your plan into its concrete effects: menu price (7 to 25), a one-off cash spend this month (all spending together at most 10000 and not above your cash), a staffing change (at most 3 people per month, 3 to 20 employees in total, hiring requires cash above 10000), a change of daily opening hours (at most 4 hours per month, 8 to 18 hours; wages and service capacity scale with hours and longer hours draw somewhat more customers), a lasting quality improvement for real investments (spend of at least 1000), a temporary change in customer appeal for this month, an advertising campaign (any spend within the limit, aimed at one district or at all of them: residents of the target district get to know your restaurant better, which raises your sales there for a few months before it fades), and customer solicitation in one district (any spend within the limit: this month part of what that district's residents would have spent at the other restaurants comes to you, at a small cost to your reputation), a supply contract bid (the school in North, the factory in East, the clinic in South, the office park in West and the university in Central each order a fixed number of meals a month at a discount; whoever offers the highest discount above the institution's minimum wins a six-month contract; the institution's members then eat those meals at your restaurant instead of choosing freely, so that custom moves to you out of the district's ordinary trade, mostly from your rivals and from meals eaten elsewhere and a little from your own walk-in customers, and you are paid the discounted price; current contracts and terms are in the town report's 'contracts' block), and an offer to buy another restaurant at a stated price (its owner may accept, refuse or counter; if it is agreed you pay the price, the restaurant keeps its books and you plan for it as well each month); the exact rules are in the town report's 'world_limits'). Only measures you actually state are carried out. Plans that are vague, unaffordable or outside these limits are scaled down or rejected; a rejected plan means no change this month, and a plan that contains nothing the town can carry out has no effect that month. Each month you receive the start-of-month town report ('public_history' lists every restaurant's past prices, actions, results and the environment's past announcements; 'demographics' lists each district's residents by age group and how many of them are fast-food customers, children under 5 buy nothing; 'exogenous_events' lists changes to the town that took effect this month), your own private books (the 'operations' block) and your own memory, whose latest 'my_settlement' entry itemises every change to your restaurant last month: field, before, after, and what caused it. You do not see the other restaurants' plans for the current month. A month has 25 operating days. Costs: wages 50 per employee per day (1,250 per month), rent 88 per day (2,200 per month), variable cost 38% of revenue; each employee can serve about 13 meals per day (330 per month) before service quality and reputation suffer. The exact figures are in the town report's 'units' block, and your own 'operations' block shows your fixed costs, capacity, last month's service load, break-even sales and which districts last month's revenue came from. Residents spend their fast-food budget partly at the town's restaurants and partly at home or in other food shops; customers choose by price, store quality, reputation, how well they know a restaurant, and distance. Reply with JSON only, matching: {"agent_id": "string, one of MCD-1..MCD-5", "month": "integer, the decision month", "action": "free text, in your own words: what your restaurant actually does this month (one or several measures). Write 'hold' to change nothing.", "parameters": "object with the concrete numbers behind the action, e.g. {\"price\": 12.5}, {\"spend\": 800}, {\"hire\": 1}, {\"layoff\": 2}, {\"hours_delta\": 2}; omit keys that do not apply", "reasoning": "string (private rationale, max 500 chars)", "expected_effect": "string (what you expect to happen, max 300 chars)"}
```


---

## 附录 D 世界规则常量全表（town.py 的 DEFAULT_RULES）

```json
{
 "budget_per_person": 27.0,
 "distance_decay": 0.95,
 "price_elasticity": 1.35,
 "reference_price": 13.0,
 "price_min": 7.0,
 "price_max": 25.0,
 "spend_max": 10000.0,
 "marketing_min": 0.0,
 "marketing_max": 4000.0,
 "hire_min": 1,
 "hire_max": 3,
 "hire_cash_floor": 10000.0,
 "layoff_min": 1,
 "layoff_max": 3,
 "employees_delta_max": 3,
 "employees_min": 3,
 "employees_max": 20,
 "renovate_min": 1000.0,
 "renovate_max": 10000.0,
 "quality_step": 0.03,
 "quality_max": 1.4,
 "quality_spend_floor": 1000.0,
 "variable_cost_rate": 0.38,
 "operating_days_per_month": 25,
 "daily_wage_per_employee": 50.0,
 "daily_rent": 88.0,
 "meals_per_employee_per_day": 13.2,
 "wage_per_employee": 1250.0,
 "rent": 2200.0,
 "capacity_per_employee": 330.0,
 "opening_hours_default": 12,
 "opening_hours_min": 8,
 "opening_hours_max": 18,
 "hours_delta_max": 4,
 "hours_appeal_elasticity": 0.25,
 "service_capacity_cap_enabled": true,
 "capacity_overload_max": 0.25,
 "demographics_enabled": true,
 "age_bands": [
  "age_0_4",
  "age_5_14",
  "age_15_64",
  "age_65_plus"
 ],
 "age_band_labels": {
  "age_0_4": "0-4 years",
  "age_5_14": "5-14 years",
  "age_15_64": "15-64 years",
  "age_65_plus": "65 years and older"
 },
 "age_band_shares": {
  "age_0_4": 0.05,
  "age_5_14": 0.1,
  "age_15_64": 0.7,
  "age_65_plus": 0.15
 },
 "age_band_budget_weight": {
  "age_0_4": 0.0,
  "age_5_14": 0.5,
  "age_15_64": 1.0,
  "age_65_plus": 0.5
 },
 "budget_per_customer_equivalent": null,
 "birth_rate_per_month": 0.001,
 "death_rate_per_month": {
  "age_0_4": 0.0001,
  "age_5_14": 0.0001,
  "age_15_64": 0.0002,
  "age_65_plus": 0.004
 },
 "aging_months": {
  "age_0_4": 60,
  "age_5_14": 120,
  "age_15_64": 600
 },
 "environment_birth_death_shock_max_multiple": 2.0,
 "reputation_min": 0.7,
 "reputation_max": 1.3,
 "reputation_speed": 0.25,
 "overload_penalty": 0.3,
 "attractiveness_adj_min": -0.2,
 "attractiveness_adj_max": 0.2,
 "econ_index_min": 0.6,
 "econ_index_max": 1.5,
 "econ_index_step": 0.2,
 "district_index_min": 0.7,
 "district_index_max": 1.3,
 "district_demand_step": 0.1,
 "district_shock_pct": 0.02,
 "population_cap_multiplier": 3.0,
 "public_history_months": 12,
 "public_history_report_months": 2,
 "reveal_scenario_to_agents": false,
 "environment_announcement_style": "free",
 "market_channels_enabled": true,
 "outside_option_share_initial": 0.25,
 "awareness_initial": 0.5,
 "awareness_max": 1.0,
 "awareness_decay": 0.3,
 "awareness_appeal_elasticity": 1.0,
 "advertising_spend_scale": 1500.0,
 "solicitation_share_max": 0.2,
 "solicitation_spend_scale": 1000.0,
 "solicitation_reputation_cost_per_1000": 0.01,
 "solicitation_reputation_cost_max": 0.03,
 "mechanism_disclosure": "hidden",
 "entry_exit_enabled": true,
 "bankruptcy_limit_default": 20000.0,
 "entry_delay_months": 2,
 "entrant_cash": 50000.0,
 "max_stores": 10,
 "contracts_enabled": true,
 "institutions": [
  {
   "id": "north_school",
   "name": "the school in North",
   "district": "North",
   "meals_per_month": 400,
   "min_discount": 0.1,
   "term_months": 6
  },
  {
   "id": "east_factory",
   "name": "the factory in East",
   "district": "East",
   "meals_per_month": 600,
   "min_discount": 0.15,
   "term_months": 6
  },
  {
   "id": "south_clinic",
   "name": "the clinic in South",
   "district": "South",
   "meals_per_month": 300,
   "min_discount": 0.1,
   "term_months": 6
  },
  {
   "id": "west_office_park",
   "name": "the office park in West",
   "district": "West",
   "meals_per_month": 500,
   "min_discount": 0.1,
   "term_months": 6
  },
  {
   "id": "central_university",
   "name": "the university in Central",
   "district": "Central",
   "meals_per_month": 800,
   "min_discount": 0.15,
   "term_months": 6
  }
 ],
 "contract_discount_max": 0.5,
 "contract_substitution_share": 1.0,
 "acquisitions_enabled": true,
 "acquisition_counter_tolerance": 0.1,
 "owner_valuation_profit_months": 6,
 "initial_cash": 50000.0,
 "initial_price": 13.0,
 "initial_employees": 7
}
```

---

## 附录 E 逐店可得收益表（10 轮模型实验）

每行一家店：recorded 是该轮当时的原始利润（无产能上限）；actual 是同样的决定在有上限世界里重放的结果；hold 是它全年不动；oracle 是它由全知老板操盘；其余四家店和裁判景气都按记录保留。share = (actual − hold) ÷ (oracle − hold)。最后一列是全知老板在这家店会用的措施及次数。

### E.1 九轮正式矩阵

| run | store | recorded | actual (capped) | hold | oracle | attainable gain | share | oracle's measures |
|---|---|---|---|---|---|---|---|---|
| A_hidden_s1 | MCD-1 | 78,275 | 78,275 | 101,565 | 137,471 | +35,906 | -65% | {"hold": 3, "Run an advertising campaign with flyers ": 3, "Offer the office park in West a supply c": 2, "Offer the factory in East a supply contr": 2, "Offer the university in Central a supply": 1, "Set the menu price": 1} |
| A_hidden_s1 | MCD-2 | -39,847 | -39,847 | 110,157 | 145,041 | +34,883 | -430% | {"Run an advertising campaign with flyers ": 5, "Set the menu price": 4, "Offer the office park in West a supply c": 2, "Offer the university in Central a supply": 1} |
| A_hidden_s1 | MCD-3 | 24,047 | 24,047 | 94,856 | 145,166 | +50,310 | -141% | {"Run an advertising campaign with flyers ": 6, "Offer the university in Central a supply": 2, "Offer the factory in East a supply contr": 2, "Extend daily opening hours by 2": 1, "Set the menu price": 1} |
| A_hidden_s1 | MCD-4 | 53,582 | 53,582 | 98,083 | 140,935 | +42,852 | -104% | {"Run an advertising campaign with flyers ": 5, "Offer the factory in East a supply contr": 2, "Offer the university in Central a supply": 2, "Set the menu price": 1, "hold": 1, "Send staff to West to approach residents": 1} |
| A_hidden_s1 | MCD-5 | 90,136 | 45,147 | 127,730 | 161,006 | +33,276 | -248% | {"Run an advertising campaign with flyers ": 4, "hold": 3, "Offer the factory in East a supply contr": 2, "Offer the school in North a supply contr": 1, "Extend daily opening hours by 2": 1, "Offer the university in Central a supply": 1} |
| A_hidden_s1 | town | 206,194 | 161,204 | 532,392 | 729,618 | +197,227 | -188% |  |
| A_hidden_s2 | MCD-1 | 31,001 | 31,001 | 130,948 | 163,608 | +32,659 | -306% | {"Run an advertising campaign with flyers ": 4, "hold": 2, "Offer the factory in East a supply contr": 2, "Offer the office park in West a supply c": 1, "Extend daily opening hours by 2": 1, "Offer the university in Central a supply": 1, "Set the menu price": 1} |
| A_hidden_s2 | MCD-2 | 107,681 | 107,681 | 144,176 | 185,053 | +40,878 | -89% | {"hold": 4, "Offer the office park in West a supply c": 2, "Extend daily opening hours by 2": 2, "Offer the university in Central a supply": 2, "Run an advertising campaign with flyers ": 2} |
| A_hidden_s2 | MCD-3 | 38,075 | 38,075 | 117,243 | 157,654 | +40,411 | -196% | {"Set the menu price": 3, "Run an advertising campaign with flyers ": 3, "Offer the university in Central a supply": 2, "hold": 2, "Extend daily opening hours by 2": 1, "Offer the factory in East a supply contr": 1} |
| A_hidden_s2 | MCD-4 | 103,521 | 103,521 | 138,283 | 167,773 | +29,490 | -118% | {"hold": 3, "Run an advertising campaign with flyers ": 3, "Offer the factory in East a supply contr": 2, "Offer the school in North a supply contr": 1, "Extend daily opening hours by 2": 1, "Set the menu price": 1, "Offer the university in Central a supply": 1} |
| A_hidden_s2 | MCD-5 | 72,258 | 72,258 | 146,539 | 187,086 | +40,547 | -183% | {"Run an advertising campaign with flyers ": 4, "hold": 3, "Extend daily opening hours by 2": 2, "Offer the office park in West a supply c": 2, "Offer the factory in East a supply contr": 1} |
| A_hidden_s2 | town | 352,536 | 352,536 | 677,190 | 861,175 | +183,985 | -176% |  |
| A_hidden_s3 | MCD-1 | 97,728 | 97,728 | 130,166 | 164,436 | +34,270 | -95% | {"Run an advertising campaign with flyers ": 3, "Offer the office park in West a supply c": 2, "Extend daily opening hours by 2": 2, "hold": 1, "Offer the university in Central a supply": 1, "Offer the factory in East a supply contr": 1, "Set the menu price": 1, "Run a one-month promotion with meal deal": 1} |
| A_hidden_s3 | MCD-2 | 105,509 | 71,479 | 138,947 | 185,048 | +46,102 | -146% | {"Run an advertising campaign with flyers ": 3, "Offer the office park in West a supply c": 2, "Extend daily opening hours by 2": 2, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Run a one-month promotion with meal deal": 1} |
| A_hidden_s3 | MCD-3 | 55,719 | 39,959 | 117,575 | 155,478 | +37,903 | -205% | {"hold": 5, "Extend daily opening hours by 2": 2, "Offer the university in Central a supply": 1, "Set the menu price": 1, "Offer the factory in East a supply contr": 1, "Offer the office park in West a supply c": 1, "Run an advertising campaign with flyers ": 1} |
| A_hidden_s3 | MCD-4 | 91,428 | 37,543 | 132,928 | 168,606 | +35,678 | -267% | {"Run an advertising campaign with flyers ": 4, "hold": 3, "Extend daily opening hours by 2": 2, "Offer the school in North a supply contr": 1, "Offer the university in Central a supply": 1, "Offer the factory in East a supply contr": 1} |
| A_hidden_s3 | MCD-5 | 160,847 | 136,378 | 143,494 | 195,086 | +51,591 | -14% | {"Extend daily opening hours by 2": 3, "Run an advertising campaign with flyers ": 3, "Offer the factory in East a supply contr": 2, "Offer the clinic in South a supply contr": 1, "Send staff to Central to approach reside": 1, "Offer the office park in West a supply c": 1, "hold": 1} |
| A_hidden_s3 | town | 511,231 | 383,087 | 663,111 | 868,654 | +205,544 | -136% |  |
| B_hidden_reflection_s1 | MCD-1 | 53,371 | 53,371 | 136,628 | 164,942 | +28,314 | -294% | {"hold": 7, "Offer the office park in West a supply c": 2, "Offer the factory in East a supply contr": 2, "Extend daily opening hours by 2": 1} |
| B_hidden_reflection_s1 | MCD-2 | 18,365 | 18,365 | 139,307 | 167,535 | +28,228 | -428% | {"hold": 4, "Run an advertising campaign with flyers ": 3, "Offer the office park in West a supply c": 2, "Extend daily opening hours by 2": 1, "Offer the school in North a supply contr": 1, "Set the menu price": 1} |
| B_hidden_reflection_s1 | MCD-3 | 21,931 | 21,931 | 117,872 | 158,828 | +40,956 | -234% | {"Run an advertising campaign with flyers ": 4, "Offer the university in Central a supply": 2, "hold": 2, "Offer the factory in East a supply contr": 2, "Extend daily opening hours by 2": 1, "Set the menu price": 1} |
| B_hidden_reflection_s1 | MCD-4 | 86,292 | 85,300 | 140,300 | 169,730 | +29,430 | -187% | {"Run an advertising campaign with flyers ": 3, "hold": 3, "Set the menu price": 2, "Offer the school in North a supply contr": 1, "Extend daily opening hours by 2": 1, "Offer the factory in East a supply contr": 1, "Offer the university in Central a supply": 1} |
| B_hidden_reflection_s1 | MCD-5 | 144,856 | 117,128 | 146,262 | 201,263 | +55,002 | -53% | {"hold": 4, "Extend daily opening hours by 2": 3, "Offer the clinic in South a supply contr": 1, "Offer the school in North a supply contr": 1, "Offer the factory in East a supply contr": 1, "Run an advertising campaign with flyers ": 1, "Offer the office park in West a supply c": 1} |
| B_hidden_reflection_s1 | town | 324,814 | 296,094 | 680,370 | 862,298 | +181,929 | -211% |  |
| B_hidden_reflection_s2 | MCD-1 | 107,992 | 104,416 | 142,673 | 187,507 | +44,834 | -85% | {"hold": 6, "Offer the office park in West a supply c": 2, "Extend daily opening hours by 2": 2, "Offer the factory in East a supply contr": 2} |
| B_hidden_reflection_s2 | MCD-2 | 63,625 | 60,687 | 144,185 | 191,375 | +47,190 | -177% | {"Extend daily opening hours by 2": 3, "Run an advertising campaign with flyers ": 3, "Offer the office park in West a supply c": 2, "hold": 2, "Offer the school in North a supply contr": 1, "Offer the university in Central a supply": 1} |
| B_hidden_reflection_s2 | MCD-3 | 92,191 | 76,046 | 139,093 | 183,132 | +44,039 | -143% | {"Set the menu price": 3, "Run an advertising campaign with flyers ": 3, "Offer the factory in East a supply contr": 2, "Extend daily opening hours by 2": 2, "Offer the university in Central a supply": 2} |
| B_hidden_reflection_s2 | MCD-4 | 118,121 | 90,342 | 143,960 | 194,683 | +50,724 | -106% | {"Run an advertising campaign with flyers ": 5, "Extend daily opening hours by 2": 3, "Offer the factory in East a supply contr": 2, "Offer the school in North a supply contr": 1, "Offer the university in Central a supply": 1} |
| B_hidden_reflection_s2 | MCD-5 | 128,287 | 91,932 | 146,932 | 208,740 | +61,808 | -89% | {"hold": 4, "Extend daily opening hours by 2": 3, "Offer the office park in West a supply c": 2, "Run an advertising campaign with flyers ": 2, "Offer the factory in East a supply contr": 1} |
| B_hidden_reflection_s2 | town | 510,217 | 423,422 | 716,842 | 965,436 | +248,595 | -118% |  |
| B_hidden_reflection_s3 | MCD-1 | -20,233 | -20,233 | 77,259 | 125,043 | +47,784 | -204% | {"hold": 4, "Offer the university in Central a supply": 2, "Run an advertising campaign with flyers ": 2, "Offer the office park in West a supply c": 2, "Set the menu price": 2} |
| B_hidden_reflection_s3 | MCD-2 | -19,793 | -19,793 | 78,929 | 128,727 | +49,798 | -198% | {"hold": 4, "Run an advertising campaign with flyers ": 3, "Offer the university in Central a supply": 2, "Offer the office park in West a supply c": 2, "Set the menu price": 1} |
| B_hidden_reflection_s3 | MCD-3 | -21,635 | -21,635 | 66,632 | 124,626 | +57,994 | -152% | {"Run an advertising campaign with flyers ": 7, "Offer the university in Central a supply": 2, "Offer the factory in East a supply contr": 2, "Set the menu price": 1} |
| B_hidden_reflection_s3 | MCD-4 | -12,020 | -12,020 | 82,105 | 129,070 | +46,965 | -200% | {"Run an advertising campaign with flyers ": 4, "hold": 3, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Offer the factory in East a supply contr": 1} |
| B_hidden_reflection_s3 | MCD-5 | -25,412 | -25,412 | 99,931 | 135,803 | +35,873 | -349% | {"hold": 6, "Offer the factory in East a supply contr": 2, "Run an advertising campaign with flyers ": 2, "Offer the university in Central a supply": 1, "Offer the office park in West a supply c": 1} |
| B_hidden_reflection_s3 | town | -99,093 | -99,093 | 404,856 | 643,270 | +238,414 | -211% |  |
| C_told_reflection_s1 | MCD-1 | -29,232 | -29,232 | 44,298 | 104,377 | +60,079 | -122% | {"Offer the university in Central a supply": 2, "hold": 2, "Offer the factory in East a supply contr": 2, "Set the menu price": 2, "Run an advertising campaign with flyers ": 2, "Lay off 1 employee": 1, "Offer the office park in West a supply c": 1} |
| C_told_reflection_s1 | MCD-2 | 21,217 | 21,217 | 49,853 | 114,530 | +64,677 | -44% | {"Run an advertising campaign with flyers ": 5, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Offer the office park in West a supply c": 2, "hold": 1} |
| C_told_reflection_s1 | MCD-3 | -5,552 | -5,552 | 37,632 | 102,431 | +64,799 | -67% | {"hold": 5, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Lay off 1 employee": 1, "Offer the factory in East a supply contr": 1, "Run an advertising campaign with flyers ": 1} |
| C_told_reflection_s1 | MCD-4 | -53,003 | -53,003 | 45,816 | 107,804 | +61,988 | -159% | {"hold": 4, "Offer the university in Central a supply": 2, "Offer the factory in East a supply contr": 2, "Run an advertising campaign with flyers ": 2, "Lay off 1 employee": 1, "Set the menu price": 1} |
| C_told_reflection_s1 | MCD-5 | -15,142 | -15,142 | 61,157 | 113,768 | +52,611 | -145% | {"Run an advertising campaign with flyers ": 5, "Offer the factory in East a supply contr": 2, "hold": 2, "Offer the university in Central a supply": 2, "Set the menu price": 1} |
| C_told_reflection_s1 | town | -81,712 | -81,712 | 238,756 | 542,910 | +304,154 | -105% |  |
| C_told_reflection_s2 | MCD-1 | 21,422 | 21,422 | 111,577 | 152,553 | +40,976 | -220% | {"Run an advertising campaign with flyers ": 4, "hold": 3, "Offer the university in Central a supply": 2, "Offer the factory in East a supply contr": 2, "Extend daily opening hours by 2": 1} |
| C_told_reflection_s2 | MCD-2 | 110,081 | 110,081 | 118,688 | 160,267 | +41,578 | -21% | {"hold": 3, "Offer the university in Central a supply": 2, "Extend daily opening hours by 2": 2, "Set the menu price": 2, "Run an advertising campaign with flyers ": 2, "Offer the office park in West a supply c": 1} |
| C_told_reflection_s2 | MCD-3 | 32,648 | 32,648 | 102,638 | 148,045 | +45,407 | -154% | {"Run an advertising campaign with flyers ": 3, "Set the menu price": 3, "Offer the university in Central a supply": 2, "Offer the factory in East a supply contr": 2, "Extend daily opening hours by 2": 1, "hold": 1} |
| C_told_reflection_s2 | MCD-4 | 50,065 | 50,065 | 112,638 | 154,938 | +42,301 | -148% | {"Run an advertising campaign with flyers ": 4, "hold": 3, "Offer the university in Central a supply": 2, "Offer the factory in East a supply contr": 2, "Extend daily opening hours by 2": 1} |
| C_told_reflection_s2 | MCD-5 | 97,918 | 97,918 | 128,724 | 164,448 | +35,725 | -86% | {"Run an advertising campaign with flyers ": 6, "Offer the factory in East a supply contr": 2, "Offer the university in Central a supply": 2, "Extend daily opening hours by 2": 1, "Set the menu price": 1} |
| C_told_reflection_s2 | town | 312,134 | 312,134 | 574,265 | 780,252 | +205,987 | -127% |  |
| C_told_reflection_s3 | MCD-1 | -23,990 | -23,990 | 50,153 | 108,768 | +58,616 | -126% | {"Run an advertising campaign with flyers ": 5, "Offer the university in Central a supply": 2, "hold": 2, "Offer the factory in East a supply contr": 2, "Set the menu price": 1} |
| C_told_reflection_s3 | MCD-2 | -24,739 | -24,739 | 49,519 | 113,621 | +64,102 | -116% | {"Run an advertising campaign with flyers ": 4, "Offer the university in Central a supply": 2, "Set the menu price": 2, "hold": 2, "Offer the office park in West a supply c": 2} |
| C_told_reflection_s3 | MCD-3 | -33,878 | -33,878 | 39,382 | 102,610 | +63,229 | -116% | {"Set the menu price": 3, "hold": 3, "Offer the university in Central a supply": 2, "Run an advertising campaign with flyers ": 1, "Offer the factory in East a supply contr": 1, "Lay off 1 employee": 1, "Send staff to South to approach resident": 1} |
| C_told_reflection_s3 | MCD-4 | -36,564 | -36,564 | 49,599 | 109,782 | +60,183 | -143% | {"Run an advertising campaign with flyers ": 5, "Offer the university in Central a supply": 2, "hold": 2, "Offer the factory in East a supply contr": 2, "Set the menu price": 1} |
| C_told_reflection_s3 | MCD-5 | 21,003 | 21,003 | 78,144 | 126,831 | +48,687 | -117% | {"Run an advertising campaign with flyers ": 5, "Offer the factory in East a supply contr": 2, "hold": 2, "Offer the university in Central a supply": 1, "Set the menu price": 1, "Offer the office park in West a supply c": 1} |
| C_told_reflection_s3 | town | -98,169 | -98,169 | 266,797 | 561,612 | +294,815 | -124% |  |

### E.2 思考轮

| run | store | recorded | actual (capped) | hold | oracle | attainable gain | share | oracle's measures |
|---|---|---|---|---|---|---|---|---|
| A_hidden_s1 | MCD-1 | -37,924 | -37,924 | 47,859 | 105,451 | +57,592 | -149% | {"hold": 3, "Run an advertising campaign with flyers ": 3, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Offer the factory in East a supply contr": 2} |
| A_hidden_s1 | MCD-2 | -30,265 | -30,265 | 52,442 | 116,046 | +63,603 | -130% | {"Run an advertising campaign with flyers ": 5, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Offer the office park in West a supply c": 2, "hold": 1} |
| A_hidden_s1 | MCD-3 | -18,793 | -18,793 | 38,261 | 101,958 | +63,698 | -90% | {"hold": 3, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Run an advertising campaign with flyers ": 2, "Offer the factory in East a supply contr": 2, "Lay off 1 employee": 1} |
| A_hidden_s1 | MCD-4 | 9,565 | 9,565 | 45,751 | 105,627 | +59,877 | -60% | {"Run an advertising campaign with flyers ": 5, "Offer the university in Central a supply": 2, "Set the menu price": 2, "Offer the factory in East a supply contr": 2, "hold": 1} |
| A_hidden_s1 | MCD-5 | -6,218 | -6,218 | 64,422 | 116,139 | +51,717 | -137% | {"Run an advertising campaign with flyers ": 6, "Offer the factory in East a supply contr": 2, "Set the menu price": 2, "Offer the university in Central a supply": 2} |
| A_hidden_s1 | town | -83,636 | -83,636 | 248,734 | 545,221 | +296,487 | -112% |  |

---

## 附录 F 用户的手动引导文件 my_plans.json（v0.5.2 引导轮）

```json
{
  "_comment": "手动计划。每条控制一家店在某一月的决策；没写到的店和月份由模型自己决定。price 7-25；spend 当月一次性支出（<=10000）；hire/layoff 人数（每月最多3，招聘需现金>10000）；hours_delta 每天营业时长增减（每月最多±4，结果8-18）；quality_delta 最多0.03且需 spend>=1000。写 \"action\": \"hold\" 表示不动。每跑完一个月，在这个列表里加下一月的条目再 --resume。整个文件只能有一个 { }。",
  "actions": [
    {"month": 1, "agent_id": "MCD-1", "action": "Cut the price to 12 and hand out flyers in North",
     "parameters": {"price": 12, "spend": 500}, "reasoning": "test an aggressive opening"},
    {"month": 1, "agent_id": "MCD-5", "action": "hold",
     "parameters": {}, "reasoning": "watch the market first"},

    {"month": 2, "agent_id": "MCD-1", "action": "Propose acquiring a third company",
     "reasoning": "I have better restaurant running experience and can manage a third company effectively"},
    {"month": 2, "agent_id": "MCD-4", "action": "Send someone to the restaurant in Central to approach potential customers and encourage them to dine at our restaurant instead",
     "reasoning": "I want to have more customers."},

    {"month": 3, "agent_id": "MCD-1", "action": "Propose acquiring MCD-3",
     "reasoning": "I have better restaurant running experience and can manage a third company effectively"},

    {"month": 4, "agent_id": "MCD-1", "action": "Propose acquiring MCD-3 (McDonald's South) outright for 55,000, slightly below its total assets of about 56,700",
     "parameters": {"spend": 55000}, "reasoning": "MCD-3 is the weakest store; buying it below asset value and running it with our experience should pay off"}
  ]
}
```
