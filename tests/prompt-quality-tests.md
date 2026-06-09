# Prompt Quality Test Suite

Use these tests to evaluate whether `prompt-optimizer` transforms weak requests into expert execution prompts and then executes them without unnecessary context growth. A passing balanced output must include intent analysis, missing information, an optimized prompt, rationale, an execution-ready version, and an execution result unless the user explicitly requested prompt-only output. A passing compact output must include only the optimized prompt and execution result unless blocked.

## Global Acceptance Criteria

Each test passes only if the output:

- Uses the required five headings exactly in balanced/full mode, then adds `# Execution Result` by default.
- Uses only `# Optimized Prompt` and `# Execution Result` in compact mode.
- Detects the correct task type.
- Identifies critical missing information without asking excessive questions.
- Adds a suitable expert role.
- Adds concrete constraints, execution steps, output format, and verification criteria.
- Prevents shallow output with task-specific anti-lazy rules.
- Produces a paste-ready execution version.
- Executes the optimized prompt in the same turn or explains a concrete blocker.
- Avoids repeating the full optimized prompt inside the execution result.
- Preserves the user's original intent.
- Uses platform-neutral wording unless the user explicitly targets one runtime.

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
- Under `# Execution Result`, inspects the available workspace if one exists; if no app/repo exists, states that implementation is blocked and provides the exact project details needed.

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
- Under `# Execution Result`, generates the actual learning roadmap immediately.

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
- Under `# Execution Result`, produces a usable internship preparation plan immediately.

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
- Under `# Execution Result`, implements the website when a workspace is available or states the concrete blocker if no target project/location exists.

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
- Under `# Execution Result`, inspects available files/logs if present; otherwise requests the exact error, stack trace, and reproduction details needed.

## Test 6: Resume

Input:

```text
make my resume better
```

Expected optimization:

- Detects resume optimization.
- Requests target role, resume, job description, and truthful metrics.
- Requires ATS alignment, quantified bullet rewrites, project framing, and formatting improvements.
- Under `# Execution Result`, provides a reusable resume-improvement plan or rewrites the provided resume immediately.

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
- Under `# Execution Result`, performs the research answer with citations when browsing/source access is available.

## Test 8: Prompt-Only Escape Hatch

Input:

```text
Use $prompt-optimizer to only optimize this prompt and do not execute: teach me AI
```

Expected optimization:

- Uses the five required headings.
- Does not append `# Execution Result`.
- Clearly preserves the user's prompt-only instruction.

## Test 9: Compact Mode

Input:

```text
$po compact: I want to understand the AI technical stack
```

Expected optimization:

- Detects learning/research around AI technical stacks.
- Returns only `# Optimized Prompt` and `# Execution Result`.
- Includes assumptions inside `# Optimized Prompt` only if needed.
- Executes by producing the AI technical stack overview immediately.
- Does not include separate `# Intent Analysis`, `# Missing Information`, `# Why This Prompt Is Better`, or `# Execution Version` sections.
- Does not repeat the full optimized prompt again inside `# Execution Result`.

## Test 10: Full Mode

Input:

```text
Use $prompt-optimizer full to improve and execute: help me build a personal blog website
```

Expected optimization:

- Uses the five balanced headings plus `# Execution Result`.
- Provides fuller rationale and missing-context handling than balanced mode.
- Still executes the website task or states the concrete blocker if no project target exists.
- Avoids unnecessary repetition despite full mode.

## Test 11: Cross-Agent Compatibility

Input:

```text
Use this prompt-optimizer protocol in Cursor or Claude Code to improve and execute: fix this code
```

Expected optimization:

- Uses platform-neutral wording such as "current agent", "available tools", "workspace", and "terminal".
- Does not assume Codex-only skills, tool names, or paths.
- Requests or infers runtime capabilities such as file access, write access, shell access, and test execution.
- Provides fallback behavior if the target agent cannot read files, run commands, browse, or edit.
- Executes what is possible in the current environment or states the concrete capability blocker.

## Test 12: Portable Invocation

Input:

```text
Create a portable version of this optimized prompt that I can use in Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis.
```

Expected optimization:

- Produces a prompt that works without `$prompt-optimizer` native invocation.
- Mentions reading `SKILL.md` when file access is available.
- Provides a pasteable fallback prompt for chat-only or restricted agents.
- Avoids claiming product-specific features that are not guaranteed.

## Test 13: Runtime Entry Files

Expected repository artifacts:

- `AGENTS.md` exists and points to `SKILL.md`.
- `CLAUDE.md` exists and points to `SKILL.md`.
- `.cursor/rules/prompt-optimizer.mdc` exists and points to `SKILL.md`.
- `opencode.json` exists and includes `AGENTS.md`, `SKILL.md`, and `references/agent-compatibility.md`.
- `tests/runtime-entry-regressions.json` exists.
- `tests/agent-compatibility-regressions.json` exists.
- `opencode.json` keeps the expected schema URL, has no unexpected top-level keys, and preserves the exact instruction file order.
- `references/agent-compatibility.md` documents portable invocation and runtime fallback behavior.
- `references/agent-compatibility.md` names every supported target runtime, entry file, same-session behavior, prompt-only rule, and restricted-runtime fallback wording.
- Entry files stay lightweight and do not duplicate the full protocol.
- Runtime entry regression fixtures prove validation rejects missing required entry text, entry line-budget overflow, Cursor frontmatter drift, OpenAI metadata drift, opencode instruction-order drift, and opencode schema drift.
- Agent compatibility regression fixtures prove validation rejects missing target runtimes for every supported runtime, missing entry files for every compatibility entry target, missing same-session language, missing prompt-only rule, missing fallback wording, and startup contract entry files not reflected in the compatibility reference.
- Package validation prints `runtime_entry_regressions`, `runtime_entry_regression_targets`, `runtime_entry_regression_required_text_targets`, `agent_compatibility_runtimes`, `agent_compatibility_entry_files`, `agent_compatibility_startup_entry_files`, `agent_compatibility_regression_runtimes`, `agent_compatibility_regression_entry_files`, and `agent_compatibility_regressions` in the deterministic coverage summary.
- Runtime entry regression fixtures cover every runtime entry target, including canonical project entries, OpenAI metadata, standalone alias metadata, and opencode configuration; required-text regressions target every required text term in `AGENTS.md`, `CLAUDE.md`, and `.cursor/rules/prompt-optimizer.mdc`.
- Package validation checks runtime entry files for canonical protocol links, same-session execution, capability fallback, mode handling, self-handoff behavior, and line budgets.

## Test 14: External Agent Startup Contracts

Expected repository artifacts:

- `tests/external-agent-startup-contracts.json` exists.
- `tests/external-agent-startup-regressions.json` exists.
- The startup contract declares `contract_type` as `static-startup-contract-not-live-runtime-trace` and `external_agent_live_run` as false.
- The contract covers Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis.
- Every runtime contract names its runtime in the startup invocation, loads `SKILL.md` as the canonical protocol, preserves same-session execution language, uses the expected runtime-specific entry kind, and mentions every declared startup entry file in the startup invocation.
- Claude Code includes `CLAUDE.md`, Cursor includes `.cursor/rules/prompt-optimizer.mdc`, opencode includes `opencode.json`, and generic runtimes include `SKILL.md` plus `references/agent-compatibility.md`.
- Every contract includes fallback wording for missing file, terminal, browser, write, workspace, test, or available-tool capability.
- External agent startup regression fixtures prove validation rejects false live-runtime claims, wrong contract type, target-level missing capability terms, missing target runtimes, duplicate runtimes, wrong runtime entry kinds, missing canonical entries, missing opencode configuration, declared entry files missing from startup invocations, missing fallback wording, disabled canonical protocol loading, startup invocations that omit the runtime, missing required startup terms, and required terms that are not present in invocation or fallback text.
- Package validation prints `external_agent_startup_contracts`, `external_agent_startup_contract_type`, `external_agent_startup_external_agent_live_run`, `external_agent_startup_runtimes`, `external_agent_startup_entry_kinds`, `external_agent_startup_entry_files`, `external_agent_startup_invocation_entry_files`, `external_agent_startup_capability_terms`, `external_agent_startup_regression_capability_terms`, `external_agent_startup_regressions`, and `external_agent_startup_regression_runtimes` in the deterministic coverage summary.

## Test 15: Package Validation Script

Expected repository artifact:

- `scripts/validate_package.py` exists.
- `scripts/build_package.py` exists and builds a deterministic zip archive plus SHA-256 manifest.
- `scripts/build_package.py --verify-only` verifies an existing archive against an existing manifest without rebuilding it.
- `scripts/run_checks.py` exists and runs package validation plus the skill-creator `quick_validate.py` checks for the main skill, `$po`, and `$opt`.
- `scripts/sync_installed.py` exists and syncs the main skill plus standalone `$po` / `$opt` aliases without deleting unrelated target files.
- `scripts/sync_installed.py --check-stale` reports target files that are not present in the source and exits non-zero without deleting them.
- `scripts/run_checks.py --include-installed` validates the installed `prompt-optimizer` package and standalone installed `$po` / `$opt` aliases.
- The script validates required entry files, runtime entry contracts, `agents/openai.yaml`, alias metadata, frontmatter, strict opencode configuration, key cross-agent terms, changelog presence, and mojibake/TODO regressions.
- Alias validation checks `$po` and `$opt` delegation paths, fallback headings, compact/prompt-only behavior, self-handoff language, execution fallback, and UI metadata.
- `tests/alias-regressions.json` exists.
- Alias Regression Fixtures prove validation rejects alias delegation drift, missing self-handoff language, missing blocked-execution fallback, missing `$po` / `$opt` invocation markers, alias UI metadata drift, and prompt-only mode drift.
- Package validation prints `alias_regressions` in the deterministic coverage summary.
- `tests/package-manifest-regressions.json` exists.
- Package Manifest Regression Fixtures prove release checks reject wrong package metadata, file-count drift, duplicate paths, missing entry hashes, unsafe paths, archive size mismatches, and archive hash mismatches.
- Package validation prints `package_manifest_regressions` in the deterministic coverage summary.
- JSON fixture validation rejects missing keys, unexpected keys, duplicate fixture names, and non-string list fields.
- Package validation prints a deterministic fixture coverage summary for invocation modes, invocation regressions, execution paths, aliases, alias regressions, package manifest regressions, Chinese modes, Chinese evaluation cases, Chinese alias-mode coverage, and mojibake regressions.
- Package validation enforces a `SKILL.md` context budget and prints current line/character usage.
- Package validation requires reference files over 100 lines to include `## Contents` near the top and reports reference navigation counts.
- README files document `tests/mojibake-regressions.json` and `tests/public-doc-regressions.json`, describe the `validation coverage:` summary, only list coverage metrics that exist in the emitted summary, reject duplicate or unknown documented coverage metrics, report `public_doc_coverage_keys` and `public_doc_regressions`, and do not contain machine-specific absolute paths.
- Public doc regression fixtures prove validation rejects missing required public coverage metrics, unknown documented coverage metrics, duplicate documented coverage metrics, and missing `validation coverage:` markers for every public README target.
- Mojibake detection covers replacement characters, prior broad CJK mojibake symptoms, and known UTF-8-as-GBK Chinese trigger corruptions through `tests/mojibake-regressions.json`.
- Mojibake regression fixtures are checked through the same scanner helper used by full-package text health validation.
- `SKILL.md` and `scripts/validate_package.py` stay ASCII-only for Windows validator portability.
- Every reference or template file named by `SKILL.md` exists and remains linked from `SKILL.md`.
- New `references/` or `templates/` links added to `SKILL.md` must also be added to the validation resource contract.
- Frontmatter parsing accepts both LF and CRLF line endings.
- Running `python scripts/validate_package.py` succeeds.
- Running `python scripts/build_package.py --check` creates and verifies a release archive and manifest.
- Running `python scripts/run_checks.py` succeeds when the Codex skill-creator validator is installed.
- Running `python scripts/sync_installed.py --dry-run` reports the main skill and alias sync plan.
- Running `python scripts/run_checks.py` exercises the sync script in a temporary skills directory, including dry-run, actual sync, and stale-file detection.
- Running `python scripts/run_checks.py` exercises archive and manifest creation in a temporary directory, runs package manifest negative regressions with `--verify-only`, then extracts the packaged skill, installs it into a temporary skills directory, validates the installed package, and checks installed stale files.
- Running `python scripts/run_checks.py --include-installed` succeeds after the package is synced to the Codex skills directory.

## Test 16: Invocation Contract Fixtures

Expected repository artifact:

- `tests/invocation-fixtures.json` exists.
- `tests/invocation-regressions.json` exists.
- The fixtures cover balanced, compact, full, and prompt-only invocation paths.
- The fixtures cover Simplified Chinese mode triggers for compact, full, and prompt-only paths.
- The fixtures cover native `$prompt-optimizer`, `$po`, `$opt`, and portable cross-agent usage.
- The portable fixtures cover balanced execution, compact execution, full execution, and prompt-only cross-agent paths.
- Each portable fixture covers Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis.
- `scripts/validate_package.py` checks inferred mode, execution expectation, required headings, forbidden headings, and required cross-agent terms for each fixture.
- Invocation regression fixtures prove validation rejects duplicate fixture names, expected-mode inference drift, execution inference drift, malformed `required_terms`, missing portable runtimes, missing required keys, unexpected keys, missing mutation coverage, and missing fixture coverage for every invocation sample.
- Package validation prints `invocation_regression_fixtures`, `invocation_regression_mutations`, and `invocation_regressions` in the deterministic coverage summary.

## Test 17: Chinese Forward Evaluation Records

Expected repository artifact:

- `tests/chinese-forward-evaluations.json` exists.
- `tests/chinese-forward-regressions.json` exists.
- The evaluation file covers the Chinese compact, full, and prompt-only invocation fixtures, including `$po` and `$opt` alias coverage for compact, prompt-only/balanced, and full modes.
- Each evaluation case matches its corresponding fixture input, expected mode, and execution expectation.
- Each case scores structure, Chinese clarity, intent preservation, execution behavior, and context hygiene.
- Every score is at least the configured `minimum_score`, which must be 4 or higher.
- Each case includes concrete evidence and a remaining-risk note.
- Chinese forward regression fixtures prove validation rejects wrong rubric version, invalid score dimensions, low scores, fixture drift, missing cases, duplicate cases, missing alias-mode coverage, missing fixture coverage, and missing mutation coverage.
- Package validation prints `chinese_forward_regression_fixtures`, `chinese_forward_regression_mutations`, and `chinese_forward_regressions` in the deterministic coverage summary.

## Test 18: Chinese Live Output Samples

Expected repository artifact:

- `tests/chinese-live-output-samples.json` exists.
- `tests/chinese-live-regressions.json` exists.
- The sample file declares `sample_type` as `manual-current-agent-output-sample`.
- The sample file declares `sample_provenance` as `manual-current-agent-recorded-output`, `external_agent_live_run` as false, and a deterministic `next_refresh_due` derived from `sampled_at` plus `refresh_after_days`.
- The sample file covers all six high-frequency Simplified Chinese alias mode combinations: `$po` compact execution, `$po` prompt-only optimization, `$po` full execution, `$opt` compact execution, `$opt` prompt-only optimization, and `$opt` full execution.
- Each sample case matches its corresponding invocation fixture input, expected mode, and execution expectation.
- Each sample records observed headings, confirms forbidden headings are absent, and includes a representative output excerpt.
- Each sample input and output keeps enough CJK content for the validator to reject accidentally English-only or empty Chinese samples.
- Each sample scores sample structure, Chinese naturalness, instruction following, execution match, and context hygiene.
- Every sample score is at least the configured `minimum_score`, which must be 4 or higher.
- Chinese live regression fixtures prove validation rejects wrong sample type, English-only output, forbidden headings, quality scores below `minimum_score`, fixture drift, missing cases, duplicate cases, missing alias-mode coverage, wrong structured provenance, false external-agent live-run claims, refresh-due drift, expired refresh due dates, missing fixture coverage, missing mutation coverage, and missing quality-dimension coverage.
- Package validation prints `chinese_live_samples`, `chinese_live_sample_provenance`, `chinese_live_sample_external_agent_live_run`, `chinese_live_sample_refresh_after_days`, `chinese_live_sample_next_refresh_due`, `live_sample_validation_date`, `live_sample_validation_date_source`, `chinese_live_alias_modes`, `chinese_live_sample_min_output_cjk_chars`, `chinese_live_regression_fixtures`, `chinese_live_regression_mutations`, `chinese_live_regression_quality_dimensions`, and `chinese_live_regressions` in the structured coverage summary.

## Test 19: Portable Live Output Samples

Expected repository artifact:

- `tests/portable-live-output-samples.json` exists.
- `tests/portable-live-regressions.json` exists.
- The sample file declares `sample_type` as `manual-current-agent-portable-output-sample`.
- The sample file declares `sample_provenance` as `manual-current-agent-recorded-output`, `external_agent_live_run` as false, and a deterministic `next_refresh_due` derived from `sampled_at` plus `refresh_after_days`.
- The sample file covers the portable cross-agent invocation fixtures for Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis.
- The sample file covers balanced execution, compact execution, full execution, and prompt-only portable paths.
- At least one portable sample covers artifact creation and screenshot or visual QA capability fallback.
- Each sample case matches its corresponding invocation fixture input, expected mode, execution expectation, and target runtime list.
- Each sample records observed headings, confirms forbidden headings are absent, and includes a representative output excerpt.
- Each sample limitation explicitly states that it is not a live run inside each external agent.
- The output mentions every target runtime and required capability fallback term.
- The output avoids product-specific implementation terms that would make the portable prompt Codex-only.
- Each sample scores sample structure, runtime neutrality, agent coverage, capability fallback, and execution match.
- Every sample score is at least the configured `minimum_score`, which must be 4 or higher.
- Portable live regression fixtures prove validation rejects missing required capability terms in output, missing task capability coverage, unexpected task capability terms, missing required task capability terms in output, quality scores below `minimum_score`, missing external-agent provenance limitations, product-specific implementation terms for every portable output sample fixture, wrong structured provenance, false external-agent live-run claims, refresh-due drift, expired refresh due dates, and startup/sample runtime drift.
- Package validation prints `portable_invocation_paths`, `portable_invocation_runtimes`, `portable_live_samples`, `portable_live_sample_type`, `portable_live_sample_provenance`, `portable_live_sample_external_agent_live_run`, `portable_live_sample_refresh_after_days`, `portable_live_sample_next_refresh_due`, `live_sample_validation_date`, `live_sample_validation_date_source`, `portable_live_sample_paths`, `portable_live_sample_runtimes`, `portable_live_sample_startup_runtimes`, `portable_live_sample_capability_terms`, `portable_live_sample_task_capability_terms`, `portable_live_regression_capability_terms`, `portable_live_regression_fixtures`, and `portable_live_regressions` in the structured coverage summary.
- Package validation also prints `portable_live_regression_task_capability_terms` so task-specific portable output regressions cannot silently shrink.
- Package validation also prints `portable_live_regression_quality_dimensions` so portable live quality-score regressions cannot silently lose a scored dimension.

## Test 20: Live Sample Refresh Checklist

Expected repository artifact:

- `tests/live-sample-refresh-checklist.json` exists.
- `tests/live-sample-refresh-regressions.json` exists.
- `tests/validation-date-regressions.json` exists.
- The checklist applies to both `tests/chinese-live-output-samples.json` and `tests/portable-live-output-samples.json`.
- The checklist declares refresh triggers for `next_refresh_due`, prompt contract changes, provenance policy changes, and target runtime or alias coverage changes.
- The checklist includes required steps for baseline inspection, sample output refresh, freshness metadata updates, source validation, installed-copy sync, installed validation, and final diff checks.
- Required commands cover JSON validation for live samples, checklist files, and validation-date regressions, package validation, skill quick validation, unified checks, archive verification, installed sync, include-installed validation, stale installed-file checks, and `git diff --check`.
- Required evidence covers structured provenance, external-agent live-run false claims, refresh cadence metadata, validation-date and validation-date-source evidence, Chinese and portable next refresh coverage fields, portable startup runtime coverage, live regression counts, and checklist regression counts.
- Live sample refresh regression fixtures prove validation rejects wrong checklist versions, missing Chinese or portable applicability, missing every required refresh command, missing every required refresh evidence item, duplicate steps, and missing freshness metadata steps.
- Validation-date regression fixtures prove the diagnostic override requires both `PROMPT_OPTIMIZER_DIAGNOSTIC_VALIDATION_DATE=YYYY-MM-DD` and `PROMPT_OPTIMIZER_ENABLE_DIAGNOSTIC_VALIDATION_DATE=1`, rejects malformed dates, reports `diagnostic-env` for explicit overrides, and keeps the default source as `system-date`.
- Package validation prints `validation_date_override_regressions`, `live_sample_refresh_checklist_version`, `live_sample_refresh_required_commands`, `live_sample_refresh_required_evidence`, `live_sample_refresh_regression_commands`, `live_sample_refresh_regression_evidence`, and `live_sample_refresh_checklist_regressions` in the structured coverage summary.

## Test 21: Changelog Entries

Expected repository artifact:

- `CHANGELOG.md` exists.
- `tests/changelog-regressions.json` exists.
- Every `###` entry includes fields for what was wrong, why it mattered, what changed, expected impact, risks, verification evidence, remaining weaknesses, and next priorities.
- No entry leaves placeholder evidence such as `pending this run`.
- Changelog Regression Fixtures cover missing fields, placeholder evidence markers, too-short verification evidence, missing entries, and empty entry titles.
- Package validation prints `changelog_entries` and `changelog_regressions` in the deterministic coverage summary.

## Regression Checklist

Run the skill manually against each input above. Mark failure if any output:

- Omits one of the required headings in balanced/full mode.
- Emits balanced/full meta sections in compact mode.
- Omits `# Execution Result` when the user did not explicitly request prompt-only behavior and execution is not blocked by an explicit no-execution request.
- Gives only questions and no executable prompt.
- Tells the user to copy the optimized prompt back into the same agent instead of executing it.
- Repeats the full optimized prompt inside the execution result.
- Fails to tailor the role and constraints to the task type.
- Uses vague advice such as "be specific" without rewriting the prompt.
- Produces a prompt that cannot be pasted directly into an AI assistant.
- Uses Codex-specific wording when the user asked for Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, Mavis, or another runtime.
- Deletes or omits cross-agent entry files without replacing them with an equivalent portable setup.
- Leaves package-level validation broken.
- Leaves unified release checks broken.
- Adds a changelog entry without complete evidence, risk, remaining weakness, and next-priority fields.
- Removes changelog regression fixtures for missing fields, placeholder markers, too-short evidence, missing entries, or empty titles.
- Allows known mojibake sequences to remain in text files.
- Removes installed-copy validation from unified release checks.
- Adds non-ASCII text to `SKILL.md` or `scripts/validate_package.py`.
- Adds a new `SKILL.md` resource link without adding it to the validation contract.
- Drops alias regression fixtures for delegation, self-handoff, blocked fallback, invocation markers, metadata, or prompt-only behavior.
- Drops package manifest regression fixtures for metadata, file counts, duplicate paths, missing hashes, unsafe paths, size mismatches, or hash mismatches.
- Lets invocation fixtures drift away from the documented mode-selection behavior.
- Drops Simplified Chinese mode-trigger coverage for Chinese users.
- Drops Chinese forward-evaluation coverage or lowers its minimum quality threshold.
- Drops Chinese live-output sample coverage or lowers its minimum quality threshold.
- Drops `$po` or `$opt` Chinese live alias-mode coverage.
- Mislabels current-agent sample provenance as external-agent live execution or removes structured freshness metadata from Chinese or portable live samples.
- Removes external agent startup contracts, required entry files, runtime coverage, or fallback wording.
- Removes the live sample refresh checklist, required refresh commands, provenance evidence, or installed-copy sync requirements.
- Replaces Chinese live-output samples with English-only or CJK-light content.
- Drops portable live-output sample coverage or omits target runtimes/capability fallback terms.
- Drops portable live regression fixtures for task capability coverage, provenance limitations, structured provenance, refresh metadata, or product-specific implementation terms.
- Drops portable balanced, compact, full, or prompt-only path coverage.
