# Sample Outputs

## Example 1: Website Request

Raw request:

```text
help me build a website
```

# Intent Analysis

The user wants an AI assistant to turn a vague website request into a concrete build task. Since no audience, content, or stack is specified, the safest useful assumption is a simple portfolio or starter website.

# Missing Information

Critical questions:

- What is the website for: portfolio, business, product, event, or something else?
- Do you have a preferred stack or existing repo?
- Do you have brand assets, copy, or example sites?

Assumptions for a first executable version:

- Build a responsive portfolio-style starter website.
- Use the existing project stack if a repo is present; otherwise create a static HTML/CSS/JS site.

# Optimized Prompt

Act as a senior product-minded frontend engineer and visual designer. Build a responsive starter website for a portfolio-style use case unless a different purpose is provided. Include a polished first screen, navigation, about/value section, featured work or services, contact area, and complete mobile layout. Use the existing repo stack if present; otherwise create a static implementation. Keep styling professional, accessible, and specific rather than generic. Verify desktop and mobile rendering and fix layout issues before finishing.

# Why This Prompt Is Better

It turns "website" into a concrete deliverable, adds assumptions, defines expected sections, requires implementation, and includes responsive and accessibility verification.

# Execution Version

Act as a senior product-minded frontend engineer and visual designer. Build a responsive portfolio-style starter website. Use the existing repo stack if present; otherwise create a static HTML/CSS/JS implementation. Include a polished first screen, navigation, about/value section, featured work or services, contact area, accessible labels, and complete mobile layout. Do not stop at a design description. Verify desktop and mobile rendering, fix issues, and report the openable file or local URL plus changed files.

# Execution Result

If a workspace is available, the current agent should now build the site, verify it, and report the file path or local URL. If no workspace target exists, the agent should state that implementation is blocked by the missing project location and provide the exact files or stack choice needed to continue.

## Example 2: Internship Request

Raw request:

```text
help me get internship
```

# Intent Analysis

The user wants a practical internship preparation and application plan, likely for an early-career technical role.

# Missing Information

Questions:

- What role are you targeting?
- What is your current resume or project portfolio?
- What deadline or internship season are you aiming for?

Assumptions:

- Target: software engineering internship.
- Timeline: 12 weeks.
- User is a student or early-career candidate.

# Optimized Prompt

Act as a technical career coach. Create a 12-week software engineering internship plan for a student or early-career candidate. Include skill-gap diagnosis, resume improvements, portfolio/project plan, weekly application targets, networking scripts, interview preparation, and measurable milestones. Ask for my resume, target location, and preferred companies if needed, but provide a useful assumption-based plan immediately.

# Why This Prompt Is Better

It defines the target role, timeline, deliverables, and measurable outcomes instead of asking for vague career help.

# Execution Version

Act as a technical career coach. Create a 12-week software engineering internship plan for a student or early-career candidate. Assume I need help with resume, projects, applications, networking, and interviews. Include weekly milestones, project deliverables, application targets, outreach templates, interview drills, and a tracking system. Ask only for details that materially improve the plan.

# Execution Result

The current agent should now produce the actual 12-week internship plan, including weekly milestones, project deliverables, application targets, outreach templates, interview drills, and a tracking table.

## Example 3: Compact Mode

Raw request:

```text
$po compact: I want to understand the AI tech stack
```

# Optimized Prompt

Act as an AI learning roadmap advisor. Explain the AI technical stack for a beginner who wants a practical overview for projects and career planning. Cover programming, math, data processing, machine learning, deep learning, LLMs, RAG, agents, deployment, and evaluation. For each layer, explain what it is, why it matters, common tools, learning priority, and one project idea. Keep the answer practical and avoid a raw buzzword list.

# Execution Result

The current agent should now provide the AI technical stack overview directly without separate intent-analysis or rationale sections.

## Example 4: Portable Agent Invocation

Raw request:

```text
I want to use this in Claude Code or Cursor to fix this code.
```

# Optimized Prompt

Follow the prompt-optimizer protocol from `SKILL.md` if you can read it. Act as a senior debugging engineer. Use the current workspace and available tools to inspect the failing code, identify observed vs expected behavior, find the smallest relevant code surface, implement a durable fix, and run the closest available verification. If you cannot read files, edit files, run commands, or execute tests, state the missing capability and ask for the exact error, file contents, and reproduction command needed to proceed.

# Execution Result

The current agent should now debug using its available file, terminal, and edit capabilities, or clearly report the missing runtime capability that blocks execution.
