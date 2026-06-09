# Prompt Optimizer

`prompt-optimizer` 是一个跨 Agent 的提示词优化与自动执行协议，同时也是 Codex Skill。它可以把模糊、笼统、低质量或信息不完整的用户指令，自动改写成更专业、更可执行的高质量提示词，然后默认交给当前 Agent 继续完成任务。

它适合中文用户日常使用，也适合在 Codex、Claude Code、Cursor、Antigravity、TraeCN、opencode、openclaw、qclaw、workbuddy、codebuddy、Mavis、ChatGPT、Claude 等 Agent 工具中使用。

如果你觉得 `$prompt-optimizer` 太长，可以安装可选短别名：

- `$po`：最短，适合日常快速调用
- `$opt`：语义更清楚，表示 optimize

如果你担心上下文变长，日常最推荐：

```text
$po compact: 我想了解 AI 相关的技术栈
```

`compact` 模式只保留优化后的提示词和执行结果，比默认完整报告更省上下文。

## 这个 Skill 解决什么问题

很多时候，我们给 AI 的指令太短，比如：

```text
帮我做个网站
教我 AI
帮我找实习
优化我的简历
修复这个代码
```

这类指令通常会导致 AI 输出空泛建议、模板化回答，或者只给计划不执行。

`prompt-optimizer` 会先理解你的真实意图，再补全任务背景、专家角色、约束条件、执行步骤、输出格式和验证标准，最终生成一个专业提示词，并把这个提示词作为当前 Agent 的执行指令继续完成任务。

## 核心能力

- 自动识别任务类型
- 分析用户真实意图
- 找出缺失信息和关键问题
- 为任务匹配合适的专家角色
- 把模糊请求改写成结构化提示词
- 加入防止 AI 偷懒的约束
- 为编程、网站、学习、求职、科研等任务加入验证标准
- 默认把优化后的提示词交给当前 Agent 继续执行
- 如果你明确说“只优化，不执行”，也可以只输出提示词
- 支持 `compact` 精简模式，减少上下文占用
- 尽量使用跨工具通用表达，不强依赖 Codex 专属能力

## 支持的 Agent 工具

这个项目不再只面向 Codex。它支持两种使用方式：

- 在 Codex 中作为原生 Skill 使用
- 在其他 Agent 工具中让 Agent 读取 `SKILL.md` 或使用便携调用模板

适配目标包括：

- Codex
- Claude Code
- Cursor
- Antigravity
- TraeCN
- opencode
- openclaw
- qclaw
- workbuddy
- codebuddy
- Mavis
- ChatGPT
- Claude
- 其他能读取文件、运行命令或进行对话执行的 Agent 工具

## 支持的任务类型

- 编程开发
- 软件工程
- 调试修复
- 网站和前端页面构建
- AI/ML 项目
- 实习准备
- 学习计划
- 大学课程学习
- 考试备考
- 简历优化
- 面试准备
- 研究分析
- 技术写作
- 内容创作
- 创业和产品规划
- 项目计划

## 输出格式

Skill 会固定输出以下结构：

```markdown
# Intent Analysis
# Missing Information
# Optimized Prompt
# Why This Prompt Is Better
# Execution Version
# Execution Result
```

含义如下：

- `Intent Analysis`：分析你真正想完成的目标
- `Missing Information`：指出缺少的信息、关键问题或默认假设
- `Optimized Prompt`：生成专业、完整、结构化的优化提示词
- `Why This Prompt Is Better`：解释为什么新提示词更好
- `Execution Version`：给出可以直接在当前 Agent 或其他 Agent 工具中执行的版本
- `Execution Result`：当前 Agent 根据优化后的提示词继续执行后得到的结果

默认会追加 `Execution Result`。如果你只想要提示词本身，请明确写“只优化，不执行”。

## 输出模式

| 模式 | 调用方式 | 输出内容 |
| --- | --- | --- |
| 默认 balanced | `$po: 帮我做一个网站` | 五段优化报告 + `Execution Result` |
| 精简 compact | `$po compact: 我想了解 AI 技术栈` | 只输出 `Optimized Prompt` + `Execution Result` |
| 详细 full | `$opt full: 帮我规划一个 AI 项目` | 更完整的分析、提示词和执行结果 |
| 只优化 prompt only | `$po prompt only: 帮我优化这个提示词` | 只给优化提示词，不执行 |

## 示例

原始请求：

```text
教我 AI
```

优化后会变成类似：

```text
Act as an AI learning coach and ML practitioner. Build a 12-week beginner-friendly AI learning plan for a student who knows basic Python but has limited math background. Include weekly goals, daily study tasks, hands-on notebooks or small projects, prerequisite math refreshers, checkpoints, and a final portfolio project. Tie every resource to a task and measurable outcome. Avoid a generic resource list.
```

这样 AI 不会只给一堆泛泛的学习资源，而是会先生成更好的提示词，然后继续输出可执行的阶段计划、实践任务、项目和检查点。

## 目录结构

```text
prompt-optimizer/
|-- AGENTS.md
|-- CLAUDE.md
|-- SKILL.md
|-- opencode.json
|-- .cursor/
|   `-- rules/
|       `-- prompt-optimizer.mdc
|-- aliases/
|   |-- po/
|   `-- opt/
|-- agents/
|   `-- openai.yaml
|-- references/
|   |-- agent-compatibility.md
|   |-- coding.md
|   |-- learning.md
|   |-- internship.md
|   |-- websites.md
|   |-- research.md
|   `-- prompting-rules.md
|-- templates/
|   |-- coding-template.md
|   |-- learning-template.md
|   |-- website-template.md
|   `-- project-template.md
|-- examples/
|   |-- bad-to-good-prompts.md
|   `-- sample-outputs.md
|-- scripts/
|   |-- build_package.py
|   |-- run_checks.py
|   |-- sync_installed.py
|   `-- validate_package.py
|-- tests/
|   |-- agent-compatibility-regressions.json
|   |-- alias-regressions.json
|   |-- changelog-regressions.json
|   |-- chinese-forward-evaluations.json
|   |-- chinese-forward-regressions.json
|   |-- chinese-live-output-samples.json
|   |-- chinese-live-regressions.json
|   |-- external-agent-startup-contracts.json
|   |-- external-agent-startup-regressions.json
|   |-- invocation-fixtures.json
|   |-- invocation-regressions.json
|   |-- live-sample-refresh-checklist.json
|   |-- live-sample-refresh-regressions.json
|   |-- mojibake-regressions.json
|   |-- package-manifest-regressions.json
|   |-- public-doc-regressions.json
|   |-- portable-live-regressions.json
|   |-- portable-live-output-samples.json
|   |-- prompt-quality-tests.md
|   |-- runtime-entry-regressions.json
|   `-- validation-date-regressions.json
|-- README.md
|-- README.zh-CN.md
|-- CHANGELOG.md
|-- LICENSE
`-- .gitignore
```

## 在 Codex 中安装

把整个 `prompt-optimizer` 文件夹复制到你的 Codex skills 目录：

```powershell
python .\scripts\sync_installed.py
```

如果你想先预览同步计划，不写入文件：

```powershell
python .\scripts\sync_installed.py --dry-run
```

安装后，重启 Codex 或重新加载 Skills。

## 安装短别名

如果你想更方便地调用，可以把别名 Skill 也复制到 Codex skills 目录：

```powershell
python .\scripts\sync_installed.py
```

安装后可以这样调用：

```text
$po: 我想了解 AI 相关的技术栈
```

```text
$opt: 帮我做一个个人博客网站
```

日常省上下文调用：

```text
$po compact: 我想了解 AI 相关的技术栈
```

只优化、不执行：

```text
$po prompt only: 帮我优化这个简历修改提示词
```

## 在 Claude Code、Cursor、TraeCN 等工具中使用

如果不是 Codex 原生 Skill 环境，可以让当前 Agent 读取 `SKILL.md`：

```text
请读取 ./SKILL.md，并遵循 prompt-optimizer 协议。先优化我的原始请求，再把优化后的提示词作为当前任务指令直接执行：帮我做一个个人博客网站
```

如果当前工具不能读取本地文件，可以使用便携调用模板：

```text
请先把我的原始请求改写成专业、清晰、可执行的专家级提示词，然后把优化后的提示词作为你的当前任务指令，在同一轮对话里直接执行。默认使用 balanced 模式；如果我说 compact，就只输出 Optimized Prompt 和 Execution Result；如果我说 full，就给出更完整分析；只有当我明确说“只优化，不执行”时才不要执行。如果你无法读写文件、运行命令、联网或访问工作区，请说明限制，并完成可以安全完成的部分。

原始请求：
帮我做一个个人博客网站
```

适合 Claude Code、Cursor、Antigravity、TraeCN、opencode、openclaw、qclaw、workbuddy、codebuddy、Mavis 等工具。

更多适配说明见：

```text
references/agent-compatibility.md
```

仓库里也直接提供了常见 Agent 的入口文件：

- `CLAUDE.md`：给 Claude Code 项目记忆使用
- `AGENTS.md`：给 opencode 和其他支持仓库级指令文件的 Agent 使用
- `opencode.json`：给 opencode 显式配置 instruction 文件
- `.cursor/rules/prompt-optimizer.mdc`：给 Cursor Project Rules 使用

## 使用方式

显式调用：

```text
Use $prompt-optimizer to improve this rough request: 帮我做个网站
```

这会先优化提示词，然后直接继续执行任务。

如果想强调执行：

```text
Use $prompt-optimizer to optimize and then execute this request: 帮我写一个机器学习学习计划
```

如果只想要优化后的提示词，不想让它执行：

```text
Use $prompt-optimizer to only optimize this request and do not execute: 帮我写一个机器学习学习计划
```

如果 Codex 开启了 Skill 自动调用能力，它也可以在识别到模糊请求时自动触发。其他 Agent 工具通常需要你显式让它读取 `SKILL.md` 或粘贴便携调用模板。

## 适合中国用户的使用场景

### 学习和考试

```text
Use $prompt-optimizer to improve this request: 我想三个月学会机器学习
```

适合生成每日/每周学习计划、项目练习、复习节奏和阶段目标。

### 实习和求职

```text
Use $prompt-optimizer to improve this request: 帮我准备互联网大厂后端实习
```

适合生成简历优化、项目包装、投递计划、八股文复习、算法训练和面试模拟方案。

### 编程和项目开发

```text
Use $prompt-optimizer to improve this request: 帮我做一个个人博客网站
```

适合生成真正可执行的开发提示词，包括技术栈、页面结构、代码实现、测试和部署说明。

### 科研和论文

```text
Use $prompt-optimizer to improve this request: 帮我调研 AI Agent 的发展趋势
```

适合生成带研究范围、资料标准、引用要求、结构化分析和结论总结的研究任务。

## 验证 Skill

运行完整本地发布校验：

```powershell
python .\scripts\run_checks.py
```

同步到 Codex skills 目录后，同时校验源码包和已安装副本：

```powershell
python .\scripts\run_checks.py --include-installed
```

如需检查已安装目录是否存在源目录没有的陈旧文件，但不删除任何文件：

```powershell
python .\scripts\sync_installed.py --dry-run --check-stale
```

构建并校验可分发压缩包和 SHA-256 清单：

```powershell
python .\scripts\build_package.py --check
```

`run_checks.py` 还会在临时目录中解压归档，校验解压后的包，安装到临时 skills 目录，并检查已安装目录是否存在陈旧文件。

使用 Codex Skill 官方校验脚本：

```powershell
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .\prompt-optimizer
```

运行项目级完整性校验：

```powershell
python .\scripts\validate_package.py
```

项目级校验会输出结构化的 `validation coverage:` 摘要。重点查看 `skill_lines`、`reference_files`、`alias_contracts`、`alias_regressions`、`agent_compatibility_runtimes`、`agent_compatibility_entry_files`、`agent_compatibility_startup_entry_files`、`agent_compatibility_regression_runtimes`、`agent_compatibility_regression_entry_files`、`agent_compatibility_regressions`、`runtime_entry_files`、`runtime_entry_max_lines`、`runtime_entry_regressions`、`runtime_entry_regression_targets`、`runtime_entry_regression_required_text_targets`、`external_agent_startup_contracts`、`external_agent_startup_contract_type`、`external_agent_startup_external_agent_live_run`、`external_agent_startup_runtimes`、`external_agent_startup_entry_kinds`、`external_agent_startup_entry_files`、`external_agent_startup_invocation_entry_files`、`external_agent_startup_capability_terms`、`external_agent_startup_regression_capability_terms`、`external_agent_startup_regressions`、`external_agent_startup_regression_runtimes`、`opencode_instruction_files`、`changelog_entries`、`changelog_regressions`、`package_manifest_regressions`、`validation_date_override_regressions`、`invocation_fixtures`、`invocation_regression_fixtures`、`invocation_regression_mutations`、`invocation_regressions`、`zh_modes`、`chinese_forward_cases`、`chinese_forward_alias_modes`、`chinese_forward_regression_fixtures`、`chinese_forward_regression_mutations`、`chinese_forward_regressions`、`chinese_live_samples`、`chinese_live_sample_type`、`chinese_live_sample_provenance`、`chinese_live_sample_external_agent_live_run`、`chinese_live_sample_refresh_after_days`、`chinese_live_sample_next_refresh_due`、`live_sample_validation_date`、`live_sample_validation_date_source`、`chinese_live_alias_modes`、`chinese_live_sample_min_output_cjk_chars`、`chinese_live_regression_fixtures`、`chinese_live_regression_mutations`、`chinese_live_regression_quality_dimensions`、`chinese_live_regressions`、`portable_invocation_paths`、`portable_invocation_runtimes`、`portable_live_samples`、`portable_live_sample_type`、`portable_live_sample_provenance`、`portable_live_sample_external_agent_live_run`、`portable_live_sample_refresh_after_days`、`portable_live_sample_next_refresh_due`、`portable_live_sample_paths`、`portable_live_sample_runtimes`、`portable_live_sample_startup_runtimes`、`portable_live_sample_capability_terms`、`portable_live_sample_task_capability_terms`、`portable_live_regression_capability_terms`、`portable_live_regression_fixtures`、`portable_live_regressions`、`live_sample_refresh_checklist_version`、`live_sample_refresh_required_commands`、`live_sample_refresh_required_evidence`、`live_sample_refresh_regression_commands`、`live_sample_refresh_regression_evidence`、`live_sample_refresh_checklist_regressions`、`mojibake_regressions`、`public_doc_coverage_keys` 和 `public_doc_regressions`；agent compatibility 负向回归夹具位于 `tests/agent-compatibility-regressions.json`，alias 负向回归夹具位于 `tests/alias-regressions.json`，changelog 回归夹具位于 `tests/changelog-regressions.json`，package manifest 负向回归夹具位于 `tests/package-manifest-regressions.json`，validation-date override 回归夹具位于 `tests/validation-date-regressions.json`，public doc 负向回归夹具位于 `tests/public-doc-regressions.json`，并覆盖两个公开 README 目标，调用夹具负向回归位于 `tests/invocation-regressions.json`，runtime entry 负向回归位于 `tests/runtime-entry-regressions.json`，外部 Agent 启动契约位于 `tests/external-agent-startup-contracts.json` 和 `tests/external-agent-startup-regressions.json`，中文 forward evaluation 负向回归位于 `tests/chinese-forward-regressions.json`，中文真实输出样本位于 `tests/chinese-live-output-samples.json`，中文真实输出负向回归位于 `tests/chinese-live-regressions.json`，并覆盖 alias-mode 缺失漂移，便携跨 Agent 输出样本位于 `tests/portable-live-output-samples.json`，便携输出负向回归夹具位于 `tests/portable-live-regressions.json`，live sample refresh checklist 位于 `tests/live-sample-refresh-checklist.json` 和 `tests/live-sample-refresh-regressions.json`，mojibake 回归夹具位于 `tests/mojibake-regressions.json`。
中文真实输出负向回归摘要还会输出质量维度定向覆盖，用于确认每个中文 live 质量评分维度都有定向覆盖。
便携输出负向回归摘要还会输出 `portable_live_regression_task_capability_terms`，用于确认 `artifact creation` 和 `screenshot or visual QA` 等任务能力词都有定向覆盖；也会输出 `portable_live_regression_quality_dimensions`，用于确认质量评分维度都有定向覆盖。

当 `next_refresh_due` 小于或等于当前校验日期时，live sample 校验会失败，所以记录的 current-agent 样本必须在 freshness window 关闭前刷新。
仅在诊断场景中，可以同时设置 `PROMPT_OPTIMIZER_DIAGNOSTIC_VALIDATION_DATE=YYYY-MM-DD` 和 `PROMPT_OPTIMIZER_ENABLE_DIAGNOSTIC_VALIDATION_DATE=1` 来复现日期敏感失败；校验器会输出 `live_sample_validation_date_source`，让覆盖日期的使用在证据中可见。

也可以查看人工测试用例：

```text
tests/prompt-quality-tests.md
```

## 推送到 GitHub

```powershell
cd prompt-optimizer
git init
git add .
git commit -m "Initial prompt optimizer skill"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/prompt-optimizer.git
git push -u origin main
```

如果当前仓库已经初始化并提交过，只需要：

```powershell
git remote add origin https://github.com/YOUR_USERNAME/prompt-optimizer.git
git push -u origin main
```

## 开源协议

本项目使用 MIT License，详见 `LICENSE`。
