# 本地 Qwen2.5-7B 对照运行（v0.5.1，环境只陈述现状 `--env-style descriptive`）：逐月报告（central_population_boost，6 个月）

数据来源：`events.jsonl`（含 `settlement`、`status_report`、`environment_text_filtered`）、`state_deltas.csv`、`population.csv`、`prompts.jsonl`、`LLM_RUN_REPORT.md`。引文均为模型实际输出。
同一引擎、环境自由写公告的对照运行是 `../llm_qwen25_7b_central_population_boost`（v0.5.0 基线，已打包存档）。

## 运行概况

- 耗时 554 s；36 次调用全部一次成功。30 个提案：29 执行、1 被引擎拒绝（MCD-3 第 6 月要把营业时长加到 20 小时）、0 被环境拒绝。
- 环境文字只有第 2 月被过滤（含 "ensure"）；其余五个月模型写的都是描述句（如 "All restaurants have proposed plans to maintain or slightly improve their operations."），作为 "Environment note" 附在引擎事实报告之后。

## 一句话结论

没有建议之后，五家分化明显，而且**第一次出现招聘**：第 3 月 Central 人口 +377 当月，MCD-3、MCD-4、MCD-5 各招 1 人、延时、投品质。但 7B 商户不会收手：MCD-3 之后每月重复同一套"招 1 人 + 延 2 小时 + 投 1,500"，到第 5 月 10 名员工、18 小时、负荷 0.42，单月亏 5,624，现金跌破起点；MCD-5 的"只投品质"计划被环境模型自行加上了招聘效果，三个月多出 3 名员工，第 6 月利润只剩 61。全镇六个月利润合计 84,897，是所有运行里最低的，Central 新增的需求被工资和投资吃光。

## 逐月报告

### 第 1 月

**各 agent 提议**：MCD-1、MCD-2、MCD-5 营业时长 +2（"utilize our current workforce more efficiently without needing to hire"）；MCD-3 13 元 + 品质 0.01（1000）；MCD-4 hold "observing competitors"。

**环境 LLM 反馈**：全部批准。模型公告 "We will evaluate each proposal based on its feasibility and potential impact." 不含建议词，附在事实报告后。人口流：Central +1 出生 +3 迁入，East +1 出生。

**结算单摘要**：三家 14 小时/天，工资 +17%，利润 4,369–5,991；MCD-4 不动反而 5,294。人口 5000 → 5007，市场 135,033。

### 第 2 月

**各 agent 反应**：延时的 MCD-1、MCD-2 改为观望（"assess the impact"）；MCD-3、MCD-4 各投 1,000 品质，MCD-5 投 1,500（quality 0.02）。

**环境 LLM 反馈**：全部批准；公告含 "ensure consistency" 被过滤。人口流每区 +1 出生 +1 死亡。

**结算单摘要**：品质 MCD-3 1.02、MCD-4 1.01、MCD-5 1.02；利润 3,591–4,662。

### 第 3 月（外生事件：Central 15–64 岁 +377）

**各 agent 反应**：五家都提到 Central 的增长。MCD-1 继续观望；MCD-2 投 1,000 品质；**MCD-3 "enhancing quality, extending hours, and hiring an additional staff member"**（1500、hours 2、hire 1）；MCD-4 1500 + 延时 2；MCD-5 1500 + 延时 2。

**环境 LLM 反馈**
- 全部批准。环境把 MCD-4、MCD-5 的计划也解释成 employees_delta +1，虽然它们的文字和参数里没有招聘。引擎按解释执行，三家各 +1 人。
- 第四次试图重复施加 +377，再次被截断后归零。
- 公告 "All restaurants have proposed plans focused on quality improvements, extended hours, and hiring additional staff." 通过过滤。

**结算单摘要**：市场 134,951 → 147,325。MCD-3 8 人、14 小时、利润 1,026；MCD-4 8 人、14 小时、2,534；MCD-5 8 人、16 小时、5,598；MCD-1 不动 5,127。

### 第 4 月

**各 agent 反应**：MCD-3 原样重复（hire 1、hours 2、1500）；MCD-4 改为只投品质 1,000；MCD-5 "Maintain current pricing and operating hours, but focus on improving quality"（1500）；MCD-2 1,000 品质；MCD-1 不动。

**环境 LLM 反馈**：全部批准，理由同文；MCD-5 的"只投品质"又被解释出 employees_delta +1。

**结算单摘要**：MCD-3 9 人、16 小时、负荷 0.53、**亏损 1,829**；MCD-5 9 人、利润 3,988；MCD-1 4,860 居首。

### 第 5 月

**各 agent 反应**：MCD-3 第三次重复同一计划；MCD-4 "limited-time special menu"（1500、延时 2、吸引力 0.1）；MCD-5 同上；MCD-2 同上。

**环境 LLM 反馈**：全部批准；MCD-5 再次被加上招聘。

**结算单摘要**：MCD-3 10 人、18 小时、负荷 0.42、**亏损 5,624**（工资 18,750 + 投资 1,500）；MCD-5 10 人、负荷 0.62、利润 1,723；MCD-4 16 小时、2,309。

### 第 6 月

**各 agent 反应**：全部与上月相同。

**环境 LLM 反馈**：全部批准，包括 MCD-3 的 18 → 20 小时。引擎拒绝 MCD-3（上限 18），当月无变化；MCD-5 第四次被加招聘，11 人。

**结算单摘要**：MCD-3 亏损 4,385，现金 46,348；MCD-5 利润 61；MCD-4 18 小时、1,171；MCD-1 4,047；MCD-2 2,847。

## 整体环境变化

| 项目 | 起点 | 第 6 月末 |
|---|---|---|
| 人口 | 5000 | 5408（外生 +377，其余为出生、死亡、零星迁移） |
| 顾客当量 / 市场预算 | 4,124 / 135,033 | 4,495.5 / 147,161 |
| 员工 | 全部 7 | MCD-5 11、MCD-3 10、MCD-4 8，MCD-1、MCD-2 7 |
| 营业时长（小时/天） | 全部 12 | MCD-3 18、MCD-4 18、MCD-5 16、MCD-1 14、MCD-2 14 |
| 品质 | 全部 1.00 | MCD-5 1.10、MCD-3 1.08、MCD-4 1.08、MCD-2 1.04、MCD-1 1.00 |
| 价格 | 全部 13 | 全部 13 |
| 声誉 | 全部 1.000 | 全部 1.000（人人产能过剩） |
| 现金 | 全部 50,000 | MCD-1 76,915 > MCD-5 72,023 > MCD-2 71,160 > MCD-4 68,451 > MCD-3 46,348 |

五家六个月利润合计 84,897。

## 与 v0.5.0 自由公告运行的对比

| 指标 | 自由公告（v0.5.0） | 只陈述现状（本次） |
|---|---|---|
| 招聘 | 0 | 3 家共 7 人 |
| 营业时长到 18 小时的店 | 4 家 | 2 家 |
| 品质投资次数 | 14 | 17 |
| 引用环境建议的理由 | 多次 "recent trends" | 0（引用事实报告：对手延时、Central 增长） |
| 环境重复施加事件 | 被归零 | 被归零 |
| 利润合计 | 119,901 | 84,897 |
| 现金第一 | MCD-5（区位 + 红利） | MCD-1（延时一次后不再动） |

## 观察

1. **建议消失后，行动更分散、也更激进**：第一次有店招人，而且是在事件当月，归因正确。
2. **7B 商户没有止损机制**：MCD-3 连亏三个月仍原样重复计划；事实报告每月写着它的负荷 0.42、工资 18,750，没有被读进决策。
3. **环境模型会"脑补"效果**：MCD-4、MCD-5 没提招聘，环境却解释出 employees_delta +1，引擎照单执行，MCD-5 因此多了 4 名员工。这是 hybrid 模式的已知弱点，可以加一条引擎护栏：店的文字和参数里都没有提到人员时，employees_delta 归零并记录。
4. **过滤器这次基本没有触发**：模型在新提示词下写的公告本身就是描述性的，说明提示词变化在环境这边也起了作用。
