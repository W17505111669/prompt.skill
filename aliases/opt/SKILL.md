---
name: opt
description: Convenient alias for the prompt-optimizer skill. Use when the user invokes $opt or wants to optimize a rough request and have Codex execute the optimized instruction immediately. Delegates to prompt-optimizer behavior for intent analysis, missing-context detection, expert prompt rewriting, anti-lazy constraints, self-handoff, execution, verification, and prompt-only escape hatches.
---

# OPT Alias

`opt` is a convenience alias for `prompt-optimizer`.

## Delegation

When this skill triggers, follow the canonical `prompt-optimizer` skill if it is available:

- Installed alias location: `../prompt-optimizer/SKILL.md`
- Repository alias location: `../../SKILL.md`

Load relevant references and templates from the same canonical skill folder as needed.

If the canonical skill is unavailable, use this fallback behavior:

1. Analyze the user's real intent.
2. Identify critical missing information and safe assumptions.
3. Produce:

```markdown
# Intent Analysis
# Missing Information
# Optimized Prompt
# Why This Prompt Is Better
# Execution Version
```

4. Unless the user explicitly requested prompt-only output, append `# Execution Result` and complete the task using the execution version.
5. Do not ask the user to paste the optimized prompt again. Execute it in the same turn.
6. If blocked, explain the blocker and finish any safe preparatory work.

## Quick Invocation Examples

```text
$opt: help me find an internship
```

```text
$opt: teach me AI
```

```text
$opt do not execute: improve this vague coding prompt
```
