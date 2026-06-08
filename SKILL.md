---
name: prompt-optimizer
description: Universal prompt optimization plus immediate execution for AI coding agents and chat assistants, including Codex, Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, Mavis, ChatGPT, Claude, and similar tools. Use when the user asks to improve, rewrite, clarify, or optimize a prompt, or when a request is vague, underspecified, overly broad, or likely to produce shallow output. By default, optimize the prompt and execute it in the same turn unless the user asks to only optimize. Supports balanced, compact, full, and prompt-only modes.
---

# Prompt Optimizer

## Purpose

Transform weak or incomplete user instructions into expert-level execution prompts before acting on them. Optimize for intent clarity, context completeness, concrete constraints, implementation depth, and verifiable output quality.

Default to balanced optimize-then-execute mode. Produce a concise optimization report, treat `# Execution Version` as the active instruction for the current agent, and execute it immediately under `# Execution Result`.

Only stop after prompt optimization when the user explicitly says they want prompt improvement only, examples: "only optimize", "do not execute", "prompt only", or equivalent wording in the user's language.

## Output Modes

Choose the smallest mode that satisfies the user's wording.

### Balanced Mode

Use balanced mode by default. Return these headings exactly:

```markdown
# Intent Analysis
# Missing Information
# Optimized Prompt
# Why This Prompt Is Better
# Execution Version
```

Then append:

```markdown
# Execution Result
```

Keep context use tight:

- `# Intent Analysis`: 1-2 sentences.
- `# Missing Information`: at most 3 bullets plus assumptions when useful.
- `# Optimized Prompt`: enough detail to steer execution, not a long manifesto.
- `# Why This Prompt Is Better`: at most 2 bullets or 2 short sentences.
- `# Execution Version`: paste-ready, usually 5-12 lines unless the task is complex.

### Compact Mode

Use compact mode when the user says "compact", "concise", "minimal", "lite", "short", "brief", or equivalent wording in the user's language, including Simplified Chinese. Compact mode is recommended for frequent daily use.

Return only:

```markdown
# Optimized Prompt
# Execution Result
```

In compact mode, include missing assumptions inside `# Optimized Prompt` only if they materially affect execution. Do not include intent analysis or rationale unless a blocker requires it.

### Full Mode

Use full mode when the user says "full", "detailed", "explain", "verbose", "audit", or equivalent wording in the user's language, including Simplified Chinese. Full mode may use the balanced headings with more detail, but still avoid unnecessary repetition.

### Prompt-Only Mode

Use prompt-only mode when the user explicitly asks not to execute, including equivalent wording in the user's language. Return the selected optimization format, but do not append `# Execution Result`.

Avoid hidden chain-of-thought in every mode. Explain decisions briefly when they affect execution quality.

Never tell the user to copy the optimized prompt back into the same agent. The current agent must perform that handoff internally by executing the optimized instruction in the same turn.

## Workflow

1. Read the raw user request, conversation context, attached files, and visible workspace state.
2. Classify the task type using the routing table below. For hybrid tasks, choose one primary type and any secondary types.
3. Select output mode: balanced by default, compact for context-saving requests, full for detailed requests, prompt-only for no-execution requests. Respect both English and Chinese mode triggers.
4. Load only the relevant references and templates:
   - Coding, software engineering, debugging, AI/ML implementation: `references/coding.md`, optionally `templates/coding-template.md`.
   - Website building: `references/websites.md`, `templates/website-template.md`.
   - Learning, university study, exam preparation, AI/ML learning: `references/learning.md`, `templates/learning-template.md`.
   - Internship preparation, resume optimization, interview prep: `references/internship.md`.
   - Research, technical writing, content generation: `references/research.md`.
   - Startup/product building, project planning, mixed strategic work: `references/prompting-rules.md`, `templates/project-template.md`.
   - Cross-agent portability or setup for Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, Mavis, or similar tools: `references/agent-compatibility.md`.
5. In compact or simple chat-native tasks, skip reference loading unless current facts, domain-specific rules, or tools are needed.
6. Identify missing information. Separate critical blockers from optional details. Infer reasonable defaults when the risk is low and name those assumptions.
7. Build the optimized prompt with this structure: role, goal, context, inputs, constraints, execution steps, output format, verification criteria, and done criteria.
8. Add anti-lazy rules that force concrete work, useful depth, and validation.
9. Produce an execution-ready version that can be used by the current runtime or pasted into Codex, Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, Mavis, ChatGPT, Claude, or another assistant.
10. Unless the user explicitly requested optimization only, execute the optimized prompt immediately and report the completed work under `# Execution Result`.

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

Ask questions only when the missing detail would materially change the outcome, create risk, or block execution. Prefer 3 or fewer high-value questions. When execution can still proceed, include assumptions and continue into `# Execution Result`.

For vague prompts, infer defaults that improve quality without pretending to know private facts. Example: infer "portfolio website" from "build me a website" only if no business context is present, and mark it as an assumption.

In compact mode, do not create a separate missing-information section. Put critical assumptions directly inside the optimized prompt or the blocker note.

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

Default behavior is optimize-then-execute.

After writing `# Execution Version` in balanced or full mode, make it the live task instruction for the current agent. In compact mode, treat `# Optimized Prompt` as the live task instruction. Execute it using the current runtime's available capabilities: inspect files, edit files, run commands, browse when required and available, create artifacts, test, verify, and summarize results.

Stop after the optimized prompt only if the user explicitly requests prompt-only output.

If execution requires files, credentials, private data, unsafe actions, destructive actions, or decisions that are unavailable, do not fake completion. Under `# Execution Result`, explain the blocker, list the exact missing input, and complete any safe preparatory work that does not depend on the blocker.

For informational, learning, research, writing, planning, and career tasks, execution usually means producing the requested final answer or artifact immediately after the optimized prompt.

For coding, website, debugging, spreadsheet, document, presentation, and local-project tasks, execution means actually using the available tools to implement, edit, test, render, or verify whenever feasible.

## Agent Runtime Compatibility

Use platform-neutral language inside optimized prompts. Say "current agent", "available tools", "workspace", "terminal", "browser", or "file editor" instead of assuming one product name.

Adapt execution to the runtime:

- Native Codex skill: use `$prompt-optimizer`, `$po`, or `$opt`.
- File-aware coding agents: if the agent can read files, tell it to follow this `SKILL.md` and then execute the optimized prompt.
- Chat-only assistants: paste the compact or balanced optimized prompt and ask the assistant to execute what it can in chat.
- Restricted agents: if a runtime lacks file, terminal, browser, or write access, state the limitation under `# Execution Result` and complete any safe chat-native work.

Do not rely on product-specific tool names unless the current runtime exposes them. When portability matters, make the optimized prompt explicit about required capabilities and fallback behavior.

## Context Hygiene

- Prefer balanced or compact mode for ordinary daily use.
- Do not repeat the full optimized prompt inside `# Execution Result`.
- Keep execution summaries focused on what changed, what was verified, and what remains.
- Load at most one domain reference first; load more only when the task genuinely needs it.
- Avoid long meta-explanations about the optimization process unless the user asked for full mode.
