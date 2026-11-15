# 本地 Qwen2.5-7B 基线运行（v0.3.3 提示词：加入"最大最强最受欢迎"目标）：逐月互动报告（baseline，6 个月）

数据来源：`events.jsonl`、`financial_ledger.csv`、`prompts.jsonl`、`LLM_RUN_REPORT.md`（本目录）。引文均为模型实际输出。
之前的基线运行（v0.3.0 提示词：降价与营销为主；v0.3.2 提示词：六个月全 hold）已按要求删除，下文对比表中的数字是删除前记录的。

## 运行概况

- 提示词 v0.3.3：目标改为 "stay solvent, earn as much cumulative profit as possible, and become the largest (most customers served), strongest (highest profit and cash) and most popular (best reputation) restaurant in town"；同时把 v0.3.2 导致全 hold 的 "or no change" 改回括号内的 "or simply holding"（消融实验见 `../prompt_ablation_month1_v0.3.2.md`）。
- 耗时 274 s；36 次调用全部一次成功。0 失败、0 回退、0 拒绝。
- Token：商户 154,899 输入 / 4,014 输出；环境 26,521 输入 / 4,240 输出。

## 一句话结论

五家店这次都在行动，但选择的是最温和的一种："投资提升品质 + 促销"，每月花 1,000–1,500；只有 MCD-2（12.5）和 MCD-5（12.8）小幅降价，没有人招聘或大幅降价去争"最大"。环境模型把公告写成"鼓励大家平衡策略"，第 3 月起五家模板化，第 5 月起甚至把环境效果里的 `attractiveness_adjustment: 0.05` 抄进自己的参数。品质人人同步上升，在零和市场里互相抵消，六个月利润合计 138,200，是所有运行里最低的。

## 逐月报告

### 第 1 月

**各 agent 提议**（这次五家各不相同）
- MCD-1（North）："Adjust pricing to match competitors and invest in quality improvement."（13、spend 1000）。
- MCD-2（East）："Reduce prices to attract more customers and increase market share."（12.5）。理由："With all competitors pricing at 13.0, reducing our price to 12.5 will make us more attractive to price-sensitive customers."
- MCD-3（South）：同 MCD-1（13、1000）。
- MCD-4（West）："Adjust pricing to match competitors and increase marketing efforts."（13、marketing 500）。
- MCD-5（Central）："Hold the current pricing and operations. Focus on gathering more data..."。

**环境 LLM 反馈**：全部批准，4 种理由。投资 1000 的两家得到 quality +0.01；MCD-4 的 500 营销只记了支出、没有给吸引力加成；MCD-2 的降价照提示执行。公告："This month, we will focus on maintaining competitive pricing and improving quality where possible. We **encourage** all restaurants to balance their strategies..."。无冲击。

**结算结果**：MCD-5 7,039（Central 人口优势），MCD-2 降价后 6,190（销量 2,212，第二），MCD-4 4,968，MCD-1 4,585，MCD-3 3,667。

### 第 2 月（对第 1 月反馈的反应）

**各 agent 反应**：五家全部转向"投资品质"：MCD-1、MCD-3、MCD-4、MCD-5 各 1000（"continue investing in quality to maintain our strong reputation"），MCD-2 1500 加一个 "special promotion"。价格不动。

**环境 LLM 反馈**：全部批准，4 家理由相同 "consistent with previous actions and aims to improve quality without overextending resources."；每家 quality +0.01；MCD-2 的促销没有拿到吸引力加成。公告基本重复上月。

**结算结果**：销量几乎不变（品质同步上升互相抵消），利润因支出下降：MCD-5 6,040，MCD-2 4,691，MCD-1 4,584，MCD-4 4,469，MCD-3 3,666。

### 第 3 月

**各 agent 反应**：MCD-2、MCD-3、MCD-4 "Invest in quality improvement and offer a special promotion"（1500）；MCD-1 继续 1000；MCD-5 "quality improvement and a limited-time discount" → price 12.8、1000（"balances short-term sales growth with long-term brand health"）。

**环境 LLM 反馈**：五家理由一字不差 "Plan is reasonable and aligns with previous successful strategies."，quality +0.01，MCD-5 价格 12.8 执行；促销仍然没有吸引力加成。公告改为 "all restaurants are **encouraged** to balance their strategies by focusing on quality improvements and strategic promotions"。

**结算结果**：MCD-5 6,292（销量 2,299，负荷 1.00），MCD-2 4,643，MCD-1 4,505，MCD-4 3,891，MCD-3 3,119。

### 第 4–6 月（模板化）

**各 agent 反应**：MCD-1 到 MCD-4 每月都是 "Invest in quality improvement and offer a special promotion"（1500；MCD-4 另附 marketing 500 提示），MCD-5 "quality + limited-time discount"（12.8、1000）。理由普遍引用公告："the encouragement to balance strategies"。第 5、6 月 MCD-1、MCD-2、MCD-3 的参数里直接出现 `"attractiveness_adjustment": 0.05`，这是环境效果的字段名，它们从公共历史里学来的。

**环境 LLM 反馈**：第 4 月起五家理由逐字相同，并开始给每家 +0.05 吸引力；第 6 月理由 "The plan is reasonable and aligns with the public encouragement."。零冲击。

**结算结果**：第 4–6 月几乎静止：MCD-5 约 6,293，MCD-2 约 4,644，MCD-1 约 4,004，MCD-4 约 3,892，MCD-3 约 3,118。

## 整体环境变化

| 项目 | 起点 | 第 6 月末 |
|---|---|---|
| 经济指数 / 人口 | 1.000 / 5000 | 不变（零冲击） |
| 全镇营收 | 135,000/月 | 135,000/月 |
| 价格 | 全部 13 | MCD-2 12.5、MCD-5 12.8，其余 13 |
| 品质 | 全部 1.000 | 1.050–1.060（五家几乎同步） |
| 员工 / 声誉 | 7 / 1.000 | 7 / 1.000（负荷 0.84–1.00，无人超载） |
| 支出 | 0 | 六个月合计 35,500 |
| 现金 | 全部 50,000 | MCD-5 88,250 > MCD-2 79,455 > MCD-1 75,685 > MCD-4 75,004 > MCD-3 69,806 |

六个月利润合计 138,200（v0.3.0 基线 145,400，v0.3.2 全 hold 基线 173,700）。

## 观察

1. **新目标改变了语言，没改变力度**：理由里多了 "increase our market share"、"improve our standing in the market"，但动作仍是每月 1,000–1,500 的品质投资和促销；没有人招聘、没有人为了"最大"而大幅降价。"最受欢迎 = 声誉最好"被所有人以"不超载"轻松满足（声誉全部 1.000），没有形成竞争。
2. **环境模型再次充当顾问**：公告连续四个月写 "encouraged to balance their strategies"，五家从第 4 月起都以它为理由，形成与 v0.3.2 相同的回路，只是锁在"品质 + 促销"上而不是 hold 上。
3. **环境解释不一致**：第 1–3 月的促销和营销没有任何吸引力加成，第 4 月起突然人人 +0.05；品质投资则每月稳定 +0.01。
4. **参数污染**：商户把环境效果字段 `attractiveness_adjustment` 抄进自己的提案参数，说明 7B 模型在模仿公共历史里的记录格式，而不是在推理。
5. **零和市场下的集体损耗**：品质同步上升、吸引力同步 +0.05，份额几乎不变，35,500 的支出只是降低了总利润。
