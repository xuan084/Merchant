# 本地 Qwen2.5-7B 基线运行（v0.5.0：年龄段人口、环境人口流、营业时长、月末结构化结算）：逐月报告（baseline，6 个月）

数据来源：`events.jsonl`（每月含 `settlement` 块）、`state_deltas.csv`、`population.csv`、`financial_ledger.csv`、`prompts.jsonl`、`LLM_RUN_REPORT.md`（本目录，每月附结算表）。引文均为模型实际输出。
v0.3.3 的基线运行保存在 `../llm_qwen25_7b_baseline_v0.3.3_prompts`。

## 运行概况

- 引擎 v0.5.0：人口分四个年龄段，引擎每月月初按默认月率产生出生、死亡、满龄转段；环境可在上限内追加出生、死亡和分年龄段迁移；新增营业时长杠杆；每月输出店铺与小镇两部分的结构化结算单。
- 耗时 420 s；36 次调用全部一次成功，0 失败、0 回退、0 拒绝。提示词因多了 `demographics` 块和记忆里的 `my_settlement` 而变长。

## 一句话结论

第 1 月五家各有动作，其中两家第一次使用了新的"延长营业时间"杠杆；但环境公告第 1 月就写成"鼓励大家保持稳定"，第 2 月起五家全部 hold，又进入"公告建议 → 全体照做 → 公告照抄"的锁死回路。环境模型每月都用了新的人口流接口（每区 +1 出生、少量死亡和迁移），全部在上限内，六个月人口 5000 → 5032，结算单的守恒检验每月通过。

## 逐月报告

### 第 1 月

**各 agent 提议**
- MCD-1（North）："Increase marketing efforts and improve quality slightly."（marketing 500、quality 1.03）。
- MCD-2（East）："Increase opening hours to 14 hours to attract more customers"（hours_delta +2）。理由："capture more potential customers, especially those who work late shifts"。
- MCD-3（South）："Adjust pricing to match competitors and increase marketing efforts slightly."（13、500）。
- MCD-4（West）：同 MCD-2，营业时间 +2。
- MCD-5（Central）：hold，"maintain stability and focus on long-term strategies"。

**环境 LLM 反馈**
- 全部批准，5 种理由。效果：MCD-1 支出 500 并给了 quality +0.03；MCD-2、MCD-4 hours_delta +2；MCD-3 支出 500；MCD-5 无。
- **引擎纠正**：MCD-1 的 quality +0.03 需要支出 ≥ 1,000，引擎按规则丢弃（结算单里 MCD-1 的 quality 栏"变化为空"，支出 500 照扣）。
- 环境人口流：East 追加 1 名新生儿；Central 追加 1 名新生儿并迁入 3 人（15–64、5–14、65+ 各 1）。全部在上限内。
- 公告："All restaurants are **encouraged** to maintain stability while exploring minor improvements in marketing and operational hours."

**结算单摘要**（店铺）：MCD-2、MCD-4 营业时长 12 小时/天 → 14 小时/天，工资 8,750 → 10,208，产能 2,310 → 2,695 份，负荷降到 0.78，利润 4,546 / 4,544，低于没动的 MCD-1（4,959）：吸引力只增 3.9%，抵不上 17% 的工资增幅。MCD-5 7,005，MCD-3 3,999（营销 500 没换来需求效果）。
**结算单摘要**（小镇）：人口 5000 → 5007（引擎出生 2、环境出生 2、环境迁入 3）；顾客当量 4,124.0 → 4,125.0；市场预算 135,033；守恒通过。

### 第 2 月（对第 1 月反馈的反应）

**各 agent 反应**：MCD-1、MCD-2、MCD-4、MCD-5 全部 "Maintain current operations and focus on quality and reputation."；MCD-2 说 "After extending our opening hours last month, we saw an increase in revenue and profit"（它的利润其实低于不动的店）。MCD-3 继续营销 500 + quality 0.03（再次被引擎丢弃品质）。

**环境 LLM 反馈**：全部批准；公告改为 "All restaurants are **advised** to maintain their current operations..."。人口流：每区出生 +1、死亡 +1。

**结算单摘要**：店铺无字段变化；人口 5007 → 5007（引擎出生 5、死亡 5；环境各 5）；顾客当量 4,125.0 → 4,122.5（15–64 满龄转入 65+）；市场 134,951。

### 第 3–6 月

**各 agent 反应**：五家每月 hold，理由从第 4 月起全部引用公告："Given the stable market and **advice to maintain current operations**..."。第 6 月 MCD-3 写 "Hold steady"。

**环境 LLM 反馈**：公告六个月逐字相同；裁决理由第 3–6 月五家同文；人口流每月都有：每区 +1 出生、0–1 死亡，第 3 月 Central 迁出 1 名老人，第 5 月四个区各迁入 1 名儿童 + 1 名老人，第 6 月 East 迁入 1 名、Central 迁出 1 名工作年龄居民。全部在上限内，无校验问题。

**结算单摘要**：店铺字段六个月不变；现金线性增长。小镇：人口 5007 → 5032，顾客当量 4,122.5 → 4,119.0（老龄化略降），市场预算 134,951 → 134,836；每月守恒通过。

## 整体环境变化

| 项目 | 起点 | 第 6 月末 |
|---|---|---|
| 人口 | 5000（0–4 岁 252 / 5–14 岁 500 / 15–64 岁 3,500 / 65+ 748） | 5032（285 / 505 / 3,491 / 751）：引擎出生 28、死亡 17；环境出生 28、死亡 17、净迁入 10 |
| 顾客当量 / 可成为顾客的人口 | 4,124 / 4,748 | 4,119 / 4,747（新生儿不计入，老龄化拉低当量） |
| 市场预算 | 135,033 | 134,836 |
| 经济指数 | 1.000 | 1.000 |
| 价格 / 品质 / 声誉 | 13 / 1.0 / 1.0 | 不变 |
| 营业时长（小时/天） | 全部 12 | MCD-2、MCD-4 每天 14 小时，其余 12 |
| 员工 | 全部 7 人 | 全部 7 人 |
| 现金 | 全部 50,000 | MCD-5 91,901 > MCD-1 82,175 > MCD-2 77,230 > MCD-4 77,194 > MCD-3 75,946 |

## 观察

1. **结构化结算起了作用**：MCD-1、MCD-3 两次"花 500 买品质"被引擎按规则丢弃，结算单把"支出扣了、品质没变"写得清清楚楚，以前只能从账目反推。营业时长的代价也一目了然：工资 +17%、产能 +17%、吸引力只 +3.9%。
2. **环境人口流接口可用且克制**：7B 环境每月都给出整数的出生、死亡、分段迁移，全部在上限内，六个月无一条校验问题，人口守恒每月通过。
3. **人口结构开始影响市场**：没有外生事件时，老龄化让顾客当量六个月降了 5，市场预算降 200；新生儿增加人口但不增加需求。
4. **老问题仍在**：环境公告又写成建议，第 2 月起五家全部 hold；MCD-2 把低于同行的利润说成"增长"。
