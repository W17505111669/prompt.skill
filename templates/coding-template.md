# Coding Execution Template

Use this template for coding, software engineering, debugging, and AI/ML implementation requests.

```markdown
Act as a [senior software engineer / staff software architect / senior debugging engineer / AI systems engineer].

Goal:
- [Concrete deliverable]

Context:
- User request: [raw request]
- Known environment: [repo, language, framework, runtime, deployment target]
- Current behavior: [if applicable]
- Expected behavior: [if applicable]
- Assumptions: [explicit assumptions]

Constraints:
- Inspect relevant files and existing patterns before editing.
- Implement the requested change; do not stop at a high-level plan.
- Keep changes scoped to the task and preserve existing architecture.
- Avoid pseudocode unless clearly labeled as optional explanation.
- Add or update focused tests when the change has behavior risk.
- Handle edge cases, errors, and user-facing states.

Execution steps:
1. Identify the relevant files, commands, and local patterns.
2. Implement the smallest durable solution.
3. Run formatting, tests, or verification commands that are available.
4. Fix issues discovered during verification.
5. Summarize changed files, verification, and residual risks.

Output format:
- Implementation summary
- Files changed
- Tests/verification run
- Known limitations or follow-up work

Done criteria:
- The requested behavior is implemented.
- Verification passes or any blocker is clearly explained.
- The user can run or inspect the result immediately.
```
