# 店长角色卡与决策台账：借鉴 AgenTRPG 记忆设计的改造方案（草案，2026-11-25）

参考对象：Spirit-ZeroHeart/AgenTRPG（Agentopia 改造版，提交 da264aa），设计总结 `docs/agentopia-demographic-system-design-revised.html`，源码 `src/agents/summary_memory.py`、`commitments.py`、`src/world/event_prompts.py`。

## 1. 对方设计里值得借鉴的六件事（按我们的语言）

| AgenTRPG 的机制 | 它解决的问题 | 我们现在的对应物 | 差距 |
|---|---|---|---|
| 三权分立：角色自由表达 → 环境只提固定栏位的有界变更 → 程序校验后原子写入 | 角色不能"自说自话"改世界 | 店长计划 → 裁判翻译成效果 → 引擎结算；裁判看不到店长私人笔记 | 已有，结构相同 |
| 五栏工作卡（目标与约束 / 人物关系 / 学到的做法（带来源）/ 计划与未决 / 近期经历），每栏 ≤ 1000 字，每次调用渲染进系统提示 | 记忆有固定位置，不会整段丢失 | 一份 800 字 playbook + 最近 4 条 lesson | playbook 每月整份重写，条目无状态、无来源；没有"对手"栏位 |
| `system_sync` 只读区：程序渲染的官方事实（档案、有效承诺），角色不能改 | 把"我以为"和"世界说"分开 | 月报里有官方账目，但与店长笔记不分区 | 店长笔记可以写"夜间生意稀薄"而旁边没有官方的分时损益 |
| 承诺账本 `CommitmentLedger`：程序从活动结果里自动提取口头承诺，带状态（proposed / confirmed / fulfilled / cancelled / expired），只读投影进卡片 | 承诺不会在整理时被整栏抹掉 | 无 | "暂时保持 06–23"写进 playbook 后 11 个月原样抄，没有到期检验 |
| 收尾两阶段：A 只读反思（拿官方回执）→ B 只整理受影响栏目，附旧文和版本号 | 整理不会从零重写、不会覆盖旧事实 | 一次反思同时写 lesson 和 playbook | 整份 playbook 从零生成 |
| OUTCOME 纪律："对话结束 ≠ 行动完成"，宣称完成必须引用回合；每人只给 −5..5 的有界增量 | 环境不能凭空判定成功 | 裁判只能填固定效果字段；`plan_outcome` 记录状态 | 无"计划里哪些项没有渠道"的结构化回执 |

不借鉴的部分：分钟级日历引擎、CLM 会话编辑、PageRank 社会奖赏、工具调用循环（我们保持 JSON 单轮接口，本地 Qwen 也能用）、词法检索（我们的档案是按月结构化的，直接按月取即可）。

## 2. 我们这边暴露的问题，对应到上表

run2（gpt-6.1-sol + 反思）里：

- 麦当劳 1 月关夜班，手册写"暂时保持 06:00–23:00，看数据再定"，之后每月照抄；关掉的小时在它的分时表里是 0，损失不可见。→ 缺"待验证事项"的账本与到期检验；缺官方的分时损益只读区。
- 12 份反思都把份数下降归因于自己的价格试验，没有一句提到四家对手进了早餐。→ 卡片没有"市场与对手"栏位，公开记录里对手的窗口变化没有落到它的记忆里。
- Chipotle 7 月的施工指路标识被裁判记成"无效果"，店长不知道这项措施没有被执行。→ 缺"计划项 → 执行状态"的回执。
- Chipotle、Shake Shack、CAVA 6 点开门拿到早餐，而现实里它们没有早餐菜单。→ 裁判和引擎没有每家店的能力目录。

## 3. 改造方案（v0.9）

### 3.1 店长工作卡（owner card，私有，五栏）

每栏 ≤ 800 字，每月渲染进店长提示词，替代现在的 `my_notes`：

1. `goals_and_constraints` 目标与约束：经营目标、现金政策、学到的规则（质量投入最低 5,000、月支出上限 60,000、招人现金门槛 50,000 等）。
2. `market_and_rivals` 市场与对手：四家对手的窗口、价格、促销和它的解读；由公开状态报告喂入素材，但由店长自己写。
3. `tested_facts` 验证过的事实：每条写"事实 — 证据月份 — 来源（本店账 / 公开报告 / 简报）"，例如"4 月客单价 12 → 12.5，份数 −10%（本店账 M4）"。
4. `standing_decisions_and_open_questions` 既定做法与待验证事项：店长对决策台账（3.2）的解读和下一步打算。
5. `recent_experiences` 近期经历：最近 3 个月的 lesson，程序自动追加（保底归档），店长不手写。

所有月份的 lesson 和卡片版本保留在 `notes` 档案里（现在已保留），提示词只放卡片。

### 3.2 决策台账（decision ledger，程序维护，只读投影）

每一项被执行的变更自动立项：`{decided_month, kind: window|price|staff|investment|promotion|advertising, what, stated_reason, expected_effect, status, review_by_month, evidence}`。

- 素材来自已有字段：计划的 `reasoning` 和 `expected_effect`，裁判记录的 `effects`，结算的 `plan_outcome`。
- 状态：`provisional`（新决定，默认两个月后复查）→ `kept` / `reversed` / `expired`；计划里裁判无法翻译的项记为 `no_channel`，店长下月能看到"这项没有被执行"。
- 到期项进入反思的必答题：对每一条到期的 provisional 决定，店长必须回答 keep / drop / need_more_data 并给证据；不回答则程序保持 provisional 并再次到期。这是"暂时保持"问题的直接解法。

### 3.3 只读同步区（system_sync，程序渲染）

和卡片一起渲染，店长不能改：

- 当前官方状态：窗口、客单价、员工、质量、现金、各片区认知度。
- 上月分时损益表：每小时份数、收入、在岗人数、工资、水电、变动成本、贡献（引擎已有逐小时份数和在岗人数，只差汇总成钱）。第 1 月没有历史时，用持有基线的第 1 月结算作为"上年同期"。
- 对手的当前窗口和价格（公开信息）。
- 台账中有效和到期的条目。

### 3.4 店铺能力卡（capability card，公开，给裁判和引擎）

每家店档案增加 `capabilities`：可服务的时段（有无早餐菜单）、外送、营业许可的最长小时数、座位或产能、可用渠道。

- 裁判提示词改为"只在该店能力卡范围内翻译计划"：没有早餐菜单的店写"6 点开门抓早餐"，裁判记为需要先做"增加早餐菜单"的投入项（有成本和一个月生效期），而不是直接给早餐客流。
- 引擎按小时分配需求时，早餐时段只分给 `dayparts_served` 含 breakfast 的店；没有早餐能力的店在这些小时只拿到很小的份额（具体比例待定，先用 0.2 做敏感性）。
- 这正是"给环境 LLM 每个人的目录"的做法：裁判对每家店能动什么、不能动什么有一张明细，而不是五家共用一张杠杆清单。

### 3.5 反思改成两阶段

- 阶段 A（只读）：输入本月结算、台账到期项、计划项执行回执；输出 lesson 和"受影响栏目"清单。
- 阶段 B（整理）：只传受影响栏目的旧文和 lesson，输出这些栏目的新文；其余栏目程序原样保留；每栏带版本号，版本不符则拒绝写入。

## 4. 实施顺序、验证和代价

1. 冻结 v0.8.0 的店长、裁判、反思提示词（`prompts/frozen_prompts_v080.json`）。
2. 3.3 分时损益表 + 3.2 台账 + 3.1 卡片 + 3.5 两阶段反思：全部是确定性代码和提示词改动，不动经济规则；`notes` 的检查点结构从 `{playbook, lessons}` 改为 `{card, versions, ledger, lessons}`，旧检查点自动迁移。
3. 3.4 能力卡：档案字段、裁判提示词、逐小时分配一个开关 `dayparts_capability_enabled`，默认关，保证 v0.8 世界重放不变。
4. 验证：先跑 3 个月大模型店长（约 1.5 美元），看麦当劳是否还关夜班、看到分时损益后是否重开、对手是否在没有早餐菜单时仍提前开门；再跑 12 个月 Qwen（免费）看卡片对小模型是否有帮助。
5. 对照设计：同一世界、同一模型、同一随机种子，卡片臂 vs 现有 playbook 臂；只改记忆，不改别的。

## 4b. 实施状态（2026-11-25，v0.9.0）

已实现，全部带开关，默认关闭时 v0.8.0 的提示词、世界和结算逐字节不变（`prompts/frozen_prompts_v080.json`，`test_town_v09.py` 14 项，四套测试共 190 项通过）：

| 方案条目 | 实现 | 位置 |
|---|---|---|
| 3.1 工作卡 | `--memory-mode card`：五栏各 800 字，`recent_experiences` 由程序写入；版本号与历史保留在检查点 `notes` 里 | `town.py` `CARD_SECTIONS`、`empty_card_notes`、`card_view`、`write_card_sections` |
| 3.2 决策台账 | 结算后由程序从记录立项（客单价、人手、窗口、质量投入、促销、广告、揽客；未执行的计划项记 `not_carried_out` 并附裁判理由），两个月后到期，复盘必答 keep / drop / need_more_data，三次不答作废 | `ledger_entries_from_month`、`apply_ledger_review`、`ledger_summary` |
| 3.3 只读同步区 | `system_sync`：官方状态、四家对手现状、台账（有效、到期、上月未执行、上月关闭）；分时损益放在 `operations.last_month_books_by_daypart`，第 1 月给持有预演的参考月 | `system_sync_view`、`daypart_pnl`、`preview_hold_month`、规则 `report_dayparts_pnl` |
| 3.4 能力卡与目录 | 档案 `capabilities`（可服务时段、最长营业小时、外送、座位、备注）；规则 `capability_cards_enabled`：非服务时段只保留 0.2 的吸引力，窗口不超过最长小时；快照带 `catalogue`（每店：格式、现状、可调项与上下限、无渠道事项） | `validate_capabilities`、`capability_hour_factors`、`store_max_daily_hours`、`store_catalogue` |
| 裁判两步走 | 提示词先"可受理性"（逐项对照目录和上限，写进 `check`），再"翻译成效果"；部分不可受理的计划只执行可受理部分；裁判被告知看不到店长私人笔记 | `real_place_env_prompt`、`real_place_adjudication_schema`、`adjudication_json_schema(check=)`、`Decision.environment_check` |
| 3.5 两阶段复盘 | 阶段 A `card_review_prompt`（lesson、台账裁定、受影响栏目）；阶段 B `card_update_prompt`（只重写被点名的栏目） | `_ReflectMixin.reflect(stage=)`、`simulate` 5a/5b |
| 店长提示词 | 说明自己能写什么（工作卡，经复盘）、不能改什么（system_sync、台账、世界），以及目录的含义 | `real_place_role_prompt(memory_mode=)` |

华盛顿档案 `profiles/dc_foggy_dupont_2025.json` 已加能力卡（麦当劳全时段、24 小时；Chipotle 和 CAVA 无早餐、最长 18 / 16 小时；Shake Shack 与达美乐无早餐但含夜间、最长 20 / 18 小时）并打开两个开关。未做：能力投入渠道（"增加早餐菜单"作为有成本、有生效期的投入），留到观察本轮结果之后。

**验证跑（2026-11-25，`outputs/v09_dc/run3_card_3m`，3 个月，1.29 美元）**：没有一家在 10 点前开门；裁判 15 次审核全部可受理并逐项写了 `check`；麦当劳按参考月的分时损益关掉 0–5 点、保留 23 点（0–5 点贡献 −99）；第 3 月 17 条到期台账全部作答并引用账目（14 need_more_data、2 keep、1 drop）；全区 3 个月比同年景持有低 29%，几乎全是第 1 月的集体投入。暴露的漏洞：复盘两阶段没有收到公开状态报告和对手现状，五家的"市场与对手"栏都写"无对手信息"，跑完后已修（`public_status_report`、`competitors_now` 进入两阶段，加测试）。详见该目录的 FULL_REPORT_zh.md 第四部分。

## 4c. 存储结构改造（2026-11-25，v0.9.1）：独立记录，按地址引用

v0.9.0 只借了对方的概念，没有借存储结构：五家店的背景挤在一个档案里，工作卡、台账、教训全塞在 `checkpoint.json` 的 `notes` 里，店长每月只能看到硬塞进提示词的那部分。v0.9.1 按 AgenTRPG 的"每个角色一个目录"改成：

```
outputs/<run>/
  restaurants/<店id>/
    profile.json        背景（brand）、facts、能力卡、经济参数、标定
    card.json           店长看到的工作卡：各栏文本与版本、references 目录、system_sync
    sections/<栏目>.jsonl   持久层，每行一个完整版本
    ledger/decisions.jsonl  决策台账，每行一个完整条目，同一 id 以最后一行为准；条目带 evidence_refs
    lessons/Mxx.md      每月教训
    books/Mxx.json      当月账本行、逐项结算、分时账（M00 = 参考月）
    plans/Mxx.json      计划、裁判决定与 check、结果、复盘裁定、改卡、读取记录
  judge/prompt.txt、judge/Mxx.json   裁判的系统提示、每月收到的包和裁决
  public/status_reports.jsonl、history.jsonl、catalogue.json
```

引用机制：卡片末尾是程序生成的 `references` 目录（profile、非空栏目、最近 10 条教训、最多 13 个月账本、最近 10 份计划、有效或上月关闭的台账条目，各带一行概要）。店长在计划或复盘的 JSON 里写 `"read": [最多 3 个地址]`，引擎把记录附上（`records_read`）再问一次，每次请求最多一轮；只能读自己的记录，地址形式固定，错误地址返回"no such record"。检查点不再存 notes，续跑从文件重建（`RunStore.load_notes`）。v0.9.0 的提示词先冻结在 `prompts/frozen_prompts_v090.json`。

与 AgenTRPG 仍有的差别：对方用函数调用（read_memory / search_memory，不限次数），我们是单轮 JSON 加一轮补读；对方有周/年归档索引和词法检索，我们按月定址就够；对方卡片栏目放不下时只放概要，我们每栏 800 字直接给全文。

**验证跑（2026-11-25，`outputs/v09_dc/run4_card_high_6m`，6 个月，店长与裁判均 high 推理，5.08 美元）**：店长确实用了 `read`，但只读账簿——8 次、17 个地址全是 `books/Mxx`，没有人读台账条目、往月计划、教训或栏目。计划阶段 1 次：麦当劳第 6 月先读 `books/M00`，推算"整夜 −99 不能说明 05:00 那一小时的毛利，估计 325 份对盈亏平衡 263 份"，只重开一小时（结果 329 份、+394）。复盘阶段 7 次，集中在第 3 月台账到期时（三家读 `M00–M02`），读出的数字直接进了裁定证据。55 条裁定 11 keep、40 need_more_data、4 drop；对手栏修复后每月都有对手的价格、窗口、拒客数，且没有人跟进 Shake Shack 的深夜。全区 6 个月 −0.4%（第 1 月 −12.5 万，后五个月每月跑赢持有）。待解决：卡片里"卡片只是意向"的套话占栏目一到两成；need_more_data 仍是默认答案；读取范围窄可能只是因为摘要已经够用，需要一轮"只留地址"的实验来分辨。详见该目录 MY_SUMMARY_zh.md。

**全年跑（2026-12-04，`outputs/v09_dc/run5_card_high_12m`，12 个月，v0.9.2 文本上限，店长与裁判均 high 推理，估算 9.65 美元）**：`read` 11 次、29 个地址，28 个账簿加 1 个台账条目（达美乐第 4 月读 `ledger/D02-1`，第一次有人读台账），全部在复盘阶段，计划阶段 0 次；读取集中在台账到期月（第 3 月四家同读 M00–M02）和裁员前后对账（Shake Shack 第 9、11、12 月）。116 条裁定 29 keep / 72 need_more_data / 15 drop：drop 全部能用账簿反驳（5 笔第 1 月广告、3 次第 1 月招人、6 个被下一步试验取代的价位、1 次裁员）；keep 是赢了的价格步、营业窗口、裁员和两件设备；need_more_data 里 55 条来自 6 个条目（四家店的第 1 月设备"品质在、收益分不出"、Chipotle 的 10 点那一小时、CAVA 的 22–24 点），每月重判、结论不变。卡片第一次支撑了完整的试验循环：一步一测的价格阶梯、第 8 月的反向试验、输了退回并记台账；全区对同年景持有 +14.7%（上半年 −9.7%，下半年 +55.5%）。待解决：台账缺"现有账目无法判定、结案"的出口；开局投入反射更重（11.5 万 + 3.2 万 + 8 人）；goals_and_constraints 四家店全年为空；"Only monthly plans execute changes"套话每张卡都有；具体性检查器退回 53%，全部是把“本月不做广告 / 促销”的否定句误判为未写金额的措施（检查器不识别否定句，待修）。详见该目录 MY_SUMMARY_zh.md。

## 5. 风险

- 卡片越多，提示词越长：五栏 4,000 字加同步区，本地 Qwen3-8B 的上下文够，但要测它能不能按栏目输出 JSON。
- 台账的"必答题"可能让店长机械地写 keep；要在报告里统计每种答案的比例和它引用的证据是否存在。
- 能力卡会减弱"提前开门"这个最大的增益来源，三家跑赢持有的结论会变化，这是预期内的。
