# 本地 Qwen2.5-7B 对照运行（v0.3.3 提示词：加入"最大最强最受欢迎"目标）：逐月互动报告（central_population_boost，6 个月）

数据来源：`events.jsonl`、`financial_ledger.csv`、`prompts.jsonl`、`LLM_RUN_REPORT.md`（本目录）。引文均为模型实际输出。
同场景的早先运行（v0.3.0 场景名泄露版、v0.3.1 旧提示词版、v0.3.2 全 hold 版）已按要求删除，下文对比表中的数字是删除前记录的。

## 运行概况

- 提示词 v0.3.3：目标加入"成为小镇最大（顾客最多）、最强（利润与现金最高）、最受欢迎（声誉最好）的餐厅"；"or no change" 改回括号内的 "or simply holding"。事件对模型隐藏，第 3 月才出现在 `exogenous_events`。
- 耗时 265 s；36 次调用全部一次成功。0 失败、0 回退、0 拒绝。

## 一句话结论

五家都在行动但手法保守：第 2 月起四家挤在"忠诚计划"上，环境没有给它任何需求效果，等于白花钱；只有 MCD-1 持续小幅降价加品质投资，从第 4 名爬到第 2 名。环境模型第 3 月再次把已施加的 +375 人口重复加了一遍，被引擎截到 +32。MCD-5 守着 Central 的人口红利拿第一，负荷 1.10–1.13、声誉跌到 0.977，仍不招人。

## 逐月报告

### 第 1 月

**各 agent 提议**
- MCD-1（North）："Adjust pricing to match competitors and invest in quality improvement"（13、spend 1500）。
- MCD-2（East）："Reduce prices to attract more customers and increase market share."（12.5）。理由："The initial phase is critical for establishing a competitive edge."
- MCD-3（South）："Introduce a loyalty program to reward repeat customers."（marketing 500）。
- MCD-4（West）："Adjust pricing to match competitors and offer a new menu item"（13，无支出）。
- MCD-5（Central）："Hold the current pricing and operations. Focus on gathering data from the first month."

**环境 LLM 反馈**：全部批准，五家理由一字不差 "The plan is feasible and aligns with the guidelines."。MCD-1 的 1500 得到 quality +0.015；MCD-3 的忠诚计划只记了 500 支出、没有吸引力加成；MCD-4 的"新菜品"零效果。公告是评估性的："We will evaluate each proposal based on its feasibility and alignment with our guidelines."（没有像基线那样写成建议）。无冲击。

**结算结果**：MCD-5 7,042，MCD-2 6,207（降价后销量 2,214），MCD-4 5,490，MCD-1 4,163，MCD-3 4,047。

### 第 2 月（对第 1 月反馈的反应）

**各 agent 反应**：MCD-1 "Invest in quality improvement and slightly reduce price" → 12.8、1500。其余四家全部转向忠诚计划：MCD-2 500、MCD-3 750（"Given the success of the previous loyalty program"，其实上月它没有任何可测效果）、MCD-4 500（"competitors have already adjusted their prices and introduced new menu items, we should focus on retaining existing customers"）、MCD-5 1000。

**环境 LLM 反馈**：全部批准，理由仍然五家同文；忠诚计划一律只记支出、零吸引力效果。公告逐字重复。

**结算结果**：MCD-5 5,927，MCD-2 5,596，MCD-4 4,921，MCD-1 4,523（降价后销量 2,061 → 2,139），MCD-3 3,733。

### 第 3 月（事件生效：Central 1250 → 1625）

**各 agent 反应**：五家都正确读到 "population growth in the Central district"。
- MCD-1："attract more customers from the influx of new residents" → price 12.7、1500。
- MCD-2、MCD-3、MCD-4、MCD-5：都用忠诚计划（500–1000）"to attract customers from there"。East、South、West 的店想用忠诚计划吸引 Central 的新居民，逻辑并不成立。

**环境 LLM 反馈**：全部批准，理由同文。**再次重复施加事件**：Central population_delta 375，注释 "Population increased by 375 due to new residents."，引擎截到 +32 并记录 "Central.population_delta 375 clamped to 32"；人口 5407。公告："All restaurants propose loyalty programs and slight price adjustments to attract new customers from the influx in the Central district."

**结算结果**：全镇 135,000 → 145,989。增量 10,990 的去向：MCD-5 +5,091（46%），MCD-1 +2,543（含降价效果），MCD-4 +1,943，MCD-2 +703，MCD-3 +710。MCD-5 利润 9,083，负荷 1.13，声誉 0.990。

### 第 4–6 月

**各 agent 反应**
- MCD-1 每月再降 0.1：12.6 → 12.5 → 12.4，每月 1500 品质投资，理由 "keep our price slightly lower than the competitors"。品质升到 1.065，负荷 1.09，声誉 0.987。
- MCD-2 维持 12.5 + 忠诚计划 500；MCD-4 忠诚计划 1000；MCD-5 忠诚计划 1000，第 6 月写明 "contributing to our goal of becoming the most popular"。
- MCD-3 第 5、6 月改为"品质 + 忠诚计划"（1500，另附 marketing 1000 提示）。
- 没有一家提到人手。

**环境 LLM 反馈**：全部批准；第 4 月有 2 种理由，第 5、6 月又是同文；忠诚计划整个运行零吸引力效果；无冲击。

**结算结果**：MCD-1 利润 6,388 → 6,623 → 6,838，升至第二；MCD-5 8,867 → 8,679 → 8,526（声誉 0.984 → 0.977）；MCD-2 约 5,900；MCD-4 约 5,550；MCD-3 约 3,500。

## 整体环境变化

| 项目 | 起点 | 第 3 月 | 第 6 月末 |
|---|---|---|---|
| 经济指数 | 1.000 | 1.000 | 1.000 |
| 人口 | 5000 | 5407（外生 +375，环境重复施加被截为 +32） | 5407 |
| 全镇营收 | 135,000 | 145,989 | 145,989 |
| 价格 | 全部 13 | MCD-1 12.7、MCD-2 12.5 | MCD-1 12.4、MCD-2 12.5、其余 13 |
| 品质 | 全部 1.000 | MCD-1 1.035 | MCD-1 1.065、MCD-3 1.020、其余 1.000 |
| 员工 / 声誉 | 7 / 1.000 | MCD-5 0.990 | MCD-5 0.977、MCD-1 0.987，无人增聘 |
| 支出 | 0 | 11,250 | 六个月合计 27,250 |
| 现金 | 全部 50,000 | MCD-5 72,053 | MCD-5 98,124 > MCD-2 85,534 > MCD-1 84,636 > MCD-4 82,736 > MCD-3 72,673 |

五家六个月利润合计 173,703。

## 四次同场景运行的对比

| 指标 | attempt1（v0.3.0，名字可见） | v0.3.1 | v0.3.2（全 hold） | v0.3.3（本次） |
|---|---|---|---|---|
| 第 1–2 月提到人口 | 10/10 | 0/10 | 0/10 | 0/10 |
| 第 3 月归因正确 | 不适用 | 3/5 | 5/5 | 5/5 |
| 环境重复施加事件 | 是（+32） | 否 | 否 | 是（+32） |
| 改价次数 / 支出 | 6 / 30,150 | 11 / 29,300 | 0 / 0 | 14 / 27,250 |
| 环境吸引力加成合计 | 3.0 | 1.5 | 0 | 0 |
| MCD-5 期末现金 | 118,162 | 89,073 | 104,741 | 98,124 |
| 利润合计 | 170,803 | 169,510 | 198,810 | 173,703 |

## 观察

1. **新目标起了作用，但只在措辞上**：理由里出现了 "competitive edge"、"market share"、"our goal of becoming the most popular"；真正争"最大"的只有 MCD-1 的逐月降价。四家把"最受欢迎"理解成忠诚计划，而环境从未给忠诚计划任何需求效果，这笔钱在本运行里是纯损耗。
2. **环境模型的解释前后不一**：v0.3.0 给忠诚计划 +0.10，v0.3.1 给 +0.05，本次 0；品质投资倒是稳定 +0.01（1500 时给过 +0.015）。同一个 7B 环境在不同运行里对同类动作的"物理定律"不同，这是跨运行比较时必须注意的噪声来源。
3. **重复施加事件的问题又出现了**：提示词已明确 "Changes listed in 'exogenous_events' are already in effect this month; do not add them again"，7B 环境仍然照抄了 +375。引擎的 ±2% 上限再次兜底。要彻底解决，可以在引擎里直接禁止环境在有外生事件的月份对同一区施加同向人口冲击。
4. **公告语气这次是评估性的**，agent 没有引用公告；它们引用的是"上月的成功"，哪怕那个成功并不存在（MCD-3 第 2 月）。
5. **依然无人招聘**：MCD-5 负荷 1.10–1.13、MCD-1 1.09，声誉都在下滑，60 个提案里 0 个涉及人手。
