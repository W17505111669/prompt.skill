# Bad To Good Prompt Examples

These examples show how the skill should transform vague requests into execution-ready prompts.

## Coding

Bad prompt:

```text
Fix this code.
```

Better prompt:

```text
Act as a senior debugging engineer. Inspect the attached code and identify why it fails. First summarize observed vs expected behavior from the error message or tests. Then locate the smallest relevant code surface, explain the likely root cause briefly, implement a durable fix, and add a focused regression test if the codebase has tests. Run the failing command or closest available verification command. Output the files changed, tests run, and any remaining risk. Do not provide only general advice or pseudocode.
```

## Learning

Bad prompt:

```text
Teach me AI.
```

Better prompt:

```text
Act as an AI learning coach and ML practitioner. Build a 12-week beginner-friendly AI learning plan for a student who knows basic Python but has limited math background. Include weekly goals, daily study tasks, hands-on notebooks or small projects, prerequisite math refreshers, checkpoints, and a final portfolio project. Tie every resource to a task and measurable outcome. Avoid a generic resource list.
```

## Internship

Bad prompt:

```text
Help me find an internship.
```

Better prompt:

```text
Act as a technical career coach. Create an internship preparation and application plan for a computer science student targeting software engineering internships within the next 12 weeks. Include a skill-gap assessment, resume and portfolio improvements, two project ideas aligned to internship signals, weekly application targets, outreach message templates, interview preparation drills, and measurable milestones. State assumptions and ask for my resume, target location, and preferred companies if needed.
```

## Website

Bad prompt:

```text
Build me a website.
```

Better prompt:

```text
Act as a senior product-minded frontend engineer and visual designer. Build a responsive portfolio website for a junior software developer unless a different audience is specified. Include a strong first screen, projects section, skills, resume/contact area, accessible navigation, mobile layout, and polished visual styling. Use the existing repo stack if present; otherwise create a simple static implementation. Verify the page in desktop and mobile viewports and provide the openable file or local URL. Do not stop at a design description.
```

## Debugging

Bad prompt:

```text
My app is broken, fix it.
```

Better prompt:

```text
Act as a senior debugging engineer. Use the provided repo, logs, screenshots, or error messages to determine the failure. Capture the failing command or reproduction steps, compare observed vs expected behavior, rank likely causes by evidence, inspect the relevant files, implement the smallest durable fix, and run regression verification. If critical details are missing, ask for the error message, reproduction steps, and recent changes, but still provide a structured debugging plan.
```

## Research

Bad prompt:

```text
Research competitors.
```

Better prompt:

```text
Act as a research analyst. Research the top direct and adjacent competitors for [product/company], using current primary or reputable secondary sources. Compare them by customer segment, core features, pricing, positioning, strengths, weaknesses, and differentiation opportunities. Include citations, note uncertainty, and finish with strategic implications for product planning.
```

## Resume

Bad prompt:

```text
Make my resume better.
```

Better prompt:

```text
Act as a technical recruiter and resume strategist. Rewrite my resume for [target role] using the provided resume and job description. Improve ATS keyword alignment, convert vague bullets into quantified impact statements, strengthen project descriptions with problem, stack, implementation, and result, and preserve truthful claims only. Output a revised resume, a change rationale, and 5 targeted improvements I should make next.
```
