# 本地 Qwen2.5-7B 对照运行（v0.5.0：年龄段人口、环境人口流、营业时长、月末结构化结算）：逐月报告（central_population_boost，6 个月）

数据来源：`events.jsonl`（每月含 `settlement` 块）、`state_deltas.csv`、`population.csv`、`financial_ledger.csv`、`prompts.jsonl`、`LLM_RUN_REPORT.md`（本目录）。引文均为模型实际输出。
v0.3.3 的同场景运行保存在 `../llm_qwen25_7b_central_population_boost_v0.3.3_prompts`。

## 运行概况

- 耗时 456 s；36 次调用全部一次成功。30 个提案：29 个执行，1 个被引擎拒绝（MCD-4 第 6 月要把营业时间加到 20 小时，超出 8–18 的上限），0 个被环境拒绝。
- 第 3 月外生事件改为明确进入 15–64 岁段：Central 15–64 岁 876 → 1,252（+377，含月初基线流后的基数）。

## 一句话结论

新的"营业时长"杠杆成了这次运行的主线：第 1 月三家把每天营业时长从 12 小时延到 14 小时，之后四家一路加到 18 小时上限，工资涨 50%、负荷掉到 0.6 左右，吸引力只涨 11%，利润被吃掉，MCD-3 第 5 月亏损、MCD-2 第 6 月只赚 409。只有 MCD-1（停在 14 小时、只做促销）和守着 Central 人口红利的 MCD-5 保持盈利。环境模型第 3 月第三次试图把 +377 人口重复施加，这次被新的"同向迁移禁令"直接归零。

## 逐月报告

### 第 1 月

**各 agent 提议**：MCD-1、MCD-3、MCD-4 "Increase opening hours to 14"（hours_delta +2，理由 "utilize our current staff more efficiently without needing to hire"）；MCD-2 降价到 12.5 "increase market share"；MCD-5 "Hold the current price and hours, but invest in quality improvement"（1000、quality 0.01）。

**环境 LLM 反馈**：全部批准，5 种理由，效果按提案解释；人口流：East +1 出生，Central +1 出生、迁入 3 人（15–64、5–14、65+ 各 1）。公告："All restaurants are encouraged to explore strategies that enhance their market presence and customer satisfaction."

**结算单摘要**：三家营业时长 12 → 14 小时/天，工资 8,750 → 10,208，负荷 0.72–0.77，利润 3,313–4,279；MCD-2 降价后 5,879（销量第二）；MCD-5 品质 1.00 → 1.01，利润 5,865。小镇 5000 → 5007，顾客当量 4,124 → 4,125，市场 135,033，守恒通过。

### 第 2 月（对第 1 月反馈的反应）

**各 agent 反应**：MCD-1 "Maintain current pricing and hours, but offer a special promotion"（环境只记了 price 13，没给促销效果）；MCD-2、MCD-4、MCD-5 各投 1000 品质；MCD-3 hold，"assess the impact" of 延长营业时间。

**环境 LLM 反馈**：全部批准；公告从这月起固定为 "All restaurants are encouraged to balance their strategies between maintaining competitiveness and enhancing customer experience through quality improvements."，之后五个月逐字不变。人口流：每区 +1 出生、+1 死亡。

**结算单摘要**：三家品质 +0.01；MCD-3 延时后利润仍是最低（3,215）。小镇人口不变，顾客当量 4,125 → 4,122.5（满龄转段），市场 134,951。

### 第 3 月（外生事件：Central 15–64 岁 +377）

**各 agent 反应**：五家都写到 "recent population increase in the Central district"。MCD-2、MCD-3、MCD-5 "Invest in quality and extend opening hours"（1000 + 2 小时）；MCD-4 品质 + 临时吸引力 0.1；MCD-1 继续促销（这次环境给了 +0.1 吸引力）。

**环境 LLM 反馈**
- 全部批准，理由同文 "aligns with the recent population increase in the Central district"。
- **第三次试图重复施加事件**：Central population_delta 377 → 先被截到 +32，再被"同向迁移禁令"归零，三条校验记录在案。人口精确为 1,255 + 377 = 1,632。
- 人口流：每区 +1 出生，Central +1 死亡。

**结算单摘要**：MCD-2、MCD-5 每天 14 小时，MCD-3、MCD-4 16 小时；全镇市场 134,951 → 147,325（+12,374，新居民全部是 15–64 岁的满权重顾客，所以增幅大于 v0.3.x 的 +10,125）。MCD-5 利润 7,917，MCD-1 6,246，MCD-3 只有 1,174（16 小时、负荷 0.65）。顾客当量 4,122.5 → 4,500.5。

### 第 4 月

**各 agent 反应**：MCD-2、MCD-4、MCD-5 再加 2 小时 + 1000 品质；MCD-3 改为降价 12.5（"recent quality improvements by my competitors"）；MCD-1 继续促销。

**环境 LLM 反馈**：全部批准，理由同文 "does not exceed the limits"。人口流照常。

**结算单摘要**：MCD-4 18 小时（上限），MCD-2、MCD-5 16 小时。利润 MCD-5 6,627，MCD-1 5,662，MCD-2 2,574，MCD-3 2,377，MCD-4 1,686。

### 第 5 月

**各 agent 反应**：MCD-3、MCD-5 再加 2 小时到 18；MCD-1、MCD-2、MCD-4 改为"special promotion"，MCD-2、MCD-4 直接在参数里写 `attractiveness: 0.1`（从公共历史里学到的环境字段）。

**环境 LLM 反馈**：全部批准；促销各 +0.1 吸引力。

**结算单摘要**：MCD-3 18 小时、负荷 0.59、**亏损 386**（工资 13,125 + 投资 1000）；MCD-5 18 小时后利润从 6,627 跌到 4,920；MCD-1 4,812。

### 第 6 月

**各 agent 反应**：MCD-2、MCD-4 还要再加 2 小时；MCD-3 降到 12.0；MCD-5 降到 12.5 + 促销；MCD-1 促销。

**环境 LLM 反馈**：全部批准，包括 MCD-4 的 18 → 20 小时。**引擎拒绝**：MCD-4 "Opening hours would be 20, outside 8..18"，本月无变化。人口流：East +1 工作年龄迁入，Central +2 老人迁入。

**结算单摘要**：MCD-2 18 小时、利润 409；MCD-4 被拒后 1,110；MCD-5 降价后反弹到 8,182；MCD-1 4,258；MCD-3 2,532。

## 整体环境变化

| 项目 | 起点 | 第 6 月末 |
|---|---|---|
| 人口 | 5000（0–4 岁 252 / 5–14 岁 500 / 15–64 岁 3,500 / 65+ 748） | 5407（287 / 501 / 3,867 / 752）：外生 +377，引擎出生 29、死亡 17，环境出生 29、死亡 17、净迁入 6 |
| 可成为顾客的人口 / 顾客当量 | 4,748 / 4,124 | 5,120 / 4,493.5 |
| 市场预算 | 135,033 | 147,096 |
| 营业时长（小时/天） | 全部 12 | MCD-1 每天 14 小时，其余四家 18 小时（上限） |
| 价格 | 全部 13 | MCD-2 12.5、MCD-3 12.0、MCD-5 12.5，MCD-1、MCD-4 13 |
| 品质 | 全部 1.00 | MCD-5 1.05、MCD-2 1.04、MCD-4 1.03、MCD-3 1.02、MCD-1 1.00 |
| 员工 / 声誉 | 7 / 1.000 | 7 / 1.000（延时后无人超载） |
| 现金 | 全部 50,000 | MCD-5 89,424 > MCD-1 79,432 > MCD-2 71,964 > MCD-4 66,857 > MCD-3 62,224 |

五家六个月利润合计 119,901，是所有运行里最低的：营业时长军备竞赛把增量市场吃光了。

## 观察

1. **营业时长杠杆暴露了 7B 商户的另一种从众**：第 1 月三家同时延时，之后看到对手延时就跟进，直到撞上 18 小时的上限。工资随小时线性上涨，吸引力只按 (小时/12)^0.25 上升，结算单里每个月都能看到"工资 +、产能 +、负荷 −、利润 −"的组合，但没有一家据此回调。
2. **"同向迁移禁令"生效**：环境第三次重复施加 +377，这次没有残留（之前两次各残留 +32）。
3. **分年龄段让事件更有分量**：+377 全部是满权重顾客，市场增幅 12,374，而旧模型按人头算只有 10,125。
4. **环境人口流被常态化使用**：每月每区 1 名新生儿、0–1 名死亡，偶尔 1–2 人迁移，全部在上限内；没有一次校验问题（第 3 月除外）。
5. **环境依旧零拒绝、公告五个月逐字相同、理由同文**；商户们把环境效果字段抄进参数的现象再次出现（`attractiveness: 0.1`）。
