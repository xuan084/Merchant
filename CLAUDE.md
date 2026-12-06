# CLAUDE.md — 接手须知（Mini Merchant Town, town.py 0.9.2）

English summary: a deterministic multi-agent restaurant-town sandbox (five LLM restaurant owners, one LLM "judge"
environment, one trusted engine) used to test whether an LLM makes sound business decisions. Current world: five real
fast-food stores in Washington, DC, 2025. Read `HANDOFF_zh.md` first; it is the complete current-state handoff.
All project documentation and all reports are in Chinese; reply to the user in Chinese.

## 先读

1. `HANDOFF_zh.md`（现状、文件地图、怎么跑、实验总表、待决定事项）
2. `docs/PROJECT_GOAL_zh.md`、`README.md`、`CHANGELOG.md`
3. 最近一轮：`outputs/v09_dc/run5_card_high_12m/MY_SUMMARY_zh.md`

## 常用命令

```bash
python -m unittest discover -p "test_*.py"          # 194 个测试，必须全过再交付
python town.py --mode mock --months 6 --seed 1 --output-dir outputs/mock_trial
python check_llm_connections.py --skip-role --env-model openai/gpt-6.1-sol
python hold_same_conditions.py RUN_DIR && python card_run_stats.py RUN_DIR
python plot_monthly_pnl.py RUN_DIR && python plot_profit_vs_hold.py RUN_DIR
python v07_full_report.py RUN_DIR --translations RUN_DIR/translations_zh.json --hold RUN_DIR/hold_same_conditions.json --summary RUN_DIR/MY_SUMMARY_zh.md
```

付费运行的完整命令见 `HANDOFF_zh.md` 第 6 节（run5 原始命令）。

## 硬规则（用户定的，不可违反）

- 密钥只从环境变量读（`ENV_API_KEY` / `ENV_BASE_URL` / `ENV_MODEL`，店长端 `ROLE_BASE_URL` / `ROLE_API_KEY`）。不写进代码、JSON、日志、对话；不要求用户粘贴密钥；不扫描、不打印密钥。`town.env_var(name)` 返回 `(value, source)`，永远不要打印第一个元素。
- 没有 `ENV_API_KEY` 就清楚报错，不改调其他付费模型。
- 付费调用：开发阶段 5 美元上限；任何 12 个月运行、矩阵、大模型当店长都要用户明确批准；绝不自行提高预算或连跑多轮。
- 店长模型默认 Qwen3-8B（`local_qwen_server.py`）；用 gpt-6.1-sol 当店长只在用户明确要求时。
- 不编造没跑过的结果；mock 结果不是模型表现；报告数字一律从 `events.jsonl` / 账簿生成。
- 不删、不覆盖任何 `outputs/` 历史实验数据和 `_original_*` 备份。
- 已保存世界必须逐字重放：新机制一律加开关、默认关闭、加测试。
- 改提示词前先 `python show_prompts.py --freeze` 冻结到 `prompts/frozen_prompts_vXXX.json`，再改，bump `VERSION`，写 `CHANGELOG.md`。
- 提示词只写世界内信息（店长或小镇环境会知道的事），不写项目标签、任务书约束、设计讨论、引擎内部用语。
- 不为了放大行为差异而改经济规则。
- 不擅自安装大量外部软件；标准库优先。

## 汇报方式

- 中文，先定义术语。每次运行后给四部分汇报：各店提案 / 环境反馈 / 下月反应 / 环境变化。
- 完整报告用 `v07_full_report.py` 的批准版式，结尾加"我的总结"。
- 每轮运行后更新 `docs/REAL_PLACE_DC_2025_zh.md` 的运行小节、`docs/MEMORY_CARD_DESIGN_zh.md`、`CHANGELOG.md`。

## 当前接口的坑

- modelhub.renlab.ai：模型 id 写 `openai/gpt-6.1-sol`；必须传 `--env-api chat_reasoning`；hub 不回报计费，费用靠牌价估算。
- 进程环境里的旧变量优先于 Windows 保存的用户变量，必要时 `env -u ENV_API_KEY -u ENV_BASE_URL -u ENV_MODEL python town.py ...`。
- 在 Bash 工具的 heredoc 里反斜杠会被减半，含反斜杠的脚本用 Write 工具落盘再运行；中文输出用 `python -X utf8`。
