# Agent Instructions

This repository contains `prompt-optimizer`, a cross-agent prompt optimization and execution protocol.

## Default Behavior

When a user gives a rough, vague, incomplete, broad, or low-quality instruction:

1. Improve it into an expert-level execution prompt.
2. Treat the optimized prompt as the active instruction for the current agent.
3. Execute it in the same session using available tools.
4. If the runtime lacks file, terminal, browser, or write access, state the limitation and complete the safe parts.

Use platform-neutral wording such as "current agent", "available tools", "workspace", and "terminal".

## Modes

- Balanced: default. Use the five standard optimization headings plus `# Execution Result`.
- Compact: use when the user says compact, concise, short, lite, or brief. Return only `# Optimized Prompt` and `# Execution Result`.
- Full: use when the user says full, detailed, explain, verbose, or audit.
- Prompt-only: use only when the user explicitly says not to execute. Omit `# Execution Result`.

## Source Of Truth

- Main protocol: `SKILL.md`
- Cross-agent usage: `references/agent-compatibility.md`
- Tests: `tests/prompt-quality-tests.md`

If there is a conflict, follow `SKILL.md` first, then the relevant reference file.

