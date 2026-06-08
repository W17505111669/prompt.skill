# Claude Code Instructions

Use this project as a prompt optimization and execution protocol.

Primary instructions:

- Read and follow @SKILL.md.
- For cross-agent details, read @references/agent-compatibility.md when needed.
- For expected behavior, consult @tests/prompt-quality-tests.md when validating changes.

## Runtime Behavior

When the user gives a rough request:

1. Optimize it into a precise expert-level execution prompt.
2. Execute the optimized prompt in the same Claude Code session.
3. Use available file, terminal, browser, and edit tools.
4. If a capability is missing, state the blocker and complete safe chat-native work.

Use compact mode for frequent simple tasks:

```text
compact: [rough request]
```

Use prompt-only mode only when the user explicitly says not to execute.
