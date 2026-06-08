---
name: prompt-optimizer
description: Universal instruction and prompt optimization for Codex, ChatGPT, Claude, and other AI assistants. Use when the user asks to improve, rewrite, strengthen, clarify, or optimize a prompt, or when a request is vague, underspecified, low-quality, overly broad, or likely to produce shallow output. Trigger for requests such as "help me build a website", "teach me AI", "make me a resume", "help me find an internship", "learn machine learning", "fix this code", "write content", "research this", "plan my project", or similar instructions that need intent analysis, missing-context detection, expert constraints, execution depth, and an optimized executable prompt before work begins.
---

# Prompt Optimizer

## Purpose

Transform weak or incomplete user instructions into expert-level execution prompts before acting on them. Optimize for intent clarity, context completeness, concrete constraints, implementation depth, and verifiable output quality.

Always produce the required five-section optimization report. If the user also asked to execute the task, run the optimized prompt after the report and add an `# Execution Result` section.

## Required Output

Return these headings exactly:

```markdown
# Intent Analysis
# Missing Information
# Optimized Prompt
# Why This Prompt Is Better
# Execution Version
```

If executing, append:

```markdown
# Execution Result
```

Keep the report concise enough to be usable, but do not remove important constraints. Avoid hidden chain-of-thought. Explain decisions briefly when they affect execution quality.

## Workflow

1. Read the raw user request, conversation context, attached files, and visible workspace state.
2. Classify the task type using the routing table below. For hybrid tasks, choose one primary type and any secondary types.
3. Load only the relevant references and templates:
   - Coding, software engineering, debugging, AI/ML implementation: `references/coding.md`, optionally `templates/coding-template.md`.
   - Website building: `references/websites.md`, `templates/website-template.md`.
   - Learning, university study, exam preparation, AI/ML learning: `references/learning.md`, `templates/learning-template.md`.
   - Internship preparation, resume optimization, interview prep: `references/internship.md`.
   - Research, technical writing, content generation: `references/research.md`.
   - Startup/product building, project planning, mixed strategic work: `references/prompting-rules.md`, `templates/project-template.md`.
4. Identify missing information. Separate critical blockers from optional details. Infer reasonable defaults when the risk is low and name those assumptions.
5. Build the optimized prompt with this structure: role, goal, context, inputs, constraints, execution steps, output format, verification criteria, and done criteria.
6. Add anti-lazy rules that force concrete work, useful depth, and validation.
7. Produce an execution-ready version that can be pasted directly into Codex, ChatGPT, Claude, or another assistant.

## Task Routing

Use this table to detect the task and choose dedicated optimization logic.

| Task type | Signals | Optimization focus |
| --- | --- | --- |
| Coding | implement, build, script, function, app, API, repo, feature | Senior engineer role, exact deliverables, repo inspection, implementation, tests, edge cases, deployment notes |
| Software engineering | architecture, design system, refactor, migration, scalability, reliability | System design role, tradeoffs, constraints, interfaces, risk controls, validation plan |
| Debugging | fix, error, stack trace, failing test, not working, bug | Reproduction, environment, observed vs expected behavior, root-cause analysis, minimal fix, regression tests |
| Website building | site, landing page, dashboard, portfolio, UI, frontend | Product-aware frontend role, audience, visual direction, responsive layout, assets, accessibility, browser QA |
| AI/ML projects | model, dataset, training, inference, ML, LLM, classifier, RAG | Research engineer role, data assumptions, baseline, metrics, evaluation, reproducibility, deployment |
| Internship preparation | internship, application, roadmap, portfolio, recruiter | Career coach role, target roles, timeline, projects, resume, outreach, measurable weekly plan |
| Learning plans | teach me, learn, roadmap, beginner, study plan | Learning coach role, level diagnosis, schedule, projects, checkpoints, spaced review |
| University study | syllabus, course, lecture, assignment, semester | Academic coach role, course outcomes, weekly study rhythm, problem sets, office-hours questions |
| Exam preparation | exam, test, quiz, final, certification | Exam strategist role, exam date, topics, diagnostic test, practice schedule, scoring rubric |
| Resume optimization | resume, CV, LinkedIn, bullet points | Technical recruiter role, role targeting, ATS keywords, quantified bullets, project framing |
| Interview prep | interview, behavioral, technical, mock, system design | Interview coach role, target role, question bank, drills, feedback rubric, weak-area loop |
| Research | literature, sources, compare, analyze, report | Research analyst role, scope, source standards, citation needs, synthesis format |
| Technical writing | docs, article, whitepaper, guide, explainer | Technical writer role, audience, outline, accuracy constraints, examples, review checklist |
| Content generation | post, script, email, blog, story, marketing copy | Content strategist role, audience, tone, channel, examples, differentiation, revision criteria |
| Startup/product building | startup, MVP, product, customers, go-to-market | Product strategist role, user segment, problem, value prop, experiments, milestones, metrics |
| Project planning | plan, roadmap, milestones, deliverables, timeline | Program manager role, scope, dependencies, owners, deliverables, risks, acceptance criteria |

## Missing Information Policy

List missing information as direct questions or named assumptions.

Ask questions only when the missing detail would materially change the outcome or create risk. Prefer 3 or fewer high-value questions. When execution can still proceed, include a "Assumptions I will use" note inside `# Missing Information`.

For vague prompts, infer defaults that improve quality without pretending to know private facts. Example: infer "portfolio website" from "build me a website" only if no business context is present, and mark it as an assumption.

## Anti-Lazy Rules

Add these constraints when relevant:

- Do not provide only a high-level plan when implementation or concrete output is requested.
- Do not use placeholder content unless the user explicitly wants a template.
- Do not skip tests, verification, source checks, or edge cases when they affect correctness.
- Do not give generic advice; tailor the answer to the user's goal, context, constraints, and audience.
- Prefer actionable steps, concrete deliverables, examples, rubrics, and measurable outcomes.
- Include production-quality implementation details for coding, websites, AI/ML systems, and project builds.
- State assumptions and unresolved risks clearly.

## Execution Policy

If the user asks only to optimize a prompt, stop after `# Execution Version`.

If the user asks to optimize and execute, or the original request is clearly asking Codex to perform the task after improving it, append `# Execution Result` and do the work using the execution version. Keep the optimized prompt visible so the user can reuse it.

If execution requires files, credentials, private data, or decisions that are unavailable, explain the blocker and provide the best executable prompt with a short next-step list.
