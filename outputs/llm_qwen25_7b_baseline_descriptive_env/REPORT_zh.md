# 本地 Qwen2.5-7B 基线运行（v0.5.1，环境只陈述现状 `--env-style descriptive`）：逐月报告（baseline，6 个月）

数据来源：`events.jsonl`（含 `settlement`、`status_report`、`environment_text_filtered`）、`state_deltas.csv`、`population.csv`、`prompts.jsonl`、`LLM_RUN_REPORT.md`。引文均为模型实际输出。
同一引擎、环境自由写公告的对照运行是 `../llm_qwen25_7b_baseline`（v0.5.0 基线，已打包存档）。

## 运行概况

- 环境模型拿到"只报事实、不给建议"的提示词；餐厅读到的公告由引擎根据结算单生成（每家店本月改了什么、现在什么状态；有没有新店开张或关门；各区人口怎么变、为什么；镇指数和市场预算），环境模型自己的文字只有在不含建议词时才附在后面。
- 耗时 528 s；36 次调用全部一次成功。30 个提案：27 执行、2 被引擎拒绝（营业时长超过 18 小时）、1 被环境拒绝。
- **六个月环境文字全部被过滤**：模型每月都写 "focusing on quality and reputation" 或 "maintaining their current strategies"，命中过滤词 `focus on` / `strateg*`。餐厅六个月读到的只有引擎的事实报告。

## 一句话结论

去掉环境的建议以后，"全体 hold 锁死"没有再出现：五家分成了三条路线。MCD-2 六个月坚持"12.5 元 + 每月 1,000 品质投资"，品质 1.00 → 1.15，成为现金第一；MCD-3 第 1 月招人并延时，之后每月再加 1 小时直到 18 小时，负荷掉到 0.50，第 4 月起连续亏损，现金回到起点；MCD-5 同样把营业时长推到 18 小时，利润从 7,033 掉到 3,335；MCD-1、MCD-4 六个月不动，MCD-4 每月都说"观察市场反应"。餐厅的理由开始引用事实报告里的数字（"slight increase in customer equivalents in our district"、"ongoing trend of expanding opening hours among competitors"），而不是引用环境的建议。

## 逐月报告

### 第 1 月

**各 agent 提议**：MCD-1、MCD-5 hold；MCD-2 降到 12.5（"initial price is set high"）；MCD-3 "Increase opening hours by 2 hours and hire 1 new employee"；MCD-4 hold "to assess market reactions"。

**环境 LLM 反馈**：全部批准，5 种理由。模型公告 "all restaurants have decided to maintain their current operations and focus on quality and reputation" 因 "focus on" 被过滤，餐厅读到的是引擎报告："MCD-2 (East): price 13.0 -> 12.5 ... MCD-3 (South): staff 7 people -> 8 people; opening hours 12 h/day -> 14 h/day ... No new restaurants opened; 5 of 5 restaurants are operating. North: population 900 -> 900 (1 births) ..."。人口流：Central +1 出生 +3 迁入，East +1 出生。

**结算单摘要**：MCD-3 工资 8,750 → 11,667、负荷 0.64、利润 2,087（最低）；MCD-2 降价后 6,122；MCD-5 7,033。人口 5000 → 5007，市场 135,033。

### 第 2 月

**各 agent 反应**：MCD-2 加投 1,000 品质（quality_delta 0.03）；MCD-3 再加 1 小时（"slightly increase our service capacity without overextending"）；MCD-5 也开始延时 +2；MCD-1、MCD-4 不动。

**环境 LLM 反馈**：全部批准；公告 "maintaining their current strategies" 被过滤。人口流每区 +1 出生 +1 死亡。

**结算单摘要**：MCD-2 品质 1.03、利润 5,301；MCD-3 15 小时、负荷 0.60、利润 1,245；MCD-5 14 小时、利润从 7,033 降到 5,919。

### 第 3–4 月

**各 agent 反应**：格局固定：MCD-2 每月 1,000 品质；MCD-3 每月 +1 小时（16 → 17），第 4 月理由引用报告 "slight increase in customer equivalents in our district and the ongoing trend of expanding opening hours among competitors"；MCD-5 每月 +2 小时（16 → 18）；MCD-1 把参数全写成 0；MCD-4 把当前状态原样写进参数（price 13、employees 7、opening_hours 12）表示不动。

**环境 LLM 反馈**：全部批准，理由各不相同；公告被过滤；第 4 月 Central 追加死亡 3 被截到 2。

**结算单摘要**：第 4 月 MCD-3 17 小时、负荷 0.53、**亏损 399**；MCD-5 18 小时、利润 3,537；MCD-2 品质 1.09、利润 5,726，升至第一。

### 第 5 月

**各 agent 反应**：MCD-3 "Given the slight decrease in profit last month" 的对策仍是再加 1 小时；MCD-5 再要 +2；MCD-2 继续品质；MCD-1、MCD-4 不动。

**环境 LLM 反馈**：全部批准，包括 MCD-5 的 18 → 20 小时。**引擎拒绝** MCD-5（上限 18）。

**结算单摘要**：MCD-3 18 小时、负荷 0.50、亏损 1,154；MCD-2 负荷 1.00、声誉开始微降（0.9998）、利润 6,002；MCD-5 停在 18 小时、利润 3,428。

### 第 6 月

**各 agent 反应**：MCD-3 还要再加 1 小时；MCD-5 改为 hold；其余不变。

**环境 LLM 反馈**：MCD-3 的 19 小时被环境批准、被引擎拒绝；MCD-5 的 hold 被环境拒绝（"does not align with the guidelines"，五版提示词以来环境的第一次拒绝，对象却是一个什么都不做的提案）。公告仍被过滤。

**结算单摘要**：MCD-2 品质 1.15、利润 6,331；MCD-3 亏损 1,244；MCD-5 3,335。

## 整体环境变化

| 项目 | 起点 | 第 6 月末 |
|---|---|---|
| 人口 | 5000 | 5035（引擎与环境的出生、死亡、零星迁移） |
| 顾客当量 / 市场预算 | 4,124 / 135,033 | 4,126.5 / 135,082 |
| 价格 | 全部 13 | MCD-2 12.5，其余 13 |
| 品质 | 全部 1.00 | MCD-2 1.15，其余 1.00 |
| 营业时长（小时/天） | 全部 12 | MCD-3 18、MCD-5 18，其余 12 |
| 员工 | 全部 7 | MCD-3 8，其余 7 |
| 声誉 | 全部 1.000 | MCD-2 0.998（负荷 1.02），其余 1.000 |
| 现金 | 全部 50,000 | MCD-2 85,006 > MCD-4 79,217 > MCD-1 79,016 > MCD-5 78,013 > MCD-3 50,974 |

五家六个月利润合计 122,226。

## 与 v0.5.0 自由公告基线的对比

| 指标 | 自由公告（v0.5.0） | 只陈述现状（本次） |
|---|---|---|
| 第 2–6 月全体 hold | 是 | 否 |
| 引用环境建议的理由 | 第 4 月起全部 | 0 |
| 引用事实报告数字的理由 | 无 | 有（顾客当量、对手营业时长） |
| 改价 / 品质投资 / 延时 / 招聘 | 0 / 0 / 2 家 1 次 / 0 | 1 家 / 6 次 / 2 家 11 次 / 1 人 |
| 引擎拒绝 / 环境拒绝 | 0 / 0 | 2 / 1 |
| 利润合计 | 173,700 | 122,226 |
| 现金第一 | MCD-5（区位） | MCD-2（策略） |

## 观察

1. **建议消失后从众也消失了一部分**：五家走了三条不同路线，第一次出现靠策略而不是靠区位拿第一的店（MCD-2）。
2. **但 7B 商户对事实的解读仍然浅**：MCD-3 看到利润下降，对策是继续延长营业时间；连续三个月亏损也没有回调。事实报告把"负荷 0.50、工资 13,000"写得很清楚，模型没有把两者连起来。
3. **过滤器偏严**：环境六个月的文字都是描述性的，但因为含 "strategies"、"focus on" 被整段拦下。若希望环境的叙述能通过，可以把这两个词从过滤表里去掉，只拦 advise / encourage / should / recommend 这类词。
4. **环境裁决出现新毛病**：批准了两次超上限的营业时长（引擎兜底），却拒绝了一次 hold。
