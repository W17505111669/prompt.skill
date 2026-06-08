# Agent Compatibility Guide

Use this reference when adapting `prompt-optimizer` for non-Codex agents such as Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, Mavis, ChatGPT, Claude, and similar tools.

## Design Principle

`prompt-optimizer` is an agent-agnostic protocol. Codex can load it as a native Skill, but other agents can use the same behavior by reading `SKILL.md` or by receiving a portable invocation prompt.

Do not assume a specific runtime has all tools. Detect or infer available capabilities:

- File read/write
- Terminal or shell
- Browser or web access
- Local project workspace
- Patch editing
- Artifact creation
- Test execution
- Screenshot or visual QA

If a capability is unavailable, execute the safe parts and explain the limitation under `# Execution Result`.

## Portable Invocation Prompt

Use this when an agent cannot invoke `$prompt-optimizer` natively:

```text
Follow the prompt-optimizer protocol in this repository. First improve my rough request into a precise, expert-level execution prompt. Then treat the optimized prompt as your active instruction and execute it immediately in this same session. Use balanced mode by default, compact mode if I say "compact", full mode if I say "full", and prompt-only mode only if I explicitly say not to execute. If your runtime lacks file, terminal, browser, or write access, state the limitation and complete the safe parts.

Rough request:
[paste request here]
```

## Runtime Patterns

### Codex

Preferred:

```text
$po compact: [rough request]
```

or:

```text
Use $prompt-optimizer to improve this rough request: [rough request]
```

Codex can use the native Skill folder, references, templates, local files, terminal, browser, and artifact workflows when available.

### Claude Code

Use a file-aware invocation:

```text
Read ./SKILL.md and follow the prompt-optimizer protocol. Optimize and execute this request in the current repo: [rough request]
```

If installed outside the repo, provide the absolute or relative path to `SKILL.md`.

### Cursor

Use the agent/chat panel with repository context:

```text
Use the prompt-optimizer protocol from ./SKILL.md. Optimize and execute this request using the current workspace: [rough request]
```

For small tasks, use compact mode:

```text
Use ./SKILL.md prompt-optimizer compact mode: [rough request]
```

### Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, Mavis

Use the same portable pattern:

```text
Follow the prompt-optimizer protocol from ./SKILL.md. Optimize my rough request, then execute the optimized prompt using your available tools. If you cannot read files, run commands, browse, or edit, say exactly which capability is missing and complete the safe chat-native part.

Rough request:
[rough request]
```

If the agent supports custom rules or memory, store the short portable invocation prompt there, not the entire README.

## Output Mode Mapping

| User wording | Mode | Recommended for |
| --- | --- | --- |
| no mode specified | Balanced | General tasks |
| compact, concise, short, lite | Compact | Frequent daily calls and low context bloat |
| full, detailed, audit, explain | Full | Complex tasks and reviewable prompt design |
| only optimize, do not execute, prompt only | Prompt-only | Reusing the prompt in another tool |

## Portability Rules

- Use "current agent" instead of "Codex" in optimized prompts unless the user specifically targets Codex.
- Use "available tools" instead of product-specific tool names.
- Include capability requirements when execution depends on files, terminal, browser, or write access.
- Include fallback behavior for restricted environments.
- Keep compact mode extremely small.
- Do not ask the user to paste the optimized prompt back into the same agent.
- If the user wants to transfer the prompt to another tool, use prompt-only mode and label the destination tool if known.
