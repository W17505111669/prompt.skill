# Prompt Optimizer

[简体中文文档](README.zh-CN.md)

`prompt-optimizer` is a production-ready Codex Skill that turns vague, incomplete, or low-quality user instructions into expert-level execution prompts before work begins.

It is designed for daily use with Codex, ChatGPT, Claude, and other AI assistants.

By default, it runs in **balanced optimize-then-execute** mode: it writes a concise optimized prompt, treats that prompt as the active Codex instruction, and completes the task in the same turn. Use `compact` for lower context usage, `full` for detailed analysis, and prompt-only wording such as `only optimize` or `do not execute` when you only want the rewritten prompt.

For faster daily use, install the optional aliases in `aliases/`:

- `$po` - shortest alias
- `$opt` - readable alias

## What It Does

- Detects task type automatically.
- Analyzes user intent.
- Identifies missing context and useful assumptions.
- Adds the right expert role.
- Rewrites vague prompts into structured execution prompts.
- Adds anti-lazy constraints that prevent generic output.
- Adds verification requirements for coding, websites, research, learning, career, and project tasks.
- Executes the optimized prompt immediately by default.
- Supports prompt-only mode when explicitly requested.
- Supports compact mode to reduce context growth during daily use.

## Supported Task Types

- Coding
- Software engineering
- Debugging
- Website building
- AI/ML projects
- Internship preparation
- Learning plans
- University study
- Exam preparation
- Resume optimization
- Interview prep
- Research
- Technical writing
- Content generation
- Startup/product building
- Project planning

## Repository Structure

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

## Install In Codex

Copy the `prompt-optimizer` folder into your Codex skills directory:

```powershell
Copy-Item -Recurse -Force .\prompt-optimizer "$env:USERPROFILE\.codex\skills\prompt-optimizer"
```

Restart Codex or reload skills if your environment requires it. Then invoke it explicitly:

```text
Use $prompt-optimizer to improve this rough request: help me build a website
```

The skill will optimize the request and then execute it. The skill can also be invoked implicitly for vague prompts when Codex has skill auto-invocation enabled.

## Install Short Aliases

Install the optional aliases:

```powershell
Copy-Item -Recurse -Force .\aliases\po "$env:USERPROFILE\.codex\skills\po"
Copy-Item -Recurse -Force .\aliases\opt "$env:USERPROFILE\.codex\skills\opt"
```

Then use shorter calls:

```text
$po: help me build a website
```

```text
$opt: teach me machine learning
```

Recommended compact daily call:

```text
$po compact: teach me machine learning
```

## Output Modes

| Mode | How to call | Output |
| --- | --- | --- |
| Balanced | `$po: help me build a website` | Five optimization headings plus `# Execution Result` |
| Compact | `$po compact: teach me AI` | Only `# Optimized Prompt` and `# Execution Result` |
| Full | `$opt full: plan my startup MVP` | Detailed optimization report plus execution |
| Prompt only | `$po prompt only: improve this request` | Optimized prompt without execution |

## Example

Input:

```text
teach me AI
```

Output includes:

- `# Intent Analysis`
- `# Missing Information`
- `# Optimized Prompt`
- `# Why This Prompt Is Better`
- `# Execution Version`
- `# Execution Result`

The execution version becomes a detailed learning-plan prompt with expert role, schedule, projects, checkpoints, and measurable outcomes. The execution result then produces the actual learning plan.

Prompt-only example:

```text
Use $prompt-optimizer to only optimize this rough request and do not execute it: teach me AI
```

Compact example:

```text
$po compact: I want to understand the AI tech stack
```

## Validation

Validate the skill frontmatter and naming rules with the Codex skill creator validator:

```powershell
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .\prompt-optimizer
```

Review the manual test suite:

```text
tests/prompt-quality-tests.md
```

## GitHub Deployment

From the parent folder:

```powershell
cd prompt-optimizer
git init
git add .
git commit -m "Initial prompt optimizer skill"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/prompt-optimizer.git
git push -u origin main
```

## License

MIT License. See `LICENSE`.
