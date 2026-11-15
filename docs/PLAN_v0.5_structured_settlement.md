# 计划：结构化单位与月末结构化结算（v0.5，待确认后实施）

日期：2026-11-09。状态：已按用户 2026-11-09 的决定实现（v0.5.0），见 CHANGELOG。原计划如下。基于 v0.4.0（已有日单位、`units` / `operations` 块、`--actions` 手动计划）。

## 0. 目标

1. 环境（小镇）和每家店都有一套**带单位的结构化状态**，字段、单位、取值范围、谁能改、怎么改都写死在 schema 里。
2. 每月结束后**显式输出两部分的结构化结算**：每个字段的"月初值 → 本月变化 → 月末值 → 变化来源"。来源分为：店的计划（经环境批准）、环境冲击、外生事件、引擎动力学（需求分配、声誉、人口自然变动）。
3. 人口按年龄段记录，区分"总人口"和"可成为顾客的人口"；新生儿、死亡、满龄、迁入迁出都作为整数人口流记账，总量守恒可核对。
4. 保持现有分工：环境 LLM 只产出**结构化效果和冲击**（含理由），引擎是唯一写状态的组件并产出结算单。这与指令文件"环境不得直接写入营收、利润、人口"的约束一致。

## 1. 店铺的结构化状态（每店一份）

| 字段 | 单位 | 范围 | 谁能改 | 怎么改 |
|---|---|---|---|---|
| `employees` | 人 | 3..20 | 店计划 → 环境 `employees_delta` | 每月 ±3 以内；招聘需现金 > 10,000；当月即生效并付全月工资 |
| `wage_per_employee_per_day` | 钱/人/日 | 规则常量 50 | 场景覆盖 | 不可由 agent 改（可选扩展：加薪提升留人/产能） |
| `operating_days` | 日/月 | 25 | 场景覆盖 | 固定 |
| `wages` | 钱/月 | 派生 | 引擎 | employees × 日工资 × 营业日 |
| `rent_per_day` → `rent` | 钱/日 → 钱/月 | 88 → 2,200 | 场景覆盖 | 固定 |
| `price` | 钱/份 | 7..25 | 店计划 → 环境 `price` | 当月生效 |
| `service_capacity` | 份/月 | 派生 | 引擎 | employees × 13.2 × 25 |
| `quality` | 指数（1.0 基准） | 1.0..1.4 | 店计划 → 环境 `quality_delta` | ≤ 0.03/月，需投资 ≥ 1,000；永久 |
| `reputation` | 指数 | 0.7..1.3 | 引擎 | 由服务负荷决定（超过产能下滑，回落恢复） |
| `appeal_bonus_this_month` | 指数 | −0.2..0.2 | 环境 `attractiveness_adjustment` | 仅当月 |
| `cash` | 钱 | 可为负 | 引擎 | 月初 + 经营利润 − 投资 |
| `meals_sold` / `revenue` / `variable_cost` / `operating_profit` / `investment` / `net_profit` | 份/月、钱/月 | 派生 | 引擎 | 需求分配与账目 |
| `service_load` | 比率 | ≥ 0 | 引擎 | meals_sold / service_capacity |
| `status` | 枚举 | open / closed | 引擎 | 破产阈值 |

可选扩展（不在本轮）：`opening_hours_per_day`（影响产能与工资）、`seats`、`wage_level`（影响离职/产能）。

## 2. 环境（小镇）的结构化状态

### 2.1 人口按年龄段

每个区维护四个年龄段的整数人口：

| 段 | 年龄 | 初始占比（合成） | 快餐消费权重 | 说明 |
|---|---|---|---|---|
| `age_0_4` | 0–4 | 5% | 0 | 婴幼儿，不是顾客 |
| `age_5_14` | 5–14 | 10% | 0.5 | 随家长消费 |
| `age_15_64` | 15–64 | 70% | 1.0 | 主力顾客 |
| `age_65_plus` | 65+ | 15% | 0.5 | 消费较少 |

- **总人口** = 四段之和（现有的 `population`）。
- **可成为顾客的人口**（`potential_customers`）= 5 岁及以上人口数。
- **顾客当量**（`customer_equivalents`）= Σ 段人口 × 权重。5000 人的小镇 = 250×0 + 500×0.5 + 3500×1 + 750×0.5 = 4,125。
- **区月度快餐预算** = 顾客当量 × `budget_per_customer_equivalent` × 全镇指数 × 区指数。为保持基线市场仍是 135,000，`budget_per_customer_equivalent` = 135,000 / 4,125 ≈ 32.73（原来的"每人 27"退役，改为按顾客当量计）。
- 旧的世界文件（只有标量人口）按默认占比拆成四段加载，和 v0.4.0 的 `with_unit_defaults` 同样处理。

### 2.2 人口流（每区每月，整数人）

| 流 | 方向 | 来源 | 默认月率（合成，可覆盖） | 是否影响顾客 |
|---|---|---|---|---|
| `births` | → age_0_4 | 引擎基线 | 总人口 × 0.1%（≈ 5 人/月/全镇） | 否 |
| `deaths` | age_65_plus（主）/ 其他段（少量）→ 出 | 引擎基线 | 65+ × 0.4%，其他段 × 0.01% | 是（减少） |
| `aging_5` | age_0_4 → age_5_14 | 引擎基线 | 段人口 / 60 | 是（增加 0.5 当量） |
| `aging_15` | age_5_14 → age_15_64 | 引擎基线 | 段人口 / 120 | 是（+0.5 当量） |
| `aging_65` | age_15_64 → age_65_plus | 引擎基线 | 段人口 / 600 | 是（−0.5 当量） |
| `migration_exogenous` | 任一段 | 场景事件 | 事件指定（默认全部进 15–64） | 视段而定 |
| `migration_environment` | 任一段 | 环境 LLM 冲击 | 每区每月 |Δ总人口| ≤ 2%，且不能与当月外生事件同向叠加 | 视段而定 |
| `shock_births` / `shock_deaths` | 环境 LLM 冲击 | 每月 ≤ 基线的 2 倍 | 否 / 是 |

- 小数用逐区逐流的**累积余数**（carry）推进，保证每月移动的是整数人且长期均值正确；给定种子完全确定。
- 守恒检验：每区 Δ总人口 = births − deaths + 迁入 − 迁出；各段 Δ = 对应流之和；全镇 Δ = 各区之和；写进 `conservation_check`。
- 现有 `population_delta`（标量）保留兼容：解释为 15–64 段的迁移。

### 2.3 其他环境字段

| 字段 | 单位 | 改动来源 |
|---|---|---|
| `economic_index`（全镇、分区） | 指数 | 环境宏观 / 区冲击（现有上限） |
| `budget_per_customer_equivalent` | 钱/当量/月 | 规则常量 |
| `market_budget` | 钱/月 | 派生：Σ 区预算 |
| `unallocated_budget` | 钱/月 | 派生 |
| `announcements` | 文本 | 环境 |

## 3. 月末结构化结算单（settlement）

### 3.1 形式

每月 `events.jsonl` 记录新增 `settlement` 块，公共公告 `public_bulletin.settlement` 携带同一份（延续现有"账目公开"政策，若你想只公开部分字段可配置）：

```json
"settlement": {
  "stores": {
    "MCD-1": {
      "employees":  {"unit": "people",      "before": 7,     "delta": 1,      "after": 8,
                     "sources": [{"kind": "plan", "text": "hire one more cook", "approved_by": "environment", "effect": "employees_delta +1"}]},
      "service_capacity": {"unit": "meals/month", "before": 2310, "delta": 330, "after": 2640, "sources": [{"kind": "derived", "from": "employees"}]},
      "price":      {"unit": "money/meal",  "before": 13.0,  "delta": 0,      "after": 13.0,  "sources": []},
      "quality":    {"unit": "index",       "before": 1.00,  "delta": 0.01,   "after": 1.01,  "sources": [{"kind": "plan", "effect": "quality_delta +0.01 (spend 1000)"}]},
      "reputation": {"unit": "index",       "before": 1.000, "delta": -0.043, "after": 0.957, "sources": [{"kind": "engine", "rule": "service_load 1.57 > 1"}]},
      "cash":       {"unit": "money",       "before": 55678, "delta": 4585,   "after": 60263,
                     "sources": [{"kind": "engine", "operating_profit": 5585}, {"kind": "plan", "investment": -1000}]},
      "flows": {"meals_sold": 2052, "revenue": 26670, "variable_cost": 10135, "wages": 10000, "rent": 2200,
                "operating_profit": 5585, "investment": 1000, "net_profit": 4585, "service_load": 0.78}
    }
  },
  "town": {
    "economic_index": {"unit": "index", "before": 1.0, "delta": 0.0, "after": 1.0, "sources": []},
    "districts": {
      "Central": {
        "population": {"unit": "people", "before": 1250, "delta": 376, "after": 1626},
        "by_age": {"age_0_4": {"before": 62, "delta": 2, "after": 64}, "age_5_14": {...}, "age_15_64": {"before": 875, "delta": 375, "after": 1250}, "age_65_plus": {...}},
        "flows": {"births": 1, "deaths": 1, "aging_5": 1, "aging_15": 0, "aging_65": 1,
                  "migration_exogenous": {"age_15_64": 375}, "migration_environment": {}},
        "potential_customers": {"unit": "people", "before": 1188, "delta": 375, "after": 1563},
        "customer_equivalents": {"unit": "customer-equivalents", "before": 1031.3, "delta": 375.5, "after": 1406.8},
        "budget": {"unit": "money/month", "before": 33750, "delta": 12288, "after": 46038}
      }
    },
    "market_budget": {"unit": "money/month", "before": 135000, "delta": 12288, "after": 147288},
    "unallocated_budget": {"unit": "money/month", "value": 0},
    "conservation": {"population_ok": true, "revenue_ok": true}
  }
}
```

### 3.2 输出位置

- `events.jsonl`：`settlement` 块（权威记录）。
- `public_bulletin`：同一份，五家都读到；agent 私有记忆里加入 `my_settlement`（自己那份），这样"我上月招的人到岗了没有"一目了然。
- 新 CSV：`state_deltas.csv`（长表：month, entity, field, unit, before, delta, after, source_kind, source_text）和 `population.csv`（month, district, 年龄段, before, flows…, after）。
- 终端：每月在现有汇总行下方打印两小块（店：人数/价格/品质/声誉/现金的前后值；镇：人口与顾客当量的前后值和流），`--quiet` 时不打印。
- `llm_run_report.py` 和 `REPORT_zh.md`：新增"结构化结算"小节，每月一张店表、一张镇表。

## 4. 环境 LLM 的接口变化

- 裁决 schema 的 `effects` 不变（employees_delta、price、one_off_spend、quality_delta、attractiveness_adjustment），它们本来就是结构化单位；新增可选 `employees_delta_reason` 等不必要。
- `district_shocks[区]` 新增可选 `flows`：`{"births": int, "deaths": int, "migration": {"age_15_64": int, ...}}`，并保留 `population_delta`（兼容）。引擎按 2.2 的上限截断并记录 `validation.issues`。
- 新增硬规则（引擎）：当月有外生人口事件的区，环境不得再施加同向迁移；这是为了解决已出现两次的"重复施加 +375"。
- 提示词：环境提示词补一句"人口流以整数人、分年龄段给出，新生儿不是顾客"；商户提示词补"town report 的 `demographics` 块列出各区各年龄段人口与顾客当量"。两段都只说镇内事实。

## 5. 快照与私有视图的变化

- 公共快照新增 `demographics`：每区四段人口、potential_customers、customer_equivalents、本区预算；`units` 块新增年龄段与权重表、`budget_per_customer_equivalent`。
- `public_history` 每月加 `customer_equivalents` 与 `market_budget`。
- 私有 `operations` 不变，`memory` 新增 `my_settlement`。

## 6. 实施步骤与工作量（估计）

| 阶段 | 内容 | 工作量 |
|---|---|---|
| A | 结算单生成器（店 + 镇，当前标量人口）、`state_deltas.csv`、公告与记忆接入、终端输出、报告小节、测试 | 约 1 天 |
| B | 年龄段人口与基线流（births/deaths/aging，carry 取整）、顾客当量与预算重定义、旧世界文件迁移、守恒测试 | 约 1 天 |
| C | 环境冲击 schema 扩展（分段迁移、生育死亡冲击、同向叠加禁令）、提示词、场景事件分段、`population.csv`、报告 | 约 0.5–1 天 |
| D | 用本地 Qwen 跑两个场景并出报告 | 约 0.5 小时 |

全部完成后版本号 0.5.0；mock 结果会变（市场按顾客当量计算），需重生成 RUN_REPORT.md 并在 CHANGELOG 记录参数。

## 7. 需要你拍板的点

1. 年龄段边界与权重：上面用 0–4 / 5–14 / 15–64 / 65+ 与 0 / 0.5 / 1 / 0.5，是否接受？
2. 新生儿和死亡：由引擎按默认月率**自动**产生（环境只能在上限内加减），还是**只**由环境 LLM 提出？我建议前者，7B 环境逐月"决定几个婴儿出生"不可靠，而且基线动力学让世界即使在环境什么都不做时也会缓慢变化。
3. 结算单是否全部公开给五家店（延续现在的账目公开），还是只公开镇级与各店的价格、人数、品质，隐藏对手现金与利润？
4. 招聘当月生效、付全月工资（现状），还是下月到岗？
5. 是否顺带加 `opening_hours_per_day` 这类新杠杆？我建议本轮不加，先把结算做扎实。
