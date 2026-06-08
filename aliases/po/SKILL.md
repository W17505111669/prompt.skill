---
name: po
description: Short alias for the prompt-optimizer skill. Use when the user invokes $po or wants a faster way to optimize a vague, incomplete, broad, or low-quality request and then execute it immediately. Delegates to prompt-optimizer behavior for intent analysis, missing information detection, optimized prompt writing, self-handoff, same-turn execution, and prompt-only escape hatches.
---

# PO Alias

`po` is a short alias for `prompt-optimizer`.

## Delegation

When this skill triggers, follow the canonical `prompt-optimizer` skill if it is available:

- Installed alias location: `../prompt-optimizer/SKILL.md`
- Repository alias location: `../../SKILL.md`

Load relevant references and templates from the same canonical skill folder.

If the canonical skill is unavailable, use this fallback behavior:

1. Return these headings exactly:

```markdown
# Intent Analysis
# Missing Information
# Optimized Prompt
# Why This Prompt Is Better
# Execution Version
```

2. Add `# Execution Result` by default and execute the `# Execution Version` immediately.
3. Stop after `# Execution Version` only when the user explicitly requests prompt-only output, such as "only optimize", "do not execute", "prompt only", or equivalent wording.
4. Never ask the user to copy the optimized prompt back into Codex. Perform the handoff internally.
5. If execution is blocked by missing files, credentials, unsafe actions, or unavailable private context, explain the blocker under `# Execution Result` and complete any safe preparatory work.

## Quick Invocation Examples

```text
$po: build me a portfolio website
```

```text
$po: help me learn machine learning
```

```text
$po prompt only: improve this prompt for a resume rewrite
```
