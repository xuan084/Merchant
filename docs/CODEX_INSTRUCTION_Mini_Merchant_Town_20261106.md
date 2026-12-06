# CODEX INSTRUCTION | Mini Merchant Town | 2026-11-06

> **给 Codex 执行的指令。** 这是工程实施任务，不是论文写作任务。请直接检查并修改仓库、运行测试、交付可运行结果，不要只输出设计方案。

## 目标

基于当前目录中的 `town_agentopia_prototype/`（如当前工作区只有 `mini_merchant_town_agentopia.zip`，先解压），完成一个 **Agentopia-inspired Mini Merchant Town** 的可靠可运行原型：5 个地区、每区 1 家初始标记为 McDonald's 的快餐店、5 个独立 Restaurant LLM Agents、1 个独立 Environment LLM（God Model）。每个模拟月餐厅同时提案，环境统一判断、产生可公开的解释和有限环境冲击，可信的程序执行财务结算，并将同一份公共信息广播给所有餐厅。Agent 下个月根据历史反馈调整决策。

保留用户原定架构：**只需要 5 个 Restaurant Agents + 1 个 Environment Model；不要增加 Household、Government、Central Bank Agents，不要自行将其扩成大型社会或企业多部门系统。** 初始商户都是相同类型的快餐餐厅，McDonald's 仅作虚拟情景标签，不使用真实麦当劳经营数据，不声称品牌授权。全部参数暂为合成，研究目标是先验证交互机制是否运行、是否具备一致的状态变化，而非证明真实世界预测精度。

参考 Agentopia 论文 https://arxiv.org/abs/2606.07513 和代码 https://github.com/Neph0s/Agentopia 的 **Role Agent / Environment Model / 外部持久状态 / 自主记忆** 分离思想。当前项目是独立实现，**不要声称它是 Agentopia 原版 fork 或完全复刻**。

## 现有项目与初始场景

先阅读 `README.md`、`town.py`、`test_town.py`，确认现有功能和问题，**优先在现有代码上渐进修改，不要在没有必要时整体重写**。

初始场景应该维持：North 900、East 1050、South 850、West 950、Central 1250，总人口 5000；5 个餐厅每个初始现金 50,000、套餐价 13、员工 7 人。地区之间是简化的环状距离关系；一个月是一个决策周期；初始动作集合为 `set_price`, `marketing`, `hire`, `layoff`, `renovate`, `hold`。允许修复单位、状态及规则上的漏洞，但任何改变都需记录。

## 必须完成的工程工作

### A. 严格定义消息和状态协议

1. 分清三类对象：`RestaurantAgent` 提案，`EnvironmentAgent` 裁决与解释，`WorldEngine` 执行真实状态变更。
2. 定义明确的 JSON schema / dataclass / Pydantic（优先标准库以控制依赖）：
   - Restaurant proposal: `agent_id`, `month`, `action_type`, `parameters`, `reasoning`, `expected_effect`。
   - Environment adjudication: `approved`, `reason`, `modified_action`（如适用）, `public_explanation`, `district_shocks`, `macro_shock`, `attractiveness_adjustment`（须限幅）。
   - State: districts (population, economic_index), restaurants (price, employees, cash, quality, reputation, history), global ledger, announcements.
3. 模型输出必须验证并限制字段及数值；对于无效 JSON、模型超时或不合法动作，采用可追溯的有限次数重试和安全 `hold` fallback，并记录原因，不得静默删除错误。
4. Environment 模型不得直接写入营收、利润、账户余额或任意创造人口；人口增减须满足上限、非负和全镇人数核算一致。明确 `proposed`、`approved`、`executed` 的区别。

### B. 运行流程与公平性

每月必须依序执行：
1. 冻结同一份月初公共 World Snapshot，并提供每家餐厅自己的私人历史记忆。
2. 所有 5 家餐厅独立提案，禁止在该月提案时提前看到其他餐厅当月决定（避免顺序优势）。
3. Environment LLM 一次读取完整的月初状态及五份提案，形成一次**统一**裁决与公开解释；同样也可以单独产出宏观/人口冲击，但必须明确它属于模拟假设。
4. 由可信、确定性的 `WorldEngine` 执行约束检查、应用动作、聚合需求分配、计算现金流、更新人口和商户状态。
5. 产生单份公共 bulletin，将相同文本/JSON 广播到五家餐厅邮箱；允许私有记忆不同，但公开世界状态保持一致。
6. 持久化本月输入、原始 LLM 输出、验证结果、最终执行结果、财务 ledger、所有地区的需求流、最新状态，然后推进下个月。

**经济计算规则要保留可复现性**：给定初始状态、批准后的行动及随机种子，财务结算应确定。使用现有简化空间吸引力/需求分配即可，不必加入真实居民 Agent。明确市场需求总量与各店获得份额之间的守恒，禁止销量/资金凭空重复增加；定义现金为负时的处理和可选破产限制。

### C. LLM 模式与 Mock 模式

- `mock` 模式不使用 API，确保默认可运行，可重复产生相同输出，仅验证管道，不可把 mock 结果写成模型性能发现。
- `llm` 模式支持 OpenAI-compatible API；role_model 与 environment_model 可分别指定；API key 从环境变量读取，绝不提交密钥；提供调用超时、最大重试次数、模型 JSON 解析与错误处理；明确 LLM 调用开销。
- 在 CLI 提供至少 `--mode`, `--months`, `--seed`, `--output-dir`, `--role-model`, `--env-model`，尽量保持现有 CLI 兼容。
- 提供一个可复现的 `--scenario` / JSON 场景功能，至少含：`baseline` 与 `central_population_boost`（第三个月 Central 人口一次性增加 30%，同时保持定义清楚的全镇总人口口径）；清楚区分外生注入事件和 LLM 自己生成的冲击，避免重复施加。

### D. 必须做的测试

使用 `unittest` 或仓库既有测试，增加并实际执行以下验证：
1. 初始世界准确：五区人口总和 5000，每区恰好一家店，初始金额/价格/人数正确。
2. 无效动作、超预算、越界价格、少于最低员工数时均被正确拦截；所有拒绝有日志。
3. 同月五个 Agent 在同一冻结 Snapshot 决策；不会通过循环顺序偷看别人当月的提案。
4. 相同种子、动作与场景产生一致的 World Transition。
5. 所有商户收到完全相同的 public bulletin，且可看到已执行（不是仅提议）的动作。
6. 各地区人口非负，人口汇总一致；消费分配守恒；不出现负销量、NaN、重复收入或非法现金操作。
7. 运行至少 6 个月 baseline 和 6 个月人口干预场景，并检查每月有完整的状态快照、行动、裁决、账本和广播。
8. `llm` 失败路径能优雅回退，至少通过 mocked HTTP response 的集成测试；如没有真实 API Key，不要伪称完成了真实 LLM 实验。

### E. 实验输出与可读性

提供以下文件（字段名如需兼容原代码可调整）：
- `initial_world.json`, `final_world.json`
- `events.jsonl`：每月五个 proposal、Environment verdict、执行动作、失败原因和公共消息
- `snapshots.jsonl`：月度状态
- `financial_ledger.csv`：每店每月售价、销量、营收、变动成本、工资、租金、投资、利润、现金
- `district_flows.csv`：各地区的消费预算以及分配给五家店的金额
- `messages/<restaurant>.jsonl`：公共广播及接收时间
- `summary.json` 和一份简短 `RUN_REPORT.md`：实际执行的命令、测试结果、输出路径、已知局限。

README 应写明架构、信息可见性、数值经济规则、三种模型的职责、如何配置 API、如何运行 baseline 与干预实验、输出结构、限制。尽可能保持项目独立、简单，不要引入前端或数据库。

## 研究边界与评价方法

这个原型不是实际商业世界模型。切勿声称模拟营业额等于麦当劳真实营业额、LLM 环境裁决等于真实因果效应、或者出现涨价/促销反应就证明模型具备真实预测能力。

为了让后续研究具备价值，请在代码中把 Environment Model 抽象成可替换的接口，方便未来公平比较：
- `rule_env`：环境冲击及裁决全部采用确定性规则；
- `llm_env`：LLM 参与有限裁决及反馈；
- `hybrid_env`：LLM 生成语义反馈，经济数据由规则引擎结算（本轮默认）。

本次优先保证**当前 hybrid 原型运行可靠**；其他模式如实现成本低可加入，否则只预留接口并在报告中明确未完成。后续对照时，必须固定相同餐厅模型、相同初始状态、相同事件和种子，不把模型自身创造的冲击误当作真实 Ground Truth。

## 完成标准（Definition of Done）

1. 不依赖 API Key 时，`mock` 模式可从头跑完两个六个月场景，重复运行一致。
2. 所有自动化测试通过；如失败，先修复再交付。
3. Git diff / 文件清单清晰；不删除原始源码或用户数据。
4. 有可读的实际结果和 `RUN_REPORT.md`；列出已验证、未验证、后续事项。
5. 最终回复仅简洁说明：实现的功能、运行命令、测试统计、输出路径、潜在风险。**不要用想象数据填充实验结果，也不要宣称已经完成没有执行的真实 API 测试。**

请现在开始检查仓库、实现、测试和报告，完成后交付可运行的当前版本，而不只是讨论设计。
