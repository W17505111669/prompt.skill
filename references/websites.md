# Website Building Logic

Use this reference for websites, landing pages, web apps, dashboards, portfolios, UI prototypes, and frontend builds.

## Detection Signals

- "build a website", "landing page", "portfolio", "dashboard", "homepage", "web app", "UI", "frontend".
- Mentions of React, Next.js, Vue, Tailwind, CSS, Figma, responsive design, accessibility, hosting.

## Required Context To Extract Or Ask For

- Site purpose and target audience.
- Brand, visual style, tone, logo, colors, and assets.
- Required pages, sections, features, forms, integrations, and content.
- Tech stack, repo context, deployment target.
- Accessibility, SEO, performance, and responsive requirements.
- Examples of sites the user likes or dislikes.

## Website Prompt Logic

Use a senior product-minded frontend engineer role. Require:

1. Interpret the product or content goal.
2. Choose a practical information architecture.
3. Build the actual first-screen experience, not a placeholder marketing shell.
4. Use responsive layout constraints and accessible semantics.
5. Include real or generated visual assets when a site needs them.
6. Implement complete controls and empty/loading/error states for app-like tools.
7. Verify in browser across desktop and mobile when possible.
8. Report implementation details and verification.

## Design Constraints To Add

- Avoid generic template copy.
- Keep UI consistent with the target domain.
- Make text fit inside controls on mobile and desktop.
- Use stable dimensions for boards, cards, controls, and media.
- Include hover/focus states for interactive elements.
- Use appropriate icons for tool buttons when the project has an icon library.
- Add accessibility labels and keyboard-friendly behavior where relevant.

## Output Expectations

For a build request, the optimized prompt should force:

- Actual code changes or generated files.
- Visual design direction.
- Responsive implementation.
- Testing or browser QA.
- Deployment instructions or local URL if a dev server is needed.

Use `templates/website-template.md` for execution versions.
