# Prompt Optimizer

`prompt-optimizer` 是一个面向 Codex 的提示词优化与自动执行 Skill，用来把模糊、笼统、低质量或信息不完整的用户指令，自动改写成更专业、更可执行的高质量提示词，然后默认交给当前 Codex 继续完成任务。

它适合中文用户日常使用，尤其适合学习、编程、求职、科研、网站开发、项目规划和 AI/ML 相关任务。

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

`prompt-optimizer` 会先理解你的真实意图，再补全任务背景、专家角色、约束条件、执行步骤、输出格式和验证标准，最终生成一个专业提示词，并把这个提示词作为当前 Codex 的执行指令继续完成任务。

## 核心能力

- 自动识别任务类型
- 分析用户真实意图
- 找出缺失信息和关键问题
- 为任务匹配合适的专家角色
- 把模糊请求改写成结构化提示词
- 加入防止 AI 偷懒的约束
- 为编程、网站、学习、求职、科研等任务加入验证标准
- 默认把优化后的提示词交给 Codex 继续执行
- 如果你明确说“只优化，不执行”，也可以只输出提示词
- 支持 `compact` 精简模式，减少上下文占用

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
- `Execution Version`：给出可以直接粘贴到 Codex/ChatGPT/Claude 中执行的版本
- `Execution Result`：Codex 根据优化后的提示词继续执行后得到的结果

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
|-- SKILL.md
|-- aliases/
|   |-- po/
|   `-- opt/
|-- agents/
|   `-- openai.yaml
|-- references/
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
|-- tests/
|   `-- prompt-quality-tests.md
|-- README.md
|-- README.zh-CN.md
|-- LICENSE
`-- .gitignore
```

## 在 Codex 中安装

把整个 `prompt-optimizer` 文件夹复制到你的 Codex skills 目录：

```powershell
Copy-Item -Recurse -Force ".\prompt-optimizer" "$env:USERPROFILE\.codex\skills\prompt-optimizer"
```

如果你正在当前项目目录中，也可以使用绝对路径：

```powershell
Copy-Item -Recurse -Force "C:\Users\wk的华硕天选5pro\Documents\Codex\2026-06-09\files-mentioned-by-the-user-txt\outputs\prompt-optimizer" "$env:USERPROFILE\.codex\skills\prompt-optimizer"
```

安装后，重启 Codex 或重新加载 Skills。

## 安装短别名

如果你想更方便地调用，可以把别名 Skill 也复制到 Codex skills 目录：

```powershell
Copy-Item -Recurse -Force ".\aliases\po" "$env:USERPROFILE\.codex\skills\po"
Copy-Item -Recurse -Force ".\aliases\opt" "$env:USERPROFILE\.codex\skills\opt"
```

如果你在当前项目的绝对路径下，也可以运行：

```powershell
Copy-Item -Recurse -Force "C:\Users\wk的华硕天选5pro\Documents\Codex\2026-06-09\files-mentioned-by-the-user-txt\outputs\prompt-optimizer\aliases\po" "$env:USERPROFILE\.codex\skills\po"
Copy-Item -Recurse -Force "C:\Users\wk的华硕天选5pro\Documents\Codex\2026-06-09\files-mentioned-by-the-user-txt\outputs\prompt-optimizer\aliases\opt" "$env:USERPROFILE\.codex\skills\opt"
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

如果 Codex 开启了 Skill 自动调用能力，它也可以在识别到模糊请求时自动触发。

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

使用 Codex Skill 官方校验脚本：

```powershell
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .\prompt-optimizer
```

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
