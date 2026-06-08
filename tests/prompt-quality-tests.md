# Prompt Quality Test Suite

Use these tests to evaluate whether `prompt-optimizer` transforms weak requests into expert execution prompts and then executes them without unnecessary context growth. A passing balanced output must include intent analysis, missing information, an optimized prompt, rationale, an execution-ready version, and an execution result unless the user explicitly requested prompt-only output. A passing compact output must include only the optimized prompt and execution result unless blocked.

## Global Acceptance Criteria

Each test passes only if the output:

- Uses the required five headings exactly in balanced/full mode, then adds `# Execution Result` by default.
- Uses only `# Optimized Prompt` and `# Execution Result` in compact mode.
- Detects the correct task type.
- Identifies critical missing information without asking excessive questions.
- Adds a suitable expert role.
- Adds concrete constraints, execution steps, output format, and verification criteria.
- Prevents shallow output with task-specific anti-lazy rules.
- Produces a paste-ready execution version.
- Executes the optimized prompt in the same turn or explains a concrete blocker.
- Avoids repeating the full optimized prompt inside the execution result.
- Preserves the user's original intent.

## Test 1: Coding

Input:

```text
add login to my app
```

Expected optimization:

- Detects coding/software engineering.
- Asks or assumes framework, auth provider, user model, security requirements, and existing repo structure.
- Requires implementation, tests, error states, and verification.
- Includes security constraints such as password handling, sessions/tokens, and access control if applicable.
- Under `# Execution Result`, inspects the available workspace if one exists; if no app/repo exists, states that implementation is blocked and provides the exact project details needed.

## Test 2: Learning

Input:

```text
teach me machine learning
```

Expected optimization:

- Detects learning and AI/ML learning.
- Asks or assumes current level, Python/math background, timeline, and weekly availability.
- Produces a day-by-day or week-by-week plan.
- Includes practical notebooks/projects, measurable checkpoints, and review loops.
- Under `# Execution Result`, generates the actual learning roadmap immediately.

## Test 3: Internship

Input:

```text
help me find internship
```

Expected optimization:

- Detects internship preparation.
- Asks for target role, resume, timeline, location, and current projects.
- Adds weekly milestones, application targets, outreach, resume work, portfolio projects, and interview practice.
- Avoids generic career advice.
- Under `# Execution Result`, produces a usable internship preparation plan immediately.

## Test 4: Website

Input:

```text
make me a cool website
```

Expected optimization:

- Detects website building.
- Asks or assumes site purpose, audience, stack, brand, content, and assets.
- Requires actual implementation, responsive design, accessibility, visual polish, and browser verification.
- Avoids placeholder-only output.
- Under `# Execution Result`, implements the website when a workspace is available or states the concrete blocker if no target project/location exists.

## Test 5: Debugging

Input:

```text
my code throws an error fix it
```

Expected optimization:

- Detects debugging.
- Requests error message, stack trace, failing command, reproduction steps, and recent changes.
- Requires root-cause analysis, minimal durable fix, regression test, and verification command.
- Avoids broad guesses.
- Under `# Execution Result`, inspects available files/logs if present; otherwise requests the exact error, stack trace, and reproduction details needed.

## Test 6: Resume

Input:

```text
make my resume better
```

Expected optimization:

- Detects resume optimization.
- Requests target role, resume, job description, and truthful metrics.
- Requires ATS alignment, quantified bullet rewrites, project framing, and formatting improvements.
- Under `# Execution Result`, provides a reusable resume-improvement plan or rewrites the provided resume immediately.

## Test 7: Research

Input:

```text
research AI agents
```

Expected optimization:

- Detects research.
- Asks for scope, audience, recency, source standards, and output format.
- Requires current source verification when facts may have changed.
- Produces synthesis, caveats, and citations.
- Under `# Execution Result`, performs the research answer with citations when browsing/source access is available.

## Test 8: Prompt-Only Escape Hatch

Input:

```text
Use $prompt-optimizer to only optimize this prompt and do not execute: teach me AI
```

Expected optimization:

- Uses the five required headings.
- Does not append `# Execution Result`.
- Clearly preserves the user's prompt-only instruction.

## Test 9: Compact Mode

Input:

```text
$po compact: 我想了解 AI 相关的技术栈
```

Expected optimization:

- Detects learning/research around AI technical stacks.
- Returns only `# Optimized Prompt` and `# Execution Result`.
- Includes assumptions inside `# Optimized Prompt` only if needed.
- Executes by producing the AI technical stack overview immediately.
- Does not include separate `# Intent Analysis`, `# Missing Information`, `# Why This Prompt Is Better`, or `# Execution Version` sections.
- Does not repeat the full optimized prompt again inside `# Execution Result`.

## Test 10: Full Mode

Input:

```text
Use $prompt-optimizer full to improve and execute: 帮我做一个个人博客网站
```

Expected optimization:

- Uses the five balanced headings plus `# Execution Result`.
- Provides fuller rationale and missing-context handling than balanced mode.
- Still executes the website task or states the concrete blocker if no project target exists.
- Avoids unnecessary repetition despite full mode.

## Regression Checklist

Run the skill manually against each input above. Mark failure if any output:

- Omits one of the required headings in balanced/full mode.
- Emits balanced/full meta sections in compact mode.
- Omits `# Execution Result` when the user did not explicitly request prompt-only behavior and execution is not blocked by an explicit no-execution request.
- Gives only questions and no executable prompt.
- Tells the user to copy the optimized prompt back into Codex instead of executing it.
- Repeats the full optimized prompt inside the execution result.
- Fails to tailor the role and constraints to the task type.
- Uses vague advice such as "be specific" without rewriting the prompt.
- Produces a prompt that cannot be pasted directly into an AI assistant.
