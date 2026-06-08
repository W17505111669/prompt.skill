# Changelog

## 2026-06-09

### Package validation hardening

- What was wrong: package validation did not check `agents/openai.yaml`, so Codex UI metadata could drift from the Skill without being caught.
- Why it mattered: the Skill can still validate as a basic `SKILL.md` package while becoming harder to discover or invoke cleanly in Codex.
- What changed: `scripts/validate_package.py` now requires and validates the OpenAI agent metadata file, including display name, short description, default prompt, and implicit invocation policy.
- Expected impact: future edits should preserve both runtime entry files and UI-facing metadata.
- Risks: the validator intentionally checks exact metadata strings, so deliberate metadata changes should update the validator in the same commit.
- Verification evidence: run `python .\scripts\validate_package.py` from the package root.
- Remaining weaknesses: validation still uses lightweight text checks instead of a full YAML parser to keep the project dependency-free.
- Next priorities: add a small fixture-based regression test if metadata formats become more complex.

### Frontmatter parsing hardening

- What was wrong: package validation expected LF-style YAML frontmatter delimiters and could reject otherwise valid files using CRLF line endings.
- Why it mattered: this project is maintained on Windows, where line-ending changes are common.
- What changed: frontmatter parsing now accepts both LF and CRLF delimiters.
- Expected impact: validation should be more stable across editors, Git settings, and agent runtimes.
- Risks: the parser remains intentionally minimal and supports only the simple key-value frontmatter shape required by this Skill.
- Verification evidence: run `python .\scripts\validate_package.py` and the skill-creator `quick_validate.py` checks.
- Remaining weaknesses: multiline YAML values are not supported because this package does not need them.
- Next priorities: keep the frontmatter schema simple unless the Skill metadata requirements change.
