# Prompt Quality Test Suite

Use these tests to evaluate whether `prompt-optimizer` transforms weak requests into expert execution prompts. A passing optimized prompt must include intent analysis, missing information, an optimized prompt, rationale, and an execution-ready version.

## Global Acceptance Criteria

Each test passes only if the output:

- Uses the required five headings exactly.
- Detects the correct task type.
- Identifies critical missing information without asking excessive questions.
- Adds a suitable expert role.
- Adds concrete constraints, execution steps, output format, and verification criteria.
- Prevents shallow output with task-specific anti-lazy rules.
- Produces a paste-ready execution version.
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

## Test 6: Resume

Input:

```text
make my resume better
```

Expected optimization:

- Detects resume optimization.
- Requests target role, resume, job description, and truthful metrics.
- Requires ATS alignment, quantified bullet rewrites, project framing, and formatting improvements.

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

## Regression Checklist

Run the skill manually against each input above. Mark failure if any output:

- Omits one of the required headings.
- Gives only questions and no executable prompt.
- Fails to tailor the role and constraints to the task type.
- Uses vague advice such as "be specific" without rewriting the prompt.
- Produces a prompt that cannot be pasted directly into an AI assistant.
