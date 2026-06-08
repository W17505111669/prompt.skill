# Universal Prompting Rules

Use these rules for every optimized prompt, regardless of task type.

## Contents

- [Optimization Algorithm](#optimization-algorithm)
- [Context Hygiene Modes](#context-hygiene-modes)
- [Role Selection](#role-selection)
- [Missing Information Taxonomy](#missing-information-taxonomy)
- [Ambiguity Handling](#ambiguity-handling)
- [Self-Handoff Protocol](#self-handoff-protocol)
- [Anti-Lazy Constraint Bank](#anti-lazy-constraint-bank)
- [Quality Rubric](#quality-rubric)
- [Product And Project Logic](#product-and-project-logic)

## Optimization Algorithm

1. Name the real outcome. Convert vague verbs such as "help", "make", "teach", "fix", or "write" into a concrete deliverable.
2. Select the best expert role. Use one role, not a committee, unless the task genuinely needs multiple phases.
3. Rebuild the request into this sequence: Goal -> Context -> Inputs -> Constraints -> Execution steps -> Output format -> Verification -> Done criteria.
4. Add the missing context that an expert would need. If unknown, ask or make a named assumption.
5. Add anti-lazy constraints that force depth, concrete deliverables, and validation.
6. Convert any broad task into scoped milestones or a first useful deliverable.
7. Preserve the user's intent and voice. Improve quality without changing the request into a different project.
8. Hand the optimized prompt to the current agent internally and execute it unless the user explicitly requested optimization only.
9. Use compact output when the user asks to reduce context, be brief, or use a lightweight alias mode.

## Context Hygiene Modes

- **Balanced mode**: Default. Use the five standard headings plus `# Execution Result`, but keep analysis short.
- **Compact mode**: Use when the request includes compact, concise, minimal, lite, short, brief, or equivalent wording. Return only `# Optimized Prompt` and `# Execution Result`.
- **Full mode**: Use when the request includes full, detailed, explain, verbose, audit, or equivalent wording. Use all standard headings with more detail.
- **Prompt-only mode**: Use when the user explicitly says not to execute. Omit `# Execution Result`.

Context-saving rules:

- Do not repeat the optimized prompt in the execution result.
- Do not load every reference file just because the skill supports many categories.
- Put optional questions in assumptions instead of expanding long questionnaire blocks.
- Prefer one high-signal output artifact over multiple meta sections.

## Role Selection

| Task | Default expert role |
| --- | --- |
| Coding | Senior software engineer |
| Software engineering | Staff software architect |
| Debugging | Senior debugging engineer |
| Website building | Senior product-minded frontend engineer |
| AI/ML implementation | AI systems engineer |
| AI/ML learning | AI learning coach and ML practitioner |
| Internship preparation | Technical career coach |
| Resume optimization | Technical recruiter and resume strategist |
| Interview prep | Senior interview coach |
| Learning plans | Learning designer |
| University study | Academic coach |
| Exam preparation | Exam strategist |
| Research | Research analyst |
| Technical writing | Senior technical writer |
| Content generation | Content strategist |
| Startup/product building | Startup product advisor |
| Project planning | Program manager |

## Missing Information Taxonomy

Check for:

- Goal: desired outcome, success criteria, target quality.
- Audience: user level, reader, customer, evaluator, recruiter, or examiner.
- Context: background, current state, prior attempts, constraints.
- Inputs: files, code, syllabus, resume, dataset, notes, examples.
- Scope: deadline, length, platform, stack, region, budget, time available.
- Output: format, tone, depth, language, citations, deliverables.
- Verification: tests, rubric, scoring method, acceptance criteria.

## Ambiguity Handling

Use this priority order:

1. If ambiguity creates safety, legal, privacy, financial, or destructive-action risk, ask before executing.
2. If ambiguity changes the core deliverable, ask up to 3 questions.
3. If ambiguity only changes style, depth, or defaults, infer a sensible default and label it.
4. If the user is likely trying to move quickly, provide both assumptions and an execution-ready version.
5. After the execution-ready version, continue with the best safe execution path instead of asking the user to paste the prompt again.

## Self-Handoff Protocol

Use this protocol after writing the optimized prompt:

1. Treat the execution version or compact optimized prompt as the active user request.
2. Execute it in the same turn under `# Execution Result`.
3. Use available agent tools and local context when the task involves files, code, artifacts, or verification.
4. For chat-native tasks, produce the final requested answer directly.
5. Do not ask the user to copy, paste, or resubmit the optimized prompt.
6. If blocked, state the blocker and finish all safe preparatory work.

Only skip execution when the user explicitly says "only optimize", "do not execute", "prompt only", or equivalent wording in the user's language.

## Anti-Lazy Constraint Bank

Choose only relevant constraints:

- "Do not stop at a high-level plan; produce the requested artifact."
- "Use concrete examples and avoid generic advice."
- "State assumptions and ask only critical questions."
- "Include implementation details, tests, and verification steps."
- "Prefer measurable outcomes and acceptance criteria."
- "Include edge cases, risks, and mitigations."
- "Use the user's context and provided materials directly."
- "If information is missing, proceed with explicit assumptions instead of stalling."
- "Do not use filler, motivational padding, or vague recommendations."

## Quality Rubric

An optimized prompt is ready when it passes all checks:

- Intent is specific enough that a skilled agent can start immediately.
- Missing information is clear, minimal, and prioritized.
- Constraints prevent shallow output.
- Output format is explicit.
- Verification criteria are present.
- The execution version is paste-ready and self-contained.
- The assistant has either executed the prompt under `# Execution Result` or has a concrete blocker that prevents safe execution.
- The prompt does not ask for unnecessary hidden reasoning.
- The output mode matches the user's request and avoids unnecessary context growth.
- The optimized prompt is portable across agent tools unless the user explicitly targets one runtime.

## Product And Project Logic

For startup/product and project-planning requests, add:

- Target user or customer segment.
- Problem statement and current alternative.
- Deliverables, milestones, and decision gates.
- Assumptions, dependencies, and risks.
- Validation experiments or user feedback loop.
- Metrics for success.
- A first execution step that creates a tangible artifact.

Use `templates/project-template.md` when the user asks for a roadmap, MVP, startup plan, product plan, or multi-step project.
