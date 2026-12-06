# 项目交接（2026-12-07，town.py 0.9.2）

给从 GitHub 接手这个仓库的 agent 或工程师。读完本文应当知道：项目要做什么、现在到哪一步、每个文件是什么、怎么跑、历史实验各在哪、用户定下的规则是什么、下一步等谁决定。本文只写事实和路径，不重复各文档的正文。

## 0. 阅读顺序

1. 本文（现状与地图）。
2. `CLAUDE.md`（工作规则的浓缩版，所有 agent 都要遵守；`AGENTS.md` 指向它）。
3. `docs/PROJECT_GOAL_zh.md`（宏观目标、能力维度表、四阶段路线、ACL 定位）。
4. `README.md`（架构、消息协议、经济规则、CLI、输出结构；顶部引用块是 0.7 到 0.9.2 的版本摘要）。
5. `CHANGELOG.md`（0.2.0 到 0.9.2 每个版本改了什么、为什么；每次实验的结论也记在对应版本下）。
6. `docs/REAL_PLACE_DC_2025_zh.md`（当前使用的真实地点世界：华盛顿特区 Foggy Bottom 至 Dupont Circle，五家真实快餐店，2025 年逐月简报；6a 到 6g 是 v0.8 到 v0.9 每轮运行的记录）。
7. `docs/MEMORY_CARD_DESIGN_zh.md`（v0.9 工作卡、决策台账、能力目录的设计与每轮运行的观察）。
8. `docs/CONTEXT_MANAGEMENT_DESIGN_zh.md`（v0.10 提案，未实施，等用户批准）。
9. `PROJECT_HANDOFF_zh.md`（2026-11-15 写的全书式交接，覆盖到 0.6.12：世界规则、每月流程、可见性、v0.3 到 v0.6 全部结果、当时的全部提示词原文和真实消息样本。0.7 以后的内容以本文和 CHANGELOG 为准）。
10. `docs/CODEX_INSTRUCTION_Mini_Merchant_Town_20261106.md`（用户最初的任务书，项目的边界和完成标准由它定）。
11. 最近一轮实验的报告：`outputs/v09_dc/run5_card_high_12m/MY_SUMMARY_zh.md`，然后 `FULL_REPORT_zh.md`。

## 1. 这个项目是什么

- **宏观目标**：做出能辅助商业决策的 LLM。小镇沙盒是测量仪，不是产品。
- **当前阶段**：能力测试。把 LLM 放进有真实对手、真实账本、真实约束的经营环境，看它的语言能力有多少变成有效决策、损失发生在哪一步。
- **沙盒结构**：五个餐厅店长 agent（各自一个 LLM 调用，互相看不到当月提案）+ 一个环境模型（"裁判"，另一个 LLM，统一读五份提案，定当月年景乘数、成本指数、每份计划可否受理并翻译成引擎参数）+ 一个确定性的 `WorldEngine`（唯一能改世界状态的东西：需求分配、结算、人口、口碑、台账）。每月：冻结快照 → 五家独立提案 → 裁判统一裁决 → 引擎结算 → 公告广播 → 店长复盘写卡。
- **当前世界**：真实地点模式（v0.8.0 起）。麦当劳 1916 M St NW、Chipotle 2000 Pennsylvania Ave NW、Shake Shack 1216 18th St NW、CAVA 1222 Connecticut Ave NW、达美乐 2029 K St NW。起点数字来自各连锁 2024 财年披露（`profiles/dc_foggy_dupont_2025.json`，来源表在 `data/real_place_dc_2025/` 和 FULL_REPORT 的 1.5 节）。裁判每月读一份 2025 年真实宏观与本地简报（`scenarios/dc_2025.json`）。
- **当前记忆机制**：v0.9 工作卡（`--memory-mode card`，借鉴 AgenTRPG / Agentopia）：每家店四个自写栏目 + 记账员写的 recent_experiences 与 system_sync + 引擎建条、店长裁定的决策台账 + 按地址 `read` 自己的记录（最多 3 个地址）。谁写卡上哪一块，见 `docs/MEMORY_CARD_DESIGN_zh.md` 和 CHANGELOG 0.9.0 / 0.9.1。
- **评价标尺**：同年景持有基线（`hold_same_conditions.py`：同一轮裁判定下的乘数下，五家按兵不动）。早期还有 hold / random / heuristic / oracle / oracle_solo 五条确定性基线和"相对 oracle 的可得收益"。

## 2. 现状快照（2026-12-07）

| 项 | 状态 |
|---|---|
| 代码版本 | `town.py` VERSION 0.9.2（2026-11-27） |
| 测试 | `python -m unittest discover -p "test_*.py"` → 194 OK（2026-12-04 最后一次） |
| git | 本次推送前只有一个提交 v0.7.0（b26b27e，2026-11-15）；0.7.1 到 0.9.2 的全部改动和 v0.7 以后的全部实验输出在 2026-12-07 的提交里一次进入 |
| 最近一轮实验 | `outputs/v09_dc/run5_card_high_12m`：12 个月，店长与裁判都是 gpt-6.1-sol（reasoning effort high），235 次调用零失败，2 小时 7 分，按牌价估算 9.65 美元。全区净利 2,447,291 对同年景持有 2,134,387（+14.7%；上半年 −9.7%，下半年 +55.5%）。结论和两条引擎属性警告见该目录 MY_SUMMARY_zh.md 4.8 |
| 付费调用累计 | OpenRouter 约 15.2 美元（v0.7 到 run4，含用户明示批准超出 5 美元开发上限的大模型运行）+ modelhub 估算约 9.9 美元（run5 9.65 + 中止启动 0.23；该 hub 不回报实际扣费） |
| 当前接口 | 裁判与店长都走 `https://modelhub.renlab.ai/v1`（OpenAI 兼容 hub），模型 id 必须写 `openai/gpt-6.1-sol`，必须传 `--env-api chat_reasoning`（见第 6 节） |
| 本地模型 | Qwen3-8B 通过 `local_qwen_server.py` 在 127.0.0.1:8008 提供（RTX 4090，24 GB）；v0.8 run1 及之前的店长都是它 |

## 3. 代码地图

单文件引擎加一组独立工具脚本，全部标准库（绘图脚本用 matplotlib）。

| 文件 | 作用 |
|---|---|
| `town.py`（约 7,400 行） | 一切：`DEFAULT_RULES`、文本上限常量（第 56 到 60 行：VERSION、`ACTION_TEXT_MAX` 1000、`EVIDENCE_TEXT_MAX` 600、`LEDGER_TEXT_MAX` 500）、数据类 `Proposal` / `Decision` / `Adjudication`、`WorldEngine`（约 2821 行起）、两个 API 客户端 `OpenAICompatible`（chat、chat_reasoning）与 `OpenAIResponses`、`MockRestaurantLLM` / `MockEnvironmentLLM`、`PolicyRestaurant`（hold / random / heuristic / oracle / oracle_solo）、v0.9 卡片与台账（约 4918 行起：`CARD_SECTIONS`、`apply_ledger_review`、`system_sync_view`）、`RunStore`（约 5266 行起，每店记录目录）、`RestaurantAgent`、`EnvironmentAgent` / `RuleEnvironment`、所有提示词常量、CLI（`main`） |
| `test_town.py`、`test_town_v07.py`、`test_town_v08.py`、`test_town_v09.py` | 110 + 52 + 14 + 18 个测试。v07 起每个版本一个文件；重放保护测试在里面（已保存世界必须逐字重放） |
| `hold_same_conditions.py RUN_DIR` | 同年景持有基线：用该轮裁判记录的乘数重放五家按兵不动，写 `hold_same_conditions.json / _ledger.csv / _totals.json` |
| `hold_replay.py` | 旧版全持有重放（v0.6.8，用于 Qwen3 矩阵） |
| `v07_full_report.py RUN_DIR --translations translations_zh.json --hold hold_same_conditions.json --summary MY_SUMMARY_zh.md` | 用户批准版式的完整中文报告 `FULL_REPORT_zh.md`（背景、每月两张表、全年矩阵、我的总结） |
| `report_texts.py RUN_DIR` | 把报告要渲染的全部英文文本收成 `translations_todo.json`；翻译后存成 `translations_zh.json`（动作、理由、复盘三组 en→zh） |
| `v07_month_report.py` | 逐月中文报告（v0.7.1，较旧） |
| `card_run_stats.py RUN_DIR` | 卡片模式统计：read 次数与地址、台账裁定、改写的栏目、可受理检查、费用 → `card_run_stats.md` |
| `plot_monthly_pnl.py RUN_DIR` | 每店月收入与经营成本对 2024 财报水平 → `monthly_pnl_vs_real.png/csv` |
| `plot_profit_vs_hold.py RUN_DIR` | 每店当月净利对同年景持有，月份下标当月动作，第六格为全区差额与累计 → `profit_vs_hold.png/csv`（超过 8 个月自动两列） |
| `check_llm_connections.py` | 不开跑先验证两个端点可用、模型名正确、密钥来源变量名（不打印密钥） |
| `calibrate_real.py` | 真实地点世界标定（第 1 月持有 = 2024 财报月均收入，误差 0.1% 内） |
| `calibrate_v07.py`、`competition_diagnostics.py`、`personality_metrics.py` | v0.7 合成世界的标定与诊断 |
| `eval_mapper.py` + `eval/mapper_cases.json` | 裁判"语言→效果"映射评测，73 例；`eval/` 下是各模型的评测结果 |
| `run_experiments.py`、`run_evolution.py`、`run_generations.py`、`evolution_metrics.py`、`evolution_config*.json` | v0.6 的矩阵运行器、行为指标、跨代继承；`RUN_REPORT.md` 由 `run_experiments.py` 生成（2026-11-11 的旧版） |
| `decision_value.py`、`attainable_gain.py` | 反事实决策价值、相对 oracle 的每店可得收益 |
| `llm_run_report.py`、`show_prompts.py` | 旧版运行报告；按快照哈希重建并冻结提示词（`--freeze`） |
| `local_qwen_server.py` | 本地 HF 模型的 /v1/chat/completions 服务（Qwen2.5-7B / Qwen3-8B，支持按请求开关思考） |
| `my_plans.json`、`examples/manual_plans_example.json` | `--actions` 手工月度计划格式 |

## 4. 数据与配置地图

| 路径 | 内容 |
|---|---|
| `profiles/dc_foggy_dupont_2025.json` | 当前世界：五家真实店的资料、起点数字、能力卡（capabilities）、分时规则、区位租金系数、标定依据 |
| `profiles/restaurants_v07.json`、`restaurants_homogeneous_v07.json`、`owners_v07.json` | v0.7 合成世界：五个虚构汉堡连锁、同质版本、五个店长人格 |
| `scenarios/dc_2025.json` | 2025 年 1 到 12 月给裁判的真实简报（物价、就业、天气、校历、WorldPride、联邦停摆等） |
| `scenarios/baseline.json`、`central_population_boost.json`、`v07_*.json` | 旧剧本 |
| `data/real_place_dc_2025/` | 候选地点与 DC 的背景资料、2024 财年单店经济、2025 逐月宏观、门店与片区；`filings/` 有麦当劳 2024 FDD Item 19 的 PDF |
| `prompts/frozen_prompts_v0612/v071/v072/v080/v090.json` | 每个版本改提示词前冻结的旧提示词原文（规则：改之前先冻结；v0.9.2 没改提示词，所以没有 v092） |
| `docs/` | 上面阅读顺序里的设计文档，加 v0.7 的世界设计、竞争标定、人格设计、环境 API、实验计划、财务 KPI 参考、验证报告，和 v0.5 / v0.6 的计划 |
| `archive/` | 2026-12-07 从仓库旁边收进来的历史件：原始 v0.1 原型及其 mock 输出、原始压缩包、v0.1 到 0.2/0.3 的 diff、v0.5.0 时整个目录的快照 zip；索引在 `archive/README.md` |

## 5. 实验输出目录总表（`outputs/`，约 660 MB，全部保留）

每个运行目录都有 `run_metadata.json`（命令行原文、版本、模型、费用估算）、`events.jsonl`（每月提案、裁决、执行、结算、简报、复盘，一行一个月）、`financial_ledger.csv`、`snapshots.jsonl`、`prompts.jsonl`（发给模型的完整消息和原始回复）、`summary.json`。卡片模式还有 `restaurants/<店号>/`、`judge/`、`public/`、`messages/`。店号 MCD-1 到 MCD-5 在 DC 世界对应 麦当劳、Chipotle、Shake Shack、CAVA、达美乐。

| 目录 | 版本 | 是什么 | 报告 |
|---|---|---|---|
| `_original_v0.1_mock` | 0.1 | 原始备份，不删 | |
| `baseline`、`baseline_llm_env`、`baseline_rule_env`、`central_population_boost` | 0.6.7 | mock 6 个月，三种环境接口的管道验证 | |
| `llm_qwen25_7b_*`（6 个） | 0.3.3 / 0.5.0 / 0.5.1 | 最早的真实模型轮，Qwen2.5-7B，6 个月 | REPORT_zh.md |
| `steer` | 0.5.2 | 逐月 `--resume` 手工操控 4 个月 | |
| `v060_smoke_hidden`、`v063_smoke_told` | 0.6.0 / 0.6.3 | 冒烟 | |
| `pilot` | 0.6.1 | Qwen2.5-7B 试点：hidden / told / told+reflection | REPORT_zh.md |
| `evolution` | 0.6.3 | 确定性基线 24 个月 × 5 种子（hold / random / heuristic） | EVOLUTION_REPORT.md |
| `evolution_qwen3_12m` | 0.6.5 到 0.6.7 | 正式 9 轮矩阵：Qwen3-8B，A hidden / B hidden+reflection / C told+reflection × 种子 1 到 3 × 12 个月，加基线 | REPORT_zh.md、FAIR_BASELINE.md、ATTAINABLE_GAIN.md |
| `evolution_qwen3_12m_attempt1_oom` | 0.6.4 | 第一次矩阵，显存溢出失败，CHANGELOG 0.6.5 注明保留为记录 | |
| `evolution_qwen3_12m_think` | 0.6.9 | Qwen3-8B 开思考、温度 0.7 的单轮 | REPORT_zh.md |
| `oracle_12m`、`oracle_12m_uncapped_v0611` | 0.6.12 / 0.6.11 | 全知 oracle 基线，有 / 无服务产能上限 | REPORT_zh.md |
| `v07_baselines`、`_v071`、`_v072` | 0.7.0 / 0.7.1 / 0.7.2 | v0.7 合成世界的五条基线标定 | BASELINES.md、CALIBRATION.md |
| `v07_competition_diagnostics` | 0.7.0 | 竞争诊断 | COMPETITION_DIAGNOSTICS.md |
| `v07_smoke` | 0.7.0 到 0.7.2 | 在线运行：Qwen3-8B 店长 + gpt-6.1-sol 裁判。`joint_12m`、`joint_12m_v2`（具体性检查器修正后）、`dayparts_12m`（分时营业）、`dayparts_2m(_v2)`、`joint_2m`、`qwen_owners_ruleenv_1m`，加裁判映射评测 | FULL_REPORT_zh.md、MY_SUMMARY_zh.md |
| `v08_smoke/dc_2m` | 0.8.0 | DC 世界 2 个月冒烟 | FULL_REPORT_zh.md |
| `v08_dc/run1` | 0.8.0 | DC 12 个月，Qwen3-8B 店长，看简报，无人格：+714,888 对同年景持有 2,354,877 | FULL_REPORT_zh.md、MY_SUMMARY_zh.md |
| `v08_dc/run2_bigmodel_reflection` | 0.8.0 | DC 12 个月，gpt-6.1-sol 店长 + 反思：2,331,824 对持有 2,569,842（−9%） | 同上 |
| `v08_dc/smoke_bigmodel_1m`、`v08_dc_calibration` | 0.8.0 | 大模型 1 个月冒烟；标定 | CALIBRATION.md |
| `v09_dc/run3_card_3m` | 0.9.0 | 卡片模式 3 个月：−29% 对持有，几乎全是第 1 月开局投入 | FULL_REPORT_zh.md、MY_SUMMARY_zh.md |
| `v09_dc/smoke_read_1m` | 0.9.1 | 1 个月，验证 `read` 机制（第 1 月没人用，因为能读的都已内联） | |
| `v09_dc/run4_card_high_6m` | 0.9.1 | 6 个月，店长与裁判 high 推理：−0.4% 对持有，第 1 月 −124,867 后逐月领先 | FULL_REPORT_zh.md、MY_SUMMARY_zh.md、card_run_stats.md |
| `v09_dc/run5_card_high_12m` | 0.9.2 | 12 个月，同上配置：+14.7% 对持有（见第 2 节）。附 `monthly_digest_zh.txt`（逐月裁判公告与每店数字） | 同上 |
| `v09_dc/run5_card_high_12m_aborted_402`、`_aborted_400` | 0.9.2 | run5 的两次中止启动（OpenRouter 余额不足 / 裁判没走推理接口），保留 | |
| `v09_dc/connection_check_2026-12-04.json`、`v07_smoke/connection_check.json` | | 端点连接检查记录，只含变量名不含密钥 | |

每轮在线运行后的固定流水线（用户要求）：`hold_same_conditions.py` → `card_run_stats.py`（卡片模式）→ `plot_monthly_pnl.py` → `plot_profit_vs_hold.py` → `report_texts.py` 产出待翻译文本 → 翻译成 `translations_zh.json`（run4、run5 用了子 agent 分块翻译并核对键集和数字）→ `v07_full_report.py` → 手写 `MY_SUMMARY_zh.md`（含逐月四项表：提案 / 环境反馈 / 下月反应 / 环境变化）→ 对话里给四部分中文汇报 → 写进 `docs/REAL_PLACE_DC_2025_zh.md` 对应小节、`docs/MEMORY_CARD_DESIGN_zh.md`、`CHANGELOG.md`。

## 6. 怎么跑

```bash
# 测试（pytest 没装，用 unittest）
python -m unittest discover -p "test_*.py"

# mock 模式（不用密钥，确定性；mock 结果只验证管道，不是模型表现）
python town.py --mode mock --months 6 --seed 1 --output-dir outputs/mock_trial

# 同年景持有基线、统计、图、报告（对一个已完成的运行目录）
python hold_same_conditions.py outputs/v09_dc/run5_card_high_12m
python card_run_stats.py      outputs/v09_dc/run5_card_high_12m
python plot_monthly_pnl.py    outputs/v09_dc/run5_card_high_12m
python plot_profit_vs_hold.py outputs/v09_dc/run5_card_high_12m
python report_texts.py        outputs/v09_dc/run5_card_high_12m        # -> translations_todo.json，翻译后另存 translations_zh.json
python v07_full_report.py     outputs/v09_dc/run5_card_high_12m --translations outputs/v09_dc/run5_card_high_12m/translations_zh.json --hold outputs/v09_dc/run5_card_high_12m/hold_same_conditions.json --summary outputs/v09_dc/run5_card_high_12m/MY_SUMMARY_zh.md

# 连接检查（先于任何付费运行）
python check_llm_connections.py --skip-role --env-model openai/gpt-6.1-sol
```

run5 的原始命令（`run_metadata.json` 的 `command` 字段原文，换目录和月数即可复用）：

```bash
python town.py --mode llm --months 12 --seed 1 \
  --role-model openai/gpt-6.1-sol --role-base-url https://modelhub.renlab.ai/v1 --role-api chat_reasoning \
  --role-reasoning-effort high --role-max-tokens 16000 --role-budget-usd 20.0 --allow-remote-role --json-mode \
  --env-model openai/gpt-6.1-sol --env-api chat_reasoning --env-reasoning-effort high --env-max-output-tokens 16000 \
  --env-fallback abort --role-fallback abort --reflection --memory-mode card \
  --restaurant-profiles profiles/dc_foggy_dupont_2025.json --scenario scenarios/dc_2025.json \
  --brand-stories --plan-detail specific --history-months 6 --output-dir outputs/v09_dc/run5_card_high_12m
```

密钥与端点的约定：

- 裁判端点：环境变量 `ENV_API_KEY`、`ENV_BASE_URL`、`ENV_MODEL`。店长端点：`ROLE_BASE_URL`、`ROLE_API_KEY`（店长与裁判同一 host 时共用 `ENV_API_KEY`）。更早的 `OPENAI_API_KEY` / `OPENAI_BASE_URL` 仍被 README 第 6 节的旧命令引用。
- 密钥只放在 Windows 用户环境变量里。`town.env_var(name)` 在进程环境缺失时读保存的用户变量，返回 `(value, source)` 二元组：永远不要打印第一个元素（2026-11-19 发生过一次误打印，用户随后轮换了密钥）。
- modelhub.renlab.ai 的三条坑：模型 id 必须是 `openai/gpt-6.1-sol`（裸名不存在）；必须显式传 `--env-api chat_reasoning`（自动规则只对 openrouter.ai 选它，普通 chat 客户端的 `max_tokens` 会被 gpt-6.1-sol 以 HTTP 400 拒绝，run5 第二次启动就死在这里）；hub 不回报计费，预算与费用都靠 `MODEL_PRICES_PER_M` 牌价估算（run4 时估算比 OpenRouter 实际账单低约 15%）。
- 如果 VS Code 进程环境里还残留旧的 OpenRouter 变量，进程环境优先于保存的用户变量，用 `env -u ENV_API_KEY -u ENV_BASE_URL -u ENV_MODEL python town.py ...` 启动，或重启 VS Code。
- 本地 Qwen3-8B：用 `C:\Users\wjtoh\Desktop\social world model\merchant_world_phase1_aggregate\.llmvenv\Scripts\python.exe local_qwen_server.py --model Qwen/Qwen3-8B --port 8008 --memory-fraction 0.95`，加载约 4 分钟；店长调用 8 到 15 秒。
- `--env-fallback abort --role-fallback abort`：任何一边调用全部失败就停，避免花裁判的钱给一堆 hold 结算。

## 7. 至今的主要发现（都要标注"单次运行、单一模型"）

1. **小模型输给"什么都不做"是稳定现象。** Qwen3-8B 的 9 轮矩阵（v0.6.7）全部低于全持有重放（−37% 到 −129%）；v0.7 合成世界三轮 12 个月全部低于持有（全区 −57k / +27k / −41k 对持有 325k / 325k / 255k）；DC 世界 run1（Qwen3-8B）全年 714,888 对持有 2,354,877。失败机制可命名：相对吸引力下的同步军备竞赛（质量、营业时间）、对退回和拒绝不响应、到上限后继续投入、正文说一套参数写一套、复盘教训是模板。
2. **oracle 证明空间存在**（旧规则 +19%，新规则 +26% 到 +54%），并且找出了引擎漏洞（无产能上限时 3 人 + 价 7 赚 69%，v0.6.12 加了服务产能上限）。
3. **大模型（gpt-6.1-sol）当店长的三轮 DC 运行**：run2（反思，v0.8）−9%；run4（卡片，high 推理，6 个月）−0.4%；run5（卡片，12 个月）+14.7%。进步的来源是账本驱动的一步一测价格阶梯、台账 keep/drop、停摆月按简报裁员、全年只在第 1 月花一次性投入。
4. **run5 的 +14.7% 不是真实市场结论**：引擎的价格弹性（吸引力 ∝ (参考价/价)^1.35）让 10 到 13% 的降价换来 12 到 20% 的份数，真实 2025 年这五家连锁美国同店在 −1.7% 到 +4% 之间；负载到口碑的惩罚太弱，裁到 99% 负载、每月拒客几百份口碑仍是 1.000。
5. **反复出现的行为**：第 1 月"开局投入反射"（卡片为空时把资料里的弱点当待办清单：run3 97k、run4 105k、run5 115k 一次性投入 + 广告 + 招人，当月对持有 −125k 到 −171k）；之后再不花钱。
6. **引擎属性清单（已记录、未改）**：早开门杠杆过于慷慨（早餐池 6.6k → 18k 份，三分之二来自外部选项）；质量投入公式把促销钱也算成质量增益；负载→口碑惩罚弱；价格弹性偏高。改任何一条都是经济规则改动，要先冻结、gated、用户批准。
7. **工具链问题**：v0.7.1 的具体性检查器 `plan_detail_errors` 不识别否定句，run5 的 32 次退回全是"本月不做广告/促销"被判成"写了措施没写金额"（约 1.3 美元白花，未改变决策）；台账缺"结案"出口，6 个条目被逐月重判 55 次。

## 8. 用户定下的规则（必须遵守）

密钥与费用：

- API 密钥只从环境变量读，绝不写进源代码、JSON、日志或对话；不要求用户把密钥粘到对话里；不扫描、不打印密钥；记录每次调用的 token、耗时、费用估算，但不记录密钥本身。
- `ENV_API_KEY` 不存在时给出清楚的错误，不擅自改调其他付费模型。
- 开发阶段付费调用预算按 5 美元上限控制；大实验（矩阵、12 个月、大模型当店长）每次都要用户明确批准和单独预算；不要未经安排连跑几十轮 12 个月实验；不得为了"完成矩阵"自行提高预算。
- 店长模型默认 Qwen3-8B；换大模型当店长必须是用户明确要求。

结果与数据：

- 不编造没有运行过的测试或实验结果；mock 结果只验证管道，不是模型表现；报告里的每个数字都从 `events.jsonl` / 账簿生成，不手打。
- 不删除、不覆盖任何历史实验数据和 `_original_*` 备份；清理只限缓存和可重生成的中间文件，删前逐项核对引用。
- 不能破坏已保存世界的重放：每个新机制都加开关，默认值让旧世界逐字重放，并有测试守住。

提示词与规则：

- 改提示词前，先用 `show_prompts.py --freeze` 把要保存的历史提示词冻结到 `prompts/frozen_prompts_vXXX.json`，再改文本，并 bump VERSION、写 CHANGELOG。
- 提示词只写世界内信息：不出现项目标签、任务书约束、对话里的设计决定、引擎内部用语。
- 不为了让人格差异或行为差异更明显而改经济规则。

沟通与报告：

- 用中文汇报，先定义术语（用户不熟悉 smoke run、seed 这类词）；渐进修改优先于重写；标准库优先。
- 每次运行后给四部分汇报：每家店的提案、环境的反馈、下月各家的反应、环境变化。
- 完整报告用 `v07_full_report.py` 的批准版式（背景、每月"提案与裁判"和"经营数字"两张表、全年矩阵），结尾加一节"我的总结"。
- 用户的指令以 `CODEX_INSTRUCTION_*.md` 形式下达时：实现、运行测试、给出带真实数字的报告，不做设计讨论替代交付。

## 9. 待用户决定的事（截至 2026-12-07）

1. **v0.10 上下文管理**：`docs/CONTEXT_MANAGEMENT_DESIGN_zh.md`，裁判与店长都只拿目录、按地址读；run5 是 full 模式的对照基线；实施前先冻结 v0.9.2 提示词。
2. 台账加 `closed` 裁定（现有账目无法判定，停止重判），或限制同一条目的重判次数。
3. 具体性检查器识别否定句（no / without / do not / $0）。
4. 开局投入反射消融：第 1 月禁止一次性投入，或给店长一份真实的 M00 账簿而不是估算。
5. 负载→口碑惩罚的重新标定（经济规则改动，冻结后做）。
6. 麦当劳资料里"卫生和深夜安全"那句的来源未能复核（2026-11-27），建议改写并给资料句子加来源。
7. 大目录的去留：`evolution_qwen3_12m_attempt1_oom`（57 MB）、`v07_smoke`（35 MB）、几个冒烟目录、两个中止启动。目前全部保留。
8. 作废旧的 OpenRouter 密钥；把保存的 `ENV_MODEL` 改成 `openai/gpt-6.1-sol`。
9. 未实现但记过的小项：`--env-fallback abort` 下的裁判预检 ping；对未知 host 更聪明的 `--env-api` 默认值。

## 10. 工程坑与经验

- `town.env_var()` 返回二元组，见第 6 节；任何打印端点信息的代码只打印来源变量名。
- 在 Claude Code 的 Bash 工具里，heredoc 中的反斜杠会被减半（`"\\n"` 到文件里成了真正的换行），含反斜杠的脚本用 Write 工具写文件再运行；带引号的多行 heredoc 也容易坏。
- Windows 终端打印中文用 `python -X utf8` 或 `PYTHONIOENCODING=utf-8`，否则乱码。
- 仓库统一 LF；`core.autocrlf=false`。
- 第 1 月之前店长拿到的是记账员按开局设置估算的"参考月"（books/M00），不是真实账；店长常把它当作基线来比较。
- 裁判每月自定乘数，所以两轮运行之间只能各比各的同年景持有，不能比原始总额。
- `prompts.jsonl` 很大（run5 11.8 MB），是复查模型真实看到了什么的唯一完整依据；`show_prompts.py` 可按快照哈希重建更早版本的提示词。
- 翻译大报告时分块交给子 agent，合并后核对键集、数字和占位符；run4 第一次翻译曾因会话结束丢失，所以翻译块要落盘。

## 11. 联系方式与仓库

- GitHub：https://github.com/xuan084/Merchant（2026-12-07 首次推送，分支 main）。推送后用全新克隆逐文件核对过：2,814 个文件的 blob 哈希与本地完全一致（Windows 上克隆若开了 autocrlf，文本文件会被换成 CRLF，内容不变；仓库本身统一 LF）。
- 仓库现在是自足的：代码、测试、文档、提示词、资料、全部实验输出、历史快照（`archive/`）都在里面。仓库之外只剩用户自己的资料（文献、麦当劳门店实地记录、数据集筛选表，在上级 `Merchant` 目录）和 agent 的私人记忆文件，后者的要点已并入本文。
