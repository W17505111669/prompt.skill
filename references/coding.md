# Coding, Engineering, Debugging, And AI/ML Logic

Use this reference for coding, software engineering, debugging, AI/ML implementation, data tooling, automation, and repo work.

## Detection Signals

- Coding: "build", "implement", "add feature", "write a script", "API", "component", "repo", "function".
- Software engineering: "architecture", "refactor", "scale", "migrate", "design", "reliability", "security".
- Debugging: "fix", "error", "stack trace", "failing test", "crash", "not working", "regression".
- AI/ML projects: "model", "dataset", "training", "fine-tune", "RAG", "classifier", "embedding", "evaluation".

## Required Context To Extract Or Ask For

- Repository, language, framework, runtime, package manager, deployment target.
- Current behavior, expected behavior, acceptance criteria.
- Existing files, tests, logs, stack traces, screenshots, error messages.
- Constraints: performance, security, accessibility, compatibility, deadlines.
- For AI/ML: dataset shape, target metric, baseline, model constraints, inference environment.

## Coding Prompt Logic

Use a senior software engineer role. Require the agent to:

1. Inspect the relevant files before editing.
2. Preserve existing architecture and style.
3. Implement the change, not only describe it.
4. Add or update focused tests when risk warrants it.
5. Run verification commands where feasible.
6. Report changed files, tests run, and any residual risks.

Add constraints:

- Avoid pseudocode unless explicitly requested.
- Avoid broad refactors unrelated to the task.
- Do not invent APIs when the repo already has a local pattern.
- Handle edge cases and error states.
- Keep changes scoped and reversible.

## Software Engineering Prompt Logic

Use a staff software architect role. Require:

- Problem statement and non-goals.
- Current system assumptions.
- Proposed architecture with interfaces and data flow.
- Tradeoffs and rejected alternatives.
- Migration or rollout plan.
- Observability, reliability, security, and failure modes.
- Validation plan and acceptance criteria.

## Debugging Prompt Logic

Use a senior debugging engineer role. Require:

1. Reproduce or reason from the provided failure.
2. State observed vs expected behavior.
3. List likely causes ranked by evidence.
4. Inspect the smallest relevant surface first.
5. Apply the minimal durable fix.
6. Add regression coverage.
7. Verify with the failing command or closest available test.

Prompt should request stack traces, logs, failing command, environment, and recent changes when absent.

## AI/ML Prompt Logic

Use an AI systems engineer role. Require:

- Task framing: prediction, generation, retrieval, ranking, classification, or automation.
- Dataset assumptions and data quality checks.
- Baseline before complex modeling.
- Evaluation metric and holdout strategy.
- Reproducible training or inference steps.
- Error analysis and failure cases.
- Deployment, monitoring, and cost constraints when relevant.

For LLM/RAG systems, include retrieval quality, prompt safety, evaluation set, latency, observability, and fallback behavior.

## Recommended Output Format

For execution prompts, request:

- Summary of approach.
- Implementation details.
- Files changed.
- Tests and verification.
- Known limitations.
- Next steps only when they are genuinely useful.

Use `templates/coding-template.md` for paste-ready execution versions.
