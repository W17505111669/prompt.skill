---
name: po
description: Short alias for the prompt-optimizer skill. Use when the user invokes $po or wants a faster way to optimize a vague, incomplete, broad, or low-quality request and then execute it immediately. Delegates to prompt-optimizer behavior for balanced, compact, full, and prompt-only modes, with intent analysis, optimized prompt writing, self-handoff, same-turn execution, and context-saving output.
---

# PO Alias

`po` is a short alias for `prompt-optimizer`.

## Delegation

When this skill triggers, follow the canonical `prompt-optimizer` skill if it is available:

- Installed alias location: `../prompt-optimizer/SKILL.md`
- Repository alias location: `../../SKILL.md`

Load relevant references and templates from the same canonical skill folder.

If the canonical skill is unavailable, use this fallback behavior:

1. Use balanced mode by default and return these headings:

```markdown
# Intent Analysis
# Missing Information
# Optimized Prompt
# Why This Prompt Is Better
# Execution Version
```

2. Add `# Execution Result` by default and execute the `# Execution Version` immediately.
3. Use compact mode when the user says "compact", "concise", "minimal", "lite", "short", or "brief". In compact mode, return only `# Optimized Prompt` and `# Execution Result`.
4. Stop after the optimized prompt only when the user explicitly requests prompt-only output, such as "only optimize", "do not execute", "prompt only", or equivalent wording.
5. Never ask the user to copy the optimized prompt back into the same agent. Perform the handoff internally.
6. If execution is blocked by missing files, credentials, unsafe actions, or unavailable private context, explain the blocker under `# Execution Result` and complete any safe preparatory work.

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

```text
$po compact: explain the AI tech stack
```
