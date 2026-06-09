# Changelog

## 2026-06-09

### Chinese live quality-score regression targeting

- What was wrong: Chinese live-output samples enforced `quality_scores` against `minimum_score`, but Chinese live regressions only lowered a hard-coded score and did not prove every scored dimension had below-threshold regression coverage.
- Why it mattered: a validator refactor could stop rejecting weak Chinese live samples in `sample_structure`, `chinese_naturalness`, `instruction_following`, `execution_match`, or `context_hygiene` while the regression suite still passed.
- What changed: added optional `target_quality_dimension` support for Chinese live regressions, required every `lower_quality_score` regression to name a valid Chinese live dimension, required regressions to cover all five Chinese live quality dimensions, expanded `tests/chinese-live-regressions.json` from 15 to 18 cases, emitted `chinese_live_regression_quality_dimensions`, and documented the coverage key in English and Chinese READMEs plus the prompt-quality checklist.
- Expected impact: package validation now fails if Chinese live quality-score regression coverage loses any scored dimension.
- Risks: adding future Chinese live quality dimensions now requires adding matching negative regression fixtures.
- Verification evidence: `python -m json.tool tests\chinese-live-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=84`, `chinese_live_regressions=18`, `chinese_live_regression_quality_dimensions=chinese_naturalness,context_hygiene,execution_match,instruction_following,sample_structure`, and `public_doc_coverage_keys=82`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 53 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; `python .\scripts\sync_installed.py` synced `targets=3 files=57 stale=0`; `python .\scripts\run_checks.py --include-installed` passed across source, package, installed main skill, and installed `po`/`opt` aliases; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` exited 0 with expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `README.zh-CN.md` retained its UTF-8 BOM; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: Chinese live samples are still manual current-agent recorded outputs, not live runs inside each supported external agent.
- Next priorities: add the same target-by-dimension guard to any remaining score-based evaluation suite that can still mutate an implicit default score.

### Portable live quality-score regression targeting

- What was wrong: portable live-output samples enforced `quality_scores` against `minimum_score`, but portable live regressions did not lower any quality score to prove the minimum-score gate still failed.
- Why it mattered: a validator refactor could stop rejecting weak portable live samples in one or more quality dimensions while the portable live regression suite still passed.
- What changed: added optional `target_quality_dimension` support for portable live regressions, added `lower_quality_score`, required regressions to target every portable live quality dimension, expanded `tests/portable-live-regressions.json` from 22 to 27 cases, emitted `portable_live_regression_quality_dimensions`, and documented the new coverage key in English and Chinese READMEs plus the prompt-quality checklist.
- Expected impact: release validation now fails if any portable live quality dimension loses explicit below-threshold regression coverage.
- Risks: adding future portable live quality dimensions now requires adding matching portable live regression fixtures.
- Verification evidence: `python -m json.tool tests\portable-live-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=83`, `portable_live_regressions=27`, `portable_live_regression_quality_dimensions=agent_coverage,capability_fallback,execution_match,runtime_neutrality,sample_structure`, and `public_doc_coverage_keys=81`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 53 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; `python .\scripts\sync_installed.py` synced `targets=3 files=57 stale=0`; `python .\scripts\run_checks.py --include-installed` passed across source, package, installed main skill, and installed `po`/`opt` aliases; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` exited 0 with expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `README.zh-CN.md` retained its UTF-8 BOM; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: portable live samples are still current-agent recorded outputs, not live runs inside each external agent.
- Next priorities: continue checking score-dimension targeting in Chinese live samples and other evaluation suites.

### Portable live task capability regression targeting

- What was wrong: portable live-output samples required task-specific fallback terms for `artifact creation` and `screenshot or visual QA`, but the negative regression suite only removed the artifact-creation wording from sample output.
- Why it mattered: a validator or sample refactor could stop rejecting portable website-style outputs that drop screenshot/visual-QA fallback language while the existing portable live regressions still passed.
- What changed: replaced the artifact-only output mutation with a targeted `remove_task_capability_term_from_output` mutation, added optional `target_task_capability`, required regressions to target every portable task capability term, expanded `tests/portable-live-regressions.json` from 21 to 22 cases, emitted `portable_live_regression_task_capability_terms`, documented the new coverage key in English and Chinese READMEs plus the prompt-quality checklist, and made public-doc coverage extraction skip non-metric backtick tokens instead of stopping at the first fixture path.
- Expected impact: release validation now fails if any required portable task capability fallback term loses explicit negative regression coverage in representative portable output samples.
- Risks: adding future portable task capability terms now requires adding matching portable live regression fixtures.
- Verification evidence: `python -m json.tool tests\portable-live-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=82`, `portable_live_regressions=22`, `portable_live_regression_task_capability_terms=artifact creation,screenshot or visual QA`, and `public_doc_coverage_keys=80`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 53 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; `python .\scripts\sync_installed.py` synced `targets=3 files=57 stale=0`; `python .\scripts\run_checks.py --include-installed` passed across source, package, installed main skill, and installed `po`/`opt` aliases; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` exited 0 with expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `README.zh-CN.md` retained its UTF-8 BOM; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: portable live samples are still current-agent recorded outputs, not live runs inside each external agent.
- Next priorities: continue checking drift between task-specific portable samples, startup contracts, invocation fixtures, and public documentation.

### Portable live capability output regression targeting

- What was wrong: portable live-output samples required every output to mention the shared capability fallback terms, but the negative regression suite did not remove those required capability terms from sample output.
- Why it mattered: a validator refactor could stop rejecting portable outputs that drop `available tools`, `browser access`, `file access`, `terminal`, `tests`, `workspace`, or `write access` while the existing portable regression fixtures still passed.
- What changed: added optional `target_capability` support for portable live regressions, added `remove_capability_term_from_output`, required regressions to target every portable capability term, expanded `tests/portable-live-regressions.json` from 14 to 21 cases, emitted `portable_live_regression_capability_terms`, and documented the new coverage key in English and Chinese READMEs plus the prompt-quality checklist.
- Expected impact: release validation now fails if any required portable capability fallback term loses explicit negative regression coverage in representative portable output samples.
- Risks: adding future portable capability terms now requires adding a matching portable live regression fixture.
- Verification evidence: `python -m json.tool tests\portable-live-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=81`, `portable_live_regressions=21`, `portable_live_regression_capability_terms=available tools,browser access,file access,terminal,tests,workspace,write access`, and `public_doc_coverage_keys=79`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 53 packaged files; `python .\scripts\sync_installed.py` synced `targets=3 files=57 stale=0`; `python .\scripts\run_checks.py --include-installed` passed across source, package, installed main skill, and installed `po`/`opt` aliases; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` exited 0 with expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `README.zh-CN.md` retained its UTF-8 BOM; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: portable live samples are still current-agent recorded outputs, not live runs inside each external agent.
- Next priorities: continue checking task-specific capability terms and cross-file drift between portable samples, startup contracts, and invocation fixtures.

### Runtime entry required-text regression targeting

- What was wrong: runtime entry contracts required many important terms across `AGENTS.md`, `CLAUDE.md`, and `.cursor/rules/prompt-optimizer.mdc`, but the negative regression suite only removed one hard-coded `AGENTS.md` term.
- Why it mattered: validator refactors could stop protecting Claude/Cursor entry links, same-session wording, prompt-only behavior, no-paste guidance, or capability fallback text while the existing runtime-entry regressions still passed.
- What changed: added optional `target_required_text` support for `remove_required_text`, required runtime-entry regressions to target every required text term in the three runtime entry contracts, expanded `tests/runtime-entry-regressions.json` from 8 to 33 cases, emitted `runtime_entry_regression_required_text_targets`, and documented the new coverage key in English and Chinese READMEs plus the prompt-quality checklist.
- Expected impact: release validation now fails if any runtime entry required term loses explicit negative regression coverage.
- Risks: future runtime-entry required terms now need matching regression fixtures, increasing fixture maintenance cost.
- Verification evidence: `python -m json.tool tests\runtime-entry-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=80`, `runtime_entry_regressions=33`, `runtime_entry_regression_required_text_targets=.cursor/rules/prompt-optimizer.mdc=9,AGENTS.md=11,CLAUDE.md=6`, and `public_doc_coverage_keys=78`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 53 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=57 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` exited 0 with expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `README.zh-CN.md` retained its UTF-8 BOM; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: these checks validate static entry files, not live startup behavior inside each external agent runtime.
- Next priorities: keep tightening drift checks between runtime entries, startup contracts, and portable live samples.

### External startup capability regression targeting

- What was wrong: external-agent startup regression coverage had one generic `remove_required_capability` case hard-coded to remove `write access`, so the other required capability terms had no target-level negative evidence.
- Why it mattered: a validator or fixture refactor could accidentally stop protecting `available tools`, `browser access`, `file access`, `terminal`, `tests`, or `workspace` while the existing regression suite still passed.
- What changed: added optional `target_capability` support for external-agent startup regressions, required the regression suite to target every portable capability term, expanded `tests/external-agent-startup-regressions.json` from one generic capability case to seven target-specific cases, emitted `external_agent_startup_regression_capability_terms`, and documented the new coverage key in English and Chinese READMEs plus the prompt-quality checklist.
- Expected impact: release validation now fails if any required cross-agent capability fallback term loses explicit negative regression coverage.
- Risks: adding future required capability terms now requires adding a matching startup regression fixture in the same change.
- Verification evidence: `python -m json.tool tests\external-agent-startup-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=79`, `external_agent_startup_regressions=21`, `external_agent_startup_regression_capability_terms=available tools,browser access,file access,terminal,tests,workspace,write access`, and `public_doc_coverage_keys=77`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 53 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=57 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` exited 0 with expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `README.zh-CN.md` retained its UTF-8 BOM; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: startup compatibility remains a static contract until stable non-interactive external-agent runners are available.
- Next priorities: continue shrinking static cross-agent blind spots and keep live sample freshness evidence current.

### Validation-date refresh command coverage

- What was wrong: `tests/validation-date-regressions.json` was required by package validation, but the live sample refresh checklist did not require maintainers to run a direct JSON formatting check for that new regression fixture.
- Why it mattered: the refresh workflow could fully validate live sample files while skipping a newly added fixture file that protects diagnostic date override behavior.
- What changed: added the validation-date regression JSON formatting command to the live sample refresh checklist, required it in `validate_package.py`, added a target-level missing-command regression, and updated the prompt-quality checklist.
- Expected impact: refresh evidence now covers every JSON fixture involved in live sample freshness and diagnostic date override validation.
- Risks: maintainers have one additional command to run during live sample refresh.
- Verification evidence: `python -m json.tool tests\validation-date-regressions.json` passed; `python -m json.tool tests\live-sample-refresh-checklist.json` passed; `python -m json.tool tests\live-sample-refresh-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=78`, `live_sample_refresh_required_commands=13`, `live_sample_refresh_regression_commands` including `python -m json.tool tests\validation-date-regressions.json`, and `live_sample_refresh_checklist_regressions=30`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 53 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=57 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` exited 0 with expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `README.zh-CN.md` retained its UTF-8 BOM; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: refresh validation still depends on recorded current-agent samples until stable external-agent live runners are available.
- Next priorities: continue reducing static external-agent contract blind spots.

### Diagnostic validation date override

- What was wrong: live sample freshness failures were date-sensitive, but maintainers could only reproduce them by waiting for the real date or editing code/fixtures locally.
- Why it mattered: stale-sample CI failures need reproducible evidence, and ad hoc code edits to simulate calendar dates can hide whether the production validation path still enforces freshness correctly.
- What changed: added guarded diagnostic environment variables for the validation date, required an explicit enable flag, reported `live_sample_validation_date_source`, added `tests/validation-date-regressions.json`, documented the override in English and Chinese README files, and required refresh evidence to capture the validation date source.
- Expected impact: maintainers can reproduce historical or future freshness failures without weakening the default `system-date` validation path, and override use is visible in coverage evidence.
- Risks: the diagnostic override is intentionally powerful, so it must remain visibly gated by `PROMPT_OPTIMIZER_ENABLE_DIAGNOSTIC_VALIDATION_DATE=1` and should not be used for normal release validation.
- Verification evidence: `python -m json.tool tests\validation-date-regressions.json` passed; `python -m json.tool tests\live-sample-refresh-checklist.json` passed; `python -m json.tool tests\live-sample-refresh-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=77`, `validation_date_override_regressions=6`, `live_sample_validation_date_source=system-date`, `live_sample_refresh_required_evidence=12`, `live_sample_refresh_checklist_regressions=29`, and `public_doc_coverage_keys=76`; a diagnostic run with `PROMPT_OPTIMIZER_DIAGNOSTIC_VALIDATION_DATE=2026-06-10` plus `PROMPT_OPTIMIZER_ENABLE_DIAGNOSTIC_VALIDATION_DATE=1` passed and reported `live_sample_validation_date_source=diagnostic-env`; an expected-failure diagnostic run for `2026-09-07` rejected expired live samples; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 53 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=57 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` exited 0 with expected CRLF normalization warnings; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: the override helps reproduce date-sensitive validation, but live samples still require periodic current-agent refreshes before the real due date.
- Next priorities: continue reducing reliance on static external-agent contracts where stable non-interactive runners become available.

### Live sample refresh validation-date evidence

- What was wrong: the validator reported `live_sample_validation_date`, but the live sample refresh checklist did not require maintainers to record that date as refresh evidence.
- Why it mattered: freshness failures are date-sensitive, so refresh records without the validation date make historical CI or local failures harder to reproduce and audit.
- What changed: added `live_sample_validation_date` to required refresh evidence, added a target-level negative regression for removing that evidence, and updated the prompt-quality suite wording from deterministic to structured coverage where date-dependent output is involved.
- Expected impact: refresh evidence now captures the exact validation date alongside `next_refresh_due`, making stale-sample diagnosis more complete without weakening freshness enforcement.
- Risks: this adds one more required refresh evidence field for maintainers to capture during sample refreshes.
- Verification evidence: `python -m json.tool tests\live-sample-refresh-checklist.json` passed; `python -m json.tool tests\live-sample-refresh-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=76`, `live_sample_validation_date=2026-06-09`, `live_sample_refresh_required_evidence=11`, `live_sample_refresh_regression_evidence` including `live_sample_validation_date`, and `live_sample_refresh_checklist_regressions=28`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; `git diff --check` exited 0 with expected CRLF normalization warnings; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: live sample freshness still depends on maintainers recording fresh current-agent samples before the due date.
- Next priorities: consider whether a guarded diagnostic-only validation-date override is worth adding for reproducing historical CI failures.

### Live sample validation date reporting

- What was wrong: after adding the live sample expiry gate, validation failures could depend on the current date, but the coverage summary did not report the exact validation date used for the Chinese and portable live sample freshness checks.
- Why it mattered: CI or scheduled validation could start failing when samples expired, and maintainers would have to infer the validation date from external logs instead of the package validator output.
- What changed: compute one `validation_date` per `validate_package.py` run, pass it into both Chinese and portable live sample checks, emit `live_sample_validation_date` in the validation coverage summary, and document that coverage key in English and Chinese public docs plus the prompt-quality suite.
- Expected impact: freshness failures are easier to diagnose without weakening the default current-date gate or allowing stale live samples to pass.
- Risks: `live_sample_validation_date` is intentionally date-dependent, so the coverage line is no longer fully stable across calendar days.
- Verification evidence: `python .\scripts\validate_package.py` passed with `changelog_entries=75`, `live_sample_validation_date=2026-06-09`, `public_doc_coverage_keys=74`, `chinese_live_regressions=15`, and `portable_live_regressions=14`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `README.zh-CN.md` retained its UTF-8 BOM; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: the validator reports the date but does not yet provide an explicit override for reproducing historical CI failures.
- Next priorities: consider whether a guarded diagnostic-only validation-date override is worth adding, or whether date reporting is sufficient.

### Live sample expiry gate

- What was wrong: live-output sample validation verified that `next_refresh_due` was calculated from `sampled_at + refresh_after_days`, but it did not reject samples whose due date had already arrived at validation time.
- Why it mattered: stale manual current-agent samples could keep passing after their freshness window closed, leaving the refresh checklist as advisory instead of enforced.
- What changed: added a shared current-date freshness gate for Chinese and portable live-output samples, kept deterministic regression testing by injecting a fixed validation date for `expire_next_refresh_due`, added Chinese and portable expiry regressions, and documented the freshness failure rule in English and Chinese README plus the prompt-quality suite.
- Expected impact: package validation now fails when live sample `next_refresh_due` is on or before the current validation date, forcing sample refresh before stale evidence is accepted.
- Risks: this intentionally makes validation date-sensitive; the current samples are due on `2026-09-07`, so validation will fail on and after that date until samples are refreshed.
- Verification evidence: `python -m json.tool tests\chinese-live-regressions.json` passed; `python -m json.tool tests\portable-live-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=74`, `chinese_live_regression_mutations=append_forbidden_heading,claim_external_agent_live_run,delay_next_refresh_due,duplicate_fixture,expire_next_refresh_due,lower_quality_score,mismatch_fixture_input,remove_required_case,replace_output_with_english,strip_alias_prefix,wrong_sample_provenance,wrong_sample_type`, `chinese_live_regressions=15`, `portable_live_regressions=14`, `chinese_live_sample_next_refresh_due=2026-09-07`, and `portable_live_sample_next_refresh_due=2026-09-07`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `README.zh-CN.md` retained its UTF-8 BOM; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: the validator now enforces freshness, but it still depends on maintainers recording fresh current-agent samples before the due date and does not collect external-agent live runtime traces.
- Next priorities: inspect whether the validation date should be optionally reported or overridden for CI diagnostics without weakening the default freshness gate.

### Live sample refresh target coverage

- What was wrong: the live sample refresh checklist required 12 commands and 10 evidence fields, but regression fixtures only sampled a few missing-command and missing-evidence cases; most refresh commands or evidence fields could be removed while target-level regression coverage still looked adequate.
- Why it mattered: live samples are time-bound evidence, so the refresh process must protect every required validation command and every required evidence field, not just the checklist as a whole.
- What changed: added target-aware refresh regressions with `target_command` and `target_evidence`, required regression coverage for every refresh command and evidence field, emitted `live_sample_refresh_regression_commands` and `live_sample_refresh_regression_evidence`, expanded refresh regressions from 9 to 27 cases, and documented the new coverage fields in English and Chinese public docs plus the prompt-quality suite.
- Expected impact: package validation now fails if any required live-sample refresh command or evidence field lacks a direct negative regression target.
- Risks: this strengthens checklist validation and recorded refresh evidence; it still does not create fresh external-agent live runtime traces.
- Verification evidence: `python -m json.tool tests\live-sample-refresh-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=73`, `live_sample_refresh_checklist_regressions=27`, `live_sample_refresh_required_commands=12`, `live_sample_refresh_required_evidence=10`, all 12 `live_sample_refresh_regression_commands`, all 10 `live_sample_refresh_regression_evidence`, and `public_doc_coverage_keys=73`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: refresh quality still depends on the maintainer actually recording fresh current-agent samples when the due date arrives.
- Next priorities: inspect whether live sample freshness validation should reject already-expired `next_refresh_due` dates relative to the current run date.

### Chinese live regression fixture coverage

- What was wrong: Chinese live-output regression fixtures covered all known mutation types, but only a subset of live sample fixtures had direct negative samples; `$po` full, `$opt` compact, and `$opt` prompt-only live samples could drift while aggregate regression coverage still passed.
- Why it mattered: Chinese live-output samples are the primary recorded evidence that the skill produces usable Simplified Chinese outputs across the preferred `$po` and `$opt` call surfaces, so every live sample needs direct negative evidence against fixture-specific drift.
- What changed: required Chinese live regressions to cover every live sample fixture and every mutation type, emitted `chinese_live_regression_fixtures` and `chinese_live_regression_mutations`, added missing regressions for `$po` full, `$opt` compact, and `$opt` prompt-only fixtures, and documented the new coverage fields in English and Chinese public docs plus the prompt-quality suite.
- Expected impact: package validation now fails if any Chinese live-output sample fixture lacks a direct negative regression or if any Chinese live mutation type loses coverage.
- Risks: this strengthens recorded current-agent sample validation, not live execution inside each external Agent runtime.
- Verification evidence: `python -m json.tool tests\chinese-live-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=72`, `chinese_live_regressions=14`, `chinese_live_regression_fixtures=chinese compact alias execution,chinese full alias execution,chinese opt compact alias execution,chinese opt prompt-only alias,chinese po full alias execution,chinese po prompt-only alias`, `chinese_live_regression_mutations=append_forbidden_heading,claim_external_agent_live_run,delay_next_refresh_due,duplicate_fixture,lower_quality_score,mismatch_fixture_input,remove_required_case,replace_output_with_english,strip_alias_prefix,wrong_sample_provenance,wrong_sample_type`, and `public_doc_coverage_keys=71`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: Chinese live evidence still uses current-agent recorded samples rather than fresh live traces from every supported external Agent product.
- Next priorities: inspect live sample freshness and refresh-checklist evidence to keep recorded samples current over time.

### Chinese forward regression fixture coverage

- What was wrong: Chinese forward regression fixtures covered all known mutation types, but not every Chinese forward evaluation fixture had direct negative evidence; some `$po`, `$opt`, compact, full, and prompt-only paths could drift while aggregate regression coverage still passed.
- Why it mattered: the skill is aimed at Chinese users, and the Chinese forward evaluations are the main recorded evidence that optimized prompts preserve intent, Chinese clarity, execution behavior, and context hygiene across the preferred alias call surfaces.
- What changed: required Chinese forward regressions to cover every evaluation fixture and every mutation type, emitted `chinese_forward_regression_fixtures` and `chinese_forward_regression_mutations`, added missing score-dimension regressions for `$opt` compact, `$opt` prompt-only, and full alias fixtures, and documented the new coverage fields in English and Chinese public docs plus the prompt-quality suite.
- Expected impact: package validation now fails if a new Chinese forward evaluation fixture lacks a direct negative regression sample or if any Chinese forward mutation type loses coverage.
- Risks: this strengthens recorded fixture-level validation, not live execution inside every supported external Agent runtime.
- Verification evidence: `python -m json.tool tests\chinese-forward-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=71`, `chinese_forward_regressions=10`, `chinese_forward_regression_fixtures=chinese compact alias execution,chinese full alias execution,chinese native prompt only,chinese opt compact alias execution,chinese opt prompt-only alias,chinese po full alias execution,chinese po prompt-only alias`, `chinese_forward_regression_mutations=duplicate_fixture,lower_quality_score,mismatch_fixture_input,remove_required_case,remove_score_dimension,strip_alias_prefix,wrong_rubric_version`, and `public_doc_coverage_keys=69`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: Chinese forward evidence still uses recorded current-agent fixture evaluations rather than fresh live traces from every external Agent product.
- Next priorities: inspect Chinese live-output samples and refresh cadence for remaining sample freshness or runtime evidence gaps.

### Invocation regression fixture coverage

- What was wrong: invocation regression fixtures covered the known mutation types, but only a few invocation fixtures had direct negative samples; many `$prompt-optimizer`, `$po`, `$opt`, Chinese, and portable invocation paths could drift while regression coverage still passed.
- Why it mattered: invocation fixtures define the user's real call surfaces, so every documented call pattern needs direct negative evidence that schema and inference validation still catches drift.
- What changed: required invocation regressions to cover every invocation fixture and every invocation mutation type, emitted `invocation_regression_fixtures` and `invocation_regression_mutations`, added unexpected-key regressions for missing invocation fixtures, and documented the new coverage fields in English and Chinese public docs plus the prompt-quality suite.
- Expected impact: package validation now fails if a new invocation fixture is added without a regression sample or if any invocation mutation type loses regression coverage.
- Risks: this strengthens fixture-level static validation, not live execution in every external Agent runtime.
- Verification evidence: `python -m json.tool tests\invocation-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=70`, `invocation_regressions=20`, `invocation_regression_mutations=add_unexpected_key,duplicate_name,malformed_required_terms,mismatch_expected_mode,mismatch_expects_execution,remove_portable_runtime,remove_required_key`, `invocation_regression_fixtures=chinese compact alias execution,chinese full alias execution,chinese native prompt only,chinese opt compact alias execution,chinese opt prompt-only alias,chinese po full alias execution,chinese po prompt-only alias,default balanced execution,full mode execution,opt alias prompt only,portable compact cross-agent execution,portable cross-agent execution,portable frontend visual QA execution,portable full cross-agent execution,portable prompt-only cross-agent,short alias compact execution`, and `public_doc_coverage_keys=67`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: invocation fixtures still validate declared prompt patterns and inference rules, not live invocation behavior across every external Agent product.
- Next priorities: inspect Chinese forward and live regression coverage for remaining target-level gaps.

### Portable live regression fixture coverage

- What was wrong: portable live regression fixtures covered every mutation type, but case-level negative samples only exercised a subset of portable output fixtures; compact, full, prompt-only, or balanced samples could lose sample-specific regression protection while aggregate mutation coverage still passed.
- Why it mattered: portable output samples are the primary evidence that the prompt-optimizer protocol remains usable across Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis, so every output fixture needs direct negative evidence against product-specific wording drift.
- What changed: added case-level portable regression fixture tracking, required case-level regressions to cover every portable live output sample fixture, added forbidden product-specific implementation term regressions for the missing portable fixtures, emitted `portable_live_regression_fixtures`, and documented the new coverage field in English and Chinese public docs plus the prompt-quality suite.
- Expected impact: package validation now fails if any portable live output sample fixture lacks a direct case-level negative regression.
- Risks: this strengthens recorded current-agent sample validation, not live execution inside each external Agent runtime.
- Verification evidence: `python -m json.tool tests\portable-live-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=69`, `portable_live_regressions=13`, `portable_live_regression_fixtures=portable compact cross-agent execution,portable cross-agent execution,portable frontend visual QA execution,portable full cross-agent execution,portable prompt-only cross-agent`, and `public_doc_coverage_keys=65`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; protected ASCII files remained `non_ascii=0`.
- Remaining weaknesses: portable live samples still rely on current-agent recorded outputs and static contracts rather than live traces from every target runtime.
- Next priorities: inspect `invocation-regressions.json` and Chinese live/forward regressions for the same target-level coverage gap.

### Agent compatibility regression target coverage

- What was wrong: agent compatibility regression fixtures covered mutation types, but only had one runtime removal sample and one entry-file removal sample; most target runtimes and entry files could lose compatibility-reference coverage while the regression suite still passed.
- Why it mattered: the skill is explicitly portable across Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis, so every documented runtime and entry target needs direct negative evidence against drift.
- What changed: made agent compatibility regressions target-aware with `target_runtime` and `target_entry_file`, added runtime-removal fixtures for all 10 supported runtimes, added entry-file-removal fixtures for all 6 compatibility entry files, required both target sets to be fully covered, emitted `agent_compatibility_regression_runtimes` and `agent_compatibility_regression_entry_files`, and documented the new coverage fields in English and Chinese public docs plus the prompt-quality suite.
- Expected impact: package validation now fails if any supported runtime or compatibility entry file lacks a dedicated negative regression sample.
- Risks: this strengthens static cross-agent documentation and fixture coverage; it still does not prove live startup or execution inside each external Agent runtime.
- Verification evidence: `python -m json.tool tests\agent-compatibility-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=68`, `agent_compatibility_regressions=20`, `agent_compatibility_regression_runtimes=Antigravity,Claude Code,Cursor,Mavis,TraeCN,codebuddy,openclaw,opencode,qclaw,workbuddy`, `agent_compatibility_regression_entry_files=.cursor/rules/prompt-optimizer.mdc,AGENTS.md,CLAUDE.md,SKILL.md,opencode.json,references/agent-compatibility.md`, and `public_doc_coverage_keys=64`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: portable cross-agent behavior remains validated through static contracts and current-agent recorded samples, not live traces from every external runtime.
- Next priorities: continue applying target-level coverage gates to remaining regression surfaces, especially portable live sample fixture coverage.

### Runtime entry regression target coverage

- What was wrong: runtime entry regression fixtures covered mutation types, but did not require every runtime entry target to have a negative sample; standalone `$po` and `$opt` OpenAI metadata could drift while runtime-entry regression coverage still passed.
- Why it mattered: shortcut aliases are part of the user's preferred invocation surface, so alias metadata needs the same regression protection as the main skill and project-level Agent entries.
- What changed: added `$po` and `$opt` alias metadata display-name regressions, made display-name mutation target-aware, required runtime entry regressions to cover every known runtime entry target, rejected no-op runtime-entry mutations, and emitted `runtime_entry_regression_targets`.
- Expected impact: package validation now fails if any runtime entry target lacks regression coverage or if a regression mutation stops changing its target.
- Risks: this validates static runtime entry metadata and config files, not live startup inside each external Agent runtime.
- Verification evidence: `python -m json.tool tests\runtime-entry-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=67`, `runtime_entry_regressions=8`, `runtime_entry_regression_targets=.cursor/rules/prompt-optimizer.mdc,AGENTS.md,CLAUDE.md,agents/openai.yaml,aliases/opt/agents/openai.yaml,aliases/po/agents/openai.yaml,opencode.json`, and `public_doc_coverage_keys=62`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: runtime-entry validation still proves local file contracts, not whether every external Agent loads those files successfully.
- Next priorities: continue applying target-level gates to remaining cross-agent regression surfaces.

### External startup regression runtime coverage

- What was wrong: external-agent startup regression fixtures covered every mutation type, but did not prove that every declared target runtime had at least one negative startup regression sample; `openclaw` had no regression fixture.
- Why it mattered: cross-agent startup support can drift per runtime, so a runtime with no negative fixture can lose invocation or fallback coverage while aggregate mutation coverage still passes.
- What changed: added an `openclaw` startup invocation regression, required external-agent startup regressions to cover every runtime declared in `tests/external-agent-startup-contracts.json`, and emitted `external_agent_startup_regression_runtimes` in the deterministic coverage summary.
- Expected impact: package validation now fails if any declared external Agent runtime lacks startup regression coverage.
- Risks: this strengthens static startup contract evidence, not live external-agent execution behavior.
- Verification evidence: `python -m json.tool tests\external-agent-startup-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=66`, `external_agent_startup_regressions=15`, `external_agent_startup_regression_runtimes=Antigravity,Claude Code,Cursor,Mavis,TraeCN,codebuddy,openclaw,opencode,qclaw,workbuddy`, and `public_doc_coverage_keys=61`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: external-agent startup behavior is still proven by static contracts and current-agent samples, not live traces from each target runtime.
- Next priorities: add target-level coverage gates to the next highest-risk cross-agent evidence surfaces.

### Bilingual public docs regression coverage

- What was wrong: public documentation regression fixtures covered all public-doc mutation types, but most mutation types only targeted the English README while the Chinese README only covered a missing marker case.
- Why it mattered: the skill is aimed at Chinese users too, so README.zh-CN.md needs the same negative evidence against stale, unknown, duplicate, and missing public coverage metrics.
- What changed: expanded `tests/public-doc-regressions.json` to cover every public README target and mutation pair, made validation fail if a mutation does not change its target, and required fixture coverage for each public-doc target/mutation combination.
- Expected impact: package validation now fails if either English or Chinese public README regression coverage stops protecting required metrics, unknown metrics, duplicate metrics, or missing `validation coverage:` markers.
- Risks: this strengthens bilingual static documentation evidence, not live external-agent execution behavior.
- Verification evidence: `python -m json.tool tests\public-doc-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=65`, `public_doc_regressions=8`, and `public_doc_coverage_keys=60`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: public docs still intentionally list a curated coverage subset rather than every diagnostic summary field.
- Next priorities: keep applying target-level fixture coverage to other bilingual or cross-agent documentation contracts.

### Public docs regression fixtures

- What was wrong: public README coverage parsing rejected stale, unknown, duplicate, or missing documented coverage metrics, but those negative paths did not have mutation fixtures proving the guard would keep failing on regressions.
- Why it mattered: a future refactor could weaken the public documentation parser while the valid README files still passed, leaving Chinese and English release evidence vulnerable to stale metric names.
- What changed: added `tests/public-doc-regressions.json`, wired four public-doc mutations into package validation, documented the new fixture in English and Chinese READMEs, and added `public_doc_regressions` to the deterministic coverage summary.
- Expected impact: package validation now fails if public doc regression coverage stops rejecting missing required metrics, unknown metrics, duplicate metrics, or missing `validation coverage:` markers.
- Risks: this validates public documentation evidence, not live external-agent execution behavior.
- Verification evidence: `python -m json.tool tests\public-doc-regressions.json` passed; `python .\scripts\validate_package.py` passed with `changelog_entries=64`, `public_doc_regressions=4`, and `public_doc_coverage_keys=60`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 52 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=56 stale=0`); `python .\scripts\run_checks.py --include-installed` passed; `python .\scripts\sync_installed.py --dry-run --check-stale` reported `stale=0`; `git diff --check` reported only expected CRLF normalization warnings.
- Remaining weaknesses: public docs still intentionally list a curated coverage subset rather than every diagnostic summary field.
- Next priorities: keep adding mutation fixtures whenever public documentation contracts gain new behavior.

### Public README coverage metric parsing

- What was wrong: public README coverage validation required known metric names to be present, but did not parse the documented `validation coverage:` metric list to reject extra stale, misspelled, or duplicate metric names.
- Why it mattered: a README could add a bogus public coverage key and still pass because the gate only checked required substrings, not the documented metric set itself.
- What changed: added README coverage-list parsing for the English and Chinese docs, reject duplicate documented metrics, reject documented metrics that are missing from the emitted validation summary, and report `public_doc_coverage_keys`.
- Expected impact: package validation now fails if public docs list unknown coverage metrics or duplicate coverage metrics in the validation summary paragraph.
- Risks: this validates public documentation evidence consistency, not live behavior inside external Agent runtimes.
- Verification evidence: `python .\scripts\validate_package.py` passed with `changelog_entries=63` and `public_doc_coverage_keys=58`; `PUBLIC_DOC_REQUIRED_COVERAGE_KEYS=58` with `duplicates=0`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 51 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: public docs still intentionally list a curated coverage subset, not every diagnostic summary field.
- Next priorities: add mutation fixtures if public documentation contracts keep growing.

### Public README coverage key consistency

- What was wrong: the public README coverage metric gate used a partial inline string list and did not prove that documented coverage metric names corresponded to keys emitted by the package validation summary.
- Why it mattered: README files could document stale or misspelled coverage evidence while `validate_package.py` still passed, weakening release evidence for Chinese and cross-agent users.
- What changed: centralized the required public coverage metric names, expanded the README gate to the full documented metric set, checked that every required public metric exists in the emitted validation summary, and updated the manual prompt-quality checklist.
- Expected impact: package validation now fails if public docs list a required coverage metric that the validator no longer emits, or if README files omit any required public coverage metric.
- Risks: this validates documented release evidence consistency, not live behavior inside external Agent runtimes.
- Verification evidence: `python .\scripts\validate_package.py` passed with `changelog_entries=62`; `PUBLIC_DOC_REQUIRED_COVERAGE_KEYS=58` with `duplicates=0`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 51 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: the public README still intentionally lists a curated subset of summary fields rather than every low-level diagnostic key.
- Next priorities: continue removing duplicated validation contracts where machine summaries, README text, and manual quality checks can drift.

### Public startup coverage metric documentation

- What was wrong: public README validation required some external-agent startup coverage metric names, but did not require the startup contract type, false external-agent live-run flag, or capability-term count that distinguish static startup contracts from live runtime traces.
- Why it mattered: future documentation edits could still pass while omitting the strongest public evidence that cross-agent startup coverage is static, non-live, and capability-fallback aware.
- What changed: added `external_agent_startup_contract_type`, `external_agent_startup_external_agent_live_run`, and `external_agent_startup_capability_terms` to the public README coverage gate, documented them in English and Chinese READMEs, and updated the manual prompt-quality checklist.
- Expected impact: package validation now fails if public docs stop listing these startup evidence fields.
- Risks: this strengthens documentation and release evidence, not true live execution inside external Agent runtimes.
- Verification evidence: `python .\scripts\validate_package.py` passed with `external_agent_startup_contract_type=static-startup-contract-not-live-runtime-trace`, `external_agent_startup_external_agent_live_run=false`, `external_agent_startup_capability_terms=7`, and `changelog_entries=61`; `python .\scripts\run_checks.py` passed; `python .\scripts\build_package.py --check` verified 51 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: external-agent startup behavior is still proven by static contracts and current-agent samples, not live traces from each target runtime.
- Next priorities: keep closing drift between machine validation summaries, public docs, and manual quality checks.

### Live sample refresh startup runtime evidence

- What was wrong: the live sample refresh checklist did not require reviewers to capture the new `portable_live_sample_startup_runtimes` coverage field after refreshing portable samples.
- Why it mattered: a refresh could update portable outputs and regression counts while missing the startup/runtime alignment evidence that now protects cross-agent coverage from drifting.
- What changed: added `portable_live_sample_startup_runtimes` to refresh required evidence, added a `remove_startup_runtime_evidence` negative regression, and updated the manual prompt-quality checklist text.
- Expected impact: package validation now fails if the refresh checklist stops requiring portable startup runtime evidence.
- Risks: this validates refresh procedure completeness, not true live execution inside external Agent runtimes.
- Verification evidence: `python .\scripts\run_checks.py` passed with `live_sample_refresh_required_evidence=10`, `live_sample_refresh_checklist_regressions=9`, and `portable_live_sample_startup_runtimes=Antigravity,Claude Code,Cursor,Mavis,TraeCN,codebuddy,openclaw,opencode,qclaw,workbuddy`; `python .\scripts\build_package.py --check` verified 51 packaged files; `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .` passed; `git diff --check` reported only expected CRLF normalization warnings; protected ASCII files remained `non_ascii=0`; `python -m project_guardian . --history-dir reports/history --format progress` was unavailable because `project_guardian` is not installed.
- Remaining weaknesses: sample refresh remains a recorded current-agent workflow until stable non-interactive external runners are available.
- Next priorities: continue connecting new cross-file coverage fields to refresh and release workflows as they are introduced.

### Portable live sample startup runtime alignment

- What was wrong: portable live-output samples proved coverage against the portable runtime constant and invocation fixtures, but did not directly compare their runtime coverage with `tests/external-agent-startup-contracts.json`.
- Why it mattered: startup contracts and portable samples are separate cross-agent evidence surfaces; if one drifted, release validation could still pass through indirect shared constants instead of proving the files agree.
- What changed: added startup-contract runtime collection to the portable live-output validator, required sample runtimes to match startup-contract runtimes, reported `portable_live_sample_startup_runtimes`, added a `remove_startup_runtime_contract` negative regression, and required portable live regression mutations to have fixture coverage.
- Expected impact: package validation now fails if portable live samples and startup contracts disagree on supported external Agent runtimes.
- Risks: this remains static cross-file validation and still does not replace live execution inside each external Agent runtime.
- Verification evidence: passed `python -m json.tool tests\portable-live-output-samples.json`; passed `python -m json.tool tests\portable-live-regressions.json`; passed `python .\scripts\validate_package.py` with `portable_live_sample_startup_runtimes=Antigravity,Claude Code,Cursor,Mavis,TraeCN,codebuddy,openclaw,opencode,qclaw,workbuddy`, `portable_live_regressions=9`, and `changelog_entries=59`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=51` and `verified=True`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=55 stale=0`); passed `python .\scripts\run_checks.py --include-installed`; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed `git diff --check`; ASCII-only validator files remain `non_ascii=0`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: portable evidence is still current-agent recorded output, not true external-agent traces.
- Next priorities: keep adding cross-file guards where representative samples, startup contracts, and runtime entry files can drift independently.

### Agent compatibility startup entry alignment

- What was wrong: `references/agent-compatibility.md` validated a fixed entry-file list, but that list was not cross-checked against the entry files declared by `tests/external-agent-startup-contracts.json`.
- Why it mattered: a future startup contract could add or remove an entry file while the cross-agent reference still appeared valid, leaving external Agent users with stale startup guidance.
- What changed: added startup-contract entry-file collection to the agent compatibility validator, required the compatibility entry contract to match the startup contract entry-file union, added `agent_compatibility_startup_entry_files` to validation coverage, and added a negative regression that simulates a startup-only entry-file addition.
- Expected impact: package validation now fails if startup contracts and the cross-agent compatibility reference drift on required entry files.
- Risks: this strengthens static cross-file consistency; it still does not execute external Agent startup flows.
- Verification evidence: passed `python -m json.tool tests\agent-compatibility-regressions.json`; passed `python .\scripts\validate_package.py` with `agent_compatibility_startup_entry_files=.cursor/rules/prompt-optimizer.mdc,AGENTS.md,CLAUDE.md,SKILL.md,opencode.json,references/agent-compatibility.md`, `agent_compatibility_regressions=6`, and `changelog_entries=58`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; synced installed skills with `python .\scripts\sync_installed.py` (`targets=3 files=55 stale=0`); passed `python .\scripts\run_checks.py --include-installed` from source and installed directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed `git diff --check`; ASCII-only validator files remain `non_ascii=0`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: external-agent behavior is still proven by static contracts and current-agent samples, not live traces from each target runtime.
- Next priorities: continue reducing cross-file drift between startup contracts, runtime entries, portable samples, and user-facing compatibility guidance.

### Agent compatibility reference regression contract

- What was wrong: `references/agent-compatibility.md` was the main cross-agent usage guide, but package validation only checked it indirectly through broad documentation terms and did not prove it preserved target runtimes, entry files, same-session behavior, prompt-only guidance, or restricted-runtime fallback wording.
- Why it mattered: an edit could weaken the portable reference that Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis users rely on while startup contracts and runtime entry files still passed.
- What changed: added a dedicated agent-compatibility reference validator, added `tests/agent-compatibility-regressions.json` with five negative mutations, reported `agent_compatibility_runtimes`, `agent_compatibility_entry_files`, and `agent_compatibility_regressions`, and documented the new gate in English and Chinese README files plus the manual prompt-quality suite.
- Expected impact: package validation now fails if the cross-agent reference drops a target runtime, entry file, same-session language, prompt-only rule, or portable fallback wording.
- Risks: this verifies reference documentation consistency, not live behavior inside external agent runtimes.
- Verification evidence: passed `python -m json.tool tests\agent-compatibility-regressions.json`; passed `python .\scripts\validate_package.py` with `agent_compatibility_runtimes=Antigravity,Claude Code,Cursor,Mavis,TraeCN,codebuddy,openclaw,opencode,qclaw,workbuddy`, `agent_compatibility_entry_files=.cursor/rules/prompt-optimizer.mdc,AGENTS.md,CLAUDE.md,SKILL.md,opencode.json,references/agent-compatibility.md`, and `agent_compatibility_regressions=5`; synced installed copies with `python .\scripts\sync_installed.py` (`targets=3 files=55 stale=0`); passed `python .\scripts\run_checks.py --include-installed`; passed installed-copy `python .\scripts\run_checks.py --include-installed`; confirmed `python .\scripts\sync_installed.py --dry-run --check-stale` still reports `stale=0`.
- Remaining weaknesses: cross-agent guidance still depends on static documentation and current-agent samples, not live traces from each external tool.
- Next priorities: continue tying reference documentation to startup contracts and portable samples, then collect live traces from external agent runtimes where feasible.

### External agent startup invocation entry coverage

- What was wrong: startup contracts listed required entry files, but validation did not prove that the startup invocation text actually told the target runtime to load every declared entry file.
- Why it mattered: a contract could keep `opencode.json`, `AGENTS.md`, `CLAUDE.md`, Cursor rules, or `references/agent-compatibility.md` in `entry_files` while the human-facing startup text stopped mentioning them.
- What changed: required every declared `entry_files` item to appear in `startup_invocation`, updated all runtime startup invocations to name their declared entry files, added `external_agent_startup_invocation_entry_files` to validation coverage, added a `remove_entry_file_from_invocation` regression fixture, and documented the expanded gate in English and Chinese README files plus the manual prompt-quality suite.
- Expected impact: package validation now fails if a startup contract declares an entry file that the runtime startup instruction no longer references.
- Risks: this is still static contract validation and does not prove the external runtime successfully loads the file.
- Verification evidence: passed `python -m json.tool tests\external-agent-startup-contracts.json`; passed `python -m json.tool tests\external-agent-startup-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=56`, `external_agent_startup_invocation_entry_files=.cursor/rules/prompt-optimizer.mdc,AGENTS.md,CLAUDE.md,SKILL.md,opencode.json,references/agent-compatibility.md`, and `external_agent_startup_regressions=14`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check`; synced installed skills with `python .\scripts\sync_installed.py`; passed `python .\scripts\run_checks.py --include-installed` from source and installed directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale`; passed `git diff --check`; ASCII-only validator files remain `non_ascii=0`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: external-agent startup behavior is still not proven by live Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, or Mavis traces.
- Next priorities: continue reducing static startup-contract blind spots where live runners are unavailable, especially cross-checks between startup contracts, runtime entry files, and portable output samples.

### External agent startup entry kind contract

- What was wrong: external-agent startup contracts required a non-empty `entry_kind`, but did not prove that Claude Code, Cursor, opencode, and generic portable runtimes used their expected startup entry types.
- Why it mattered: a future edit could misclassify opencode as a generic portable `SKILL.md` entry, or flatten Claude Code and Cursor into the wrong entry model, while the broad runtime and entry-file checks still passed.
- What changed: added runtime-specific `entry_kind` validation, reported `external_agent_startup_entry_kinds` in the deterministic coverage summary, added a `wrong_entry_kind` startup regression fixture, and documented the expanded coverage in English and Chinese README files plus the manual prompt-quality suite.
- Expected impact: package validation now fails if a startup contract uses the wrong entry category for Claude Code, Cursor, opencode, or generic portable runtimes.
- Risks: this remains static contract validation and still does not launch those external agent runtimes.
- Verification evidence: passed `python -m json.tool tests\external-agent-startup-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=55`, `external_agent_startup_entry_kinds=configured-instruction-entry,portable-skill-file-entry,project-memory-entry,project-rule-entry`, and `external_agent_startup_regressions=13`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check`; synced installed skills with `python .\scripts\sync_installed.py`; passed `python .\scripts\run_checks.py --include-installed` from source and installed directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale`; passed `git diff --check`; ASCII-only validator files remain `non_ascii=0`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: external-agent startup behavior is still not proven by live Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, or Mavis traces.
- Next priorities: continue tightening static startup contracts where live runners are unavailable, especially any cross-file drift between runtime entry files, startup contracts, and portable invocation samples.

### External agent startup regression depth

- What was wrong: external-agent startup contracts validated the positive startup map and eight negative mutations, but did not prove the validator rejected disabled canonical protocol loading, startup invocations that omit the target runtime, missing required startup terms, or required terms absent from invocation/fallback text.
- Why it mattered: those fields are the core evidence that each target runtime is explicitly mapped to the canonical `SKILL.md` protocol and same-session execution behavior, not just listed by name.
- What changed: added four startup-contract regression mutations and fixtures: `disable_canonical_protocol`, `remove_runtime_from_invocation`, `remove_required_startup_term`, and `remove_startup_term_from_invocation`; updated the manual prompt-quality suite to document the expanded negative coverage.
- Expected impact: package validation now fails if startup contracts stop proving canonical protocol loading, runtime-specific invocation text, complete required startup terms, or actual presence of required terms in startup/fallback wording.
- Risks: this remains static contract validation and still does not execute startup flows inside external agent runtimes.
- Verification evidence: passed `python -m json.tool tests\external-agent-startup-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=54`, `external_agent_startup_contracts=10`, `external_agent_startup_capability_terms=7`, and `external_agent_startup_regressions=12`; passed ASCII checks with `non_ascii=0` for `SKILL.md` and validation scripts.
- Remaining weaknesses: external-agent startup behavior is still not proven by live Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, or Mavis traces.
- Next priorities: run full release checks, sync installed copies, and keep reducing static-contract blind spots while no stable external-agent runner exists.

### External agent startup contracts

- What was wrong: cross-agent support had entry files and portable invocation samples, but no machine-checkable startup contract mapping each target runtime to its required entry files, fallback wording, and non-live provenance.
- Why it mattered: a future edit could drop a runtime-specific entry path, mislabel static startup evidence as a live external-agent trace, or weaken fallback behavior while the broad portable samples still passed.
- What changed: added `tests/external-agent-startup-contracts.json` for Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis; added `tests/external-agent-startup-regressions.json`; wired positive and negative startup-contract validation into `scripts/validate_package.py`; documented the new coverage in README files and the prompt-quality suite.
- Expected impact: package validation now fails if startup contracts lose target runtime coverage, required entry files, canonical `SKILL.md` loading, capability fallback wording, static-contract provenance, or opencode configuration coverage.
- Risks: these are static startup contracts, not live executions inside external agent runtimes.
- Verification evidence: passed `python -m json.tool tests\external-agent-startup-contracts.json`; passed `python -m json.tool tests\external-agent-startup-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=53`, `external_agent_startup_contracts=10`, `external_agent_startup_external_agent_live_run=false`, `external_agent_startup_capability_terms=7`, and `external_agent_startup_regressions=8`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check`; synced installed skills with `python .\scripts\sync_installed.py`; passed `python .\scripts\run_checks.py --include-installed` from source and installed directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale`; passed `git diff --check`; ASCII-only validator files remain `non_ascii=0`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: startup contracts still do not prove live behavior inside Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, or Mavis.
- Next priorities: add real external-agent startup traces only if stable non-interactive runners become available; otherwise continue strengthening static contracts and representative samples.

### Live sample refresh checklist contract

- What was wrong: Chinese and portable live-output samples had structured provenance and refresh dates, but the actual refresh workflow was only implied by changelog notes and validation commands.
- Why it mattered: future maintainers could refresh or relabel samples without rerunning the full source, package, installed-copy, and stale-file checks, weakening evidence for Chinese aliases and portable cross-agent support.
- What changed: added `tests/live-sample-refresh-checklist.json` with required applicability, triggers, steps, commands, evidence, and installed-copy sync requirements; added `tests/live-sample-refresh-regressions.json`; wired checklist validation and eight negative mutations into `scripts/validate_package.py`; documented the new coverage in README files and the manual quality suite.
- Expected impact: package validation now fails if the live-sample refresh process loses Chinese or portable applicability, required validation commands, provenance evidence, installed sync requirements, or freshness metadata steps.
- Risks: the checklist validates the refresh procedure and recorded evidence requirements, but still does not execute fresh samples inside every external agent runtime.
- Verification evidence: passed `python -m json.tool tests\live-sample-refresh-checklist.json`; passed `python -m json.tool tests\live-sample-refresh-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=52`, `live_sample_refresh_checklist_version=1`, `live_sample_refresh_steps=7`, `live_sample_refresh_required_commands=12`, `live_sample_refresh_required_evidence=9`, and `live_sample_refresh_checklist_regressions=8`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py` with package smoke `files=48` and sync smoke `targets=3 files=52`; passed `python .\scripts\build_package.py --check` with `files=48` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py`; passed include-installed validation from source and installed prompt-optimizer directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale`; passed `git diff --check`; ASCII-only validator files remain `non_ascii=0`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: live samples remain current-agent recorded artifacts, not automated live traces from Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, or Mavis.
- Next priorities: add external-agent startup trace fixtures or a non-interactive harness if stable tool-specific runners become available.

### Chinese live provenance freshness metadata

- What was wrong: Chinese live-output samples had representative current-agent outputs and alias-mode coverage, but no structured provenance or refresh metadata proving they were recorded current-agent artifacts rather than external-agent live traces.
- Why it mattered: the skill is aimed at Chinese users and `$po` / `$opt` are the fastest Chinese invocation paths, so this evidence needs the same machine-checkable provenance and freshness contract as portable live samples.
- What changed: added root-level `sample_provenance`, `external_agent_live_run`, `refresh_after_days`, and `next_refresh_due` fields to `tests/chinese-live-output-samples.json`; validated the deterministic refresh due date; added three Chinese live regressions for wrong provenance, false external-agent live claims, and refresh-due drift; documented the new coverage fields.
- Expected impact: package validation now fails if Chinese live samples lose structured provenance, claim external-agent live execution, or drift from the declared refresh cadence.
- Risks: the refresh check is deterministic metadata validation and still does not execute fresh Chinese prompts inside every target runtime.
- Verification evidence: passed `python -m json.tool tests\chinese-live-output-samples.json`; passed `python -m json.tool tests\chinese-live-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=51`, `chinese_live_sample_provenance=manual-current-agent-recorded-output`, `chinese_live_sample_external_agent_live_run=false`, `chinese_live_sample_refresh_after_days=90`, `chinese_live_sample_next_refresh_due=2026-09-07`, and `chinese_live_regressions=11`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=46` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=50 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed ASCII checks for `SKILL.md` and validation scripts; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: Chinese live samples are still recorded artifacts, not automated live runs across Codex, Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, or Mavis.
- Next priorities: add a reusable live-sample refresh checklist or external-agent startup trace fixtures if a stable non-interactive harness becomes available.

### Portable live provenance freshness metadata

- What was wrong: portable live-output samples only documented current-agent provenance in free-form limitations, with no structured root fields or regression coverage for false external-agent live-run claims or stale refresh metadata.
- Why it mattered: portable support targets many external agents, so release evidence must make it machine-checkable that recorded samples are current-agent artifacts and not live traces from Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, or Mavis.
- What changed: added root-level `sample_provenance`, `external_agent_live_run`, `refresh_after_days`, and `next_refresh_due` fields to `tests/portable-live-output-samples.json`; validated the deterministic refresh due date; added three portable live regressions for wrong provenance, false external-agent live claims, and refresh-due drift; documented the new coverage fields.
- Expected impact: package validation now fails if portable live samples lose structured provenance, claim external-agent live execution, or drift from the declared refresh cadence.
- Risks: the refresh check is deterministic metadata validation and still does not execute samples inside every target runtime.
- Verification evidence: passed `python -m json.tool tests\portable-live-output-samples.json`; passed `python -m json.tool tests\portable-live-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=50`, `portable_live_sample_provenance=manual-current-agent-recorded-output`, `portable_live_sample_external_agent_live_run=false`, `portable_live_sample_refresh_after_days=90`, `portable_live_sample_next_refresh_due=2026-09-07`, and `portable_live_regressions=8`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=46` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=50 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed ASCII checks for `SKILL.md` and validation scripts; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: there is still no stable non-interactive harness for true external-agent live traces.
- Next priorities: continue reducing positive-only validation paths, especially around live sample refresh workflows and external-agent startup traces.

### Chinese live alias regression fixture

- What was wrong: the new Chinese live alias-mode coverage gate required all `$po` and `$opt` mode combinations, but its negative regression suite did not prove that alias-prefix drift would fail on the alias-mode gate itself.
- Why it mattered: a validator refactor could accidentally stop enforcing `chinese_live_alias_modes` while the positive samples still looked complete.
- What changed: added a `strip_alias_prefix` Chinese live regression mutation that updates both the sample and temporary invocation fixture, added a missing-alias-mode fixture for `$po:compact`, and documented the expanded regression expectation.
- Expected impact: package validation now fails if Chinese live-output regression checks stop rejecting missing `$po` / `$opt` alias-mode coverage.
- Risks: this is still a deterministic mutation test over recorded current-agent samples, not a live execution inside each supported external agent.
- Verification evidence: passed `python -m json.tool tests\chinese-live-regressions.json`; passed `python .\scripts\validate_package.py` with `chinese_live_regressions=8`, `chinese_live_samples=6`, and `chinese_live_alias_modes=$opt:balanced,$opt:compact,$opt:full,$po:balanced,$po:compact,$po:full`.
- Remaining weaknesses: recorded live samples still need periodic refresh or real non-interactive external-agent traces when available.
- Next priorities: add comparable provenance freshness checks for portable live samples, or automate sample refresh if a stable harness becomes available.

### Chinese alias live coverage

- What was wrong: Chinese live-output samples claimed high-frequency `$po` and `$opt` compact, prompt-only, and full coverage, but the actual sample set only covered three of the six alias-mode combinations.
- Why it mattered: `$po` and `$opt` are the fastest Chinese invocation paths; missing live samples could let one alias regress in prompt-only, compact, or full mode while validation still appeared complete.
- What changed: expanded `tests/chinese-live-output-samples.json` from three to six cases, added live samples for `$po` full, `$opt` compact, and `$opt` prompt-only, required complete `chinese_live_alias_modes` coverage in package validation, and documented the new coverage evidence.
- Expected impact: release validation now fails if any `$po` or `$opt` Chinese live alias-mode combination is missing from the current-agent sample set.
- Risks: samples are still current-agent recorded outputs, not live executions inside every external agent runtime.
- Verification evidence: passed `python -m json.tool tests\chinese-live-output-samples.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=48`, `chinese_live_samples=6`, and `chinese_live_alias_modes=$opt:balanced,$opt:compact,$opt:full,$po:balanced,$po:compact,$po:full`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=46` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=50 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: this still does not prove live behavior inside Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, or Mavis.
- Next priorities: add comparable live smoke evidence for portable cross-agent outputs or automate fresh current-agent sample generation.

### Package manifest regression fixtures

- What was wrong: release packaging had a positive archive smoke test, but no negative fixtures proving manifest verification rejected malformed metadata, duplicate entries, unsafe paths, or archive content drift.
- Why it mattered: a broken manifest can make a release archive look verified while hiding missing files, stale hashes, or unsafe package paths.
- What changed: added `tests/package-manifest-regressions.json`, added `--verify-only` and strict manifest structure checks to `scripts/build_package.py`, executed eight mutation-based package manifest regressions from `scripts/run_checks.py`, documented `package_manifest_regressions`, and wired the fixture schema into package validation.
- Expected impact: release checks now fail if package verification stops rejecting wrong manifest name/format, file-count drift, duplicate paths, missing hashes, unsafe paths, archive size mismatches, or archive hash mismatches.
- Risks: these fixtures validate archive/manifest integrity, not live import behavior inside every supported agent runtime.
- Verification evidence: passed `python -m json.tool tests\package-manifest-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=47` and `package_manifest_regressions=8`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`, including eight expected `--verify-only` manifest failures; passed `python .\scripts\build_package.py --check` with `files=46` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=50 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: manifest regressions are local archive-integrity checks and do not verify third-party marketplace ingestion.
- Next priorities: add live `$po` / `$opt` smoke samples for Chinese, compact, prompt-only, and default execution paths.

### Alias regression fixtures

- What was wrong: `$po` and `$opt` alias contracts had positive validation for delegation, fallback headings, self-handoff wording, invocation examples, and UI metadata, but no negative fixtures proving those checks would fail on drift.
- Why it mattered: these aliases are the fastest user-facing invocation paths; if alias behavior regressed, users could get weaker optimization, lost same-turn execution, or stale UI prompts while the canonical skill still appeared healthy.
- What changed: added `tests/alias-regressions.json`, extracted alias validation into a pure data checker, added eight mutation-based negative cases, documented `alias_regressions`, and wired the regression suite into package validation.
- Expected impact: release validation now fails if alias checks stop rejecting missing canonical delegation, missing self-handoff wording, missing blocked fallback behavior, missing `$po` / `$opt` invocation markers, metadata drift, or prompt-only mode drift.
- Risks: the regressions prove static alias-file contracts, not live invocation behavior inside every agent runtime.
- Verification evidence: passed `python -m json.tool tests\alias-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=46` and `alias_regressions=8`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=45` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=49 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: alias regressions remain synthetic mutations and do not replace live `$po` / `$opt` smoke tests in each supported host tool.
- Next priorities: audit the deterministic package-manifest path for equivalent negative regression coverage.

### Runtime entry regression fixtures

- What was wrong: runtime entry files and agent metadata were checked only through positive contracts, with no negative fixtures proving the cross-agent entry gates stayed enforced during validator refactors.
- Why it mattered: `AGENTS.md`, `CLAUDE.md`, Cursor rules, OpenAI metadata, and `opencode.json` are the first files external agents read; drift there can break portable usage even when the core `SKILL.md` still validates.
- What changed: added `tests/runtime-entry-regressions.json`, extracted runtime entry and metadata validation into a pure data checker, added six mutation-based negative cases, documented `runtime_entry_regressions`, and wired the regression suite into package validation.
- Expected impact: release validation now fails if runtime entry checks stop rejecting missing required wording, entry line-budget overflow, Cursor frontmatter drift, OpenAI metadata drift, opencode instruction-order drift, or opencode schema drift.
- Risks: the regressions prove static entry-file contracts, not live behavior inside every external agent runtime.
- Verification evidence: passed `python -m json.tool tests\runtime-entry-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=45` and `runtime_entry_regressions=6`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=44` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=48 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: entry files are still validated by static contracts rather than live startup traces from each supported tool.
- Next priorities: continue auditing other positive-only validators, especially alias contract and package-manifest behavior.

### Chinese forward regression fixtures

- What was wrong: Chinese forward-evaluation records enforced rubric version, score dimensions, score floors, fixture alignment, required cases, and alias-mode coverage, but those failure paths had no mutation-based negative fixtures.
- Why it mattered: Chinese alias and prompt-only behavior are primary user paths; a validator refactor could accidentally allow stale evaluation records or weakened scores while the positive evaluation file still passed.
- What changed: added `tests/chinese-forward-regressions.json`, extracted Chinese forward-evaluation validation into a pure data checker, added seven negative mutations, documented `chinese_forward_regressions`, and wired the regression suite into package validation.
- Expected impact: release validation now fails if Chinese forward-evaluation checks stop rejecting malformed rubric metadata, invalid score dimensions, low scores, fixture drift, missing cases, duplicate cases, or missing alias-mode coverage.
- Risks: the new regressions validate recorded evaluation contracts, not fresh live LLM behavior for every Chinese prompt.
- Verification evidence: passed `python -m json.tool tests\chinese-forward-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=44` and `chinese_forward_regressions=7`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=43` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=47 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: Chinese forward evaluations are static records and still need periodic live review for qualitative prompt behavior.
- Next priorities: continue auditing remaining positive-only validation paths before attempting broader live-run automation.

### Chinese live regression fixtures

- What was wrong: Chinese live-output samples enforced sample type, Chinese-content thresholds, headings, score floors, and fixture alignment, but those failure paths had no negative regression fixtures.
- Why it mattered: this skill is optimized for Chinese daily use, so a validator refactor could accidentally allow English-only output, forbidden compact-mode headings, stale fixture input, or low-quality samples while the valid samples still passed.
- What changed: added `tests/chinese-live-regressions.json`, extracted Chinese live-output validation into a pure data checker, added seven mutation-based negative cases, documented `chinese_live_regressions`, and wired the regression suite into package validation.
- Expected impact: release validation now fails if Chinese live-output quality gates stop rejecting malformed sample type, missing Chinese content, forbidden headings, low scores, duplicate cases, missing cases, or fixture drift.
- Risks: the new regressions are synthetic validator mutations and still do not replace fresh live Chinese responses from every supported agent runtime.
- Verification evidence: passed `python -m json.tool tests\chinese-live-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=43` and `chinese_live_regressions=7`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=42` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=46 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: Chinese live samples are representative current-agent artifacts, not automated fresh runs across all target runtimes.
- Next priorities: add live-output refresh automation only if a stable non-interactive harness becomes available.

### Invocation regression fixtures

- What was wrong: invocation fixture validation checked many failure paths, but there was no mutation-based negative fixture proving those failures stayed enforced during validator refactors.
- Why it mattered: alias mode detection, prompt-only execution detection, portable runtime coverage, and fixture schema checks are core daily invocation guarantees; a refactor could weaken them while the valid fixture set still passed.
- What changed: added `tests/invocation-regressions.json`, extracted invocation fixture validation into a pure data checker, added seven negative mutations for schema, duplicate-name, mode inference, execution inference, required-term, and portable-runtime failures, and documented the new `invocation_regressions` coverage summary.
- Expected impact: release validation now fails if invocation fixture checks stop rejecting malformed or drifting invocation contracts.
- Risks: the new regressions are synthetic validator mutations; they still do not replace live invocation traces from every supported agent runtime.
- Verification evidence: passed `python -m json.tool tests\invocation-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=42` and `invocation_regressions=7`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=41` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=45 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: invocation behavior is still validated through static fixtures and representative samples rather than live runs inside Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis.
- Next priorities: add live external-agent traces only when a stable non-interactive harness is available.

### Pure portable live validator

- What was wrong: portable live regression fixtures reused production validation by temporarily replacing global `fail` and `read_text`, which worked but made the validator harder to reason about and risked hidden coupling during future refactors.
- Why it mattered: regression tests should exercise the same contract as release validation without mutating process-global helpers.
- What changed: extracted portable live-output validation into a pure data-checking function, made production validation load data and translate `ValueError` into `FAIL`, and made portable live regressions call the same function directly.
- Expected impact: portable live validation and negative fixtures now share one deterministic code path without global monkeypatching.
- Risks: this is an internal maintainability refactor; behavior should remain unchanged if the shared pure function preserves the prior checks.
- Verification evidence: passed `python -m json.tool tests\portable-live-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=41` and `portable_live_regressions=5`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=40` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=44 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: portable live checks are still representative artifacts rather than true external-agent execution traces.
- Next priorities: keep reducing validator coupling when future negative fixtures are added.

### Portable live regression fixtures

- What was wrong: portable live-output validation had growing contracts for task capabilities, provenance limitations, and forbidden product-specific terms, but those failure paths were not covered by negative fixtures.
- Why it mattered: a later validator refactor could accidentally stop rejecting missing visual-QA capability coverage, missing external-agent provenance disclosure, or Codex-specific implementation terms while the valid samples still passed.
- What changed: added `tests/portable-live-regressions.json`, validated five mutation-based negative cases through the same portable live-output validator, documented `portable_live_regressions`, and added the regression fixture to README coverage.
- Expected impact: release checks now fail if the portable live-output validator stops rejecting these high-risk regressions.
- Risks: the mutations are synthetic and prove validator behavior, not live behavior inside external agent runtimes.
- Verification evidence: passed `python -m json.tool tests\portable-live-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=40` and `portable_live_regressions=5`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=40` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=44 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: negative fixtures still do not replace real external-agent traces or rendered visual QA runs.
- Next priorities: add external-agent traces only if a stable non-interactive harness becomes available.

### Portable visual QA capability coverage

- What was wrong: portable compatibility documentation listed artifact creation and screenshot or visual QA, but no portable invocation fixture or live-output sample exercised those task-specific capabilities.
- Why it mattered: website-building prompts could drift into chat-only advice, skip generated artifacts, or omit visual verification fallback while the existing debugging-focused portable samples still passed.
- What changed: added a portable frontend visual QA invocation fixture, added a matching portable live-output sample, added task-specific capability validation for `artifact creation` and `screenshot or visual QA`, and documented the new `portable_live_sample_task_capability_terms` coverage summary.
- Expected impact: release validation now fails if portable website-style prompts stop preserving artifact creation or screenshot/visual QA fallback language.
- Risks: the new sample is still a representative current-agent output artifact, not a live run inside each external agent or a rendered website verification.
- Verification evidence: passed `python -m json.tool tests\invocation-fixtures.json`; passed `python -m json.tool tests\portable-live-output-samples.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=39`, `invocation_fixtures=16`, `portable_live_samples=5`, and `portable_live_sample_task_capability_terms=artifact creation,screenshot or visual QA`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=39` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=43 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: external-agent live traces and actual rendered visual QA still need a stable runtime harness before they can become release gates.
- Next priorities: add real rendered artifact checks only if this skill starts shipping example frontend projects or a repeatable external-agent harness.

### Portable capability fallback contract

- What was wrong: portable live-output samples required capability fallback wording, but the exact capability set was still local to each fixture and did not include browser access or workspace access from the broader compatibility model.
- Why it mattered: cross-agent prompts could silently lose restricted-runtime fallback language for browser or workspace access while still passing validation.
- What changed: added a single required portable capability contract in `scripts/validate_package.py`, expanded all portable live-output samples to require `available tools`, `browser access`, `file access`, `terminal`, `tests`, `workspace`, and `write access`, and documented `portable_live_sample_capability_terms` in validation coverage.
- Expected impact: release checks now fail if any portable live-output sample drifts from the shared capability fallback contract.
- Risks: this still validates representative current-agent output samples rather than live execution inside every external agent.
- Verification evidence: passed `python -m json.tool tests\portable-live-output-samples.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=38` and `portable_live_sample_capability_terms=available tools,browser access,file access,terminal,tests,workspace,write access`; passed `python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=39` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=43 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: artifact creation and screenshot/visual QA are documented compatibility dimensions but are not required in these samples because the current portable outputs do not exercise those workflows.
- Next priorities: add task-specific capability terms only when new portable fixtures cover artifact generation or visual QA.

### Strict opencode config gate

- What was wrong: `opencode.json` validation only required the instruction list to contain the expected files, allowing schema drift, unexpected keys, duplicate entries, extra instructions, or reordered loading to pass.
- Why it mattered: opencode support depends on loading the lightweight entry file, canonical skill, and compatibility reference in a predictable order.
- What changed: added strict opencode config validation for object shape, schema URL, exact top-level keys, string-list instructions, exact instruction order, and documented `opencode_instruction_files`.
- Expected impact: release checks now fail if opencode instruction loading drifts away from the intended cross-agent protocol entry path.
- Risks: intentional opencode configuration expansion now requires updating the validation contract in the same commit.
- Verification evidence: passed `python -m json.tool opencode.json`; passed `python .\scripts\validate_package.py` with `opencode_instruction_files=3`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=39`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=43 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: the gate verifies configuration shape and load order, not live opencode execution.
- Next priorities: add an opencode live-run trace only if a stable non-interactive harness becomes available.

### Runtime entry contract gate

- What was wrong: runtime entry files for AGENTS, Claude Code, and Cursor were required to exist, but only a few references and Cursor frontmatter were validated.
- Why it mattered: an entry file could lose same-session execution, capability fallback, prompt-only handling, or self-handoff wording while package validation still passed.
- What changed: added runtime entry contracts for `AGENTS.md`, `CLAUDE.md`, and `.cursor/rules/prompt-optimizer.mdc`, enforced lightweight line budgets, and documented `runtime_entry_files` plus `runtime_entry_max_lines`.
- Expected impact: release checks now fail if lightweight cross-agent entry files drift away from the canonical prompt-optimizer protocol.
- Risks: intentional entry-file wording changes may require updating the contract strings in the same commit.
- Verification evidence: passed `python .\scripts\validate_package.py` with `runtime_entry_files=3` and `runtime_entry_max_lines=30`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=39`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=43 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: the gate checks required protocol markers, not full live execution inside every external agent.
- Next priorities: consider adding a small fixture for opencode instruction-list drift if opencode support changes.

### Changelog edge-case regression fixtures

- What was wrong: changelog regression fixtures covered common incomplete entries, but not parser edge cases for a file with no change entries or a whitespace-only entry title.
- Why it mattered: those branches could silently break while current valid changelog entries and the existing negative fixtures still passed.
- What changed: added negative fixtures for missing changelog entries and empty entry titles, and updated the prompt-quality checklist to require those edge cases.
- Expected impact: package validation now proves the changelog parser still rejects absent entries and untitled entries.
- Risks: the fixtures remain structural and synthetic, so they do not measure whether real changelog evidence is semantically sufficient.
- Verification evidence: passed `python -m json.tool tests\changelog-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=35` and `changelog_regressions=5`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=39`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=43 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: changelog evidence truthfulness still depends on reviewer judgment beyond these structural gates.
- Next priorities: consider duplicate-title or date-heading validation only if changelog navigation becomes difficult.

### Changelog negative regression fixtures

- What was wrong: changelog structure validation covered the real changelog, but did not prove that its failure paths still rejected missing fields, placeholder evidence, or weak verification evidence.
- Why it mattered: a future edit could weaken the parser or error matching while the current valid changelog continued to pass, leaving broken release-record enforcement undetected.
- What changed: extracted shared changelog text validation, added `tests/changelog-regressions.json` with three negative fixtures, validated expected error substrings, and documented `changelog_regressions` in README and prompt-quality tests.
- Expected impact: release checks now fail if the changelog gate stops catching the highest-risk incomplete-entry patterns.
- Risks: synthetic fixture snippets may need updates if the changelog format intentionally changes.
- Verification evidence: passed `python -m json.tool tests\changelog-regressions.json`; passed `python .\scripts\validate_package.py` with `changelog_entries=34` and `changelog_regressions=3`; passed `python .\scripts\run_checks.py`; passed `python .\scripts\build_package.py --check` with `files=39`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=43 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both source and installed skill directories; passed `python .\scripts\sync_installed.py --dry-run --check-stale` with `stale=0`; passed ASCII checks for `SKILL.md` and validation scripts; passed `git diff --check`; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: negative fixtures check structural parser behavior, not the semantic truthfulness of real changelog evidence.
- Next priorities: add fixtures for empty titles or missing changelog entries if future parser changes make those paths more fragile.

### Changelog structure validation

- What was wrong: repeated autonomous improvement cycles depended on maintainers remembering the full changelog evidence structure manually.
- Why it mattered: an incomplete entry can hide missing verification, unclear risk, or stale next-priority information even when code validation passes.
- What changed: added a changelog-entry parser to package validation, required every `###` entry to include the eight standard evidence fields, rejected placeholder evidence markers, and documented `changelog_entries` in README and prompt-quality tests.
- Expected impact: future release checks fail when a change is recorded without complete problem, impact, evidence, risk, and follow-up context.
- Risks: intentional changelog format changes now require updating the validator in the same commit.
- Verification evidence: `python .\scripts\validate_package.py`, `python .\scripts\run_checks.py`, `python .\scripts\build_package.py --check`, `python .\scripts\sync_installed.py`, `python .\scripts\run_checks.py --include-installed`, installed-copy `python .\scripts\run_checks.py --include-installed`, `python .\scripts\sync_installed.py --dry-run --check-stale`, and `git diff --check` passed; Project Guardian was unavailable with `No module named project_guardian`.
- Remaining weaknesses: the gate checks field presence and minimum evidence length, not whether every statement is semantically perfect.
- Next priorities: run full package validation, sync installed copies, and verify stale-file detection remains clean.

### Live sample provenance gate

- What was wrong: live-output sample files recorded `sample_type`, but validation only checked that the field was non-empty and did not require portable samples to state they were not external-agent live runs.
- Why it mattered: the project still lacks stable external-agent trace automation; sample provenance must remain explicit so representative current-agent outputs are not mistaken for real Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, or Mavis execution traces.
- What changed: added exact `sample_type` gates for Chinese and portable live-output samples, required portable sample limitations to include `not a live run inside each external agent`, and documented `chinese_live_sample_type` plus `portable_live_sample_type` in validation summaries.
- Expected impact: release validation now fails if current-agent samples are mislabeled or if portable sample limitations stop disclosing that they are not external-agent live traces.
- Risks: provenance gating still does not create true external-agent automation.
- Verification evidence: passed `python -m json.tool tests\chinese-live-output-samples.json`; passed `python -m json.tool tests\portable-live-output-samples.json`; passed `python .\scripts\validate_package.py` with `chinese_live_sample_type=manual-current-agent-output-sample` and `portable_live_sample_type=manual-current-agent-portable-output-sample`; passed `python .\scripts\run_checks.py`, including archive extraction, temporary install, installed validation, and stale-file detection with `files=42`; passed `python .\scripts\build_package.py --check` with `files=38` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=42 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=42 stale=0`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: external-agent live traces still need a stable automation path before they can become a release gate.
- Next priorities: add automated external-agent trace capture only if a stable non-interactive harness becomes available.

### Full portable runtime set gate

- What was wrong: public docs and `SKILL.md` named ten external agent tools, but portable invocation fixtures and live-output samples only required five of them.
- Why it mattered: Antigravity, openclaw, qclaw, workbuddy, and codebuddy could silently disappear from tested portable behavior while the package still claimed broad cross-agent support.
- What changed: expanded all portable invocation fixtures and live-output samples to cover Claude Code, Cursor, Antigravity, TraeCN, opencode, openclaw, qclaw, workbuddy, codebuddy, and Mavis; added validator gates for full portable runtime coverage; and documented `portable_invocation_runtimes` plus `portable_live_sample_runtimes`.
- Expected impact: release validation now fails if any portable fixture or live sample drops a named target runtime.
- Risks: coverage still proves portable prompt shape and runtime naming, not live execution inside every external tool.
- Verification evidence: passed `python -m json.tool tests\invocation-fixtures.json`; passed `python -m json.tool tests\portable-live-output-samples.json`; passed `python .\scripts\validate_package.py` with `portable_invocation_runtimes=Antigravity,Claude Code,Cursor,Mavis,TraeCN,codebuddy,openclaw,opencode,qclaw,workbuddy` and `portable_live_sample_runtimes=Antigravity,Claude Code,Cursor,Mavis,TraeCN,codebuddy,openclaw,opencode,qclaw,workbuddy`; passed `python .\scripts\run_checks.py`, including archive extraction, temporary install, installed validation, and stale-file detection with `files=42`; passed `python .\scripts\build_package.py --check` with `files=38` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=42 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=42 stale=0`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: external-agent live traces still need a stable automation path before they can become a release gate.
- Next priorities: add automated external-agent trace capture only if a stable non-interactive harness becomes available.

### Portable full-mode coverage

- What was wrong: portable cross-agent regression coverage locked balanced execution, compact execution, and prompt-only behavior, but still did not require the full execution path.
- Why it mattered: full mode is the path most likely to add extra rationale, product-specific assumptions, or unsupported tool instructions when users transfer prompts to Claude Code, Cursor, TraeCN, opencode, Mavis, or similar agents.
- What changed: added a portable full-mode invocation fixture, added a matching representative live-output sample, required `full:execute` in both portable validation gates, and updated prompt-quality documentation.
- Expected impact: release validation now fails if portable cross-agent support loses full-mode execution coverage or if the full-mode sample drops target runtimes, required headings, capability fallback terms, or minimum quality scores.
- Risks: the new sample is still a current-agent representative artifact rather than a live trace inside every external agent runtime.
- Verification evidence: passed `python -m json.tool tests\invocation-fixtures.json`; passed `python -m json.tool tests\portable-live-output-samples.json`; passed `python .\scripts\validate_package.py` with `invocation_fixtures=15`, `portable_invocation_paths=balanced:execute,balanced:prompt-only,compact:execute,full:execute`, `portable_live_samples=4`, and `portable_live_sample_paths=balanced:execute,balanced:prompt-only,compact:execute,full:execute`; passed `python .\scripts\run_checks.py`, including archive extraction, temporary install, installed validation, and stale-file detection with `files=42`; passed `python .\scripts\build_package.py --check` with `files=38` and `verified=True`; synced installed skills with `python .\scripts\sync_installed.py` using `targets=3 files=42 stale=0`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=42 stale=0`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: external-agent live traces still need a stable automation path before they can become a release gate.
- Next priorities: add automated external-agent trace capture only if a stable non-interactive harness becomes available.

### Portable compact and prompt-only coverage

- What was wrong: portable cross-agent coverage had a sampled balanced execution path, but did not lock compact execution or prompt-only transfer behavior.
- Why it mattered: compact and prompt-only are high-frequency cross-tool modes; either could drift into extra headings, accidental execution, or missing fallback language while balanced portable checks still passed.
- What changed: added portable compact and prompt-only invocation fixtures, expanded `tests/portable-live-output-samples.json` to three cases, added required portable path gates to `scripts/validate_package.py`, and documented `portable_invocation_paths` plus `portable_live_sample_paths` in README and prompt-quality tests.
- Expected impact: release validation now fails if portable cross-agent support loses balanced execution, compact execution, or prompt-only coverage.
- Risks: the samples still validate current-agent representative output rather than live execution inside each external runtime.
- Verification evidence: passed `python .\scripts\validate_package.py` with `invocation_fixtures=14`, `portable_invocation_paths=balanced:execute,balanced:prompt-only,compact:execute`, `portable_live_samples=3`, and `portable_live_sample_paths=balanced:execute,balanced:prompt-only,compact:execute`; passed `python .\scripts\run_checks.py`, including archive extraction, temporary install, installed validation, and stale-file detection with `files=42`; passed `python .\scripts\build_package.py --check` with `files=38` and `verified=True`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=42 stale=0`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: full-mode portable live-output coverage is still not sampled because the current portable fixture set does not define a full-mode path.
- Next priorities: add a portable full-mode fixture only if real usage shows cross-agent full-mode transfer needs stronger regression coverage.

### Portable live-output sample gate

- What was wrong: the portable cross-agent invocation path had static fixture coverage, but no representative output artifact proving the optimized prompt stayed runtime-neutral and preserved capability fallback behavior.
- Why it mattered: the skill explicitly targets Claude Code, Cursor, TraeCN, opencode, Mavis, and similar tools; a portable path can regress by becoming Codex-specific or by omitting restricted-runtime fallback language while still passing simple fixture checks.
- What changed: added `tests/portable-live-output-samples.json`, validated its schema and fixture alignment in `scripts/validate_package.py`, required target runtimes and capability fallback terms in the sample output, rejected known Codex-specific implementation terms, documented `portable_live_samples` in both README files, and added a dedicated prompt-quality test section.
- Expected impact: release validation now fails if portable live-output samples lose target runtime coverage, capability fallback language, required headings, fixture alignment, or minimum quality scores.
- Risks: this is still a sampled current-agent output artifact, not a live execution trace inside every external agent runtime.
- Verification evidence: passed `python .\scripts\validate_package.py` with `portable_live_samples=1`, `portable_live_sample_runtimes=Claude Code,Cursor,Mavis,TraeCN,opencode`, `portable_live_sample_capability_terms=available tools,file access,terminal,tests,write access`, and `portable_live_sample_minimum_score=4`; passed `python .\scripts\run_checks.py`, including archive extraction, temporary install, installed validation, and stale-file detection with `files=42`; passed `python .\scripts\build_package.py --check` with `files=38` and `verified=True`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=42 stale=0`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: external-agent live traces still need a stable automation path before they can become a release gate.
- Next priorities: broaden portable sampled outputs if more target runtimes get dedicated invocation fixtures.

### Chinese live-output CJK content gate

- What was wrong: Chinese live-output samples validated headings, fixture alignment, and manual quality scores, but did not deterministically prove the stored inputs and outputs still contained enough Chinese text.
- Why it mattered: a future edit could accidentally replace sampled Chinese outputs with English-only, truncated, or CJK-light content while leaving the schema and scores intact.
- What changed: added CJK character counting to `scripts/validate_package.py`, enforced minimum Chinese-content thresholds for live sample inputs and outputs, and documented the new `chinese_live_sample_min_output_cjk_chars` validation summary in README and prompt-quality tests.
- Expected impact: release validation now fails if Chinese live-output samples lose their Chinese-language substance even when headings and scores are still present.
- Risks: CJK character count is a deterministic guardrail for language presence, not a semantic quality judge.
- Verification evidence: passed `python .\scripts\validate_package.py` with `chinese_live_sample_min_input_cjk_chars=10` and `chinese_live_sample_min_output_cjk_chars=245`; passed `python .\scripts\run_checks.py`, including archive extraction, temporary install, installed validation, and stale-file detection with `files=41`; passed `python .\scripts\build_package.py --check` with `files=37` and `verified=True`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=41 stale=0`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: semantic Chinese naturalness still depends on recorded scores and periodic human or agent review.
- Next priorities: add external-agent live traces only when a stable automation path exists.

### Chinese live-output sample gate

- What was wrong: Chinese quality checks had forward-evaluation scores, but no representative output artifacts proving what common `$po` and `$opt` calls actually looked like.
- Why it mattered: daily Chinese usage can regress in naturalness, heading shape, or execution behavior even when static invocation fixtures still pass.
- What changed: added `tests/chinese-live-output-samples.json`, validated its schema and fixture alignment in `scripts/validate_package.py`, documented `chinese_live_samples` in both README files, and added a dedicated prompt-quality test section.
- Expected impact: release validation now fails if sampled Chinese outputs lose required headings, include forbidden headings, drift from invocation fixtures, or drop below the configured quality threshold.
- Risks: the new gate records sampled current-agent outputs; it is not a live runtime test inside every supported external agent.
- Verification evidence: passed `python .\scripts\validate_package.py` with `chinese_live_samples=3`, `chinese_live_sample_modes=balanced,compact,full`, and `chinese_live_sample_minimum_score=4`; passed `python .\scripts\run_checks.py`, including temporary sync, archive extraction, temporary install, installed validation, and stale-file detection with `files=41`; passed `python .\scripts\build_package.py --check` with `files=37` and `verified=True`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=41 stale=0`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: live output still depends on periodic resampling when prompt wording or supported runtimes change materially.
- Next priorities: keep the sampled outputs fresh after protocol edits and add external-agent live traces only when a stable automation path exists.

### Expanded Chinese alias forward evaluations

- What was wrong: Chinese forward-evaluation records covered only three representative paths and did not explicitly lock `$po` and `$opt` across compact, prompt-only, and full modes.
- Why it mattered: the skill is optimized for Chinese users, and the short aliases are the daily-use paths most likely to drift silently.
- What changed: expanded `tests/invocation-fixtures.json` and `tests/chinese-forward-evaluations.json` to cover seven Chinese cases, added `$po` and `$opt` alias-mode coverage checks to `scripts/validate_package.py`, and documented the new `chinese_forward_alias_modes` validation summary.
- Expected impact: release validation now fails if Chinese alias forward-evaluation coverage loses compact, prompt-only/balanced, or full mode for either short alias.
- Risks: these remain recorded evaluation baselines rather than live LLM execution traces.
- Verification evidence: passed `python .\scripts\validate_package.py` with `invocation_fixtures=12`, `chinese_forward_cases=7`, and `chinese_forward_alias_modes=$opt:balanced,$opt:compact,$opt:full,$po:balanced,$po:compact,$po:full`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=40 stale=0`; `scripts/validate_package.py` remained ASCII-only; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: live LLM output quality still needs periodic manual or automated forward tests.
- Next priorities: add sampled live-output artifacts if the protocol wording changes materially.

### Extracted archive install smoke test

- What was wrong: archive validation proved the extracted source package was structurally valid, but did not prove the archive could install the main skill and standalone aliases into a clean skills directory.
- Why it mattered: external distribution depends on both the packaged source layout and the install layout for `$prompt-optimizer`, `$po`, and `$opt`.
- What changed: extended `scripts/run_checks.py` package smoke testing to install the extracted archive into a temporary skills directory, verify installed main and alias `SKILL.md` files, run installed package validation, and check installed stale files.
- Expected impact: release checks now cover source package, archive, extracted package, and clean installed layout in one command.
- Risks: the temporary install smoke test still validates static package contracts rather than live invocation inside every supported agent runtime.
- Verification evidence: passed `python .\scripts\run_checks.py`, including archive build, extraction, extracted package validation, temporary skills install, installed package validation, and installed stale check with `stale=0`; passed `python .\scripts\build_package.py --check` with `files=36` and `verified=True`; `scripts/build_package.py`, `scripts/run_checks.py`, `scripts/validate_package.py`, and `scripts/sync_installed.py` remained ASCII-only; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: no automated live LLM forward evaluation yet.
- Next priorities: add fresh Chinese live forward-evaluation records for common `$po` and `$opt` calls.

### Clean archive extraction validation

- What was wrong: the release archive gate verified zip contents and hashes, but did not prove the packaged skill could be extracted into a clean directory and validated as a standalone package.
- Why it mattered: an archive can match its manifest while still being unusable after extraction because of an unexpected root layout, generated-file leakage, or missing validator-visible files.
- What changed: extended `scripts/run_checks.py` package smoke testing to extract the generated archive into a temporary directory, reject packaged `dist/`, and run `scripts/validate_package.py` from the extracted package root.
- Expected impact: release checks now prove the archive is not only reproducible, but also structurally usable after extraction.
- Risks: the extraction smoke test validates package structure and contracts, not live behavior inside each external agent tool.
- Verification evidence: passed `python .\scripts\run_checks.py`, including temporary archive build, extraction, and extracted-package `scripts\validate_package.py`; passed `python .\scripts\build_package.py --check` with `files=36` and `verified=True`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=40 stale=0`; `scripts/build_package.py`, `scripts/run_checks.py`, `scripts/validate_package.py`, and `scripts/sync_installed.py` remained ASCII-only; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: the check still does not install the extracted package into every supported external agent runtime.
- Next priorities: add fresh Chinese live forward-evaluation records for common `$po` and `$opt` calls.

### Deterministic release archive gate

- What was wrong: the project could validate and sync installed skills, but had no repeatable archive and manifest check for external distribution.
- Why it mattered: without an archive manifest, publishing the skill outside the local Codex directory could omit aliases, include generated files, or make package contents hard to audit.
- What changed: added `scripts/build_package.py` to build a deterministic zip archive plus SHA-256 manifest, excluded `dist/` from sync and Git tracking, added a temporary-directory archive smoke test to `scripts/run_checks.py`, and documented the package command in both READMEs.
- Expected impact: release candidates now have an auditable file list and hash manifest before external sharing.
- Risks: the archive manifest proves package contents and hashes, not live LLM behavior after another tool imports the package.
- Verification evidence: passed `python .\scripts\build_package.py --check` with `files=36` and `verified=True`; passed `python .\scripts\run_checks.py`, including package archive smoke test; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; manifest and zip both contained 36 files, included `SKILL.md`, `scripts/build_package.py`, `scripts/sync_installed.py`, `$po`, and `$opt`, and excluded `dist/`; `python .\scripts\sync_installed.py --dry-run --check-stale` passed with `targets=3 files=40 stale=0`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: archive validation does not install the zip into a fresh external agent environment.
- Next priorities: add a clean extraction smoke test if external distribution becomes the main workflow.

### Installed stale-file sync check

- What was wrong: the non-deleting sync workflow preserved target extras but had no automated way to report stale installed files; the first stale check found old nested standalone alias copies under installed `$po` and `$opt`.
- Why it mattered: stale installed files make local maintenance harder to audit and can hide obsolete skill copies even when source validation passes.
- What changed: added `--check-stale` to `scripts/sync_installed.py`, added a temporary-directory smoke test to `scripts/run_checks.py` covering dry-run, actual sync, and stale-file detection, documented the check in both READMEs, and cleaned the confirmed local nested alias leftovers.
- Expected impact: maintainers can now detect installed-copy drift without using a deleting sync.
- Risks: `--check-stale` intentionally reports any target-only file and exits non-zero, so user-managed files inside target skill directories need explicit review.
- Verification evidence: passed `python .\scripts\run_checks.py`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; initial `python .\scripts\sync_installed.py --dry-run --check-stale` reported 4 stale nested alias files, and after cleanup it passed with `stale=0`; `scripts/sync_installed.py`, `scripts/run_checks.py`, and `scripts/validate_package.py` remained ASCII-only; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: the sync helper reports stale files but still does not delete them automatically or build a distributable archive.
- Next priorities: consider a packaging manifest or archive check if the skill is published externally.

### Non-deleting installed sync script

- What was wrong: installation and maintenance still relied on hand-written copy commands, which made it easy to forget standalone aliases or skip installed-copy validation after a source change.
- Why it mattered: the user invokes installed `$prompt-optimizer`, `$po`, and `$opt` skills, so source changes are only useful after a reliable sync step.
- What changed: added `scripts/sync_installed.py` to sync the main skill and standalone aliases into the Codex skills directory without deleting unrelated target files, added `--dry-run`, `--skills-dir`, and `--no-aliases`, and updated README validation contracts to require the script.
- Expected impact: install and update workflows now use a repeatable script instead of manual copy commands.
- Risks: the script copies files but does not remove stale files left in installed target directories.
- Verification evidence: passed `python .\scripts\sync_installed.py --dry-run` with `targets=3 files=39 dry_run=True`; passed `python .\scripts\sync_installed.py` with `targets=3 files=39 dry_run=False`; passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: sync is local filesystem only and does not package a distributable archive.
- Next priorities: consider a packaging manifest or archive check if the skill is published externally.

### README validation drift guard

- What was wrong: README directory trees omitted `tests/mojibake-regressions.json`, and the Chinese README still contained machine-specific absolute install paths from the local workspace.
- Why it mattered: user-facing docs are the primary installation and validation guide; stale file trees and local paths make the skill harder to reuse outside this machine.
- What changed: updated both READMEs with the mojibake regression fixture and validation coverage summary, replaced local absolute install examples with portable PowerShell, and added a validator guard against `C:\Users\` paths in public READMEs.
- Expected impact: release checks now catch README drift for key validation artifacts and prevent local workspace paths from leaking into public docs.
- Risks: the local-path guard is Windows-focused and intentionally narrow.
- Verification evidence: passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `rg` found no `C:\Users\` or local username markers in public READMEs; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: README examples are still validated by text contracts, not by executing the install commands in a clean machine.
- Next priorities: consider a dry-run packaging check if the skill is prepared for external distribution.

### Alias contract drift gate

- What was wrong: alias validation checked names, metadata, and a few keywords, but did not lock the full fallback contract for delegation paths, required headings, self-handoff language, and same-turn execution behavior.
- Why it mattered: `$po` and `$opt` are the user's fastest invocation paths; a small alias drift could break daily use while the canonical `prompt-optimizer` skill still passed validation.
- What changed: added explicit alias contract checks for `$po` and `$opt`, covering canonical-skill delegation paths, fallback headings, compact and prompt-only language, self-handoff markers, blocked-execution handling, invocation examples, and UI metadata.
- Expected impact: alias behavior and discovery metadata now fail package validation if they drift from the canonical protocol.
- Risks: static text checks still do not prove live LLM behavior.
- Verification evidence: passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; both package validators emitted `alias_contracts=2`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: alias behavior is still validated by static contract checks and invocation fixtures, not fresh live agent runs.
- Next priorities: add dated live alias forward-evaluation records if alias prompts change materially.

### Long reference navigation gate

- What was wrong: long conditional reference files could exceed 100 lines without a table of contents, making them harder to scan when loaded into context.
- Why it mattered: `skill-creator` recommends a table of contents for longer references so agents can preview scope quickly and avoid unnecessary reading.
- What changed: added `## Contents` sections to the long agent compatibility and universal prompting references, and added a release gate requiring references over 100 lines to include a contents section near the top.
- Expected impact: longer references remain navigable as the skill grows, while short references stay lightweight.
- Risks: future long references must add navigation or intentionally revise the threshold.
- Verification evidence: passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; both package validators emitted `reference_files=7`, `long_references=2`, and `reference_max_lines=141`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: the gate checks for a contents section, not whether every anchor is semantically perfect.
- Next priorities: consider reference-specific budgets only if conditional references continue growing.

### Main skill context budget gate

- What was wrong: `SKILL.md` was concise today, but release checks did not prevent future edits from growing the always-loaded skill body until context cost became noticeable.
- Why it mattered: `SKILL.md` is loaded whenever the skill triggers, so unchecked growth directly increases context use and makes cross-agent adoption harder.
- What changed: added a `SKILL_CONTEXT_BUDGET` gate to `scripts/validate_package.py` with line and character limits, and included current usage in the validation coverage summary.
- Expected impact: future protocol changes must keep the canonical skill body lean or deliberately adjust the budget with evidence.
- Risks: intentional larger protocol changes now require updating the budget contract in the same commit.
- Verification evidence: passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; both package validators emitted `skill_lines=169/220` and `skill_chars=12513/14000`; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: referenced files are not budgeted yet because they load conditionally.
- Next priorities: consider line/TOC checks for long references if reference sprawl becomes a real maintenance cost.

### Fixture coverage summary output

- What was wrong: release validation enforced fixture coverage, but the successful output did not show what coverage was actually present.
- Why it mattered: maintainers had to inspect JSON files or validator code to produce concrete progress evidence for invocation modes, aliases, Chinese paths, and encoding regressions.
- What changed: added explicit required coverage constants and a deterministic validation summary for invocation fixtures, execution paths, runtime families, Chinese modes, Chinese forward cases, and mojibake regressions.
- Expected impact: every successful package validation now emits concise coverage evidence that can be copied into progress reports and release notes.
- Risks: validation output is slightly more verbose.
- Verification evidence: passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; both package validators emitted the same coverage summary; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: the summary reports fixture coverage, not live LLM execution quality.
- Next priorities: add fresh manual forward-evaluation records when the prompt protocol changes materially.

### Strict JSON fixture schema validation

- What was wrong: JSON fixture checks validated behavior but did not reject all missing fields, unexpected fields, duplicate invocation names, or malformed string-list fields.
- Why it mattered: typo fields or stale fixture metadata could remain in release assets without affecting the existing validation gates.
- What changed: added explicit fixture key contracts for invocation fixtures, Chinese forward evaluations, and mojibake regressions, plus duplicate-name and string-list checks.
- Expected impact: fixture drift should fail during `scripts/run_checks.py` instead of becoming silent test debt.
- Risks: future intentional fixture schema changes must update the validation contract in the same commit.
- Verification evidence: passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: the schema is hand-coded rather than generated from a formal JSON Schema file.
- Next priorities: consider generated fixture summaries if manual review remains costly.

### Shared mojibake scanner regression path

- What was wrong: mojibake regression fixtures covered the pattern list, but the fixture check did not directly reuse the same scanner path as full-package text health validation.
- Why it mattered: future scanner changes could drift away from the regression fixture logic while release checks still appeared green.
- What changed: added a shared `find_mojibake_pattern` helper, routed both regression fixtures and package text scanning through it, and rejected duplicate mojibake fixture names or patterns.
- Expected impact: encoding-regression checks now exercise the same path that scans real package files.
- Risks: detection remains intentionally heuristic and limited to configured high-signal patterns.
- Verification evidence: passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories; `python -m project_guardian . --history-dir reports/history --format progress` failed because `project_guardian` is not installed.
- Remaining weaknesses: Project Guardian is unavailable in this environment, so progress reporting still depends on repository-local checks.
- Next priorities: reduce manual JSON fixture drift with stronger schema-style validation or generated summaries.

### Expanded mojibake detection

- What was wrong: package validation checked a few mojibake symptoms, but did not cover the common UTF-8-as-GBK corruptions seen when Chinese trigger examples are displayed or pasted incorrectly on Windows.
- Why it mattered: a file could contain corrupted Chinese examples while still passing validation, creating confusing documentation and unreliable Chinese invocation records.
- What changed: expanded `MOJIBAKE_PATTERNS` in `scripts/validate_package.py` with known corrupted Chinese trigger fragments while keeping the validator source ASCII-only.
- What changed: added `tests/mojibake-regressions.json` so release checks verify every mojibake pattern is covered by an explicit ASCII-only fixture.
- Expected impact: accidental mojibake in README, changelog, fixtures, references, or tests should be caught earlier.
- Risks: the detector remains heuristic and intentionally targets known high-signal corruption fragments.
- Verification evidence: passed `python .\scripts\run_checks.py --include-installed` from both the source package and installed skill directories.
- Remaining weaknesses: arbitrary encoding corruption outside the known pattern set can still require manual review.
- Next priorities: add generated fixture/schema helpers if JSON maintenance becomes error-prone.

### Installed-copy release checks

- What was wrong: `scripts/run_checks.py` validated the source package, but checking the installed Codex copies still required separate commands.
- Why it mattered: the user invokes the installed `$prompt-optimizer`, `$po`, and `$opt` skills, so source-only validation is insufficient after sync.
- What changed: added `--include-installed` and `--installed-skills-dir` to `scripts/run_checks.py` to validate the installed main Skill package and standalone alias copies.
- Expected impact: source and installed Skill validation can now be run from one command after deployment sync.
- Risks: installed validation intentionally fails if the installed Skill or standalone aliases are missing.
- Verification evidence: run `python .\scripts\run_checks.py --include-installed` after syncing to the Codex skills directory.
- Remaining weaknesses: the command still validates structure and contracts rather than live LLM output quality.
- Next priorities: add a small schema helper for JSON evaluation files if fixture maintenance becomes error-prone.

### Unified release-check runner

- What was wrong: release validation required remembering separate commands for package checks and `quick_validate.py` across the main Skill and aliases.
- Why it mattered: manual multi-command validation is easy to run partially, especially during repeated self-review cycles.
- What changed: added `scripts/run_checks.py`, which runs package validation and the Codex skill-creator `quick_validate.py` gates for the main Skill, `$po`, and `$opt`.
- Expected impact: maintainers can run one command before release or installation sync and get the same gate set used during this thread.
- Risks: environments without the Codex skill-creator validator must pass `--allow-missing-skill-validator` or install Codex skills first.
- Verification evidence: run `python .\scripts\run_checks.py` from the package root.
- Remaining weaknesses: the runner validates source packages, not live LLM output quality.
- Next priorities: add optional installed-skill validation flags if release workflow needs one command to check both source and installed copies.

### Chinese forward-evaluation records

- What was wrong: Chinese invocation paths had static structure fixtures but no reusable quality-evaluation record or minimum score gate.
- Why it mattered: structure tests can pass while actual Chinese outputs become unclear, overly verbose, or fail to preserve execution behavior.
- What changed: added `tests/chinese-forward-evaluations.json` and package validation for Chinese compact, prompt-only, and full-mode evaluation cases, including score dimensions, evidence, and remaining-risk notes.
- Expected impact: future wording changes now have a concrete Chinese quality baseline instead of only structural fixture coverage.
- Risks: this is still a recorded evaluation artifact, not live LLM execution.
- Verification evidence: run `python .\scripts\validate_package.py` from the package root.
- Remaining weaknesses: qualitative quality still benefits from periodic manual review with fresh outputs.
- Next priorities: add fresh dated evaluation entries when `SKILL.md` behavior changes materially.

### ASCII portability gate

- What was wrong: Chinese trigger literals in validator-facing files can create misleading PowerShell output and previously caused Windows `quick_validate.py` failures when non-ASCII reached `SKILL.md`.
- Why it mattered: the Skill is maintained on Windows, and validator portability is part of the install path for `$prompt-optimizer`, `$po`, and `$opt`.
- What changed: `scripts/validate_package.py` now keeps Simplified Chinese trigger terms as Unicode escapes and enforces ASCII-only content for `SKILL.md` and `scripts/validate_package.py`.
- Expected impact: Windows validation should remain stable while Chinese invocation fixtures continue to use real UTF-8 Chinese text.
- Risks: maintainers must put future Chinese examples in README, tests, fixtures, or changelog instead of `SKILL.md` or the validator source.
- Verification evidence: run `python .\scripts\validate_package.py` and the skill-creator `quick_validate.py` checks.
- Remaining weaknesses: README and fixture files still intentionally contain UTF-8 Chinese and depend on editors preserving UTF-8.
- Next priorities: add sampled Chinese forward-test notes for qualitative output checks.

### Dynamic resource-link validation

- What was wrong: package validation used a hand-maintained resource list and did not independently inspect new `references/` or `templates/` links added to `SKILL.md`.
- Why it mattered: a future edit could add a new linked resource path, forget to create it or add it to the contract, and still pass validation.
- What changed: `scripts/validate_package.py` now extracts `references/` and `templates/` links from `SKILL.md`, verifies each linked resource exists, and fails if a linked resource is not listed in the validation contract.
- Expected impact: progressive-disclosure resource changes now require an explicit contract update and cannot silently drift.
- Risks: intentionally adding a new resource requires updating both `SKILL.md` and `REQUIRED_REFERENCED_RESOURCES`.
- Verification evidence: run `python .\scripts\validate_package.py` from the package root.
- Remaining weaknesses: the extraction targets backtick-wrapped Markdown resource paths, not every possible Markdown link syntax.
- Next priorities: keep resource references in `SKILL.md` backtick-wrapped so validation remains deterministic.

### Chinese invocation trigger coverage

- What was wrong: the Skill said it supported equivalent wording in the user's language, but automated invocation fixtures covered only English mode triggers.
- Why it mattered: the Skill is intended for Chinese users, and common calls such as `$po 精简` or `只优化，不执行` could drift from the documented behavior without being caught.
- What changed: clarified Simplified Chinese mode support in ASCII-safe `SKILL.md` wording, and added explicit Chinese compact, full, and prompt-only triggers to `scripts/validate_package.py` and `tests/invocation-fixtures.json`.
- Expected impact: Chinese daily-use invocation paths now have deterministic regression coverage.
- Risks: trigger detection remains keyword-based and can miss unusual phrasing; `SKILL.md` intentionally avoids non-ASCII trigger literals so the current Windows `quick_validate.py` remains usable.
- Verification evidence: run `python .\scripts\validate_package.py` from the package root.
- Remaining weaknesses: qualitative Chinese output quality still requires sampled manual forward tests.
- Next priorities: add manual evaluation notes for Chinese outputs after substantial prompt wording changes.

### Invocation fixture validation

- What was wrong: mode-selection behavior was described in prose and manual tests, but there was no machine-readable contract for common invocations such as `$po compact` or `$opt prompt-only`.
- Why it mattered: future edits could accidentally change expected headings or execution behavior without breaking package validation.
- What changed: added `tests/invocation-fixtures.json` and package validation for mode inference, execution expectation, required headings, forbidden headings, and cross-agent terms.
- Expected impact: compact, full, balanced, prompt-only, alias, and portable invocation paths now have deterministic regression coverage.
- Risks: this validates invocation contracts statically; it does not execute an LLM and inspect real generated responses.
- Verification evidence: run `python .\scripts\validate_package.py` from the package root.
- Remaining weaknesses: fixture validation cannot catch qualitative prompt quality regressions.
- Next priorities: add sampled manual forward tests when substantial wording changes are made to `SKILL.md`.

### Referenced resource validation

- What was wrong: package validation checked only a subset of the reference files, even though `SKILL.md` routes tasks to several `references/` and `templates/` resources.
- Why it mattered: a future edit could delete or rename a domain reference and the Skill would still pass validation until a user hit that task path.
- What changed: `scripts/validate_package.py` now requires every reference and template named by `SKILL.md` to exist, and verifies each one remains linked from `SKILL.md`.
- Expected impact: broken progressive-disclosure resources should be caught before installation or release.
- Risks: deliberate resource renames now require updating both `SKILL.md` and the validator in the same change.
- Verification evidence: run `python .\scripts\validate_package.py` from the package root.
- Remaining weaknesses: the check is an explicit resource contract, not a general Markdown link crawler.
- Next priorities: add link validation for README examples if those become operational rather than illustrative.

### Alias metadata validation

- What was wrong: `$po` and `$opt` alias behavior was validated only through their `SKILL.md` names, not their UI metadata or fallback behavior.
- Why it mattered: alias discovery could degrade while the alias Skill files still passed basic validation.
- What changed: package validation now checks alias metadata files and confirms each alias keeps delegation, compact mode, prompt-only mode, and execution-result fallback language.
- Expected impact: the short invocation paths should remain reliable for daily use.
- Risks: exact metadata text is intentionally pinned; intentional copy changes should update the validator.
- Verification evidence: run `python .\scripts\validate_package.py` and the `quick_validate.py` checks for `aliases\po` and `aliases\opt`.
- Remaining weaknesses: alias behavior is still validated by static text checks rather than runtime forward tests.
- Next priorities: add a tiny simulated invocation fixture if alias behavior becomes more complex.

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
