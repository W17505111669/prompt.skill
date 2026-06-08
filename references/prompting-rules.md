# Universal Prompting Rules

Use these rules for every optimized prompt, regardless of task type.

## Optimization Algorithm

1. Name the real outcome. Convert vague verbs such as "help", "make", "teach", "fix", or "write" into a concrete deliverable.
2. Select the best expert role. Use one role, not a committee, unless the task genuinely needs multiple phases.
3. Rebuild the request into this sequence: Goal -> Context -> Inputs -> Constraints -> Execution steps -> Output format -> Verification -> Done criteria.
4. Add the missing context that an expert would need. If unknown, ask or make a named assumption.
5. Add anti-lazy constraints that force depth, concrete deliverables, and validation.
6. Convert any broad task into scoped milestones or a first useful deliverable.
7. Preserve the user's intent and voice. Improve quality without changing the request into a different project.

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
- The prompt does not ask for unnecessary hidden reasoning.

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
