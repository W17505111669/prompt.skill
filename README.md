# Prompt Optimizer

[Simplified Chinese README](README.zh-CN.md)

`prompt-optimizer` is a production-ready, cross-agent prompt optimization protocol and Codex Skill that turns vague, incomplete, or low-quality user instructions into expert-level execution prompts before work begins.

It is designed for daily use with Codex, Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, Mavis, ChatGPT, Claude, and similar agent tools.

By default, it runs in **balanced optimize-then-execute** mode: it writes a concise optimized prompt, treats that prompt as the active instruction for the current agent, and completes the task in the same turn. Use `compact` for lower context usage, `full` for detailed analysis, and prompt-only wording such as `only optimize` or `do not execute` when you only want the rewritten prompt.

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
- Adapts to the current agent's available capabilities instead of assuming one specific tool.

## Supported Agent Tools

Native Codex usage is supported through the Skill folder and aliases. Other agents can use the same protocol by reading `SKILL.md` or receiving the portable invocation prompt.

Supported targets include:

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
- Similar file-aware or chat-native agent tools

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

## Native Codex Install

Copy the `prompt-optimizer` folder into your Codex skills directory:

```powershell
python .\scripts\sync_installed.py
```

Restart Codex or reload skills if your environment requires it. Then invoke it explicitly:

```text
Use $prompt-optimizer to improve this rough request: help me build a website
```

The skill will optimize the request and then execute it. The skill can also be invoked implicitly for vague prompts when Codex has skill auto-invocation enabled.

## Install Short Aliases

Install the optional aliases:

```powershell
python .\scripts\sync_installed.py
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

## Use In Other Agent Tools

For Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, Mavis, or similar tools, point the agent at `SKILL.md`:

```text
Read ./SKILL.md and follow the prompt-optimizer protocol. Optimize and execute this request in the current workspace: help me build a website
```

Portable fallback when the agent cannot read local files:

```text
First improve my rough request into a precise, expert-level execution prompt. Then treat the optimized prompt as your active instruction and execute it immediately in this same session. Use compact mode if I say "compact", full mode if I say "full", and prompt-only mode only if I explicitly say not to execute. If your runtime lacks file, terminal, browser, or write access, state the limitation and complete the safe parts.

Rough request:
help me build a website
```

See `references/agent-compatibility.md` for more runtime patterns.

This repository also includes direct entry files for common tools:

- `CLAUDE.md` for Claude Code project memory.
- `AGENTS.md` for opencode and other agents that read repository instruction files.
- `opencode.json` for opencode instruction loading.
- `.cursor/rules/prompt-optimizer.mdc` for Cursor project rules.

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

Run all local release checks:

```powershell
python .\scripts\run_checks.py
```

After syncing to your Codex skills directory, validate both the source package and installed copies:

```powershell
python .\scripts\run_checks.py --include-installed
```

Preview the non-deleting install sync without writing files:

```powershell
python .\scripts\sync_installed.py --dry-run
```

Detect stale files in an installed target without deleting them:

```powershell
python .\scripts\sync_installed.py --dry-run --check-stale
```

Build and verify a distributable archive plus SHA-256 manifest:

```powershell
python .\scripts\build_package.py --check
```

`run_checks.py` also extracts the archive in a temporary directory, validates the extracted package, installs it into a temporary skills directory, and checks for stale installed files.

Validate the skill frontmatter and naming rules with the Codex skill creator validator:

```powershell
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .\prompt-optimizer
```

Run the package-level validation script:

```powershell
python .\scripts\validate_package.py
```

The package validator prints a structured `validation coverage:` line. Review it for `skill_lines`, `reference_files`, `alias_contracts`, `alias_regressions`, `agent_compatibility_runtimes`, `agent_compatibility_entry_files`, `agent_compatibility_startup_entry_files`, `agent_compatibility_regression_runtimes`, `agent_compatibility_regression_entry_files`, `agent_compatibility_regressions`, `runtime_entry_files`, `runtime_entry_max_lines`, `runtime_entry_regressions`, `runtime_entry_regression_targets`, `runtime_entry_regression_required_text_targets`, `external_agent_startup_contracts`, `external_agent_startup_contract_type`, `external_agent_startup_external_agent_live_run`, `external_agent_startup_runtimes`, `external_agent_startup_entry_kinds`, `external_agent_startup_entry_files`, `external_agent_startup_invocation_entry_files`, `external_agent_startup_capability_terms`, `external_agent_startup_regression_capability_terms`, `external_agent_startup_regressions`, `external_agent_startup_regression_runtimes`, `opencode_instruction_files`, `changelog_entries`, `changelog_regressions`, `package_manifest_regressions`, `validation_date_override_regressions`, `invocation_fixtures`, `invocation_regression_fixtures`, `invocation_regression_mutations`, `invocation_regressions`, `zh_modes`, `chinese_forward_cases`, `chinese_forward_alias_modes`, `chinese_forward_regression_fixtures`, `chinese_forward_regression_mutations`, `chinese_forward_regressions`, `chinese_live_samples`, `chinese_live_sample_type`, `chinese_live_sample_provenance`, `chinese_live_sample_external_agent_live_run`, `chinese_live_sample_refresh_after_days`, `chinese_live_sample_next_refresh_due`, `live_sample_validation_date`, `live_sample_validation_date_source`, `chinese_live_alias_modes`, `chinese_live_sample_min_output_cjk_chars`, `chinese_live_regression_fixtures`, `chinese_live_regression_mutations`, `chinese_live_regression_quality_dimensions`, `chinese_live_regressions`, `portable_invocation_paths`, `portable_invocation_runtimes`, `portable_live_samples`, `portable_live_sample_type`, `portable_live_sample_provenance`, `portable_live_sample_external_agent_live_run`, `portable_live_sample_refresh_after_days`, `portable_live_sample_next_refresh_due`, `portable_live_sample_paths`, `portable_live_sample_runtimes`, `portable_live_sample_startup_runtimes`, `portable_live_sample_capability_terms`, `portable_live_sample_task_capability_terms`, `portable_live_regression_capability_terms`, `portable_live_regression_fixtures`, `portable_live_regressions`, `live_sample_refresh_checklist_version`, `live_sample_refresh_required_commands`, `live_sample_refresh_required_evidence`, `live_sample_refresh_regression_commands`, `live_sample_refresh_regression_evidence`, `live_sample_refresh_checklist_regressions`, `mojibake_regressions`, `public_doc_coverage_keys`, and `public_doc_regressions`; agent compatibility regression fixtures live at `tests/agent-compatibility-regressions.json`, alias regression fixtures live at `tests/alias-regressions.json`, changelog regression fixtures live at `tests/changelog-regressions.json`, package manifest regression fixtures live at `tests/package-manifest-regressions.json`, validation-date override regression fixtures live at `tests/validation-date-regressions.json`, public doc regression fixtures live at `tests/public-doc-regressions.json` and cover both public README targets, invocation regression fixtures live at `tests/invocation-regressions.json`, runtime entry regression fixtures live at `tests/runtime-entry-regressions.json`, external agent startup fixtures live at `tests/external-agent-startup-contracts.json` and `tests/external-agent-startup-regressions.json`, Chinese forward regression fixtures live at `tests/chinese-forward-regressions.json`, Chinese live-output samples live at `tests/chinese-live-output-samples.json`, Chinese live regression fixtures live at `tests/chinese-live-regressions.json` and include alias-mode coverage drift, portable live-output samples live at `tests/portable-live-output-samples.json`, portable live regression fixtures live at `tests/portable-live-regressions.json`, live sample refresh checklist fixtures live at `tests/live-sample-refresh-checklist.json` and `tests/live-sample-refresh-regressions.json`, and the mojibake fixture lives at `tests/mojibake-regressions.json`.
The Chinese live regression summary also reports targeted quality-score coverage across every scored Chinese live dimension.
The portable live regression summary also reports `portable_live_regression_task_capability_terms` for targeted task capability coverage such as `artifact creation` and `screenshot or visual QA`, plus `portable_live_regression_quality_dimensions` for targeted quality-score coverage.

Live sample validation fails when `next_refresh_due` is on or before the current validation date, so recorded current-agent samples must be refreshed before their freshness window closes.
For diagnostics only, set `PROMPT_OPTIMIZER_DIAGNOSTIC_VALIDATION_DATE=YYYY-MM-DD` together with `PROMPT_OPTIMIZER_ENABLE_DIAGNOSTIC_VALIDATION_DATE=1`; the validator reports `live_sample_validation_date_source` so override use is visible in evidence.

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
