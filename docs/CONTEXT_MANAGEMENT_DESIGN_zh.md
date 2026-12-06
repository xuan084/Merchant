# 上下文管理设计（v0.10 提案，2026-12-04）：两个 LLM 都只拿目录，自己决定读什么

状态：提案，未实施。实施前先冻结 v0.9.2 的全部提示词文本（prompts/frozen_prompts_v092.json）。

## 1. 为什么要做

现在每月给裁判和店长的消息都是"把所有可能用到的东西一次塞进去"。run4（5 家店、6 个月、`outputs/v09_dc/run4_card_high_6m`）的实测：

| | 第 1 月输入 | 第 6 月输入 | 每月增长 | 每家店的份额（估） |
|---|---|---|---|---|
| 裁判 | 12.4k token | 16.9k token | +0.9k | ≈1.6k token |
| 店长（麦当劳，计划调用） | 13.4k token | 27.2k token | +2.8k | 共享快照 ≈ 每家店 1.2k |

第 6 月裁判消息 44.6k 字符的构成：`snapshot.stores` 全量 9.4k、`public_history`（五家店近 6 个月）12.2k、`catalogue` 4.6k、`units` 规则说明 3.0k、`demographics` 2.8k、`briefing` 2.3k、五份 `proposals` 5.3k。

第 6 月店长消息 78.2k 字符的构成：同一份 `snapshot` 37.0k（店长和裁判拿的是同一个快照）；`private` 41.1k，其中 `store.recent_history` 6.3k、`store.month_report` 3.3k、`store.operations`（分时账）3.7k、`my_brand` 3.3k、`memory`（旧式教训列表，内容与工作卡和引用目录重复）10.0k、`working_card` 6.7k、`system_sync` 6.2k（台账 4.4k）。

按店数外推：裁判 20 家店约 45k token，50 家店超过 100k；店长也一样，因为快照里有全部店的状态和历史。`--history-months 6` 已经把历史窗口封顶，但店数这一维没有封顶。

## 2. 原则

1. 每个 LLM 的固定输入 = 系统提示 + 当月的新信息 + 一张目录。目录每行一条，给地址和一行概要，不给正文。
2. 正文都是文件，按地址读。店长已有这套机制（v0.9.1 `read`，最多 3 个地址，一轮补读）；裁判照同样的机制加上。
3. 可受理性审核所需的硬信息（能力卡、限额、现金、人手、当前窗口）必须在目录行里，不依赖读取。读取只影响"翻译成效果"和"年景判断"的质量。
4. 默认关闭（`--context-mode full`），v0.9.2 运行逐字不变；`--context-mode lean` 打开新行为。

## 3. 文件层（RunStore 扩展）

```
outputs/<run>/
  restaurants/<id>/
    profile.json、card.json、sections/、ledger/、lessons/、books/、plans/      （已有）
    official.jsonl        新增：记账员每月一行的官方记录（设置、结果、公开摘要、拒客数）
  public/
    catalogue.json、status_reports.jsonl、history.jsonl                        （已有）
    area/Mxx.json         新增：裁判当月裁定的区域条件（乘数、成本指数、公告），一月一个文件
  judge/
    prompt.txt、Mxx.json                                                        （已有）
    notes.md              新增：裁判自己的跨月备忘（裁决 JSON 里可写 notes 字段，下月目录里给地址）
  world/
    demographics.json、units.json、limits.json   新增：不变的规则说明，从每月消息里移出，只给地址
```

`official.jsonl` 取代快照里的 `stores` 全量和 `public_history` 的店级部分；`area/Mxx.json` 取代 `public_history` 的区域部分。

## 4. 裁判：目录 + 动作，先决定读什么

每月输入（lean 模式）：

- 系统提示（现有两步审核文本，加一段读取说明）。
- 当月简报、片区表（五行）。
- 目录：每家店一行——业态与能力卡摘要、当前设置（价、人手、窗口、现金、品质、口碑）、上月结果一行（份数、收入、净利、拒客）、上月动作一句、可读地址（`restaurants/<id>/official`、`plans/Mxx`、`profile`）。
- 当月全部动作：`action`、`parameters`、`reasoning`。
- 可读的区域地址：`public/area/Mxx`、`public/status_reports/Mxx`、`judge/Mxx`（自己上月的裁决）、`judge/notes`、`world/*`。

输出二选一（和店长一样）：

- `{"read": [最多 READ_MAX_JUDGE 个地址], "why": "一句"}` → 引擎附上记录，再问一次，第二次必须给裁决；
- 或直接给现有的裁决 JSON（check、reason、effects、macro、district、cost_index、public_explanation，可选 notes）。

`READ_MAX_JUDGE` 默认 10（店数多时按 2 × 店数封顶）。读取记录写进 `events[month].judge_reads`、`judge/Mxx.json` 和 prompts.jsonl（`read_round`）。

## 5. 店长：精简固定输入，扩大可读范围

card 模式下去掉与文件重复的部分（第 6 月麦当劳的数字）：

| 去掉 | 字符 | 替代 |
|---|---|---|
| `private.memory` 旧式教训列表 | 10.0k | 工作卡 recent_experiences + 目录 lessons/Mxx |
| `snapshot.stores` 全量 | 9.4k | 目录（已含对手当前状态） |
| `snapshot.public_history` | 12.2k | 可读 `public/area/Mxx`、对手的 `restaurants/<id>/official` |
| `snapshot.demographics`、`units` | 5.8k | 可读 `world/*` |
| `private.store.recent_history` | 6.3k | 目录 plans/Mxx、books/Mxx |

保留：自己上月的 `month_report` 与 `operations`（分时账）、工作卡、system_sync、当月公告与简报、能力目录。预计第 6 月从 78k 字符降到约 33k（约 12k token），之后不随月份增长（台账除外）。读取白名单扩展：可读对手的 `official`（公开信息）和 `public/area/Mxx`；上限仍是 3，可配。

## 6. 规模化的第二阶段（店数 > 10 时再做，文件层已为此准备）

裁判拆成两类调用：区域裁决（一月一次：乘数、成本指数、公告）和逐店裁决（每店一次或每 5 店一批：可受理 + 翻译），可并行，每批只读自己的文件。`--judge-mode area_then_batches`。一致性由区域裁决先行保证。

## 7. 风险与对策

- 裁判少读导致翻译变差（例如不知道上月已买过同一设备）。对策：目录行里给"上月动作"一句；系统提示写明"不读就按目录判"；统计它读了什么、漏了什么。
- 多一轮调用：裁判调用次数最多翻倍，但每次 token 更少；按 run4 价格估计裁判月费用从 0.064 美元变为 0.07–0.09 美元。店长不变（已有补读轮）。
- 提示词改动：先冻结 v0.9.2 文本；旧运行的 checkpoint 仍可 resume（memory 块带版本号）。
- 行为变化：裁判和店长看到的东西少了，裁决和计划可能不同。用同种子 3 个月 low 推理做新旧对照（约 1.5–2 美元），比较 token、check/effects 的一致性、费用，再决定默认值。

## 8. 实施顺序

1. 冻结 v0.9.2 提示词；`--context-mode`、`--judge-reads` 开关；文件层（official.jsonl、area/Mxx.json、world/*、judge/notes.md）。
2. 裁判读取轮：schema 二选一、地址白名单、`_requested_reads` 复用、mock 裁判覆盖读与不读两条路径、测试。
3. 店长精简与白名单扩展、测试（full 模式逐字不变的测试保留）。
4. 工具：card_run_stats 加裁判读取统计；report 生成器显示裁判读了什么。
5. 对照跑 3 个月（新旧各一次），然后 12 个月。

与 AgenTRPG 的对应：这就是它 god/engine 侧的 read_memory 模式；我们仍是单轮 JSON 加一轮补读，不用函数调用，因为本地 Qwen 也要能跑。
