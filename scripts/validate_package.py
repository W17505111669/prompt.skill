#!/usr/bin/env python3
"""Validate the prompt-optimizer package beyond basic Codex Skill checks."""

from __future__ import annotations

import copy
import json
import os
import re
import sys
from collections.abc import Mapping
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

TEXT_EXTENSIONS = {
    ".md",
    ".mdc",
    ".yaml",
    ".yml",
    ".json",
    ".txt",
    ".py",
}

REQUIRED_FILES = [
    "SKILL.md",
    "AGENTS.md",
    "CLAUDE.md",
    "CHANGELOG.md",
    "opencode.json",
    ".cursor/rules/prompt-optimizer.mdc",
    "agents/openai.yaml",
    "references/agent-compatibility.md",
    "references/prompting-rules.md",
    "tests/agent-compatibility-regressions.json",
    "tests/alias-regressions.json",
    "tests/changelog-regressions.json",
    "tests/chinese-forward-evaluations.json",
    "tests/chinese-forward-regressions.json",
    "tests/chinese-live-output-samples.json",
    "tests/chinese-live-regressions.json",
    "tests/external-agent-startup-contracts.json",
    "tests/external-agent-startup-regressions.json",
    "tests/invocation-fixtures.json",
    "tests/invocation-regressions.json",
    "tests/live-sample-refresh-checklist.json",
    "tests/live-sample-refresh-regressions.json",
    "tests/mojibake-regressions.json",
    "tests/package-manifest-regressions.json",
    "tests/public-doc-regressions.json",
    "tests/portable-live-regressions.json",
    "tests/portable-live-output-samples.json",
    "tests/prompt-quality-tests.md",
    "tests/runtime-entry-regressions.json",
    "tests/validation-date-regressions.json",
    "README.md",
    "README.zh-CN.md",
    "scripts/build_package.py",
    "scripts/run_checks.py",
    "scripts/sync_installed.py",
]

REQUIRED_REFERENCED_RESOURCES = [
    "references/agent-compatibility.md",
    "references/coding.md",
    "references/internship.md",
    "references/learning.md",
    "references/prompting-rules.md",
    "references/research.md",
    "references/websites.md",
    "templates/coding-template.md",
    "templates/learning-template.md",
    "templates/project-template.md",
    "templates/website-template.md",
]

REQUIRED_OPENCODE_INSTRUCTIONS = [
    "AGENTS.md",
    "SKILL.md",
    "references/agent-compatibility.md",
]
OPENCODE_SCHEMA = "https://opencode.ai/config.json"
OPENCODE_CONFIG_KEYS = {
    "$schema",
    "instructions",
}
RUNTIME_ENTRY_CONTRACTS = {
    "AGENTS.md": {
        "max_lines": 80,
        "required_text": [
            "prompt optimization and execution protocol",
            "same session",
            "available tools",
            "file, terminal, browser, or write access",
            "platform-neutral wording",
            "current agent",
            "Prompt-only",
            "Omit `# Execution Result`",
            "SKILL.md",
            "references/agent-compatibility.md",
            "tests/prompt-quality-tests.md",
        ],
    },
    "CLAUDE.md": {
        "max_lines": 80,
        "required_text": [
            "@SKILL.md",
            "@references/agent-compatibility.md",
            "@tests/prompt-quality-tests.md",
            "same Claude Code session",
            "file, terminal, browser, and edit tools",
            "prompt-only mode",
        ],
    },
    ".cursor/rules/prompt-optimizer.mdc": {
        "max_lines": 80,
        "required_text": [
            "description:",
            "alwaysApply:",
            "Read `SKILL.md`",
            "active Cursor Agent instruction",
            "current workspace",
            "file, terminal, browser, or write access",
            "Compact",
            "Prompt-only",
            "Do not ask the user to paste",
        ],
    },
}
RUNTIME_ENTRY_TEXT_FILES = {
    *RUNTIME_ENTRY_CONTRACTS.keys(),
    "agents/openai.yaml",
    "aliases/po/agents/openai.yaml",
    "aliases/opt/agents/openai.yaml",
    ".cursor/rules/prompt-optimizer.mdc",
}
RUNTIME_ENTRY_REGRESSION_KEYS = {
    "name",
    "target",
    "mutation",
    "expected_error",
}
RUNTIME_ENTRY_REGRESSION_OPTIONAL_KEYS = {
    "target_required_text",
}
RUNTIME_ENTRY_REGRESSION_MUTATIONS = {
    "change_agent_display_name",
    "exceed_line_budget",
    "remove_cursor_frontmatter",
    "remove_required_text",
    "reorder_opencode_instructions",
    "wrong_opencode_schema",
}
AGENT_COMPATIBILITY_REFERENCE = "references/agent-compatibility.md"
AGENT_COMPATIBILITY_STARTUP_CONTRACTS = "tests/external-agent-startup-contracts.json"
AGENT_COMPATIBILITY_REQUIRED_SECTIONS = [
    "## Repository Entry Files",
    "## Portable Invocation Prompt",
    "## Runtime Patterns",
    "## Output Mode Mapping",
    "## Portability Rules",
]
AGENT_COMPATIBILITY_REQUIRED_ENTRY_FILES = {
    ".cursor/rules/prompt-optimizer.mdc",
    "AGENTS.md",
    "CLAUDE.md",
    "SKILL.md",
    "opencode.json",
    "references/agent-compatibility.md",
}
AGENT_COMPATIBILITY_REQUIRED_TERMS = [
    "same session",
    "available tools",
    "file, terminal, browser, or write access",
    "If a capability is unavailable",
    "Do not ask the user to paste the optimized prompt back",
    "prompt-only mode",
]
AGENT_COMPATIBILITY_REGRESSION_KEYS = {
    "name",
    "mutation",
    "expected_error",
}
AGENT_COMPATIBILITY_REGRESSION_OPTIONAL_KEYS = {
    "target_entry_file",
    "target_runtime",
}
AGENT_COMPATIBILITY_REGRESSION_MUTATIONS = {
    "add_startup_entry_file",
    "remove_entry_file",
    "remove_portable_fallback",
    "remove_prompt_only_rule",
    "remove_runtime",
    "remove_same_session",
}

ASCII_ONLY_FILES = [
    "SKILL.md",
    "scripts/build_package.py",
    "scripts/run_checks.py",
    "scripts/sync_installed.py",
    "scripts/validate_package.py",
]
PUBLIC_DOC_FILES = [
    "README.md",
    "README.zh-CN.md",
]
PUBLIC_DOC_REQUIRED_COVERAGE_KEYS = [
    "skill_lines",
    "reference_files",
    "alias_contracts",
    "alias_regressions",
    "agent_compatibility_runtimes",
    "agent_compatibility_entry_files",
    "agent_compatibility_startup_entry_files",
    "agent_compatibility_regression_runtimes",
    "agent_compatibility_regression_entry_files",
    "agent_compatibility_regressions",
    "runtime_entry_files",
    "runtime_entry_max_lines",
    "runtime_entry_regressions",
    "runtime_entry_regression_targets",
    "runtime_entry_regression_required_text_targets",
    "external_agent_startup_contracts",
    "external_agent_startup_contract_type",
    "external_agent_startup_external_agent_live_run",
    "external_agent_startup_runtimes",
    "external_agent_startup_entry_kinds",
    "external_agent_startup_entry_files",
    "external_agent_startup_invocation_entry_files",
    "external_agent_startup_capability_terms",
    "external_agent_startup_regression_capability_terms",
    "external_agent_startup_regressions",
    "external_agent_startup_regression_runtimes",
    "opencode_instruction_files",
    "changelog_entries",
    "changelog_regressions",
    "package_manifest_regressions",
    "invocation_fixtures",
    "invocation_regression_fixtures",
    "invocation_regression_mutations",
    "invocation_regressions",
    "zh_modes",
    "chinese_forward_cases",
    "chinese_forward_alias_modes",
    "chinese_forward_regression_fixtures",
    "chinese_forward_regression_mutations",
    "chinese_forward_regressions",
    "chinese_live_samples",
    "chinese_live_sample_type",
    "chinese_live_sample_provenance",
    "chinese_live_sample_external_agent_live_run",
    "chinese_live_sample_refresh_after_days",
    "chinese_live_sample_next_refresh_due",
    "live_sample_validation_date",
    "live_sample_validation_date_source",
    "validation_date_override_regressions",
    "chinese_live_alias_modes",
    "chinese_live_sample_min_output_cjk_chars",
    "chinese_live_regression_fixtures",
    "chinese_live_regression_mutations",
    "chinese_live_regression_quality_dimensions",
    "chinese_live_regressions",
    "portable_invocation_paths",
    "portable_invocation_runtimes",
    "portable_live_samples",
    "portable_live_sample_type",
    "portable_live_sample_provenance",
    "portable_live_sample_external_agent_live_run",
    "portable_live_sample_refresh_after_days",
    "portable_live_sample_next_refresh_due",
    "portable_live_sample_paths",
    "portable_live_sample_runtimes",
    "portable_live_sample_startup_runtimes",
    "portable_live_sample_capability_terms",
    "portable_live_sample_task_capability_terms",
    "portable_live_regression_capability_terms",
    "portable_live_regression_task_capability_terms",
    "portable_live_regression_quality_dimensions",
    "portable_live_regression_fixtures",
    "portable_live_regressions",
    "live_sample_refresh_checklist_version",
    "live_sample_refresh_required_commands",
    "live_sample_refresh_required_evidence",
    "live_sample_refresh_regression_commands",
    "live_sample_refresh_regression_evidence",
    "live_sample_refresh_checklist_regressions",
    "mojibake_regressions",
    "public_doc_coverage_keys",
    "public_doc_regressions",
]
PUBLIC_DOC_REGRESSION_KEYS = {
    "name",
    "target",
    "mutation",
    "expected_error",
}
PUBLIC_DOC_REGRESSION_MUTATIONS = {
    "add_unknown_metric",
    "duplicate_metric",
    "remove_coverage_marker",
    "remove_required_metric",
}
LOCAL_PATH_MARKERS = [
    "C:\\Users\\",
]
SKILL_CONTEXT_BUDGET = {
    "max_lines": 220,
    "max_chars": 14000,
}
REFERENCE_TOC_LINE_THRESHOLD = 100
REFERENCE_TOC_SCAN_LINES = 40
CHANGELOG_ENTRY_RE = re.compile(r"^### (?P<title>.+)$", re.MULTILINE)
CHANGELOG_REQUIRED_FIELDS = [
    "What was wrong",
    "Why it mattered",
    "What changed",
    "Expected impact",
    "Risks",
    "Verification evidence",
    "Remaining weaknesses",
    "Next priorities",
]
CHANGELOG_FORBIDDEN_MARKERS = [
    "pending this run",
    "tbd",
]
CHANGELOG_REGRESSION_KEYS = {
    "name",
    "text",
    "expected_error",
}
PACKAGE_MANIFEST_REGRESSION_KEYS = {
    "name",
    "mutation",
    "expected_error",
}
PACKAGE_MANIFEST_REGRESSION_MUTATIONS = {
    "duplicate_path",
    "mismatch_file_count",
    "mismatch_size",
    "missing_entry_hash",
    "unsafe_path",
    "wrong_format",
    "wrong_hash",
    "wrong_name",
}
VALIDATION_DATE_ENV = "PROMPT_OPTIMIZER_DIAGNOSTIC_VALIDATION_DATE"
VALIDATION_DATE_ENABLE_ENV = "PROMPT_OPTIMIZER_ENABLE_DIAGNOSTIC_VALIDATION_DATE"
VALIDATION_DATE_ENABLE_VALUE = "1"
VALIDATION_DATE_SOURCE_SYSTEM = "system-date"
VALIDATION_DATE_SOURCE_DIAGNOSTIC = "diagnostic-env"
VALIDATION_DATE_OVERRIDE_REGRESSION_TODAY = date(2026, 6, 9)
VALIDATION_DATE_OVERRIDE_REGRESSION_KEYS = {
    "name",
    "env",
}
VALIDATION_DATE_OVERRIDE_REGRESSION_OPTIONAL_KEYS = {
    "expected_date",
    "expected_source",
    "expected_error",
}
LIVE_SAMPLE_REFRESH_CHECKLIST_VERSION = 1
LIVE_SAMPLE_REFRESH_CHECKLIST_KEYS = {
    "checklist_version",
    "applies_to",
    "refresh_triggers",
    "steps",
    "required_commands",
    "required_evidence",
    "post_refresh_sync",
}
LIVE_SAMPLE_REFRESH_STEP_KEYS = {
    "id",
    "description",
}
LIVE_SAMPLE_REFRESH_REGRESSION_KEYS = {
    "name",
    "mutation",
    "expected_error",
}
LIVE_SAMPLE_REFRESH_REGRESSION_OPTIONAL_KEYS = {
    "target_command",
    "target_evidence",
}
LIVE_SAMPLE_REFRESH_REGRESSION_MUTATIONS = {
    "duplicate_step_id",
    "remove_required_command",
    "remove_required_evidence",
    "remove_chinese_sample",
    "remove_freshness_metadata_step",
    "remove_portable_sample",
    "remove_provenance_evidence",
    "remove_startup_runtime_evidence",
    "remove_sync_installed_command",
    "remove_validate_package_command",
    "wrong_checklist_version",
}
LIVE_SAMPLE_REFRESH_APPLIES_TO = {
    "tests/chinese-live-output-samples.json",
    "tests/portable-live-output-samples.json",
}
LIVE_SAMPLE_REFRESH_REQUIRED_TRIGGERS = {
    "next_refresh_due is reached",
    "prompt-optimizer mode or heading contract changes",
    "sample provenance or freshness policy changes",
    "target runtime or alias coverage changes",
}
LIVE_SAMPLE_REFRESH_REQUIRED_STEP_IDS = {
    "inspect-current-baseline",
    "refresh-sample-outputs",
    "update-freshness-metadata",
    "run-source-validation",
    "sync-installed-copies",
    "run-installed-validation",
    "check-final-diff",
}
LIVE_SAMPLE_REFRESH_REQUIRED_COMMANDS = {
    r"python -m json.tool tests\chinese-live-output-samples.json",
    r"python -m json.tool tests\portable-live-output-samples.json",
    r"python -m json.tool tests\live-sample-refresh-checklist.json",
    r"python -m json.tool tests\live-sample-refresh-regressions.json",
    r"python -m json.tool tests\validation-date-regressions.json",
    r"python .\scripts\validate_package.py",
    r'python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .',
    r"python .\scripts\run_checks.py",
    r"python .\scripts\build_package.py --check",
    r"python .\scripts\sync_installed.py",
    r"python .\scripts\run_checks.py --include-installed",
    r"python .\scripts\sync_installed.py --dry-run --check-stale",
    r"git diff --check",
}
LIVE_SAMPLE_REFRESH_REQUIRED_EVIDENCE = {
    "sample_provenance=manual-current-agent-recorded-output",
    "external_agent_live_run=false",
    "refresh_after_days",
    "next_refresh_due",
    "live_sample_validation_date",
    "live_sample_validation_date_source",
    "chinese_live_sample_next_refresh_due",
    "portable_live_sample_next_refresh_due",
    "portable_live_sample_startup_runtimes",
    "chinese_live_regressions",
    "portable_live_regressions",
    "live_sample_refresh_checklist_regressions",
}
LIVE_SAMPLE_REFRESH_REQUIRED_SYNC_TERMS = {
    r"python .\scripts\sync_installed.py",
    r"python .\scripts\run_checks.py --include-installed",
    r"python .\scripts\sync_installed.py --dry-run --check-stale",
    "installed prompt-optimizer skill",
}

MOJIBAKE_PATTERNS = [
    "\ufffd",
    "\u9359",
    "\u9239",
    "\u951b",
    "\u7b09",
    "\u7eee\u5267\u755d",
    "\u934f\ue041\u7d08",
    "\u6d93\u5d84\u58a6",
    "\u7487\ufe3e\u7c8f",
    "\u93b4\u621e",
    "\u750b\ue0c6",
    "\u702b\ufe44",
]
FRONTMATTER_RE = re.compile(r"\A---\r?\n(?P<body>.*?)\r?\n---\r?\n", re.DOTALL)
SKILL_RESOURCE_LINK_RE = re.compile(r"`((?:references|templates)/[^`]+)`")
PLACEHOLDER_RE = re.compile(r"\[" + "TODO" + r"\]|" + "TODO" + r":")
BALANCED_HEADINGS = [
    "# Intent Analysis",
    "# Missing Information",
    "# Optimized Prompt",
    "# Why This Prompt Is Better",
    "# Execution Version",
]
COMPACT_HEADINGS = ["# Optimized Prompt"]
EXECUTION_HEADING = "# Execution Result"
COMPACT_TRIGGERS = ("compact", "concise", "minimal", "lite", "short", "brief", "\u7cbe\u7b80", "\u7b80\u6d01", "\u7b80\u77ed")
FULL_TRIGGERS = ("full", "detailed", "explain", "verbose", "audit", "\u8be6\u7ec6", "\u5b8c\u6574", "\u5c55\u5f00")
PROMPT_ONLY_TRIGGERS = (
    "prompt-only",
    "prompt only",
    "only optimize",
    "do not execute",
    "do not run",
    "\u53ea\u4f18\u5316",
    "\u4e0d\u6267\u884c",
    "\u4e0d\u8981\u6267\u884c",
)
ZH_COMPACT_TRIGGERS = ("\u7cbe\u7b80", "\u7b80\u6d01", "\u7b80\u77ed")
ZH_FULL_TRIGGERS = ("\u8be6\u7ec6", "\u5b8c\u6574", "\u5c55\u5f00")
ZH_PROMPT_ONLY_TRIGGERS = ("\u53ea\u4f18\u5316", "\u4e0d\u6267\u884c", "\u4e0d\u8981\u6267\u884c")
CHINESE_FORWARD_FIXTURES = {
    "chinese compact alias execution",
    "chinese po prompt-only alias",
    "chinese po full alias execution",
    "chinese native prompt only",
    "chinese opt compact alias execution",
    "chinese opt prompt-only alias",
    "chinese full alias execution",
}
REQUIRED_INVOCATION_MODES = {"balanced", "compact", "full"}
REQUIRED_EXECUTION_VALUES = {True, False}
REQUIRED_INVOCATION_FAMILIES = {"$prompt-optimizer", "$po", "$opt", "portable"}
REQUIRED_PORTABLE_INVOCATION_PATHS = {
    "balanced:execute",
    "balanced:prompt-only",
    "compact:execute",
    "full:execute",
}
REQUIRED_ZH_MODES = {"compact", "full", "prompt-only"}
CHINESE_EVALUATION_DIMENSIONS = {
    "structure",
    "chinese_clarity",
    "intent_preservation",
    "execution_behavior",
    "context_hygiene",
}
INVOCATION_FIXTURE_REQUIRED_KEYS = {
    "name",
    "input",
    "expected_mode",
    "expects_execution",
    "required_headings",
    "forbidden_headings",
}
INVOCATION_FIXTURE_OPTIONAL_KEYS = {"required_terms"}
INVOCATION_REGRESSION_KEYS = {
    "name",
    "fixture",
    "mutation",
    "expected_error",
}
INVOCATION_REGRESSION_MUTATIONS = {
    "add_unexpected_key",
    "duplicate_name",
    "malformed_required_terms",
    "mismatch_expected_mode",
    "mismatch_expects_execution",
    "remove_portable_runtime",
    "remove_required_key",
}
CHINESE_EVALUATION_ROOT_KEYS = {
    "rubric_version",
    "minimum_score",
    "score_scale",
    "required_dimensions",
    "cases",
}
CHINESE_EVALUATION_CASE_KEYS = {
    "fixture",
    "input",
    "expected_mode",
    "expects_execution",
    "scores",
    "evidence",
    "remaining_risk",
}
CHINESE_FORWARD_REGRESSION_KEYS = {
    "name",
    "fixture",
    "mutation",
    "expected_error",
}
CHINESE_FORWARD_REGRESSION_MUTATIONS = {
    "duplicate_fixture",
    "lower_quality_score",
    "mismatch_fixture_input",
    "remove_required_case",
    "remove_score_dimension",
    "strip_alias_prefix",
    "wrong_rubric_version",
}
CHINESE_LIVE_SAMPLE_FIXTURES = {
    "chinese compact alias execution",
    "chinese po prompt-only alias",
    "chinese po full alias execution",
    "chinese opt compact alias execution",
    "chinese opt prompt-only alias",
    "chinese full alias execution",
}
REQUIRED_CHINESE_LIVE_ALIAS_MODES = {
    "$po:balanced",
    "$po:compact",
    "$po:full",
    "$opt:balanced",
    "$opt:compact",
    "$opt:full",
}
CHINESE_LIVE_SAMPLE_TYPE = "manual-current-agent-output-sample"
CHINESE_LIVE_SAMPLE_PROVENANCE = "manual-current-agent-recorded-output"
CHINESE_LIVE_SAMPLE_MAX_REFRESH_AFTER_DAYS = 120
LIVE_SAMPLE_EXPIRY_REGRESSION_TODAY = date(2026, 9, 8)
CHINESE_LIVE_SAMPLE_DIMENSIONS = {
    "sample_structure",
    "chinese_naturalness",
    "instruction_following",
    "execution_match",
    "context_hygiene",
}
CHINESE_LIVE_SAMPLE_MIN_INPUT_CJK_CHARS = 4
CHINESE_LIVE_SAMPLE_MIN_OUTPUT_CJK_CHARS = 80
CHINESE_LIVE_SAMPLE_ROOT_KEYS = {
    "sample_version",
    "sampled_at",
    "sample_type",
    "sample_provenance",
    "external_agent_live_run",
    "refresh_after_days",
    "next_refresh_due",
    "minimum_score",
    "required_dimensions",
    "cases",
}
CHINESE_LIVE_SAMPLE_CASE_KEYS = {
    "fixture",
    "input",
    "expected_mode",
    "expects_execution",
    "observed_headings",
    "forbidden_headings_absent",
    "sample_output",
    "quality_scores",
    "evidence",
    "limitations",
}
CHINESE_LIVE_REGRESSION_KEYS = {
    "name",
    "fixture",
    "mutation",
    "expected_error",
}
CHINESE_LIVE_REGRESSION_OPTIONAL_KEYS = {
    "target_quality_dimension",
}
CHINESE_LIVE_REGRESSION_MUTATIONS = {
    "append_forbidden_heading",
    "claim_external_agent_live_run",
    "delay_next_refresh_due",
    "duplicate_fixture",
    "expire_next_refresh_due",
    "lower_quality_score",
    "mismatch_fixture_input",
    "remove_required_case",
    "replace_output_with_english",
    "strip_alias_prefix",
    "wrong_sample_provenance",
    "wrong_sample_type",
}
PORTABLE_LIVE_SAMPLE_FIXTURES = {
    "portable cross-agent execution",
    "portable compact cross-agent execution",
    "portable frontend visual QA execution",
    "portable full cross-agent execution",
    "portable prompt-only cross-agent",
}
PORTABLE_LIVE_SAMPLE_TYPE = "manual-current-agent-portable-output-sample"
PORTABLE_LIVE_SAMPLE_PROVENANCE = "manual-current-agent-recorded-output"
PORTABLE_LIVE_SAMPLE_MAX_REFRESH_AFTER_DAYS = 120
REQUIRED_PORTABLE_LIVE_SAMPLE_PATHS = {
    "balanced:execute",
    "balanced:prompt-only",
    "compact:execute",
    "full:execute",
}
PORTABLE_TARGET_RUNTIMES = {
    "Claude Code",
    "Cursor",
    "Antigravity",
    "TraeCN",
    "opencode",
    "openclaw",
    "qclaw",
    "workbuddy",
    "codebuddy",
    "Mavis",
}
PORTABLE_LIVE_SAMPLE_DIMENSIONS = {
    "sample_structure",
    "runtime_neutrality",
    "agent_coverage",
    "capability_fallback",
    "execution_match",
}
PORTABLE_LIVE_SAMPLE_ROOT_KEYS = {
    "sample_version",
    "sampled_at",
    "sample_type",
    "sample_provenance",
    "external_agent_live_run",
    "refresh_after_days",
    "next_refresh_due",
    "minimum_score",
    "required_dimensions",
    "cases",
}
PORTABLE_LIVE_SAMPLE_CASE_KEYS = {
    "fixture",
    "input",
    "expected_mode",
    "expects_execution",
    "target_runtimes",
    "required_capability_terms",
    "required_task_capability_terms",
    "observed_headings",
    "forbidden_headings_absent",
    "sample_output",
    "quality_scores",
    "evidence",
    "limitations",
}
PORTABLE_LIVE_SAMPLE_FORBIDDEN_OUTPUT_TERMS = {
    "Codex-only",
    "Codex tool",
    "apply_patch",
}
PORTABLE_LIVE_SAMPLE_REQUIRED_LIMITATION_TERMS = {
    "not a live run inside each external agent",
}
PORTABLE_LIVE_REGRESSION_KEYS = {
    "name",
    "fixture",
    "mutation",
    "expected_error",
}
PORTABLE_LIVE_REGRESSION_OPTIONAL_KEYS = {
    "target_capability",
    "target_quality_dimension",
    "target_task_capability",
}
PORTABLE_LIVE_REGRESSION_MUTATIONS = {
    "append_forbidden_output_term",
    "clear_task_capability_terms",
    "add_unknown_task_capability_term",
    "claim_external_agent_live_run",
    "delay_next_refresh_due",
    "expire_next_refresh_due",
    "lower_quality_score",
    "remove_capability_term_from_output",
    "remove_external_agent_limitation",
    "remove_startup_runtime_contract",
    "remove_task_capability_term_from_output",
    "wrong_sample_provenance",
}
PORTABLE_LIVE_CASE_REGRESSION_MUTATIONS = {
    "append_forbidden_output_term",
    "clear_task_capability_terms",
    "add_unknown_task_capability_term",
    "lower_quality_score",
    "remove_capability_term_from_output",
    "remove_external_agent_limitation",
    "remove_task_capability_term_from_output",
}
REQUIRED_PORTABLE_CAPABILITY_TERMS = [
    "available tools",
    "browser access",
    "file access",
    "terminal",
    "tests",
    "workspace",
    "write access",
]
REQUIRED_PORTABLE_TASK_CAPABILITY_TERMS = [
    "artifact creation",
    "screenshot or visual QA",
]
EXTERNAL_AGENT_STARTUP_CONTRACT_VERSION = 1
EXTERNAL_AGENT_STARTUP_CONTRACT_TYPE = "static-startup-contract-not-live-runtime-trace"
EXTERNAL_AGENT_STARTUP_ROOT_KEYS = {
    "contract_version",
    "contract_type",
    "external_agent_live_run",
    "required_capability_terms",
    "contracts",
}
EXTERNAL_AGENT_STARTUP_CASE_KEYS = {
    "runtime",
    "entry_kind",
    "entry_files",
    "startup_invocation",
    "fallback_when_unavailable",
    "loads_canonical_protocol",
    "required_terms",
}
EXTERNAL_AGENT_STARTUP_REGRESSION_KEYS = {
    "name",
    "runtime",
    "mutation",
    "expected_error",
}
EXTERNAL_AGENT_STARTUP_REGRESSION_OPTIONAL_KEYS = {
    "target_capability",
}
EXTERNAL_AGENT_STARTUP_REGRESSION_MUTATIONS = {
    "claim_live_runtime_trace",
    "disable_canonical_protocol",
    "duplicate_runtime",
    "missing_entry_file",
    "missing_fallback_wording",
    "missing_opencode_config",
    "remove_entry_file_from_invocation",
    "remove_required_startup_term",
    "remove_required_capability",
    "remove_required_runtime",
    "remove_runtime_from_invocation",
    "remove_startup_term_from_invocation",
    "wrong_contract_type",
    "wrong_entry_kind",
}
EXTERNAL_AGENT_REQUIRED_STARTUP_TERMS = {
    "prompt-optimizer protocol",
    "SKILL.md",
    "available tools",
    "same session",
}
EXTERNAL_AGENT_STARTUP_FALLBACK_TERMS = [
    "state the missing capability",
    "complete the safe",
]
EXTERNAL_AGENT_RUNTIME_REQUIRED_ENTRY_FILES = {
    "Claude Code": {"CLAUDE.md", "SKILL.md"},
    "Cursor": {".cursor/rules/prompt-optimizer.mdc", "SKILL.md"},
    "opencode": {"opencode.json", "AGENTS.md", "SKILL.md", "references/agent-compatibility.md"},
}
EXTERNAL_AGENT_RUNTIME_REQUIRED_ENTRY_KIND = {
    "Claude Code": "project-memory-entry",
    "Cursor": "project-rule-entry",
    "opencode": "configured-instruction-entry",
}
MOJIBAKE_REGRESSION_KEYS = {"name", "escaped"}
ALIAS_CONTRACTS = {
    "po": {
        "skill_path": "aliases/po/SKILL.md",
        "agent_path": "aliases/po/agents/openai.yaml",
        "display_name": 'display_name: "PO"',
        "short_description": 'short_description: "Short alias for Prompt Optimizer."',
        "default_prompt": 'default_prompt: "Use $po to optimize and execute this rough request."',
    },
    "opt": {
        "skill_path": "aliases/opt/SKILL.md",
        "agent_path": "aliases/opt/agents/openai.yaml",
        "display_name": 'display_name: "Prompt Opt"',
        "short_description": 'short_description: "Alias for optimize-then-execute prompting."',
        "default_prompt": 'default_prompt: "Use $opt to optimize and execute this rough request."',
    },
}
ALIAS_REQUIRED_SKILL_TEXT = [
    "prompt-optimizer",
    "../prompt-optimizer/SKILL.md",
    "../../SKILL.md",
    "# Intent Analysis",
    "# Missing Information",
    "# Optimized Prompt",
    "# Why This Prompt Is Better",
    "# Execution Version",
    "# Execution Result",
    "compact",
    "prompt-only",
]
ALIAS_REQUIRED_FALLBACK_TEXT = [
    "execute",
    "blocked",
]
ALIAS_SELF_HANDOFF_TEXT = [
    "same turn",
    "same-turn",
    "handoff internally",
    "copy the optimized prompt back",
    "paste the optimized prompt again",
]
ALIAS_TEXT_FILES = {
    rel
    for contract in ALIAS_CONTRACTS.values()
    for rel in (contract["skill_path"], contract["agent_path"])
}
ALIAS_REGRESSION_KEYS = {
    "name",
    "target",
    "mutation",
    "expected_error",
}
ALIAS_REGRESSION_MUTATIONS = {
    "change_agent_default_prompt",
    "change_agent_display_name",
    "remove_alias_invocation_marker",
    "remove_blocked_fallback_wording",
    "remove_canonical_delegation_path",
    "remove_prompt_only_mode",
    "remove_self_handoff_markers",
}


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = read_text(path)
    match = FRONTMATTER_RE.match(text)
    if not match:
        fail(f"{path.relative_to(ROOT)} is missing or has invalid YAML frontmatter")
    data: dict[str, str] = {}
    for raw_line in match.group("body").splitlines():
        if not raw_line.strip():
            continue
        if ":" not in raw_line:
            fail(f"{path.relative_to(ROOT)} has invalid frontmatter line: {raw_line}")
        key, value = raw_line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def assert_contains(path: Path, needles: list[str]) -> None:
    text = read_text(path)
    for needle in needles:
        if needle not in text:
            fail(f"{path.relative_to(ROOT)} must contain {needle!r}")


def assert_contains_any(path: Path, needles: list[str], label: str) -> None:
    text = read_text(path)
    if not any(needle in text for needle in needles):
        fail(f"{path.relative_to(ROOT)} must contain one {label} marker")


def check_text_contains(label: str, text: str, needles: list[str]) -> None:
    for needle in needles:
        if needle not in text:
            raise ValueError(f"{label} must contain {needle!r}")


def check_text_contains_any(label: str, text: str, needles: list[str], marker: str) -> None:
    if not any(needle in text for needle in needles):
        raise ValueError(f"{label} must contain one {marker} marker")


def check_object_keys(label: str, data: dict[str, object], required: set[str], optional: set[str] | None = None) -> None:
    optional = optional or set()
    keys = set(data)
    missing = sorted(required - keys)
    unexpected = sorted(keys - required - optional)
    if missing:
        raise ValueError(f"{label} missing required keys: " + ", ".join(missing))
    if unexpected:
        raise ValueError(f"{label} has unexpected keys: " + ", ".join(unexpected))


def require_string_list(label: str, value: object, *, non_empty: bool = True) -> list[str]:
    if not isinstance(value, list) or not all(isinstance(item, str) and item for item in value):
        raise ValueError(f"{label} must be a string list")
    if non_empty and not value:
        raise ValueError(f"{label} must be non-empty")
    return value


def validate_object_keys(label: str, data: dict[str, object], required: set[str], optional: set[str] | None = None) -> None:
    try:
        check_object_keys(label, data, required, optional)
    except ValueError as error:
        fail(str(error))


def format_set(values: set[object]) -> str:
    return ",".join(str(value) for value in sorted(values, key=lambda item: str(item)))


def format_runtime_required_text_coverage(values: set[tuple[str, str]]) -> str:
    counts: dict[str, int] = {}
    for target, _term in values:
        counts[target] = counts.get(target, 0) + 1
    return ",".join(f"{target}={counts[target]}" for target in sorted(counts))


def format_execution_values(values: set[bool]) -> str:
    labels = ["prompt-only" if value is False else "execute" for value in sorted(values)]
    return ",".join(labels)


def format_mode_path(mode: str, expects_execution: bool) -> str:
    execution_label = "execute" if expects_execution else "prompt-only"
    return f"{mode}:{execution_label}"


def parse_iso_date(value: object, label: str) -> date:
    if not isinstance(value, str) or re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is None:
        raise ValueError(f"{label} must use YYYY-MM-DD")
    try:
        return date.fromisoformat(value)
    except ValueError as error:
        raise ValueError(f"{label} must use YYYY-MM-DD") from error


def resolve_live_sample_validation_date(
    environ: Mapping[str, str],
    today: date | None = None,
) -> tuple[date, str]:
    default_date = date.today() if today is None else today
    override = environ.get(VALIDATION_DATE_ENV)
    enabled = environ.get(VALIDATION_DATE_ENABLE_ENV)
    if override is None and enabled is None:
        return default_date, VALIDATION_DATE_SOURCE_SYSTEM
    if override is None:
        raise ValueError(f"{VALIDATION_DATE_ENABLE_ENV} must not be set without {VALIDATION_DATE_ENV}")
    if enabled != VALIDATION_DATE_ENABLE_VALUE:
        raise ValueError(f"{VALIDATION_DATE_ENV} requires {VALIDATION_DATE_ENABLE_ENV}={VALIDATION_DATE_ENABLE_VALUE}")
    return parse_iso_date(override, VALIDATION_DATE_ENV), VALIDATION_DATE_SOURCE_DIAGNOSTIC


def check_next_refresh_due_is_future(next_refresh_due: date, validation_date: date, label: str) -> None:
    if next_refresh_due <= validation_date:
        raise ValueError(f"{label} next_refresh_due must be after current validation date")


def infer_mode(invocation: str) -> str:
    lowered = invocation.lower()
    if any(trigger in lowered for trigger in COMPACT_TRIGGERS):
        return "compact"
    if any(trigger in lowered for trigger in FULL_TRIGGERS):
        return "full"
    return "balanced"


def infer_expects_execution(invocation: str) -> bool:
    lowered = invocation.lower()
    return not any(trigger in lowered for trigger in PROMPT_ONLY_TRIGGERS)


def expected_required_headings(mode: str, expects_execution: bool) -> list[str]:
    if mode == "compact":
        headings = list(COMPACT_HEADINGS)
    elif mode in {"balanced", "full"}:
        headings = list(BALANCED_HEADINGS)
    else:
        fail(f"unknown invocation fixture mode: {mode}")
    if expects_execution:
        headings.append(EXECUTION_HEADING)
    return headings


def find_mojibake_pattern(text: str) -> str | None:
    for pattern in MOJIBAKE_PATTERNS:
        if pattern in text:
            return pattern
    return None


def count_cjk_chars(text: str) -> int:
    return sum(1 for char in text if 0x4E00 <= ord(char) <= 0x9FFF)


def validate_required_files() -> None:
    missing = [rel for rel in REQUIRED_FILES if not (ROOT / rel).exists()]
    if missing:
        fail("missing required files: " + ", ".join(missing))


def validate_ascii_only_files() -> None:
    for rel in ASCII_ONLY_FILES:
        text = read_text(ROOT / rel)
        non_ascii = sorted({char for char in text if ord(char) > 127})
        if non_ascii:
            escaped = ", ".join(f"U+{ord(char):04X}" for char in non_ascii[:5])
            fail(f"{rel} must remain ASCII-only for Windows validator portability; found {escaped}")


def validate_skill_context_budget() -> dict[str, str]:
    text = read_text(ROOT / "SKILL.md")
    line_count = len(text.splitlines())
    char_count = len(text)
    max_lines = SKILL_CONTEXT_BUDGET["max_lines"]
    max_chars = SKILL_CONTEXT_BUDGET["max_chars"]
    if line_count > max_lines:
        fail(f"SKILL.md exceeds context line budget: {line_count} > {max_lines}")
    if char_count > max_chars:
        fail(f"SKILL.md exceeds context char budget: {char_count} > {max_chars}")
    return {
        "skill_lines": f"{line_count}/{max_lines}",
        "skill_chars": f"{char_count}/{max_chars}",
    }


def validate_referenced_resources() -> None:
    skill_text = read_text(ROOT / "SKILL.md")
    linked_resources = sorted(set(SKILL_RESOURCE_LINK_RE.findall(skill_text)))
    missing = [rel for rel in linked_resources if not (ROOT / rel).is_file()]
    if missing:
        fail("SKILL.md links missing resources: " + ", ".join(missing))
    unlinked = [rel for rel in REQUIRED_REFERENCED_RESOURCES if rel not in skill_text]
    if unlinked:
        fail("referenced resources are not linked from SKILL.md: " + ", ".join(unlinked))
    unexpected = [rel for rel in linked_resources if rel not in REQUIRED_REFERENCED_RESOURCES]
    if unexpected:
        fail("SKILL.md links resources missing from validation contract: " + ", ".join(unexpected))


def validate_reference_navigation() -> dict[str, str]:
    reference_paths = sorted((ROOT / "references").glob("*.md"))
    if not reference_paths:
        fail("references directory must contain markdown reference files")

    long_references: list[str] = []
    max_lines = 0
    for path in reference_paths:
        text = read_text(path)
        lines = text.splitlines()
        line_count = len(lines)
        max_lines = max(max_lines, line_count)
        if line_count <= REFERENCE_TOC_LINE_THRESHOLD:
            continue
        long_references.append(path.relative_to(ROOT).as_posix())
        intro = [line.strip().lower() for line in lines[:REFERENCE_TOC_SCAN_LINES]]
        if "## contents" not in intro and "## table of contents" not in intro:
            fail(
                f"{path.relative_to(ROOT)} is {line_count} lines and must include "
                "## Contents near the top"
            )

    return {
        "reference_files": str(len(reference_paths)),
        "long_references": str(len(long_references)),
        "reference_max_lines": str(max_lines),
    }


def validate_skill_frontmatter() -> None:
    skill = parse_frontmatter(ROOT / "SKILL.md")
    if set(skill) != {"name", "description"}:
        fail("SKILL.md frontmatter must contain only name and description")
    if skill["name"] != "prompt-optimizer":
        fail("SKILL.md name must be prompt-optimizer")
    if len(skill["description"]) > 1024:
        fail("SKILL.md description exceeds 1024 characters")
    for alias_name, contract in ALIAS_CONTRACTS.items():
        alias = contract["skill_path"]
        data = parse_frontmatter(ROOT / alias)
        if data.get("name") != alias_name:
            fail(f"{alias} name must be {alias_name}")


def load_alias_contract_texts() -> dict[str, str]:
    return {rel: read_text(ROOT / rel) for rel in ALIAS_TEXT_FILES}


def check_alias_contract_data(file_texts: dict[str, str]) -> dict[str, str]:
    for alias_name, contract in ALIAS_CONTRACTS.items():
        skill_rel = contract["skill_path"]
        agent_rel = contract["agent_path"]
        skill_text = file_texts.get(skill_rel)
        agent_text = file_texts.get(agent_rel)
        if not isinstance(skill_text, str):
            raise ValueError(f"{skill_rel} must be available for alias validation")
        if not isinstance(agent_text, str):
            raise ValueError(f"{agent_rel} must be available for alias validation")
        check_text_contains(skill_rel, skill_text, ALIAS_REQUIRED_SKILL_TEXT)
        check_text_contains(skill_rel, skill_text, ALIAS_REQUIRED_FALLBACK_TEXT)
        check_text_contains_any(skill_rel, skill_text, ALIAS_SELF_HANDOFF_TEXT, "self-handoff")
        check_text_contains(
            agent_rel,
            agent_text,
            [
                contract["display_name"],
                contract["short_description"],
                contract["default_prompt"],
                "allow_implicit_invocation: true",
            ],
        )
        invocation_marker = f"${alias_name}"
        if invocation_marker not in skill_text:
            raise ValueError(f"{skill_rel} must include {invocation_marker} invocation examples")

    return {"alias_contracts": str(len(ALIAS_CONTRACTS))}


def validate_alias_contracts() -> dict[str, str]:
    try:
        return check_alias_contract_data(load_alias_contract_texts())
    except ValueError as error:
        fail(str(error))


def replace_required_text(text: str, target: str, old: str, new: str) -> str:
    if old not in text:
        raise ValueError(f"alias regression baseline {target} must contain {old!r}")
    return text.replace(old, new)


def alias_contract_for_target(target: str) -> dict[str, str]:
    for contract in ALIAS_CONTRACTS.values():
        if target in {contract["skill_path"], contract["agent_path"]}:
            return contract
    raise ValueError(f"alias regression target {target!r} has no alias contract")


def apply_alias_regression_mutation(file_texts: dict[str, str], target: str, mutation: str) -> None:
    text = file_texts.get(target)
    if not isinstance(text, str):
        raise ValueError(f"alias regression target {target!r} is unavailable")
    contract = alias_contract_for_target(target)
    if mutation == "remove_canonical_delegation_path":
        file_texts[target] = replace_required_text(text, target, "../prompt-optimizer/SKILL.md", "../missing/SKILL.md")
        return
    if mutation == "remove_self_handoff_markers":
        mutated_text = text
        for marker in ALIAS_SELF_HANDOFF_TEXT:
            mutated_text = mutated_text.replace(marker, "")
        if mutated_text == text:
            raise ValueError(f"alias regression baseline {target} must contain self-handoff markers")
        file_texts[target] = mutated_text
        return
    if mutation == "remove_blocked_fallback_wording":
        file_texts[target] = replace_required_text(text, target, "blocked", "")
        return
    if mutation == "remove_alias_invocation_marker":
        alias_name = "po" if "aliases/po/" in target else "opt"
        marker = f"${alias_name}"
        file_texts[target] = replace_required_text(text, target, marker, alias_name)
        return
    if mutation == "change_agent_display_name":
        file_texts[target] = replace_required_text(
            text,
            target,
            contract["display_name"],
            'display_name: "Changed Alias"',
        )
        return
    if mutation == "change_agent_default_prompt":
        file_texts[target] = replace_required_text(
            text,
            target,
            contract["default_prompt"],
            'default_prompt: "Use this alias to optimize a request."',
        )
        return
    if mutation == "remove_prompt_only_mode":
        file_texts[target] = replace_required_text(text, target, "prompt-only", "prompt only")
        return
    raise ValueError(f"unknown alias regression mutation: {mutation}")


def validate_alias_regressions() -> dict[str, str]:
    base_file_texts = load_alias_contract_texts()
    regressions = json.loads(read_text(ROOT / "tests/alias-regressions.json"))
    if not isinstance(regressions, list) or not regressions:
        fail("tests/alias-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"alias regression {index} must be an object")
        validate_object_keys(f"alias regression {index}", regression, ALIAS_REGRESSION_KEYS)
        name = regression.get("name")
        target = regression.get("target")
        mutation = regression.get("mutation")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"alias regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate alias regression name: {name!r}")
        if not isinstance(target, str) or target not in ALIAS_TEXT_FILES:
            fail(f"alias regression {name!r} must reference a known target")
        if not isinstance(mutation, str) or mutation not in ALIAS_REGRESSION_MUTATIONS:
            fail(f"alias regression {name!r} must reference a known mutation")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"alias regression {name!r} must include a non-empty expected_error")

        mutated_file_texts = copy.deepcopy(base_file_texts)
        try:
            apply_alias_regression_mutation(mutated_file_texts, target, mutation)
            check_alias_contract_data(mutated_file_texts)
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"alias regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"alias regression {name!r} should fail validation")
        seen_names.add(name)

    return {"alias_regressions": str(len(regressions))}


def load_runtime_entry_texts() -> dict[str, str]:
    return {rel: read_text(ROOT / rel) for rel in RUNTIME_ENTRY_TEXT_FILES}


def check_runtime_entry_data(file_texts: dict[str, str], opencode_data: object) -> dict[str, str]:
    max_lines = 0
    for rel, contract in RUNTIME_ENTRY_CONTRACTS.items():
        text = file_texts.get(rel)
        if not isinstance(text, str):
            raise ValueError(f"{rel} must be available for runtime entry validation")
        line_count = len(text.splitlines())
        max_lines = max(max_lines, line_count)
        limit = contract["max_lines"]
        if not isinstance(limit, int):
            raise ValueError(f"{rel} max_lines contract must be an integer")
        if line_count > limit:
            raise ValueError(f"{rel} exceeds runtime entry line budget: {line_count} > {limit}")
        required_text = contract["required_text"]
        if not isinstance(required_text, list):
            raise ValueError(f"{rel} required_text contract must be a list")
        check_text_contains(rel, text, required_text)

    check_text_contains(
        "agents/openai.yaml",
        file_texts.get("agents/openai.yaml", ""),
        [
            "interface:",
            'display_name: "Prompt Optimizer"',
            'short_description: "Cross-agent prompt optimization and execution."',
            'default_prompt: "Use $prompt-optimizer to optimize and execute this rough request."',
            "policy:",
            "allow_implicit_invocation: true",
        ],
    )
    check_text_contains(
        "aliases/po/agents/openai.yaml",
        file_texts.get("aliases/po/agents/openai.yaml", ""),
        [
            'display_name: "PO"',
            'short_description: "Short alias for Prompt Optimizer."',
            'default_prompt: "Use $po to optimize and execute this rough request."',
            "allow_implicit_invocation: true",
        ],
    )
    check_text_contains(
        "aliases/opt/agents/openai.yaml",
        file_texts.get("aliases/opt/agents/openai.yaml", ""),
        [
            'display_name: "Prompt Opt"',
            'short_description: "Alias for optimize-then-execute prompting."',
            'default_prompt: "Use $opt to optimize and execute this rough request."',
            "allow_implicit_invocation: true",
        ],
    )

    cursor_text = file_texts.get(".cursor/rules/prompt-optimizer.mdc", "")
    if "description:" not in cursor_text or "alwaysApply:" not in cursor_text:
        raise ValueError(".cursor/rules/prompt-optimizer.mdc must include description and alwaysApply frontmatter")

    if not isinstance(opencode_data, dict):
        raise ValueError("opencode.json must contain an object")
    check_object_keys("opencode.json", opencode_data, OPENCODE_CONFIG_KEYS)
    if opencode_data.get("$schema") != OPENCODE_SCHEMA:
        raise ValueError(f"opencode.json $schema must be {OPENCODE_SCHEMA!r}")
    instructions = opencode_data.get("instructions")
    if not isinstance(instructions, list):
        raise ValueError("opencode.json instructions must be a list")
    if not all(isinstance(item, str) for item in instructions):
        raise ValueError("opencode.json instructions must be a string list")
    if instructions != REQUIRED_OPENCODE_INSTRUCTIONS:
        raise ValueError("opencode.json instructions must exactly match: " + ", ".join(REQUIRED_OPENCODE_INSTRUCTIONS))

    return {
        "runtime_entry_files": str(len(RUNTIME_ENTRY_CONTRACTS)),
        "runtime_entry_max_lines": str(max_lines),
        "opencode_instruction_files": str(len(instructions)),
    }


def validate_agent_entries() -> dict[str, str]:
    try:
        return check_runtime_entry_data(load_runtime_entry_texts(), json.loads(read_text(ROOT / "opencode.json")))
    except ValueError as error:
        fail(str(error))


def apply_runtime_entry_regression_mutation(
    file_texts: dict[str, str],
    opencode_data: object,
    target: str,
    mutation: str,
    target_required_text: str | None = None,
) -> object:
    if mutation == "change_agent_display_name":
        text = file_texts.get(target)
        if not isinstance(text, str):
            raise ValueError(f"runtime entry regression target {target!r} must be a text file")
        file_texts[target] = re.sub(r'display_name: "[^"]+"', 'display_name: "Prompt Helper"', text, count=1)
        return opencode_data
    if mutation == "exceed_line_budget":
        text = file_texts.get(target)
        if not isinstance(text, str):
            raise ValueError(f"runtime entry regression target {target!r} must be a text file")
        file_texts[target] = text + "\n" + "\n".join(f"extra line {index}" for index in range(100))
        return opencode_data
    if mutation == "remove_cursor_frontmatter":
        text = file_texts.get(target)
        if not isinstance(text, str):
            raise ValueError(f"runtime entry regression target {target!r} must be a text file")
        file_texts[target] = text.replace("description:", "desc:").replace("alwaysApply:", "apply:")
        return opencode_data
    if mutation == "remove_required_text":
        if target_required_text is None:
            raise ValueError("runtime entry regression target_required_text is required")
        text = file_texts.get(target)
        if not isinstance(text, str):
            raise ValueError(f"runtime entry regression target {target!r} must be a text file")
        file_texts[target] = text.replace(
            target_required_text,
            f"[removed required runtime text for {target}]",
        )
        return opencode_data
    if mutation == "reorder_opencode_instructions":
        if not isinstance(opencode_data, dict):
            raise ValueError("runtime entry regression opencode baseline must be an object")
        opencode_data["instructions"] = list(reversed(REQUIRED_OPENCODE_INSTRUCTIONS))
        return opencode_data
    if mutation == "wrong_opencode_schema":
        if not isinstance(opencode_data, dict):
            raise ValueError("runtime entry regression opencode baseline must be an object")
        opencode_data["$schema"] = "https://example.invalid/opencode.json"
        return opencode_data
    raise ValueError(f"unknown runtime entry regression mutation: {mutation}")


def validate_runtime_entry_regressions() -> dict[str, str]:
    base_file_texts = load_runtime_entry_texts()
    base_opencode_data = json.loads(read_text(ROOT / "opencode.json"))
    regressions = json.loads(read_text(ROOT / "tests/runtime-entry-regressions.json"))
    if not isinstance(regressions, list) or not regressions:
        fail("tests/runtime-entry-regressions.json must contain a non-empty list")

    known_targets = set(RUNTIME_ENTRY_TEXT_FILES) | {"opencode.json"}
    seen_names: set[str] = set()
    seen_targets: set[str] = set()
    seen_required_text_targets: set[tuple[str, str]] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"runtime entry regression {index} must be an object")
        validate_object_keys(
            f"runtime entry regression {index}",
            regression,
            RUNTIME_ENTRY_REGRESSION_KEYS,
            RUNTIME_ENTRY_REGRESSION_OPTIONAL_KEYS,
        )
        name = regression.get("name")
        target = regression.get("target")
        mutation = regression.get("mutation")
        target_required_text = regression.get("target_required_text")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"runtime entry regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate runtime entry regression name: {name!r}")
        if not isinstance(target, str) or target not in known_targets:
            fail(f"runtime entry regression {name!r} must reference a known target")
        if not isinstance(mutation, str) or mutation not in RUNTIME_ENTRY_REGRESSION_MUTATIONS:
            fail(f"runtime entry regression {name!r} must reference a known mutation")
        if target_required_text is not None and mutation != "remove_required_text":
            fail(f"runtime entry regression {name!r} target_required_text is only valid for remove_required_text")
        if mutation == "remove_required_text":
            if target not in RUNTIME_ENTRY_CONTRACTS:
                fail(f"runtime entry regression {name!r} remove_required_text must target a runtime entry contract")
            contract = RUNTIME_ENTRY_CONTRACTS[target]
            required_text = contract.get("required_text")
            if not isinstance(required_text, list):
                fail(f"runtime entry regression {name!r} target contract required_text must be a list")
            if not isinstance(target_required_text, str) or target_required_text not in required_text:
                fail(f"runtime entry regression {name!r} must target required runtime entry text")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"runtime entry regression {name!r} must include a non-empty expected_error")

        mutated_file_texts = copy.deepcopy(base_file_texts)
        mutated_opencode_data = copy.deepcopy(base_opencode_data)
        before_mutation = (
            json.dumps(mutated_opencode_data, sort_keys=True)
            if target == "opencode.json"
            else mutated_file_texts.get(target)
        )
        try:
            mutated_opencode_data = apply_runtime_entry_regression_mutation(
                mutated_file_texts,
                mutated_opencode_data,
                target,
                mutation,
                target_required_text if isinstance(target_required_text, str) else None,
            )
            after_mutation = (
                json.dumps(mutated_opencode_data, sort_keys=True)
                if target == "opencode.json"
                else mutated_file_texts.get(target)
            )
            if after_mutation == before_mutation:
                fail(f"runtime entry regression {name!r} mutation did not change {target}")
            check_runtime_entry_data(mutated_file_texts, mutated_opencode_data)
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"runtime entry regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"runtime entry regression {name!r} should fail validation")
        seen_names.add(name)
        seen_targets.add(target)
        if mutation == "remove_required_text" and isinstance(target_required_text, str):
            seen_required_text_targets.add((target, target_required_text))

    missing_targets = sorted(known_targets - seen_targets)
    if missing_targets:
        fail("runtime entry regressions missing targets: " + ", ".join(missing_targets))
    required_text_targets = {
        (rel, term)
        for rel, contract in RUNTIME_ENTRY_CONTRACTS.items()
        for term in contract["required_text"]
        if isinstance(term, str)
    }
    missing_required_text_targets = sorted(required_text_targets - seen_required_text_targets)
    if missing_required_text_targets:
        fail(
            "runtime entry regressions missing required text targets: "
            + ", ".join(f"{target}::{term}" for target, term in missing_required_text_targets)
        )

    return {
        "runtime_entry_regressions": str(len(regressions)),
        "runtime_entry_regression_targets": format_set(seen_targets),
        "runtime_entry_regression_required_text_targets": format_runtime_required_text_coverage(
            seen_required_text_targets
        ),
    }


def collect_startup_contract_entry_files(data: object) -> set[str]:
    if not isinstance(data, dict):
        raise ValueError(f"{AGENT_COMPATIBILITY_STARTUP_CONTRACTS} must contain an object")
    contracts = data.get("contracts")
    if not isinstance(contracts, list) or not contracts:
        raise ValueError(f"{AGENT_COMPATIBILITY_STARTUP_CONTRACTS} must contain a non-empty contracts list")

    entry_files: set[str] = set()
    for index, contract in enumerate(contracts, start=1):
        if not isinstance(contract, dict):
            raise ValueError(f"{AGENT_COMPATIBILITY_STARTUP_CONTRACTS} contract {index} must be an object")
        entry_files.update(
            require_string_list(
                f"{AGENT_COMPATIBILITY_STARTUP_CONTRACTS} contract {index} entry_files",
                contract.get("entry_files"),
            )
        )
    return entry_files


def collect_startup_contract_runtimes(data: object) -> set[str]:
    if not isinstance(data, dict):
        raise ValueError(f"{AGENT_COMPATIBILITY_STARTUP_CONTRACTS} must contain an object")
    contracts = data.get("contracts")
    if not isinstance(contracts, list) or not contracts:
        raise ValueError(f"{AGENT_COMPATIBILITY_STARTUP_CONTRACTS} must contain a non-empty contracts list")

    runtimes: set[str] = set()
    for index, contract in enumerate(contracts, start=1):
        if not isinstance(contract, dict):
            raise ValueError(f"{AGENT_COMPATIBILITY_STARTUP_CONTRACTS} contract {index} must be an object")
        runtime = contract.get("runtime")
        if not isinstance(runtime, str) or not runtime:
            raise ValueError(f"{AGENT_COMPATIBILITY_STARTUP_CONTRACTS} contract {index} runtime must be a non-empty string")
        runtimes.add(runtime)
    return runtimes


def check_agent_compatibility_reference_data(text: str, startup_contracts_data: object) -> dict[str, str]:
    check_text_contains(AGENT_COMPATIBILITY_REFERENCE, text, AGENT_COMPATIBILITY_REQUIRED_SECTIONS)
    check_text_contains(AGENT_COMPATIBILITY_REFERENCE, text, AGENT_COMPATIBILITY_REQUIRED_TERMS)

    missing_runtimes = sorted(runtime for runtime in PORTABLE_TARGET_RUNTIMES if runtime not in text)
    if missing_runtimes:
        raise ValueError("agent compatibility reference missing target runtimes: " + ", ".join(missing_runtimes))

    missing_entry_files = sorted(entry_file for entry_file in AGENT_COMPATIBILITY_REQUIRED_ENTRY_FILES if entry_file not in text)
    if missing_entry_files:
        raise ValueError("agent compatibility reference missing entry files: " + ", ".join(missing_entry_files))

    startup_entry_files = collect_startup_contract_entry_files(startup_contracts_data)
    missing_startup_entry_files = sorted(startup_entry_files - AGENT_COMPATIBILITY_REQUIRED_ENTRY_FILES)
    if missing_startup_entry_files:
        raise ValueError(
            "agent compatibility entry contract missing startup entry files: "
            + ", ".join(missing_startup_entry_files)
        )
    undeclared_startup_entry_files = sorted(AGENT_COMPATIBILITY_REQUIRED_ENTRY_FILES - startup_entry_files)
    if undeclared_startup_entry_files:
        raise ValueError(
            "agent compatibility entry contract contains files not declared by startup contracts: "
            + ", ".join(undeclared_startup_entry_files)
        )

    return {
        "agent_compatibility_runtimes": format_set(PORTABLE_TARGET_RUNTIMES),
        "agent_compatibility_entry_files": format_set(AGENT_COMPATIBILITY_REQUIRED_ENTRY_FILES),
        "agent_compatibility_startup_entry_files": format_set(startup_entry_files),
    }


def validate_agent_compatibility_reference() -> dict[str, str]:
    try:
        return check_agent_compatibility_reference_data(
            read_text(ROOT / AGENT_COMPATIBILITY_REFERENCE),
            json.loads(read_text(ROOT / AGENT_COMPATIBILITY_STARTUP_CONTRACTS)),
        )
    except ValueError as error:
        fail(str(error))


def apply_agent_compatibility_regression_mutation(
    text: str,
    startup_contracts_data: dict[str, object],
    regression: dict[str, object],
) -> tuple[str, dict[str, object]]:
    mutation = regression.get("mutation")
    if mutation == "add_startup_entry_file":
        contract = find_external_agent_startup_contract(startup_contracts_data, "opencode")
        entry_files = contract.get("entry_files")
        startup_invocation = contract.get("startup_invocation")
        if not isinstance(entry_files, list):
            raise ValueError("agent compatibility regression baseline entry_files must be a list")
        if not isinstance(startup_invocation, str):
            raise ValueError("agent compatibility regression baseline startup_invocation must be a string")
        entry_files.append("tests/prompt-quality-tests.md")
        contract["startup_invocation"] = startup_invocation + " Also load tests/prompt-quality-tests.md."
        return text, startup_contracts_data
    if mutation == "remove_entry_file":
        target_entry_file = regression.get("target_entry_file")
        if not isinstance(target_entry_file, str) or target_entry_file not in AGENT_COMPATIBILITY_REQUIRED_ENTRY_FILES:
            raise ValueError("remove_entry_file regression must include a known target_entry_file")
        if target_entry_file not in text:
            raise ValueError(f"remove_entry_file target {target_entry_file!r} is absent from baseline")
        return text.replace(target_entry_file, "REMOVED_ENTRY_FILE"), startup_contracts_data
    if mutation == "remove_portable_fallback":
        return text.replace("If a capability is unavailable", "If something cannot be done"), startup_contracts_data
    if mutation == "remove_prompt_only_rule":
        return text.replace("prompt-only mode", "prompt transfer mode"), startup_contracts_data
    if mutation == "remove_runtime":
        target_runtime = regression.get("target_runtime")
        if not isinstance(target_runtime, str) or target_runtime not in PORTABLE_TARGET_RUNTIMES:
            raise ValueError("remove_runtime regression must include a known target_runtime")
        if target_runtime not in text:
            raise ValueError(f"remove_runtime target {target_runtime!r} is absent from baseline")
        return text.replace(target_runtime, "REMOVED_RUNTIME"), startup_contracts_data
    if mutation == "remove_same_session":
        return text.replace("same session", "current chat"), startup_contracts_data
    raise ValueError(f"unknown agent compatibility regression mutation: {mutation}")


def validate_agent_compatibility_regressions() -> dict[str, str]:
    base_text = read_text(ROOT / AGENT_COMPATIBILITY_REFERENCE)
    base_startup_contracts_data = json.loads(read_text(ROOT / AGENT_COMPATIBILITY_STARTUP_CONTRACTS))
    regressions = json.loads(read_text(ROOT / "tests/agent-compatibility-regressions.json"))
    if not isinstance(base_startup_contracts_data, dict):
        fail("agent compatibility regression startup baseline must be an object")
    if not isinstance(regressions, list) or not regressions:
        fail("tests/agent-compatibility-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    seen_mutations: set[str] = set()
    seen_runtime_targets: set[str] = set()
    seen_entry_file_targets: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"agent compatibility regression {index} must be an object")
        validate_object_keys(
            f"agent compatibility regression {index}",
            regression,
            AGENT_COMPATIBILITY_REGRESSION_KEYS,
            AGENT_COMPATIBILITY_REGRESSION_OPTIONAL_KEYS,
        )
        name = regression.get("name")
        mutation = regression.get("mutation")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"agent compatibility regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate agent compatibility regression name: {name!r}")
        if not isinstance(mutation, str) or mutation not in AGENT_COMPATIBILITY_REGRESSION_MUTATIONS:
            fail(f"agent compatibility regression {name!r} must reference a known mutation")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"agent compatibility regression {name!r} must include a non-empty expected_error")
        target_runtime = regression.get("target_runtime")
        target_entry_file = regression.get("target_entry_file")
        if mutation == "remove_runtime":
            if not isinstance(target_runtime, str) or target_runtime not in PORTABLE_TARGET_RUNTIMES:
                fail(f"agent compatibility regression {name!r} must include a known target_runtime")
            if target_entry_file is not None:
                fail(f"agent compatibility regression {name!r} must not include target_entry_file")
        elif mutation == "remove_entry_file":
            if not isinstance(target_entry_file, str) or target_entry_file not in AGENT_COMPATIBILITY_REQUIRED_ENTRY_FILES:
                fail(f"agent compatibility regression {name!r} must include a known target_entry_file")
            if target_runtime is not None:
                fail(f"agent compatibility regression {name!r} must not include target_runtime")
        elif target_runtime is not None or target_entry_file is not None:
            fail(f"agent compatibility regression {name!r} includes target fields for non-targeted mutation")

        mutated_startup_contracts_data = copy.deepcopy(base_startup_contracts_data)
        try:
            mutated_text, mutated_startup_contracts_data = apply_agent_compatibility_regression_mutation(
                base_text,
                mutated_startup_contracts_data,
                regression,
            )
            check_agent_compatibility_reference_data(mutated_text, mutated_startup_contracts_data)
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"agent compatibility regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"agent compatibility regression {name!r} should fail validation")
        if mutation == "remove_runtime" and isinstance(target_runtime, str):
            seen_runtime_targets.add(target_runtime)
        if mutation == "remove_entry_file" and isinstance(target_entry_file, str):
            seen_entry_file_targets.add(target_entry_file)
        seen_names.add(name)
        seen_mutations.add(mutation)

    missing_mutations = sorted(AGENT_COMPATIBILITY_REGRESSION_MUTATIONS - seen_mutations)
    if missing_mutations:
        fail("agent compatibility regressions missing mutations: " + ", ".join(missing_mutations))
    missing_runtime_targets = sorted(PORTABLE_TARGET_RUNTIMES - seen_runtime_targets)
    if missing_runtime_targets:
        fail("agent compatibility regressions missing runtime targets: " + ", ".join(missing_runtime_targets))
    missing_entry_file_targets = sorted(AGENT_COMPATIBILITY_REQUIRED_ENTRY_FILES - seen_entry_file_targets)
    if missing_entry_file_targets:
        fail("agent compatibility regressions missing entry file targets: " + ", ".join(missing_entry_file_targets))

    return {
        "agent_compatibility_regression_runtimes": format_set(seen_runtime_targets),
        "agent_compatibility_regression_entry_files": format_set(seen_entry_file_targets),
        "agent_compatibility_regressions": str(len(regressions)),
    }


def required_startup_entry_files(runtime: str) -> set[str]:
    return EXTERNAL_AGENT_RUNTIME_REQUIRED_ENTRY_FILES.get(
        runtime,
        {"SKILL.md", "references/agent-compatibility.md"},
    )


def required_startup_entry_kind(runtime: str) -> str:
    return EXTERNAL_AGENT_RUNTIME_REQUIRED_ENTRY_KIND.get(runtime, "portable-skill-file-entry")


def check_external_agent_startup_contracts_data(
    data: object,
    label: str = "tests/external-agent-startup-contracts.json",
) -> dict[str, str]:
    if not isinstance(data, dict):
        raise ValueError(f"{label} must contain an object")
    check_object_keys(label, data, EXTERNAL_AGENT_STARTUP_ROOT_KEYS)
    if data.get("contract_version") != EXTERNAL_AGENT_STARTUP_CONTRACT_VERSION:
        raise ValueError(
            f"external agent startup contracts contract_version must be {EXTERNAL_AGENT_STARTUP_CONTRACT_VERSION}"
        )
    if data.get("contract_type") != EXTERNAL_AGENT_STARTUP_CONTRACT_TYPE:
        raise ValueError(
            f"external agent startup contracts contract_type must be {EXTERNAL_AGENT_STARTUP_CONTRACT_TYPE!r}"
        )
    if data.get("external_agent_live_run") is not False:
        raise ValueError("external agent startup contracts external_agent_live_run must be false")

    required_capability_terms = require_string_list(
        "external agent startup contracts required_capability_terms",
        data.get("required_capability_terms"),
    )
    if required_capability_terms != REQUIRED_PORTABLE_CAPABILITY_TERMS:
        raise ValueError("external agent startup contracts required_capability_terms must match portable capability terms")

    contracts = data.get("contracts")
    if not isinstance(contracts, list) or not contracts:
        raise ValueError("external agent startup contracts must contain a non-empty contracts list")

    seen_runtimes: set[str] = set()
    seen_entry_kinds: set[str] = set()
    seen_entry_files: set[str] = set()
    seen_invocation_entry_files: set[str] = set()
    for index, contract in enumerate(contracts, start=1):
        if not isinstance(contract, dict):
            raise ValueError(f"external agent startup contract {index} must be an object")
        check_object_keys(f"external agent startup contract {index}", contract, EXTERNAL_AGENT_STARTUP_CASE_KEYS)
        runtime = contract.get("runtime")
        if not isinstance(runtime, str) or not runtime:
            raise ValueError(f"external agent startup contract {index} runtime must be a non-empty string")
        if runtime not in PORTABLE_TARGET_RUNTIMES:
            raise ValueError(f"unexpected external agent startup runtime: {runtime!r}")
        if runtime in seen_runtimes:
            raise ValueError(f"duplicate external agent startup runtime: {runtime!r}")
        entry_kind = contract.get("entry_kind")
        startup_invocation = contract.get("startup_invocation")
        fallback = contract.get("fallback_when_unavailable")
        if not isinstance(entry_kind, str) or not entry_kind:
            raise ValueError(f"external agent startup contract {runtime!r} entry_kind must be a non-empty string")
        required_entry_kind = required_startup_entry_kind(runtime)
        if entry_kind != required_entry_kind:
            raise ValueError(
                f"external agent startup contract {runtime!r} entry_kind must be {required_entry_kind!r}"
            )
        if not isinstance(startup_invocation, str) or not startup_invocation:
            raise ValueError(f"external agent startup contract {runtime!r} startup_invocation must be a non-empty string")
        if runtime not in startup_invocation:
            raise ValueError(f"external agent startup contract {runtime!r} startup_invocation must name the runtime")
        if not isinstance(fallback, str) or not fallback:
            raise ValueError(f"external agent startup contract {runtime!r} fallback_when_unavailable must be non-empty")
        for fallback_term in EXTERNAL_AGENT_STARTUP_FALLBACK_TERMS:
            if fallback_term not in fallback:
                raise ValueError(
                    f"external agent startup contract {runtime!r} fallback_when_unavailable must contain {fallback_term!r}"
                )
        if contract.get("loads_canonical_protocol") is not True:
            raise ValueError(f"external agent startup contract {runtime!r} loads_canonical_protocol must be true")

        entry_files = require_string_list(
            f"external agent startup contract {runtime!r} entry_files",
            contract.get("entry_files"),
        )
        entry_file_set = set(entry_files)
        missing_entry_files = sorted(required_startup_entry_files(runtime) - entry_file_set)
        if missing_entry_files:
            raise ValueError(
                f"external agent startup contract {runtime!r} entry_files missing "
                + ", ".join(missing_entry_files)
            )
        for entry_file in entry_files:
            if not (ROOT / entry_file).exists():
                raise ValueError(f"external agent startup contract {runtime!r} entry file does not exist: {entry_file}")
            if entry_file not in startup_invocation:
                raise ValueError(
                    f"external agent startup contract {runtime!r} startup_invocation missing entry file {entry_file}"
                )
            seen_entry_files.add(entry_file)
            seen_invocation_entry_files.add(entry_file)

        required_terms = require_string_list(
            f"external agent startup contract {runtime!r} required_terms",
            contract.get("required_terms"),
        )
        missing_required_terms = sorted(EXTERNAL_AGENT_REQUIRED_STARTUP_TERMS - set(required_terms))
        if missing_required_terms:
            raise ValueError(
                f"external agent startup contract {runtime!r} required_terms missing "
                + ", ".join(missing_required_terms)
            )
        combined_text = startup_invocation + "\n" + fallback
        for required_term in required_terms:
            if required_term not in combined_text:
                raise ValueError(
                    f"external agent startup contract {runtime!r} invocation or fallback missing term {required_term!r}"
                )

        seen_runtimes.add(runtime)
        seen_entry_kinds.add(entry_kind)

    missing_runtimes = sorted(PORTABLE_TARGET_RUNTIMES - seen_runtimes)
    if missing_runtimes:
        raise ValueError("missing external agent startup contracts: " + ", ".join(missing_runtimes))

    return {
        "external_agent_startup_contracts": str(len(contracts)),
        "external_agent_startup_contract_type": str(data["contract_type"]),
        "external_agent_startup_external_agent_live_run": str(data["external_agent_live_run"]).lower(),
        "external_agent_startup_runtimes": format_set(seen_runtimes),
        "external_agent_startup_entry_kinds": format_set(seen_entry_kinds),
        "external_agent_startup_entry_files": format_set(seen_entry_files),
        "external_agent_startup_invocation_entry_files": format_set(seen_invocation_entry_files),
        "external_agent_startup_capability_terms": str(len(required_capability_terms)),
    }


def validate_external_agent_startup_contracts() -> dict[str, str]:
    data = json.loads(read_text(ROOT / "tests/external-agent-startup-contracts.json"))
    try:
        return check_external_agent_startup_contracts_data(data)
    except ValueError as error:
        fail(str(error))


def find_external_agent_startup_contract(data: dict[str, object], runtime: str) -> dict[str, object]:
    contracts = data.get("contracts")
    if not isinstance(contracts, list):
        raise ValueError("external agent startup regression baseline contracts must be a list")
    for contract in contracts:
        if isinstance(contract, dict) and contract.get("runtime") == runtime:
            return contract
    raise ValueError(f"external agent startup regression runtime not found: {runtime}")


def apply_external_agent_startup_regression_mutation(
    data: dict[str, object],
    runtime: str,
    mutation: str,
    target_capability: str | None = None,
) -> None:
    if mutation == "claim_live_runtime_trace":
        data["external_agent_live_run"] = True
        return
    if mutation == "wrong_contract_type":
        data["contract_type"] = "external-agent-live-runtime-trace"
        return
    if mutation == "remove_required_capability":
        if target_capability is None:
            raise ValueError("external agent startup regression target_capability is required")
        terms = data.get("required_capability_terms")
        if not isinstance(terms, list):
            raise ValueError("external agent startup regression baseline required_capability_terms must be a list")
        data["required_capability_terms"] = [item for item in terms if item != target_capability]
        return

    contracts = data.get("contracts")
    if not isinstance(contracts, list):
        raise ValueError("external agent startup regression baseline contracts must be a list")
    contract = find_external_agent_startup_contract(data, runtime)
    if mutation == "remove_required_runtime":
        data["contracts"] = [
            item for item in contracts if not (isinstance(item, dict) and item.get("runtime") == runtime)
        ]
    elif mutation == "duplicate_runtime":
        contracts.append(copy.deepcopy(contract))
    elif mutation == "wrong_entry_kind":
        contract["entry_kind"] = "portable-skill-file-entry"
    elif mutation == "missing_entry_file":
        entry_files = contract.get("entry_files")
        if not isinstance(entry_files, list):
            raise ValueError("external agent startup regression baseline entry_files must be a list")
        contract["entry_files"] = [item for item in entry_files if item != "SKILL.md"]
    elif mutation == "missing_opencode_config":
        entry_files = contract.get("entry_files")
        if not isinstance(entry_files, list):
            raise ValueError("external agent startup regression baseline entry_files must be a list")
        contract["entry_files"] = [item for item in entry_files if item != "opencode.json"]
    elif mutation == "remove_entry_file_from_invocation":
        entry_files = contract.get("entry_files")
        startup_invocation = contract.get("startup_invocation")
        if not isinstance(entry_files, list) or not entry_files:
            raise ValueError("external agent startup regression baseline entry_files must be a non-empty list")
        if not isinstance(startup_invocation, str):
            raise ValueError("external agent startup regression baseline startup_invocation must be a string")
        entry_file = entry_files[0]
        if not isinstance(entry_file, str) or not entry_file:
            raise ValueError("external agent startup regression baseline entry file must be a non-empty string")
        contract["startup_invocation"] = startup_invocation.replace(entry_file, "the configured runtime entry")
    elif mutation == "missing_fallback_wording":
        contract["fallback_when_unavailable"] = "If a capability is unavailable, explain the limitation."
    elif mutation == "disable_canonical_protocol":
        contract["loads_canonical_protocol"] = False
    elif mutation == "remove_runtime_from_invocation":
        startup_invocation = contract.get("startup_invocation")
        if not isinstance(startup_invocation, str):
            raise ValueError("external agent startup regression baseline startup_invocation must be a string")
        contract["startup_invocation"] = startup_invocation.replace(runtime, "the target runtime")
    elif mutation == "remove_required_startup_term":
        required_terms = contract.get("required_terms")
        if not isinstance(required_terms, list):
            raise ValueError("external agent startup regression baseline required_terms must be a list")
        contract["required_terms"] = [item for item in required_terms if item != "same session"]
    elif mutation == "remove_startup_term_from_invocation":
        startup_invocation = contract.get("startup_invocation")
        if not isinstance(startup_invocation, str):
            raise ValueError("external agent startup regression baseline startup_invocation must be a string")
        contract["startup_invocation"] = startup_invocation.replace("same session", "current chat")
    else:
        raise ValueError(f"unknown external agent startup regression mutation: {mutation}")


def validate_external_agent_startup_regressions() -> dict[str, str]:
    base_data = json.loads(read_text(ROOT / "tests/external-agent-startup-contracts.json"))
    regressions = json.loads(read_text(ROOT / "tests/external-agent-startup-regressions.json"))
    if not isinstance(base_data, dict):
        fail("external agent startup regression baseline must be an object")
    if not isinstance(regressions, list) or not regressions:
        fail("tests/external-agent-startup-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    seen_mutations: set[str] = set()
    seen_runtimes: set[str] = set()
    seen_capability_targets: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"external agent startup regression {index} must be an object")
        validate_object_keys(
            f"external agent startup regression {index}",
            regression,
            EXTERNAL_AGENT_STARTUP_REGRESSION_KEYS,
            EXTERNAL_AGENT_STARTUP_REGRESSION_OPTIONAL_KEYS,
        )
        name = regression.get("name")
        runtime = regression.get("runtime")
        mutation = regression.get("mutation")
        target_capability = regression.get("target_capability")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"external agent startup regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate external agent startup regression name: {name!r}")
        if not isinstance(runtime, str) or runtime not in PORTABLE_TARGET_RUNTIMES:
            fail(f"external agent startup regression {name!r} must reference a known target runtime")
        if not isinstance(mutation, str) or mutation not in EXTERNAL_AGENT_STARTUP_REGRESSION_MUTATIONS:
            fail(f"external agent startup regression {name!r} must reference a known mutation")
        if target_capability is not None and mutation != "remove_required_capability":
            fail(f"external agent startup regression {name!r} target_capability is only valid for remove_required_capability")
        if mutation == "remove_required_capability":
            if not isinstance(target_capability, str) or target_capability not in REQUIRED_PORTABLE_CAPABILITY_TERMS:
                fail(f"external agent startup regression {name!r} must target a required capability term")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"external agent startup regression {name!r} must include a non-empty expected_error")

        mutated_data = copy.deepcopy(base_data)
        try:
            capability_target = target_capability if isinstance(target_capability, str) else None
            apply_external_agent_startup_regression_mutation(mutated_data, runtime, mutation, capability_target)
            check_external_agent_startup_contracts_data(mutated_data)
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"external agent startup regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"external agent startup regression {name!r} should fail validation")
        seen_names.add(name)
        seen_mutations.add(mutation)
        seen_runtimes.add(runtime)
        if mutation == "remove_required_capability" and isinstance(target_capability, str):
            seen_capability_targets.add(target_capability)

    missing_mutations = sorted(EXTERNAL_AGENT_STARTUP_REGRESSION_MUTATIONS - seen_mutations)
    if missing_mutations:
        fail("external agent startup regressions missing mutations: " + ", ".join(missing_mutations))
    startup_runtimes = collect_startup_contract_runtimes(base_data)
    missing_runtimes = sorted(startup_runtimes - seen_runtimes)
    if missing_runtimes:
        fail("external agent startup regressions missing runtimes: " + ", ".join(missing_runtimes))
    unknown_runtimes = sorted(seen_runtimes - startup_runtimes)
    if unknown_runtimes:
        fail("external agent startup regressions reference undeclared runtimes: " + ", ".join(unknown_runtimes))
    missing_capability_targets = sorted(set(REQUIRED_PORTABLE_CAPABILITY_TERMS) - seen_capability_targets)
    if missing_capability_targets:
        fail(
            "external agent startup regressions missing capability targets: "
            + ", ".join(missing_capability_targets)
        )

    return {
        "external_agent_startup_regressions": str(len(regressions)),
        "external_agent_startup_regression_runtimes": format_set(seen_runtimes),
        "external_agent_startup_regression_capability_terms": format_set(seen_capability_targets),
    }


def extract_public_doc_coverage_keys(rel: str, text: str) -> set[str]:
    marker = "validation coverage:"
    marker_index = text.find(marker)
    if marker_index == -1:
        raise ValueError(f"{rel} must document {marker!r}")
    paragraph_start = text.rfind("\n\n", 0, marker_index)
    paragraph_start = 0 if paragraph_start == -1 else paragraph_start + 2
    paragraph_end = text.find("\n\n", marker_index)
    if paragraph_end == -1:
        paragraph_end = len(text)
    paragraph = text[paragraph_start:paragraph_end]
    tokens = re.findall(r"`([^`]+)`", paragraph)

    coverage_keys: list[str] = []
    after_marker = False
    for token in tokens:
        if token == marker:
            after_marker = True
            continue
        if not after_marker:
            continue
        if not re.fullmatch(r"[a-z0-9_]+", token):
            continue
        coverage_keys.append(token)

    if not coverage_keys:
        raise ValueError(f"{rel} must list public coverage metrics after {marker!r}")
    duplicate_keys = sorted({key for key in coverage_keys if coverage_keys.count(key) > 1})
    if duplicate_keys:
        raise ValueError(f"{rel} has duplicate public coverage metrics: " + ", ".join(duplicate_keys))
    return set(coverage_keys)


def check_public_doc_coverage_text(rel: str, text: str, emitted_summary_keys: set[str]) -> int:
    documented_coverage_keys = extract_public_doc_coverage_keys(rel, text)
    missing_doc_keys = sorted(set(PUBLIC_DOC_REQUIRED_COVERAGE_KEYS) - documented_coverage_keys)
    if missing_doc_keys:
        raise ValueError(f"{rel} missing required public coverage metrics: " + ", ".join(missing_doc_keys))
    unknown_doc_keys = sorted(documented_coverage_keys - emitted_summary_keys)
    if unknown_doc_keys:
        raise ValueError(f"{rel} documents coverage metrics missing from validation summary: " + ", ".join(unknown_doc_keys))
    return len(documented_coverage_keys)


def validate_docs_and_tests(summary_keys: set[str]) -> dict[str, str]:
    emitted_summary_keys = summary_keys | {"public_doc_coverage_keys"}
    missing_coverage_keys = sorted(set(PUBLIC_DOC_REQUIRED_COVERAGE_KEYS) - emitted_summary_keys)
    if missing_coverage_keys:
        fail("public README coverage metrics missing from validation summary: " + ", ".join(missing_coverage_keys))

    required_terms = [
        "Claude Code",
        "Cursor",
        "Antigravity",
        "TraeCN",
        "opencode",
        "openclaw",
        "qclaw",
        "workbuddy",
        "codebuddy",
        "Mavis",
    ]
    for rel in ["SKILL.md", "README.md", "README.zh-CN.md", "references/agent-compatibility.md"]:
        assert_contains(ROOT / rel, required_terms)
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["Cross-Agent Compatibility", "Runtime Entry Files"])
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["run_checks.py", "quick_validate.py", "--include-installed"])
    assert_contains(
        ROOT / "README.md",
        [
            "scripts\\run_checks.py",
            "scripts\\build_package.py",
            "scripts\\sync_installed.py",
            "validate_package.py",
            "quick_validate.py",
            "--include-installed",
            "--check-stale",
            "SHA-256",
        ],
    )
    assert_contains(
        ROOT / "README.zh-CN.md",
        [
            "scripts\\run_checks.py",
            "scripts\\build_package.py",
            "scripts\\sync_installed.py",
            "validate_package.py",
            "quick_validate.py",
            "--include-installed",
            "--check-stale",
            "SHA-256",
        ],
    )
    for rel in PUBLIC_DOC_FILES:
        assert_contains(
            ROOT / rel,
            [
                "tests/alias-regressions.json",
                "tests/agent-compatibility-regressions.json",
                "tests/mojibake-regressions.json",
                "tests/invocation-regressions.json",
                "tests/package-manifest-regressions.json",
                "tests/public-doc-regressions.json",
                "tests/chinese-forward-regressions.json",
                "tests/external-agent-startup-contracts.json",
                "tests/external-agent-startup-regressions.json",
                "tests/chinese-live-regressions.json",
                "tests/portable-live-regressions.json",
                "tests/live-sample-refresh-checklist.json",
                "tests/live-sample-refresh-regressions.json",
                "tests/runtime-entry-regressions.json",
                "tests/chinese-live-output-samples.json",
                "tests/portable-live-output-samples.json",
                "validation coverage:",
                *PUBLIC_DOC_REQUIRED_COVERAGE_KEYS,
            ],
        )
        text = read_text(ROOT / rel)
        for marker in LOCAL_PATH_MARKERS:
            if marker in text:
                fail(f"{rel} must not contain machine-specific path marker {marker!r}")
        try:
            check_public_doc_coverage_text(rel, text, emitted_summary_keys)
        except ValueError as error:
            fail(str(error))
    assert_contains(ROOT / ".gitignore", ["dist/"])
    assert_contains(ROOT / "scripts/run_checks.py", ["--include-installed", "--installed-skills-dir", "installed standalone"])
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["Chinese Live Output Samples", "tests/chinese-live-output-samples.json"])
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["Portable Live Output Samples", "tests/portable-live-output-samples.json"])
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["External Agent Startup Contracts", "tests/external-agent-startup-contracts.json"])
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["Live Sample Refresh Checklist", "tests/live-sample-refresh-checklist.json"])
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["Alias Regression Fixtures", "tests/alias-regressions.json"])
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["Changelog Entries", "CHANGELOG.md"])
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["Changelog Regression Fixtures", "tests/changelog-regressions.json"])
    assert_contains(ROOT / "tests/prompt-quality-tests.md", ["Package Manifest Regression Fixtures", "tests/package-manifest-regressions.json"])
    assert_contains(ROOT / "scripts/run_checks.py", ["sync script smoke test", "stale-target-file.txt"])
    assert_contains(
        ROOT / "scripts/run_checks.py",
        [
            "package archive smoke test",
            "scripts/build_package.py",
            "package-manifest.json",
            "extractall",
            "extracted main skill",
            "installed-skills",
            "archive-installed",
            "package manifest regression fixtures",
            "package-manifest-regressions.json",
            "--verify-only",
            "PACKAGE_MANIFEST_REGRESSION_MUTATIONS",
        ],
    )
    assert_contains(
        ROOT / "scripts/build_package.py",
        [
            "--output",
            "--manifest",
            "--check",
            "--verify-only",
            "sha256",
            "FIXED_ZIP_TIMESTAMP",
            "EXCLUDED_DIR_NAMES",
            "dist",
            "check_manifest_data",
            "manifest file_count does not match files length",
        ],
    )
    assert_contains(
        ROOT / "scripts/sync_installed.py",
        ["--dry-run", "--skills-dir", "--no-aliases", "--check-stale", "EXCLUDED_DIR_NAMES", "find_stale_files", "dist"],
    )
    return {"public_doc_coverage_keys": str(len(PUBLIC_DOC_REQUIRED_COVERAGE_KEYS))}


def apply_public_doc_regression_mutation(text: str, mutation: str) -> str:
    def replace_first_metric(english_replacement: str, chinese_replacement: str) -> str:
        replacements = [
            ("`skill_lines`, ", english_replacement),
            ("`skill_lines`\u3001", chinese_replacement),
        ]
        for old, new in replacements:
            if old in text:
                return text.replace(old, new, 1)
        return text

    if mutation == "remove_required_metric":
        return replace_first_metric("", "")
    if mutation == "add_unknown_metric":
        return replace_first_metric(
            "`obsolete_public_metric`, `skill_lines`, ",
            "`obsolete_public_metric`\u3001`skill_lines`\u3001",
        )
    if mutation == "duplicate_metric":
        return replace_first_metric(
            "`skill_lines`, `skill_lines`, ",
            "`skill_lines`\u3001`skill_lines`\u3001",
        )
    if mutation == "remove_coverage_marker":
        return text.replace("validation coverage:", "coverage summary:", 1)
    raise ValueError(f"unknown public doc regression mutation: {mutation}")


def validate_public_doc_regressions(summary_keys: set[str]) -> dict[str, str]:
    emitted_summary_keys = summary_keys | {"public_doc_coverage_keys", "public_doc_regressions"}
    regressions = json.loads(read_text(ROOT / "tests/public-doc-regressions.json"))
    if not isinstance(regressions, list) or not regressions:
        fail("tests/public-doc-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    seen_mutations: set[str] = set()
    seen_target_mutations: set[tuple[str, str]] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"public doc regression {index} must be an object")
        validate_object_keys(f"public doc regression {index}", regression, PUBLIC_DOC_REGRESSION_KEYS)
        name = regression.get("name")
        target = regression.get("target")
        mutation = regression.get("mutation")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"public doc regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate public doc regression name: {name!r}")
        if not isinstance(target, str) or target not in PUBLIC_DOC_FILES:
            fail(f"public doc regression {name!r} must reference a known public doc target")
        if not isinstance(mutation, str) or mutation not in PUBLIC_DOC_REGRESSION_MUTATIONS:
            fail(f"public doc regression {name!r} must reference a known mutation")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"public doc regression {name!r} must include a non-empty expected_error")

        source_text = read_text(ROOT / target)
        mutated_text = apply_public_doc_regression_mutation(source_text, mutation)
        if mutated_text == source_text:
            fail(f"public doc regression {name!r} mutation did not change {target}")
        try:
            check_public_doc_coverage_text(target, mutated_text, emitted_summary_keys)
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"public doc regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"public doc regression {name!r} should fail validation")
        seen_names.add(name)
        seen_mutations.add(mutation)
        seen_target_mutations.add((target, mutation))

    missing_mutations = sorted(PUBLIC_DOC_REGRESSION_MUTATIONS - seen_mutations)
    if missing_mutations:
        fail("public doc regressions missing mutations: " + ", ".join(missing_mutations))
    expected_target_mutations = {
        (target, mutation)
        for target in PUBLIC_DOC_FILES
        for mutation in PUBLIC_DOC_REGRESSION_MUTATIONS
    }
    missing_target_mutations = sorted(expected_target_mutations - seen_target_mutations)
    if missing_target_mutations:
        fail(
            "public doc regressions missing target mutations: "
            + ", ".join(f"{target}:{mutation}" for target, mutation in missing_target_mutations)
        )

    return {"public_doc_regressions": str(len(regressions))}


def check_invocation_fixtures_data(
    fixtures: object,
    label: str = "tests/invocation-fixtures.json",
) -> dict[str, str]:
    if not isinstance(fixtures, list) or not fixtures:
        raise ValueError(f"{label} must contain a non-empty list")

    seen_modes: set[str] = set()
    seen_execution_values: set[bool] = set()
    seen_invocation_families: set[str] = set()
    seen_portable_paths: set[str] = set()
    seen_portable_runtimes: set[str] = set()
    seen_zh_modes: set[str] = set()
    seen_names: set[str] = set()
    for index, fixture in enumerate(fixtures, start=1):
        if not isinstance(fixture, dict):
            raise ValueError(f"invocation fixture {index} must be an object")
        check_object_keys(
            f"invocation fixture {index}",
            fixture,
            INVOCATION_FIXTURE_REQUIRED_KEYS,
            INVOCATION_FIXTURE_OPTIONAL_KEYS,
        )
        name = fixture.get("name")
        invocation = fixture.get("input")
        expected_mode = fixture.get("expected_mode")
        expects_execution = fixture.get("expects_execution")
        required_headings = fixture.get("required_headings")
        forbidden_headings = fixture.get("forbidden_headings")
        required_terms = fixture.get("required_terms", [])

        if not all(isinstance(value, str) and value for value in [name, invocation, expected_mode]):
            raise ValueError(f"invocation fixture {index} has invalid name, input, or expected_mode")
        if name in seen_names:
            raise ValueError(f"duplicate invocation fixture name: {name!r}")
        if expected_mode not in REQUIRED_INVOCATION_MODES:
            raise ValueError(f"invocation fixture {name!r} has unknown expected_mode {expected_mode!r}")
        if not isinstance(expects_execution, bool):
            raise ValueError(f"invocation fixture {name!r} must set expects_execution to a boolean")
        if not isinstance(required_headings, list) or not all(isinstance(item, str) for item in required_headings):
            raise ValueError(f"invocation fixture {name!r} must define required_headings as a string list")
        if required_headings != expected_required_headings(expected_mode, expects_execution):
            raise ValueError(f"invocation fixture {name!r} has inconsistent required headings")
        if not isinstance(forbidden_headings, list) or not all(isinstance(item, str) for item in forbidden_headings):
            raise ValueError(f"invocation fixture {name!r} must define forbidden_headings as a string list")
        if not isinstance(required_terms, list) or not all(isinstance(item, str) for item in required_terms):
            raise ValueError(f"invocation fixture {name!r} must define required_terms as a string list")
        inferred_mode = infer_mode(invocation)
        inferred_execution = infer_expects_execution(invocation)
        if inferred_mode != expected_mode:
            raise ValueError(f"invocation fixture {name!r} mode inference does not match expected_mode")
        if inferred_execution != expects_execution:
            raise ValueError(f"invocation fixture {name!r} execution inference does not match expects_execution")

        for heading in required_headings + forbidden_headings:
            if heading not in BALANCED_HEADINGS + COMPACT_HEADINGS + [EXECUTION_HEADING]:
                raise ValueError(f"invocation fixture {name!r} uses unknown heading {heading!r}")
        for term in required_terms:
            if term not in invocation:
                raise ValueError(f"invocation fixture {name!r} missing required term {term!r} in input")

        if "$prompt-optimizer" in invocation:
            seen_invocation_families.add("$prompt-optimizer")
        if "$po" in invocation:
            seen_invocation_families.add("$po")
        if "$opt" in invocation:
            seen_invocation_families.add("$opt")
        if required_terms:
            missing_case_runtimes = sorted(PORTABLE_TARGET_RUNTIMES - set(required_terms))
            if missing_case_runtimes:
                raise ValueError(f"portable invocation fixture {name!r} missing target runtimes: " + ", ".join(missing_case_runtimes))
            seen_invocation_families.add("portable")
            seen_portable_paths.add(format_mode_path(expected_mode, expects_execution))
            seen_portable_runtimes.update(required_terms)
        if any(trigger in invocation for trigger in ZH_COMPACT_TRIGGERS) and inferred_mode == "compact":
            seen_zh_modes.add("compact")
        if any(trigger in invocation for trigger in ZH_FULL_TRIGGERS) and inferred_mode == "full":
            seen_zh_modes.add("full")
        if any(trigger in invocation for trigger in ZH_PROMPT_ONLY_TRIGGERS) and not inferred_execution:
            seen_zh_modes.add("prompt-only")

        seen_modes.add(expected_mode)
        seen_execution_values.add(expects_execution)
        seen_names.add(name)

    for required_mode in sorted(REQUIRED_INVOCATION_MODES):
        if required_mode not in seen_modes:
            raise ValueError(f"{label} must include a {required_mode} fixture")
    if seen_execution_values != REQUIRED_EXECUTION_VALUES:
        raise ValueError(f"{label} must include both execution and prompt-only fixtures")
    for family in sorted(REQUIRED_INVOCATION_FAMILIES):
        if family not in seen_invocation_families:
            raise ValueError(f"{label} must include a {family} fixture")
    missing_portable_paths = sorted(REQUIRED_PORTABLE_INVOCATION_PATHS - seen_portable_paths)
    if missing_portable_paths:
        raise ValueError(f"{label} missing portable paths: " + ", ".join(missing_portable_paths))
    missing_portable_runtimes = sorted(PORTABLE_TARGET_RUNTIMES - seen_portable_runtimes)
    if missing_portable_runtimes:
        raise ValueError(f"{label} missing portable runtimes: " + ", ".join(missing_portable_runtimes))
    for zh_mode in sorted(REQUIRED_ZH_MODES):
        if zh_mode not in seen_zh_modes:
            raise ValueError(f"{label} must include a Chinese {zh_mode} fixture")

    return {
        "invocation_fixtures": str(len(fixtures)),
        "invocation_modes": format_set(seen_modes),
        "execution_paths": format_execution_values(seen_execution_values),
        "invocation_families": format_set(seen_invocation_families),
        "portable_invocation_paths": format_set(seen_portable_paths),
        "portable_invocation_runtimes": format_set(seen_portable_runtimes),
        "zh_modes": format_set(seen_zh_modes),
    }


def validate_invocation_fixtures() -> dict[str, str]:
    fixtures = json.loads(read_text(ROOT / "tests/invocation-fixtures.json"))
    try:
        return check_invocation_fixtures_data(fixtures)
    except ValueError as error:
        fail(str(error))


def find_invocation_fixture(data: list[object], fixture_name: str) -> dict[str, object]:
    for fixture in data:
        if isinstance(fixture, dict) and fixture.get("name") == fixture_name:
            return fixture
    raise ValueError(f"invocation regression fixture not found: {fixture_name}")


def apply_invocation_regression_mutation(data: list[object], fixture_name: str, mutation: str) -> None:
    fixture = find_invocation_fixture(data, fixture_name)
    if mutation == "add_unexpected_key":
        fixture["unexpected"] = True
    elif mutation == "duplicate_name":
        data.append(copy.deepcopy(fixture))
    elif mutation == "malformed_required_terms":
        fixture["required_terms"] = ["Claude Code", 42]
    elif mutation == "mismatch_expected_mode":
        current_mode = fixture.get("expected_mode")
        replacement_mode = "compact" if current_mode != "compact" else "balanced"
        expects_execution = fixture.get("expects_execution")
        if not isinstance(expects_execution, bool):
            raise ValueError("invocation regression baseline expects_execution must be a boolean")
        fixture["expected_mode"] = replacement_mode
        fixture["required_headings"] = expected_required_headings(replacement_mode, expects_execution)
    elif mutation == "mismatch_expects_execution":
        current_mode = fixture.get("expected_mode")
        expects_execution = fixture.get("expects_execution")
        if not isinstance(current_mode, str) or current_mode not in REQUIRED_INVOCATION_MODES:
            raise ValueError("invocation regression baseline expected_mode must be valid")
        if not isinstance(expects_execution, bool):
            raise ValueError("invocation regression baseline expects_execution must be a boolean")
        replacement_execution = not expects_execution
        fixture["expects_execution"] = replacement_execution
        fixture["required_headings"] = expected_required_headings(current_mode, replacement_execution)
    elif mutation == "remove_portable_runtime":
        required_terms = fixture.get("required_terms")
        if not isinstance(required_terms, list):
            raise ValueError("invocation regression baseline required_terms must be a list")
        if "Mavis" in required_terms:
            required_terms.remove("Mavis")
        else:
            raise ValueError("invocation regression baseline required_terms must include Mavis")
    elif mutation == "remove_required_key":
        fixture.pop("input", None)
    else:
        raise ValueError(f"unknown invocation regression mutation: {mutation}")


def validate_invocation_regressions() -> dict[str, str]:
    base_data = json.loads(read_text(ROOT / "tests/invocation-fixtures.json"))
    regressions = json.loads(read_text(ROOT / "tests/invocation-regressions.json"))
    if not isinstance(base_data, list):
        fail("invocation regression baseline must be a list")
    if not isinstance(regressions, list) or not regressions:
        fail("tests/invocation-regressions.json must contain a non-empty list")

    base_names = {fixture.get("name") for fixture in base_data if isinstance(fixture, dict)}
    base_fixture_names = {name for name in base_names if isinstance(name, str)}
    seen_names: set[str] = set()
    seen_fixtures: set[str] = set()
    seen_mutations: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"invocation regression {index} must be an object")
        validate_object_keys(f"invocation regression {index}", regression, INVOCATION_REGRESSION_KEYS)
        name = regression.get("name")
        fixture = regression.get("fixture")
        mutation = regression.get("mutation")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"invocation regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate invocation regression name: {name!r}")
        if not isinstance(fixture, str) or fixture not in base_fixture_names:
            fail(f"invocation regression {name!r} must reference a known invocation fixture")
        if not isinstance(mutation, str) or mutation not in INVOCATION_REGRESSION_MUTATIONS:
            fail(f"invocation regression {name!r} must reference a known mutation")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"invocation regression {name!r} must include a non-empty expected_error")

        mutated_data = copy.deepcopy(base_data)
        try:
            apply_invocation_regression_mutation(mutated_data, fixture, mutation)
            check_invocation_fixtures_data(mutated_data)
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"invocation regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"invocation regression {name!r} should fail validation")
        seen_names.add(name)
        seen_fixtures.add(fixture)
        seen_mutations.add(mutation)

    missing_fixtures = sorted(base_fixture_names - seen_fixtures)
    if missing_fixtures:
        fail("invocation regressions missing fixtures: " + ", ".join(missing_fixtures))
    missing_mutations = sorted(INVOCATION_REGRESSION_MUTATIONS - seen_mutations)
    if missing_mutations:
        fail("invocation regressions missing mutations: " + ", ".join(missing_mutations))

    return {
        "invocation_regression_fixtures": format_set(seen_fixtures),
        "invocation_regression_mutations": format_set(seen_mutations),
        "invocation_regressions": str(len(regressions)),
    }


def check_chinese_forward_evaluations_data(
    data: object,
    fixture_by_name: dict[str, dict[str, object]],
    label: str = "tests/chinese-forward-evaluations.json",
) -> dict[str, str]:
    if not isinstance(data, dict):
        raise ValueError(f"{label} must contain an object")
    check_object_keys(label, data, CHINESE_EVALUATION_ROOT_KEYS)
    if data.get("rubric_version") != 1:
        raise ValueError("chinese forward evaluation rubric_version must be 1")
    if not isinstance(data.get("score_scale"), str) or not data["score_scale"]:
        raise ValueError("chinese forward evaluation score_scale must be a non-empty string")
    minimum_score = data.get("minimum_score")
    if not isinstance(minimum_score, int) or not 1 <= minimum_score <= 5:
        raise ValueError("chinese forward evaluation minimum_score must be an integer from 1 to 5")
    if minimum_score < 4:
        raise ValueError("chinese forward evaluation minimum_score must be at least 4")
    raw_dimensions = data.get("required_dimensions")
    if not isinstance(raw_dimensions, list) or not all(isinstance(item, str) for item in raw_dimensions):
        raise ValueError("chinese forward evaluation required_dimensions must be a string list")
    dimensions = set(raw_dimensions)
    if dimensions != CHINESE_EVALUATION_DIMENSIONS:
        raise ValueError("chinese forward evaluation dimensions must match the validation contract")

    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError(f"{label} must contain non-empty cases")
    seen_cases: set[str] = set()
    seen_alias_modes: set[str] = set()
    for index, case in enumerate(cases, start=1):
        if not isinstance(case, dict):
            raise ValueError(f"chinese forward evaluation case {index} must be an object")
        check_object_keys(f"chinese forward evaluation case {index}", case, CHINESE_EVALUATION_CASE_KEYS)
        fixture_name = case.get("fixture")
        if fixture_name not in CHINESE_FORWARD_FIXTURES:
            raise ValueError(f"unexpected chinese forward evaluation fixture: {fixture_name!r}")
        if fixture_name in seen_cases:
            raise ValueError(f"duplicate chinese forward evaluation fixture: {fixture_name!r}")
        fixture = fixture_by_name.get(fixture_name)
        if fixture is None:
            raise ValueError(f"chinese forward evaluation fixture not found in invocation fixtures: {fixture_name}")
        for field in ["input", "expected_mode", "expects_execution"]:
            if case.get(field) != fixture.get(field):
                raise ValueError(f"chinese forward evaluation {fixture_name!r} does not match invocation fixture field {field}")

        scores = case.get("scores")
        if not isinstance(scores, dict) or set(scores) != CHINESE_EVALUATION_DIMENSIONS:
            raise ValueError(f"chinese forward evaluation {fixture_name!r} has invalid score dimensions")
        for dimension, score in scores.items():
            if not isinstance(score, int) or not 1 <= score <= 5:
                raise ValueError(f"chinese forward evaluation {fixture_name!r} score {dimension} must be an integer from 1 to 5")
            if score < minimum_score:
                raise ValueError(f"chinese forward evaluation {fixture_name!r} score {dimension} is below minimum_score")

        evidence = case.get("evidence")
        if not isinstance(evidence, list) or len(evidence) < 2 or not all(isinstance(item, str) and item for item in evidence):
            raise ValueError(f"chinese forward evaluation {fixture_name!r} must include at least two evidence strings")
        if not isinstance(case.get("remaining_risk"), str) or not case["remaining_risk"]:
            raise ValueError(f"chinese forward evaluation {fixture_name!r} must include remaining_risk")
        invocation = case.get("input")
        if isinstance(invocation, str):
            if invocation.startswith("$po "):
                seen_alias_modes.add(f"$po:{case.get('expected_mode')}")
            if invocation.startswith("$opt "):
                seen_alias_modes.add(f"$opt:{case.get('expected_mode')}")
        seen_cases.add(fixture_name)

    missing = sorted(CHINESE_FORWARD_FIXTURES - seen_cases)
    if missing:
        raise ValueError("missing chinese forward evaluation cases: " + ", ".join(missing))
    required_alias_modes = {
        "$po:balanced",
        "$po:compact",
        "$po:full",
        "$opt:balanced",
        "$opt:compact",
        "$opt:full",
    }
    missing_alias_modes = sorted(required_alias_modes - seen_alias_modes)
    if missing_alias_modes:
        raise ValueError("missing chinese forward alias mode coverage: " + ", ".join(missing_alias_modes))

    return {
        "chinese_forward_cases": str(len(cases)),
        "chinese_forward_alias_modes": format_set(seen_alias_modes),
        "chinese_forward_minimum_score": str(minimum_score),
        "chinese_forward_dimensions": format_set(dimensions),
    }


def validate_chinese_forward_evaluations() -> dict[str, str]:
    data = json.loads(read_text(ROOT / "tests/chinese-forward-evaluations.json"))
    try:
        return check_chinese_forward_evaluations_data(data, load_invocation_fixture_map())
    except ValueError as error:
        fail(str(error))


def find_chinese_forward_case(data: dict[str, object], fixture_name: str) -> dict[str, object]:
    cases = data.get("cases")
    if not isinstance(cases, list):
        raise ValueError("chinese forward regression baseline cases must be a list")
    for case in cases:
        if isinstance(case, dict) and case.get("fixture") == fixture_name:
            return case
    raise ValueError(f"chinese forward regression fixture not found: {fixture_name}")


def apply_chinese_forward_regression_mutation(
    data: dict[str, object],
    fixture_by_name: dict[str, dict[str, object]],
    fixture_name: str,
    mutation: str,
) -> None:
    if mutation == "wrong_rubric_version":
        data["rubric_version"] = 2
        return

    cases = data.get("cases")
    if not isinstance(cases, list):
        raise ValueError("chinese forward regression baseline cases must be a list")
    case = find_chinese_forward_case(data, fixture_name)
    if mutation == "duplicate_fixture":
        cases.append(copy.deepcopy(case))
    elif mutation == "lower_quality_score":
        scores = case.get("scores")
        if not isinstance(scores, dict):
            raise ValueError("chinese forward regression baseline scores must be an object")
        scores["execution_behavior"] = 3
    elif mutation == "mismatch_fixture_input":
        case["input"] = "$po compact: changed Chinese forward evaluation input"
    elif mutation == "remove_required_case":
        cases[:] = [item for item in cases if not (isinstance(item, dict) and item.get("fixture") == fixture_name)]
    elif mutation == "remove_score_dimension":
        scores = case.get("scores")
        if not isinstance(scores, dict):
            raise ValueError("chinese forward regression baseline scores must be an object")
        scores.pop("structure", None)
    elif mutation == "strip_alias_prefix":
        input_text = case.get("input")
        if not isinstance(input_text, str):
            raise ValueError("chinese forward regression baseline input must be a string")
        if input_text.startswith("$po "):
            replacement = input_text.replace("$po ", "po ", 1)
        elif input_text.startswith("$opt "):
            replacement = input_text.replace("$opt ", "opt ", 1)
        else:
            raise ValueError("chinese forward regression baseline input must start with an alias")
        case["input"] = replacement
        fixture = fixture_by_name.get(fixture_name)
        if fixture is None:
            raise ValueError(f"chinese forward regression fixture not found in invocation fixtures: {fixture_name}")
        fixture["input"] = replacement
    else:
        raise ValueError(f"unknown chinese forward regression mutation: {mutation}")


def validate_chinese_forward_regressions() -> dict[str, str]:
    base_data = json.loads(read_text(ROOT / "tests/chinese-forward-evaluations.json"))
    base_fixture_by_name = load_invocation_fixture_map()
    regressions = json.loads(read_text(ROOT / "tests/chinese-forward-regressions.json"))
    if not isinstance(base_data, dict):
        fail("chinese forward regression baseline must be an object")
    if not isinstance(regressions, list) or not regressions:
        fail("tests/chinese-forward-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    seen_fixtures: set[str] = set()
    seen_mutations: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"chinese forward regression {index} must be an object")
        validate_object_keys(f"chinese forward regression {index}", regression, CHINESE_FORWARD_REGRESSION_KEYS)
        name = regression.get("name")
        fixture = regression.get("fixture")
        mutation = regression.get("mutation")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"chinese forward regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate chinese forward regression name: {name!r}")
        if not isinstance(fixture, str) or fixture not in CHINESE_FORWARD_FIXTURES:
            fail(f"chinese forward regression {name!r} must reference a known Chinese forward fixture")
        if not isinstance(mutation, str) or mutation not in CHINESE_FORWARD_REGRESSION_MUTATIONS:
            fail(f"chinese forward regression {name!r} must reference a known mutation")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"chinese forward regression {name!r} must include a non-empty expected_error")

        mutated_data = copy.deepcopy(base_data)
        mutated_fixture_by_name = copy.deepcopy(base_fixture_by_name)
        try:
            apply_chinese_forward_regression_mutation(mutated_data, mutated_fixture_by_name, fixture, mutation)
            check_chinese_forward_evaluations_data(mutated_data, mutated_fixture_by_name)
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"chinese forward regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"chinese forward regression {name!r} should fail validation")
        seen_names.add(name)
        seen_fixtures.add(fixture)
        seen_mutations.add(mutation)

    missing_fixtures = sorted(CHINESE_FORWARD_FIXTURES - seen_fixtures)
    if missing_fixtures:
        fail("chinese forward regressions missing fixtures: " + ", ".join(missing_fixtures))
    missing_mutations = sorted(CHINESE_FORWARD_REGRESSION_MUTATIONS - seen_mutations)
    if missing_mutations:
        fail("chinese forward regressions missing mutations: " + ", ".join(missing_mutations))

    return {
        "chinese_forward_regression_fixtures": format_set(seen_fixtures),
        "chinese_forward_regression_mutations": format_set(seen_mutations),
        "chinese_forward_regressions": str(len(regressions)),
    }


def check_chinese_live_output_samples_data(
    data: object,
    fixture_by_name: dict[str, dict[str, object]],
    label: str = "tests/chinese-live-output-samples.json",
    today: date | None = None,
) -> dict[str, str]:
    if not isinstance(data, dict):
        raise ValueError(f"{label} must contain an object")
    check_object_keys(label, data, CHINESE_LIVE_SAMPLE_ROOT_KEYS)
    if data.get("sample_version") != 1:
        raise ValueError("chinese live output samples sample_version must be 1")
    sampled_on = parse_iso_date(data.get("sampled_at"), "chinese live output samples sampled_at")
    sample_type = data.get("sample_type")
    if not isinstance(sample_type, str) or not sample_type:
        raise ValueError("chinese live output samples sample_type must be a non-empty string")
    if sample_type != CHINESE_LIVE_SAMPLE_TYPE:
        raise ValueError(f"chinese live output samples sample_type must be {CHINESE_LIVE_SAMPLE_TYPE!r}")
    sample_provenance = data.get("sample_provenance")
    if sample_provenance != CHINESE_LIVE_SAMPLE_PROVENANCE:
        raise ValueError(f"chinese live output samples sample_provenance must be {CHINESE_LIVE_SAMPLE_PROVENANCE!r}")
    external_agent_live_run = data.get("external_agent_live_run")
    if external_agent_live_run is not False:
        raise ValueError("chinese live output samples external_agent_live_run must be false")
    refresh_after_days = data.get("refresh_after_days")
    if (
        not isinstance(refresh_after_days, int)
        or not 1 <= refresh_after_days <= CHINESE_LIVE_SAMPLE_MAX_REFRESH_AFTER_DAYS
    ):
        raise ValueError(
            "chinese live output samples refresh_after_days must be an integer from 1 to "
            f"{CHINESE_LIVE_SAMPLE_MAX_REFRESH_AFTER_DAYS}"
        )
    next_refresh_due = parse_iso_date(data.get("next_refresh_due"), "chinese live output samples next_refresh_due")
    expected_next_refresh_due = sampled_on + timedelta(days=refresh_after_days)
    if next_refresh_due != expected_next_refresh_due:
        raise ValueError("chinese live output samples next_refresh_due must equal sampled_at plus refresh_after_days")
    check_next_refresh_due_is_future(
        next_refresh_due,
        date.today() if today is None else today,
        "chinese live output samples",
    )
    minimum_score = data.get("minimum_score")
    if not isinstance(minimum_score, int) or not 1 <= minimum_score <= 5:
        raise ValueError("chinese live output samples minimum_score must be an integer from 1 to 5")
    if minimum_score < 4:
        raise ValueError("chinese live output samples minimum_score must be at least 4")
    raw_dimensions = data.get("required_dimensions")
    if not isinstance(raw_dimensions, list) or not all(isinstance(item, str) for item in raw_dimensions):
        raise ValueError("chinese live output samples required_dimensions must be a string list")
    dimensions = set(raw_dimensions)
    if dimensions != CHINESE_LIVE_SAMPLE_DIMENSIONS:
        raise ValueError("chinese live output sample dimensions must match the validation contract")

    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError(f"{label} must contain non-empty cases")

    seen_cases: set[str] = set()
    seen_modes: set[str] = set()
    seen_execution_values: set[bool] = set()
    seen_alias_modes: set[str] = set()
    minimum_input_cjk_chars: int | None = None
    minimum_output_cjk_chars: int | None = None
    for index, case in enumerate(cases, start=1):
        if not isinstance(case, dict):
            raise ValueError(f"chinese live output sample case {index} must be an object")
        check_object_keys(f"chinese live output sample case {index}", case, CHINESE_LIVE_SAMPLE_CASE_KEYS)
        fixture_name = case.get("fixture")
        if fixture_name not in CHINESE_LIVE_SAMPLE_FIXTURES:
            raise ValueError(f"unexpected chinese live output sample fixture: {fixture_name!r}")
        if fixture_name in seen_cases:
            raise ValueError(f"duplicate chinese live output sample fixture: {fixture_name!r}")
        fixture = fixture_by_name.get(fixture_name)
        if fixture is None:
            raise ValueError(f"chinese live output sample fixture not found in invocation fixtures: {fixture_name}")
        for field in ["input", "expected_mode", "expects_execution"]:
            if case.get(field) != fixture.get(field):
                raise ValueError(f"chinese live output sample {fixture_name!r} does not match invocation fixture field {field}")
        sample_input = case.get("input")
        if not isinstance(sample_input, str):
            raise ValueError(f"chinese live output sample {fixture_name!r} input must be a string")
        input_cjk_chars = count_cjk_chars(sample_input)
        if input_cjk_chars < CHINESE_LIVE_SAMPLE_MIN_INPUT_CJK_CHARS:
            raise ValueError(f"chinese live output sample {fixture_name!r} input has too few CJK characters")

        observed_headings = case.get("observed_headings")
        required_headings = fixture.get("required_headings")
        forbidden_headings = fixture.get("forbidden_headings")
        if not isinstance(observed_headings, list) or not all(isinstance(item, str) for item in observed_headings):
            raise ValueError(f"chinese live output sample {fixture_name!r} must define observed_headings as a string list")
        if observed_headings != required_headings:
            raise ValueError(f"chinese live output sample {fixture_name!r} observed_headings must match fixture required_headings")
        expected_headings = expected_required_headings(case["expected_mode"], case["expects_execution"])
        if observed_headings != expected_headings:
            raise ValueError(f"chinese live output sample {fixture_name!r} observed_headings are inconsistent with mode")
        if case.get("forbidden_headings_absent") is not True:
            raise ValueError(f"chinese live output sample {fixture_name!r} must confirm forbidden headings are absent")

        sample_output = case.get("sample_output")
        if not isinstance(sample_output, str) or not sample_output:
            raise ValueError(f"chinese live output sample {fixture_name!r} must include sample_output")
        output_cjk_chars = count_cjk_chars(sample_output)
        if output_cjk_chars < CHINESE_LIVE_SAMPLE_MIN_OUTPUT_CJK_CHARS:
            raise ValueError(f"chinese live output sample {fixture_name!r} output has too few CJK characters")
        for heading in observed_headings:
            if heading not in sample_output:
                raise ValueError(f"chinese live output sample {fixture_name!r} output missing heading {heading!r}")
        if not isinstance(forbidden_headings, list):
            raise ValueError(f"chinese live output sample {fixture_name!r} has invalid fixture forbidden_headings")
        for heading in forbidden_headings:
            if heading in sample_output:
                raise ValueError(f"chinese live output sample {fixture_name!r} output contains forbidden heading {heading!r}")

        scores = case.get("quality_scores")
        if not isinstance(scores, dict) or set(scores) != CHINESE_LIVE_SAMPLE_DIMENSIONS:
            raise ValueError(f"chinese live output sample {fixture_name!r} has invalid quality score dimensions")
        for dimension, score in scores.items():
            if not isinstance(score, int) or not 1 <= score <= 5:
                raise ValueError(f"chinese live output sample {fixture_name!r} score {dimension} must be an integer from 1 to 5")
            if score < minimum_score:
                raise ValueError(f"chinese live output sample {fixture_name!r} score {dimension} is below minimum_score")

        evidence = case.get("evidence")
        if not isinstance(evidence, list) or len(evidence) < 2 or not all(isinstance(item, str) and item for item in evidence):
            raise ValueError(f"chinese live output sample {fixture_name!r} must include at least two evidence strings")
        if not isinstance(case.get("limitations"), str) or not case["limitations"]:
            raise ValueError(f"chinese live output sample {fixture_name!r} must include limitations")

        invocation = case.get("input")
        if isinstance(invocation, str):
            if invocation.startswith("$po "):
                seen_alias_modes.add(f"$po:{case.get('expected_mode')}")
            if invocation.startswith("$opt "):
                seen_alias_modes.add(f"$opt:{case.get('expected_mode')}")
        seen_cases.add(fixture_name)
        seen_modes.add(case["expected_mode"])
        seen_execution_values.add(case["expects_execution"])
        minimum_input_cjk_chars = (
            input_cjk_chars if minimum_input_cjk_chars is None else min(minimum_input_cjk_chars, input_cjk_chars)
        )
        minimum_output_cjk_chars = (
            output_cjk_chars if minimum_output_cjk_chars is None else min(minimum_output_cjk_chars, output_cjk_chars)
        )

    missing = sorted(CHINESE_LIVE_SAMPLE_FIXTURES - seen_cases)
    if missing:
        raise ValueError("missing chinese live output sample cases: " + ", ".join(missing))
    missing_alias_modes = sorted(REQUIRED_CHINESE_LIVE_ALIAS_MODES - seen_alias_modes)
    if missing_alias_modes:
        raise ValueError("missing chinese live output sample alias mode coverage: " + ", ".join(missing_alias_modes))

    return {
        "chinese_live_samples": str(len(cases)),
        "chinese_live_sample_type": str(sample_type),
        "chinese_live_sample_provenance": str(sample_provenance),
        "chinese_live_sample_external_agent_live_run": str(external_agent_live_run).lower(),
        "chinese_live_sample_refresh_after_days": str(refresh_after_days),
        "chinese_live_sample_next_refresh_due": next_refresh_due.isoformat(),
        "chinese_live_sample_fixtures": format_set(seen_cases),
        "chinese_live_alias_modes": format_set(seen_alias_modes),
        "chinese_live_sample_modes": format_set(seen_modes),
        "chinese_live_sample_execution_paths": format_execution_values(seen_execution_values),
        "chinese_live_sample_minimum_score": str(minimum_score),
        "chinese_live_sample_min_input_cjk_chars": str(minimum_input_cjk_chars),
        "chinese_live_sample_min_output_cjk_chars": str(minimum_output_cjk_chars),
    }


def validate_chinese_live_output_samples(validation_date: date | None = None) -> dict[str, str]:
    data = json.loads(read_text(ROOT / "tests/chinese-live-output-samples.json"))
    try:
        return check_chinese_live_output_samples_data(data, load_invocation_fixture_map(), today=validation_date)
    except ValueError as error:
        fail(str(error))


def find_chinese_live_case(data: dict[str, object], fixture_name: str) -> dict[str, object]:
    cases = data.get("cases")
    if not isinstance(cases, list):
        raise ValueError("chinese live regression baseline cases must be a list")
    for case in cases:
        if isinstance(case, dict) and case.get("fixture") == fixture_name:
            return case
    raise ValueError(f"chinese live regression fixture not found: {fixture_name}")


def apply_chinese_live_regression_mutation(
    data: dict[str, object],
    fixture_by_name: dict[str, dict[str, object]],
    fixture_name: str,
    mutation: str,
    target_quality_dimension: str | None = None,
) -> None:
    if mutation == "claim_external_agent_live_run":
        data["external_agent_live_run"] = True
        return
    if mutation == "delay_next_refresh_due":
        data["next_refresh_due"] = "2026-12-31"
        return
    if mutation == "expire_next_refresh_due":
        return
    if mutation == "wrong_sample_provenance":
        data["sample_provenance"] = "external-agent-live-run"
        return
    if mutation == "wrong_sample_type":
        data["sample_type"] = "manual-current-agent-output"
        return

    cases = data.get("cases")
    if not isinstance(cases, list):
        raise ValueError("chinese live regression baseline cases must be a list")
    case = find_chinese_live_case(data, fixture_name)
    if mutation == "append_forbidden_heading":
        case["sample_output"] = str(case.get("sample_output", "")) + "\n# Intent Analysis\nextra"
    elif mutation == "duplicate_fixture":
        cases.append(copy.deepcopy(case))
    elif mutation == "lower_quality_score":
        if target_quality_dimension is None:
            raise ValueError("chinese live regression target_quality_dimension is required")
        scores = case.get("quality_scores")
        if not isinstance(scores, dict):
            raise ValueError("chinese live regression baseline quality_scores must be an object")
        scores[target_quality_dimension] = 3
    elif mutation == "mismatch_fixture_input":
        case["input"] = "$po compact: changed Chinese live sample input"
    elif mutation == "remove_required_case":
        cases[:] = [item for item in cases if not (isinstance(item, dict) and item.get("fixture") == fixture_name)]
    elif mutation == "replace_output_with_english":
        headings = case.get("observed_headings")
        if not isinstance(headings, list) or not all(isinstance(item, str) for item in headings):
            raise ValueError("chinese live regression baseline observed_headings must be a string list")
        case["sample_output"] = "\n".join(f"{heading}\nEnglish-only placeholder output." for heading in headings)
    elif mutation == "strip_alias_prefix":
        input_text = case.get("input")
        if not isinstance(input_text, str):
            raise ValueError("chinese live regression baseline input must be a string")
        if input_text.startswith("$po "):
            replacement = input_text.replace("$po ", "po ", 1)
        elif input_text.startswith("$opt "):
            replacement = input_text.replace("$opt ", "opt ", 1)
        else:
            raise ValueError("chinese live regression baseline input must start with an alias")
        case["input"] = replacement
        fixture = fixture_by_name.get(fixture_name)
        if fixture is None:
            raise ValueError(f"chinese live regression fixture not found in invocation fixtures: {fixture_name}")
        fixture["input"] = replacement
    else:
        raise ValueError(f"unknown chinese live regression mutation: {mutation}")


def validate_chinese_live_regressions() -> dict[str, str]:
    base_data = json.loads(read_text(ROOT / "tests/chinese-live-output-samples.json"))
    base_fixture_by_name = load_invocation_fixture_map()
    regressions = json.loads(read_text(ROOT / "tests/chinese-live-regressions.json"))
    if not isinstance(base_data, dict):
        fail("chinese live regression baseline must be an object")
    if not isinstance(regressions, list) or not regressions:
        fail("tests/chinese-live-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    seen_fixtures: set[str] = set()
    seen_mutations: set[str] = set()
    seen_quality_dimension_targets: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"chinese live regression {index} must be an object")
        validate_object_keys(
            f"chinese live regression {index}",
            regression,
            CHINESE_LIVE_REGRESSION_KEYS,
            CHINESE_LIVE_REGRESSION_OPTIONAL_KEYS,
        )
        name = regression.get("name")
        fixture = regression.get("fixture")
        mutation = regression.get("mutation")
        target_quality_dimension = regression.get("target_quality_dimension")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"chinese live regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate chinese live regression name: {name!r}")
        if not isinstance(fixture, str) or fixture not in CHINESE_LIVE_SAMPLE_FIXTURES:
            fail(f"chinese live regression {name!r} must reference a known Chinese live fixture")
        if not isinstance(mutation, str) or mutation not in CHINESE_LIVE_REGRESSION_MUTATIONS:
            fail(f"chinese live regression {name!r} must reference a known mutation")
        if target_quality_dimension is not None and mutation != "lower_quality_score":
            fail(f"chinese live regression {name!r} target_quality_dimension is only valid for lower_quality_score")
        if mutation == "lower_quality_score":
            if (
                not isinstance(target_quality_dimension, str)
                or target_quality_dimension not in CHINESE_LIVE_SAMPLE_DIMENSIONS
            ):
                fail(f"chinese live regression {name!r} must target a Chinese live quality dimension")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"chinese live regression {name!r} must include a non-empty expected_error")

        mutated_data = copy.deepcopy(base_data)
        mutated_fixture_by_name = copy.deepcopy(base_fixture_by_name)
        validation_date = LIVE_SAMPLE_EXPIRY_REGRESSION_TODAY if mutation == "expire_next_refresh_due" else None
        try:
            apply_chinese_live_regression_mutation(
                mutated_data,
                mutated_fixture_by_name,
                fixture,
                mutation,
                target_quality_dimension if isinstance(target_quality_dimension, str) else None,
            )
            check_chinese_live_output_samples_data(mutated_data, mutated_fixture_by_name, today=validation_date)
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"chinese live regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"chinese live regression {name!r} should fail validation")
        seen_names.add(name)
        seen_fixtures.add(fixture)
        seen_mutations.add(mutation)
        if mutation == "lower_quality_score" and isinstance(target_quality_dimension, str):
            seen_quality_dimension_targets.add(target_quality_dimension)

    missing_fixtures = sorted(CHINESE_LIVE_SAMPLE_FIXTURES - seen_fixtures)
    if missing_fixtures:
        fail("chinese live regressions missing fixtures: " + ", ".join(missing_fixtures))
    missing_mutations = sorted(CHINESE_LIVE_REGRESSION_MUTATIONS - seen_mutations)
    if missing_mutations:
        fail("chinese live regressions missing mutations: " + ", ".join(missing_mutations))
    missing_quality_dimension_targets = sorted(CHINESE_LIVE_SAMPLE_DIMENSIONS - seen_quality_dimension_targets)
    if missing_quality_dimension_targets:
        fail("chinese live regressions missing quality dimension targets: " + ", ".join(missing_quality_dimension_targets))

    return {
        "chinese_live_regression_fixtures": format_set(seen_fixtures),
        "chinese_live_regression_mutations": format_set(seen_mutations),
        "chinese_live_regression_quality_dimensions": format_set(seen_quality_dimension_targets),
        "chinese_live_regressions": str(len(regressions)),
    }


def load_invocation_fixture_map() -> dict[str, dict[str, object]]:
    fixtures = json.loads(read_text(ROOT / "tests/invocation-fixtures.json"))
    return {fixture["name"]: fixture for fixture in fixtures if isinstance(fixture, dict) and "name" in fixture}


def check_portable_live_output_samples_data(
    data: object,
    fixture_by_name: dict[str, dict[str, object]],
    startup_contracts_data: object,
    label: str = "tests/portable-live-output-samples.json",
    today: date | None = None,
) -> dict[str, str]:
    if not isinstance(data, dict):
        raise ValueError(f"{label} must contain an object")
    check_object_keys(label, data, PORTABLE_LIVE_SAMPLE_ROOT_KEYS)
    if data.get("sample_version") != 1:
        raise ValueError("portable live output samples sample_version must be 1")
    sampled_on = parse_iso_date(data.get("sampled_at"), "portable live output samples sampled_at")
    sample_type = data.get("sample_type")
    if not isinstance(sample_type, str) or not sample_type:
        raise ValueError("portable live output samples sample_type must be a non-empty string")
    if sample_type != PORTABLE_LIVE_SAMPLE_TYPE:
        raise ValueError(f"portable live output samples sample_type must be {PORTABLE_LIVE_SAMPLE_TYPE!r}")
    sample_provenance = data.get("sample_provenance")
    if sample_provenance != PORTABLE_LIVE_SAMPLE_PROVENANCE:
        raise ValueError(f"portable live output samples sample_provenance must be {PORTABLE_LIVE_SAMPLE_PROVENANCE!r}")
    external_agent_live_run = data.get("external_agent_live_run")
    if external_agent_live_run is not False:
        raise ValueError("portable live output samples external_agent_live_run must be false")
    refresh_after_days = data.get("refresh_after_days")
    if (
        not isinstance(refresh_after_days, int)
        or not 1 <= refresh_after_days <= PORTABLE_LIVE_SAMPLE_MAX_REFRESH_AFTER_DAYS
    ):
        raise ValueError(
            "portable live output samples refresh_after_days must be an integer from 1 to "
            f"{PORTABLE_LIVE_SAMPLE_MAX_REFRESH_AFTER_DAYS}"
        )
    next_refresh_due = parse_iso_date(data.get("next_refresh_due"), "portable live output samples next_refresh_due")
    expected_next_refresh_due = sampled_on + timedelta(days=refresh_after_days)
    if next_refresh_due != expected_next_refresh_due:
        raise ValueError("portable live output samples next_refresh_due must equal sampled_at plus refresh_after_days")
    check_next_refresh_due_is_future(
        next_refresh_due,
        date.today() if today is None else today,
        "portable live output samples",
    )
    minimum_score = data.get("minimum_score")
    if not isinstance(minimum_score, int) or not 1 <= minimum_score <= 5:
        raise ValueError("portable live output samples minimum_score must be an integer from 1 to 5")
    if minimum_score < 4:
        raise ValueError("portable live output samples minimum_score must be at least 4")
    raw_dimensions = data.get("required_dimensions")
    if not isinstance(raw_dimensions, list) or not all(isinstance(item, str) for item in raw_dimensions):
        raise ValueError("portable live output samples required_dimensions must be a string list")
    dimensions = set(raw_dimensions)
    if dimensions != PORTABLE_LIVE_SAMPLE_DIMENSIONS:
        raise ValueError("portable live output sample dimensions must match the validation contract")

    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError("tests/portable-live-output-samples.json must contain non-empty cases")

    seen_cases: set[str] = set()
    seen_runtimes: set[str] = set()
    seen_capability_terms: set[str] = set()
    seen_task_capability_terms: set[str] = set()
    seen_paths: set[str] = set()
    for index, case in enumerate(cases, start=1):
        if not isinstance(case, dict):
            raise ValueError(f"portable live output sample case {index} must be an object")
        check_object_keys(f"portable live output sample case {index}", case, PORTABLE_LIVE_SAMPLE_CASE_KEYS)
        fixture_name = case.get("fixture")
        if fixture_name not in PORTABLE_LIVE_SAMPLE_FIXTURES:
            raise ValueError(f"unexpected portable live output sample fixture: {fixture_name!r}")
        if fixture_name in seen_cases:
            raise ValueError(f"duplicate portable live output sample fixture: {fixture_name!r}")
        fixture = fixture_by_name.get(fixture_name)
        if fixture is None:
            raise ValueError(f"portable live output sample fixture not found in invocation fixtures: {fixture_name}")
        for field in ["input", "expected_mode", "expects_execution"]:
            if case.get(field) != fixture.get(field):
                raise ValueError(f"portable live output sample {fixture_name!r} does not match invocation fixture field {field}")

        target_runtimes = case.get("target_runtimes")
        fixture_terms = fixture.get("required_terms", [])
        if not isinstance(target_runtimes, list) or not all(isinstance(item, str) and item for item in target_runtimes):
            raise ValueError(f"portable live output sample {fixture_name!r} target_runtimes must be a non-empty string list")
        if target_runtimes != fixture_terms:
            raise ValueError(f"portable live output sample {fixture_name!r} target_runtimes must match fixture required_terms")
        missing_case_runtimes = sorted(PORTABLE_TARGET_RUNTIMES - set(target_runtimes))
        if missing_case_runtimes:
            raise ValueError(f"portable live output sample {fixture_name!r} missing target runtimes: " + ", ".join(missing_case_runtimes))
        sample_input = case.get("input")
        if not isinstance(sample_input, str):
            raise ValueError(f"portable live output sample {fixture_name!r} input must be a string")
        for runtime in target_runtimes:
            if runtime not in sample_input:
                raise ValueError(f"portable live output sample {fixture_name!r} input missing target runtime {runtime!r}")

        observed_headings = case.get("observed_headings")
        required_headings = fixture.get("required_headings")
        forbidden_headings = fixture.get("forbidden_headings")
        if not isinstance(observed_headings, list) or not all(isinstance(item, str) for item in observed_headings):
            raise ValueError(f"portable live output sample {fixture_name!r} must define observed_headings as a string list")
        if observed_headings != required_headings:
            raise ValueError(f"portable live output sample {fixture_name!r} observed_headings must match fixture required_headings")
        expected_headings = expected_required_headings(case["expected_mode"], case["expects_execution"])
        if observed_headings != expected_headings:
            raise ValueError(f"portable live output sample {fixture_name!r} observed_headings are inconsistent with mode")
        if case.get("forbidden_headings_absent") is not True:
            raise ValueError(f"portable live output sample {fixture_name!r} must confirm forbidden headings are absent")

        sample_output = case.get("sample_output")
        if not isinstance(sample_output, str) or not sample_output:
            raise ValueError(f"portable live output sample {fixture_name!r} must include sample_output")
        for heading in observed_headings:
            if heading not in sample_output:
                raise ValueError(f"portable live output sample {fixture_name!r} output missing heading {heading!r}")
        if not isinstance(forbidden_headings, list):
            raise ValueError(f"portable live output sample {fixture_name!r} has invalid fixture forbidden_headings")
        for heading in forbidden_headings:
            if heading in sample_output:
                raise ValueError(f"portable live output sample {fixture_name!r} output contains forbidden heading {heading!r}")
        for forbidden_term in PORTABLE_LIVE_SAMPLE_FORBIDDEN_OUTPUT_TERMS:
            if forbidden_term in sample_output:
                raise ValueError(f"portable live output sample {fixture_name!r} output contains forbidden term {forbidden_term!r}")
        for runtime in target_runtimes:
            if runtime not in sample_output:
                raise ValueError(f"portable live output sample {fixture_name!r} output missing target runtime {runtime!r}")
            seen_runtimes.add(runtime)

        capability_terms = case.get("required_capability_terms")
        if not isinstance(capability_terms, list) or not all(isinstance(item, str) and item for item in capability_terms):
            raise ValueError(f"portable live output sample {fixture_name!r} required_capability_terms must be a string list")
        if capability_terms != REQUIRED_PORTABLE_CAPABILITY_TERMS:
            raise ValueError(
                f"portable live output sample {fixture_name!r} required_capability_terms must exactly match "
                "the portable capability contract"
            )
        for term in capability_terms:
            if term not in sample_output:
                raise ValueError(f"portable live output sample {fixture_name!r} output missing capability term {term!r}")
            seen_capability_terms.add(term)

        task_capability_terms = case.get("required_task_capability_terms")
        if not isinstance(task_capability_terms, list) or not all(
            isinstance(item, str) and item for item in task_capability_terms
        ):
            raise ValueError(f"portable live output sample {fixture_name!r} required_task_capability_terms must be a string list")
        unexpected_task_terms = sorted(set(task_capability_terms) - set(REQUIRED_PORTABLE_TASK_CAPABILITY_TERMS))
        if unexpected_task_terms:
            raise ValueError(
                f"portable live output sample {fixture_name!r} has unexpected task capability terms: "
                + ", ".join(unexpected_task_terms)
            )
        for term in task_capability_terms:
            if term not in sample_output:
                raise ValueError(f"portable live output sample {fixture_name!r} output missing task capability term {term!r}")
            seen_task_capability_terms.add(term)

        scores = case.get("quality_scores")
        if not isinstance(scores, dict) or set(scores) != PORTABLE_LIVE_SAMPLE_DIMENSIONS:
            raise ValueError(f"portable live output sample {fixture_name!r} has invalid quality score dimensions")
        for dimension, score in scores.items():
            if not isinstance(score, int) or not 1 <= score <= 5:
                raise ValueError(f"portable live output sample {fixture_name!r} score {dimension} must be an integer from 1 to 5")
            if score < minimum_score:
                raise ValueError(f"portable live output sample {fixture_name!r} score {dimension} is below minimum_score")

        evidence = case.get("evidence")
        if not isinstance(evidence, list) or len(evidence) < 2 or not all(isinstance(item, str) and item for item in evidence):
            raise ValueError(f"portable live output sample {fixture_name!r} must include at least two evidence strings")
        limitations = case.get("limitations")
        if not isinstance(limitations, str) or not limitations:
            raise ValueError(f"portable live output sample {fixture_name!r} must include limitations")
        for limitation_term in PORTABLE_LIVE_SAMPLE_REQUIRED_LIMITATION_TERMS:
            if limitation_term not in limitations:
                raise ValueError(f"portable live output sample {fixture_name!r} limitations missing {limitation_term!r}")
        seen_cases.add(fixture_name)
        seen_paths.add(format_mode_path(case["expected_mode"], case["expects_execution"]))

    missing = sorted(PORTABLE_LIVE_SAMPLE_FIXTURES - seen_cases)
    if missing:
        raise ValueError("missing portable live output sample cases: " + ", ".join(missing))
    missing_paths = sorted(REQUIRED_PORTABLE_LIVE_SAMPLE_PATHS - seen_paths)
    if missing_paths:
        raise ValueError("missing portable live output sample paths: " + ", ".join(missing_paths))
    missing_runtimes = sorted(PORTABLE_TARGET_RUNTIMES - seen_runtimes)
    if missing_runtimes:
        raise ValueError("missing portable live output sample runtimes: " + ", ".join(missing_runtimes))
    startup_runtimes = collect_startup_contract_runtimes(startup_contracts_data)
    missing_startup_runtimes = sorted(startup_runtimes - seen_runtimes)
    if missing_startup_runtimes:
        raise ValueError(
            "portable live output samples missing startup contract runtimes: "
            + ", ".join(missing_startup_runtimes)
        )
    undeclared_sample_runtimes = sorted(seen_runtimes - startup_runtimes)
    if undeclared_sample_runtimes:
        raise ValueError(
            "portable live output sample runtimes not declared by startup contracts: "
            + ", ".join(undeclared_sample_runtimes)
        )
    missing_task_terms = sorted(set(REQUIRED_PORTABLE_TASK_CAPABILITY_TERMS) - seen_task_capability_terms)
    if missing_task_terms:
        raise ValueError("missing portable live output sample task capability terms: " + ", ".join(missing_task_terms))

    return {
        "portable_live_samples": str(len(cases)),
        "portable_live_sample_type": str(sample_type),
        "portable_live_sample_provenance": str(sample_provenance),
        "portable_live_sample_external_agent_live_run": str(external_agent_live_run).lower(),
        "portable_live_sample_refresh_after_days": str(refresh_after_days),
        "portable_live_sample_next_refresh_due": next_refresh_due.isoformat(),
        "portable_live_sample_fixtures": format_set(seen_cases),
        "portable_live_sample_paths": format_set(seen_paths),
        "portable_live_sample_runtimes": format_set(seen_runtimes),
        "portable_live_sample_startup_runtimes": format_set(startup_runtimes),
        "portable_live_sample_capability_terms": format_set(seen_capability_terms),
        "portable_live_sample_task_capability_terms": format_set(seen_task_capability_terms),
        "portable_live_sample_minimum_score": str(minimum_score),
    }


def validate_portable_live_output_samples(validation_date: date | None = None) -> dict[str, str]:
    data = json.loads(read_text(ROOT / "tests/portable-live-output-samples.json"))
    try:
        return check_portable_live_output_samples_data(
            data,
            load_invocation_fixture_map(),
            json.loads(read_text(ROOT / AGENT_COMPATIBILITY_STARTUP_CONTRACTS)),
            today=validation_date,
        )
    except ValueError as error:
        fail(str(error))


def find_portable_live_case(data: dict[str, object], fixture_name: str) -> dict[str, object]:
    cases = data.get("cases")
    if not isinstance(cases, list):
        raise ValueError("portable live regression baseline cases must be a list")
    for case in cases:
        if isinstance(case, dict) and case.get("fixture") == fixture_name:
            return case
    raise ValueError(f"portable live regression fixture not found: {fixture_name}")


def apply_portable_live_regression_mutation(
    data: dict[str, object],
    startup_contracts_data: dict[str, object],
    fixture_name: str,
    mutation: str,
    target_capability: str | None = None,
    target_quality_dimension: str | None = None,
    target_task_capability: str | None = None,
) -> None:
    if mutation == "claim_external_agent_live_run":
        data["external_agent_live_run"] = True
        return
    if mutation == "delay_next_refresh_due":
        data["next_refresh_due"] = "2026-12-31"
        return
    if mutation == "expire_next_refresh_due":
        return
    if mutation == "remove_startup_runtime_contract":
        contracts = startup_contracts_data.get("contracts")
        if not isinstance(contracts, list):
            raise ValueError("portable live regression startup baseline contracts must be a list")
        startup_contracts_data["contracts"] = [
            item for item in contracts if not (isinstance(item, dict) and item.get("runtime") == "Mavis")
        ]
        return
    if mutation == "wrong_sample_provenance":
        data["sample_provenance"] = "external-agent-live-run"
        return

    case = find_portable_live_case(data, fixture_name)
    if mutation == "append_forbidden_output_term":
        case["sample_output"] = str(case.get("sample_output", "")) + "\napply_patch"
    elif mutation == "clear_task_capability_terms":
        case["required_task_capability_terms"] = []
    elif mutation == "add_unknown_task_capability_term":
        terms = case.get("required_task_capability_terms")
        if not isinstance(terms, list):
            raise ValueError("portable live regression baseline task capability terms must be a list")
        terms.append("database access")
    elif mutation == "lower_quality_score":
        if target_quality_dimension is None:
            raise ValueError("portable live regression target_quality_dimension is required")
        scores = case.get("quality_scores")
        if not isinstance(scores, dict):
            raise ValueError("portable live regression baseline quality_scores must be an object")
        scores[target_quality_dimension] = 1
    elif mutation == "remove_capability_term_from_output":
        if target_capability is None:
            raise ValueError("portable live regression target_capability is required")
        case["sample_output"] = str(case.get("sample_output", "")).replace(
            target_capability,
            "[removed portable capability]",
        )
    elif mutation == "remove_task_capability_term_from_output":
        if target_task_capability is None:
            raise ValueError("portable live regression target_task_capability is required")
        case["sample_output"] = str(case.get("sample_output", "")).replace(
            target_task_capability,
            "[removed portable task capability]",
        )
    elif mutation == "remove_external_agent_limitation":
        case["limitations"] = "Sample validates portable output shape only."
    else:
        raise ValueError(f"unknown portable live regression mutation: {mutation}")


def validate_portable_live_regressions() -> dict[str, str]:
    base_data = json.loads(read_text(ROOT / "tests/portable-live-output-samples.json"))
    base_startup_contracts_data = json.loads(read_text(ROOT / AGENT_COMPATIBILITY_STARTUP_CONTRACTS))
    fixture_by_name = load_invocation_fixture_map()
    regressions = json.loads(read_text(ROOT / "tests/portable-live-regressions.json"))
    if not isinstance(base_data, dict):
        fail("portable live regression baseline must be an object")
    if not isinstance(base_startup_contracts_data, dict):
        fail("portable live regression startup baseline must be an object")
    if not isinstance(regressions, list) or not regressions:
        fail("tests/portable-live-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    seen_mutations: set[str] = set()
    seen_case_fixtures: set[str] = set()
    seen_capability_targets: set[str] = set()
    seen_quality_dimension_targets: set[str] = set()
    seen_task_capability_targets: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"portable live regression {index} must be an object")
        validate_object_keys(
            f"portable live regression {index}",
            regression,
            PORTABLE_LIVE_REGRESSION_KEYS,
            PORTABLE_LIVE_REGRESSION_OPTIONAL_KEYS,
        )
        name = regression.get("name")
        fixture = regression.get("fixture")
        mutation = regression.get("mutation")
        target_capability = regression.get("target_capability")
        target_quality_dimension = regression.get("target_quality_dimension")
        target_task_capability = regression.get("target_task_capability")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"portable live regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate portable live regression name: {name!r}")
        if not isinstance(fixture, str) or fixture not in PORTABLE_LIVE_SAMPLE_FIXTURES:
            fail(f"portable live regression {name!r} must reference a known portable fixture")
        if not isinstance(mutation, str) or mutation not in PORTABLE_LIVE_REGRESSION_MUTATIONS:
            fail(f"portable live regression {name!r} must reference a known mutation")
        if target_capability is not None and mutation != "remove_capability_term_from_output":
            fail(f"portable live regression {name!r} target_capability is only valid for remove_capability_term_from_output")
        if mutation == "remove_capability_term_from_output":
            if not isinstance(target_capability, str) or target_capability not in REQUIRED_PORTABLE_CAPABILITY_TERMS:
                fail(f"portable live regression {name!r} must target a required portable capability term")
        if target_quality_dimension is not None and mutation != "lower_quality_score":
            fail(f"portable live regression {name!r} target_quality_dimension is only valid for lower_quality_score")
        if mutation == "lower_quality_score":
            if not isinstance(target_quality_dimension, str) or target_quality_dimension not in PORTABLE_LIVE_SAMPLE_DIMENSIONS:
                fail(f"portable live regression {name!r} must target a portable live quality dimension")
        if target_task_capability is not None and mutation != "remove_task_capability_term_from_output":
            fail(
                f"portable live regression {name!r} "
                "target_task_capability is only valid for remove_task_capability_term_from_output"
            )
        if mutation == "remove_task_capability_term_from_output":
            if not isinstance(target_task_capability, str) or target_task_capability not in REQUIRED_PORTABLE_TASK_CAPABILITY_TERMS:
                fail(f"portable live regression {name!r} must target a required portable task capability term")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"portable live regression {name!r} must include a non-empty expected_error")

        mutated_data = copy.deepcopy(base_data)
        mutated_startup_contracts_data = copy.deepcopy(base_startup_contracts_data)
        validation_date = LIVE_SAMPLE_EXPIRY_REGRESSION_TODAY if mutation == "expire_next_refresh_due" else None
        try:
            apply_portable_live_regression_mutation(
                mutated_data,
                mutated_startup_contracts_data,
                fixture,
                mutation,
                target_capability if isinstance(target_capability, str) else None,
                target_quality_dimension if isinstance(target_quality_dimension, str) else None,
                target_task_capability if isinstance(target_task_capability, str) else None,
            )
            check_portable_live_output_samples_data(
                mutated_data,
                fixture_by_name,
                mutated_startup_contracts_data,
                today=validation_date,
            )
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"portable live regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"portable live regression {name!r} should fail validation")
        seen_names.add(name)
        seen_mutations.add(mutation)
        if mutation in PORTABLE_LIVE_CASE_REGRESSION_MUTATIONS:
            seen_case_fixtures.add(fixture)
        if mutation == "remove_capability_term_from_output" and isinstance(target_capability, str):
            seen_capability_targets.add(target_capability)
        if mutation == "lower_quality_score" and isinstance(target_quality_dimension, str):
            seen_quality_dimension_targets.add(target_quality_dimension)
        if mutation == "remove_task_capability_term_from_output" and isinstance(target_task_capability, str):
            seen_task_capability_targets.add(target_task_capability)

    missing_mutations = sorted(PORTABLE_LIVE_REGRESSION_MUTATIONS - seen_mutations)
    if missing_mutations:
        fail("portable live regressions missing mutations: " + ", ".join(missing_mutations))
    missing_case_fixtures = sorted(PORTABLE_LIVE_SAMPLE_FIXTURES - seen_case_fixtures)
    if missing_case_fixtures:
        fail("portable live regressions missing case fixtures: " + ", ".join(missing_case_fixtures))
    missing_capability_targets = sorted(set(REQUIRED_PORTABLE_CAPABILITY_TERMS) - seen_capability_targets)
    if missing_capability_targets:
        fail("portable live regressions missing capability targets: " + ", ".join(missing_capability_targets))
    missing_quality_dimension_targets = sorted(PORTABLE_LIVE_SAMPLE_DIMENSIONS - seen_quality_dimension_targets)
    if missing_quality_dimension_targets:
        fail("portable live regressions missing quality dimension targets: " + ", ".join(missing_quality_dimension_targets))
    missing_task_capability_targets = sorted(
        set(REQUIRED_PORTABLE_TASK_CAPABILITY_TERMS) - seen_task_capability_targets
    )
    if missing_task_capability_targets:
        fail("portable live regressions missing task capability targets: " + ", ".join(missing_task_capability_targets))

    return {
        "portable_live_regression_fixtures": format_set(seen_case_fixtures),
        "portable_live_regression_capability_terms": format_set(seen_capability_targets),
        "portable_live_regression_quality_dimensions": format_set(seen_quality_dimension_targets),
        "portable_live_regression_task_capability_terms": format_set(seen_task_capability_targets),
        "portable_live_regressions": str(len(regressions)),
    }


def validate_mojibake_regressions() -> dict[str, str]:
    regressions = json.loads(read_text(ROOT / "tests/mojibake-regressions.json"))
    if not isinstance(regressions, list) or not regressions:
        fail("tests/mojibake-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    seen_patterns: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"mojibake regression {index} must be an object")
        validate_object_keys(f"mojibake regression {index}", regression, MOJIBAKE_REGRESSION_KEYS)
        name = regression.get("name")
        escaped = regression.get("escaped")
        if not isinstance(name, str) or not name:
            fail(f"mojibake regression {index} must include a non-empty name")
        if not isinstance(escaped, str) or not escaped:
            fail(f"mojibake regression {name!r} must include a non-empty escaped value")
        if name in seen_names:
            fail(f"duplicate mojibake regression name: {name!r}")
        try:
            pattern = escaped.encode("ascii").decode("unicode_escape")
        except (UnicodeEncodeError, UnicodeError):
            fail(f"mojibake regression {name!r} escaped value must be ASCII unicode escapes")
        if pattern not in MOJIBAKE_PATTERNS:
            fail(f"mojibake regression {name!r} is missing from MOJIBAKE_PATTERNS")
        if pattern in seen_patterns:
            fail(f"duplicate mojibake regression pattern: {escaped!r}")
        detected = find_mojibake_pattern(f"before {pattern} after")
        if detected != pattern:
            fail(f"mojibake regression {name!r} is not detected by the text health scanner")
        seen_names.add(name)
        seen_patterns.add(pattern)

    missing = sorted(set(MOJIBAKE_PATTERNS) - seen_patterns)
    if missing:
        escaped = ", ".join(pattern.encode("unicode_escape").decode("ascii") for pattern in missing)
        fail("MOJIBAKE_PATTERNS missing regression fixtures: " + escaped)

    return {
        "mojibake_patterns": str(len(MOJIBAKE_PATTERNS)),
        "mojibake_regressions": str(len(regressions)),
    }


def check_changelog_entries_text(text: str, label: str) -> int:
    matches = list(CHANGELOG_ENTRY_RE.finditer(text))
    if not matches:
        raise ValueError(f"{label} must contain at least one dated change entry")

    for index, match in enumerate(matches):
        title = match.group("title").strip()
        if not title:
            raise ValueError(f"{label} contains an empty change entry title")
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[start:end]
        lowered_body = body.lower()
        for marker in CHANGELOG_FORBIDDEN_MARKERS:
            if marker in lowered_body:
                raise ValueError(f"{label} entry {title!r} contains forbidden marker {marker!r}")
        for field in CHANGELOG_REQUIRED_FIELDS:
            pattern = rf"^- {re.escape(field)}: .+"
            if re.search(pattern, body, re.MULTILINE) is None:
                raise ValueError(f"{label} entry {title!r} missing field {field!r}")
        verification_match = re.search(r"^- Verification evidence: (?P<value>.+)", body, re.MULTILINE)
        if verification_match is None:
            raise ValueError(f"{label} entry {title!r} missing verification evidence")
        verification = verification_match.group("value").strip()
        if len(verification) < 20:
            raise ValueError(f"{label} entry {title!r} verification evidence is too short")

    return len(matches)


def validate_changelog_entries() -> dict[str, str]:
    text = read_text(ROOT / "CHANGELOG.md")
    try:
        entry_count = check_changelog_entries_text(text, "CHANGELOG.md")
    except ValueError as error:
        fail(str(error))

    return {"changelog_entries": str(entry_count)}


def validate_changelog_regressions() -> dict[str, str]:
    regressions = json.loads(read_text(ROOT / "tests/changelog-regressions.json"))
    if not isinstance(regressions, list) or not regressions:
        fail("tests/changelog-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"changelog regression {index} must be an object")
        validate_object_keys(f"changelog regression {index}", regression, CHANGELOG_REGRESSION_KEYS)
        name = regression.get("name")
        text = regression.get("text")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"changelog regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate changelog regression name: {name!r}")
        if not isinstance(text, str) or not text:
            fail(f"changelog regression {name!r} must include non-empty text")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"changelog regression {name!r} must include a non-empty expected_error")
        try:
            check_changelog_entries_text(text, f"changelog regression {name!r}")
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"changelog regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"changelog regression {name!r} should fail validation")
        seen_names.add(name)

    return {"changelog_regressions": str(len(regressions))}


def validate_package_manifest_regressions() -> dict[str, str]:
    regressions = json.loads(read_text(ROOT / "tests/package-manifest-regressions.json"))
    if not isinstance(regressions, list) or not regressions:
        fail("tests/package-manifest-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    seen_mutations: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"package manifest regression {index} must be an object")
        validate_object_keys(f"package manifest regression {index}", regression, PACKAGE_MANIFEST_REGRESSION_KEYS)
        name = regression.get("name")
        mutation = regression.get("mutation")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"package manifest regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate package manifest regression name: {name!r}")
        if not isinstance(mutation, str) or mutation not in PACKAGE_MANIFEST_REGRESSION_MUTATIONS:
            fail(f"package manifest regression {name!r} must reference a known mutation")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"package manifest regression {name!r} must include a non-empty expected_error")
        seen_names.add(name)
        seen_mutations.add(mutation)

    missing_mutations = sorted(PACKAGE_MANIFEST_REGRESSION_MUTATIONS - seen_mutations)
    if missing_mutations:
        fail("package manifest regressions missing mutations: " + ", ".join(missing_mutations))

    return {"package_manifest_regressions": str(len(regressions))}


def validate_validation_date_override_regressions() -> dict[str, str]:
    regressions = json.loads(read_text(ROOT / "tests/validation-date-regressions.json"))
    if not isinstance(regressions, list) or not regressions:
        fail("tests/validation-date-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"validation date regression {index} must be an object")
        validate_object_keys(
            f"validation date regression {index}",
            regression,
            VALIDATION_DATE_OVERRIDE_REGRESSION_KEYS,
            VALIDATION_DATE_OVERRIDE_REGRESSION_OPTIONAL_KEYS,
        )
        name = regression.get("name")
        env = regression.get("env")
        expected_date = regression.get("expected_date")
        expected_source = regression.get("expected_source")
        expected_error = regression.get("expected_error")
        if not isinstance(name, str) or not name:
            fail(f"validation date regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate validation date regression name: {name!r}")
        if not isinstance(env, dict) or not all(isinstance(key, str) and isinstance(value, str) for key, value in env.items()):
            fail(f"validation date regression {name!r} env must be a string object")

        if expected_error is not None:
            if not isinstance(expected_error, str) or not expected_error:
                fail(f"validation date regression {name!r} expected_error must be a non-empty string")
            if expected_date is not None or expected_source is not None:
                fail(f"validation date regression {name!r} must not mix expected_error with success fields")
            try:
                resolve_live_sample_validation_date(env, today=VALIDATION_DATE_OVERRIDE_REGRESSION_TODAY)
            except ValueError as error:
                actual_error = str(error)
                if expected_error not in actual_error:
                    fail(
                        f"validation date regression {name!r} expected error {expected_error!r}, "
                        f"got {actual_error!r}"
                    )
            else:
                fail(f"validation date regression {name!r} should fail validation")
        else:
            if not isinstance(expected_date, str) or not expected_date:
                fail(f"validation date regression {name!r} expected_date must be a non-empty string")
            if expected_source not in {VALIDATION_DATE_SOURCE_SYSTEM, VALIDATION_DATE_SOURCE_DIAGNOSTIC}:
                fail(f"validation date regression {name!r} expected_source must be a known source")
            actual_date, actual_source = resolve_live_sample_validation_date(
                env,
                today=VALIDATION_DATE_OVERRIDE_REGRESSION_TODAY,
            )
            if actual_date.isoformat() != expected_date:
                fail(
                    f"validation date regression {name!r} expected date {expected_date!r}, "
                    f"got {actual_date.isoformat()!r}"
                )
            if actual_source != expected_source:
                fail(
                    f"validation date regression {name!r} expected source {expected_source!r}, "
                    f"got {actual_source!r}"
                )
        seen_names.add(name)

    return {"validation_date_override_regressions": str(len(regressions))}


def check_live_sample_refresh_checklist_data(
    data: object,
    label: str = "tests/live-sample-refresh-checklist.json",
) -> dict[str, str]:
    if not isinstance(data, dict):
        raise ValueError(f"{label} must contain an object")
    check_object_keys(label, data, LIVE_SAMPLE_REFRESH_CHECKLIST_KEYS)
    if data.get("checklist_version") != LIVE_SAMPLE_REFRESH_CHECKLIST_VERSION:
        raise ValueError(
            f"live sample refresh checklist checklist_version must be {LIVE_SAMPLE_REFRESH_CHECKLIST_VERSION}"
        )

    applies_to = require_string_list("live sample refresh checklist applies_to", data.get("applies_to"))
    duplicate_applies_to = sorted({item for item in applies_to if applies_to.count(item) > 1})
    if duplicate_applies_to:
        raise ValueError("live sample refresh checklist applies_to has duplicates: " + ", ".join(duplicate_applies_to))
    applies_to_set = set(applies_to)
    missing_applies_to = sorted(LIVE_SAMPLE_REFRESH_APPLIES_TO - applies_to_set)
    if missing_applies_to:
        raise ValueError("live sample refresh checklist applies_to missing " + ", ".join(missing_applies_to))
    unexpected_applies_to = sorted(applies_to_set - LIVE_SAMPLE_REFRESH_APPLIES_TO)
    if unexpected_applies_to:
        raise ValueError("live sample refresh checklist applies_to has unexpected files: " + ", ".join(unexpected_applies_to))

    refresh_triggers = set(
        require_string_list("live sample refresh checklist refresh_triggers", data.get("refresh_triggers"))
    )
    missing_triggers = sorted(LIVE_SAMPLE_REFRESH_REQUIRED_TRIGGERS - refresh_triggers)
    if missing_triggers:
        raise ValueError("live sample refresh checklist refresh_triggers missing " + ", ".join(missing_triggers))

    steps = data.get("steps")
    if not isinstance(steps, list) or not steps:
        raise ValueError("live sample refresh checklist steps must be a non-empty list")
    seen_step_ids: set[str] = set()
    duplicate_step_ids: set[str] = set()
    for index, step in enumerate(steps, start=1):
        if not isinstance(step, dict):
            raise ValueError(f"live sample refresh checklist step {index} must be an object")
        check_object_keys(f"live sample refresh checklist step {index}", step, LIVE_SAMPLE_REFRESH_STEP_KEYS)
        step_id = step.get("id")
        description = step.get("description")
        if not isinstance(step_id, str) or not step_id:
            raise ValueError(f"live sample refresh checklist step {index} id must be a non-empty string")
        if not isinstance(description, str) or not description:
            raise ValueError(f"live sample refresh checklist step {step_id!r} description must be a non-empty string")
        if step_id in seen_step_ids:
            duplicate_step_ids.add(step_id)
        seen_step_ids.add(step_id)
    if duplicate_step_ids:
        raise ValueError("live sample refresh checklist steps duplicate ids: " + ", ".join(sorted(duplicate_step_ids)))
    missing_step_ids = sorted(LIVE_SAMPLE_REFRESH_REQUIRED_STEP_IDS - seen_step_ids)
    if missing_step_ids:
        raise ValueError("live sample refresh checklist steps missing " + ", ".join(missing_step_ids))
    unexpected_step_ids = sorted(seen_step_ids - LIVE_SAMPLE_REFRESH_REQUIRED_STEP_IDS)
    if unexpected_step_ids:
        raise ValueError("live sample refresh checklist steps have unexpected ids: " + ", ".join(unexpected_step_ids))

    required_commands = set(
        require_string_list("live sample refresh checklist required_commands", data.get("required_commands"))
    )
    for command in sorted(LIVE_SAMPLE_REFRESH_REQUIRED_COMMANDS):
        if command not in required_commands:
            raise ValueError(f"live sample refresh checklist required_commands missing {command!r}")

    required_evidence = set(
        require_string_list("live sample refresh checklist required_evidence", data.get("required_evidence"))
    )
    for evidence in sorted(LIVE_SAMPLE_REFRESH_REQUIRED_EVIDENCE):
        if evidence not in required_evidence:
            raise ValueError(f"live sample refresh checklist required_evidence missing {evidence!r}")

    post_refresh_sync = require_string_list(
        "live sample refresh checklist post_refresh_sync",
        data.get("post_refresh_sync"),
    )
    post_refresh_sync_text = "\n".join(post_refresh_sync)
    for term in sorted(LIVE_SAMPLE_REFRESH_REQUIRED_SYNC_TERMS):
        if term not in post_refresh_sync_text:
            raise ValueError(f"live sample refresh checklist post_refresh_sync missing {term!r}")

    return {
        "live_sample_refresh_checklist_version": str(data["checklist_version"]),
        "live_sample_refresh_applies_to": format_set(applies_to_set),
        "live_sample_refresh_steps": str(len(steps)),
        "live_sample_refresh_required_commands": str(len(required_commands)),
        "live_sample_refresh_required_evidence": str(len(required_evidence)),
    }


def validate_live_sample_refresh_checklist() -> dict[str, str]:
    data = json.loads(read_text(ROOT / "tests/live-sample-refresh-checklist.json"))
    try:
        return check_live_sample_refresh_checklist_data(data)
    except ValueError as error:
        fail(str(error))


def remove_refresh_required_command(data: dict[str, object], target_command: str) -> None:
    commands = data.get("required_commands")
    if not isinstance(commands, list):
        raise ValueError("live sample refresh regression baseline required_commands must be a list")
    data["required_commands"] = [item for item in commands if item != target_command]


def remove_refresh_required_evidence(data: dict[str, object], target_evidence: str) -> None:
    evidence = data.get("required_evidence")
    if not isinstance(evidence, list):
        raise ValueError("live sample refresh regression baseline required_evidence must be a list")
    data["required_evidence"] = [item for item in evidence if item != target_evidence]


def apply_live_sample_refresh_checklist_regression_mutation(
    data: dict[str, object],
    mutation: str,
    *,
    target_command: str | None = None,
    target_evidence: str | None = None,
) -> None:
    if mutation == "wrong_checklist_version":
        data["checklist_version"] = 2
        return
    if mutation == "remove_chinese_sample":
        applies_to = data.get("applies_to")
        if not isinstance(applies_to, list):
            raise ValueError("live sample refresh regression baseline applies_to must be a list")
        data["applies_to"] = [item for item in applies_to if item != "tests/chinese-live-output-samples.json"]
        return
    if mutation == "remove_portable_sample":
        applies_to = data.get("applies_to")
        if not isinstance(applies_to, list):
            raise ValueError("live sample refresh regression baseline applies_to must be a list")
        data["applies_to"] = [item for item in applies_to if item != "tests/portable-live-output-samples.json"]
        return
    if mutation == "remove_required_command":
        if not isinstance(target_command, str) or target_command not in LIVE_SAMPLE_REFRESH_REQUIRED_COMMANDS:
            raise ValueError("live sample refresh regression remove_required_command needs a known target_command")
        remove_refresh_required_command(data, target_command)
        return
    if mutation == "remove_required_evidence":
        if not isinstance(target_evidence, str) or target_evidence not in LIVE_SAMPLE_REFRESH_REQUIRED_EVIDENCE:
            raise ValueError("live sample refresh regression remove_required_evidence needs a known target_evidence")
        remove_refresh_required_evidence(data, target_evidence)
        return
    if mutation == "remove_validate_package_command":
        remove_refresh_required_command(data, r"python .\scripts\validate_package.py")
        return
    if mutation == "remove_sync_installed_command":
        remove_refresh_required_command(data, r"python .\scripts\sync_installed.py")
        return
    if mutation == "remove_provenance_evidence":
        remove_refresh_required_evidence(data, "sample_provenance=manual-current-agent-recorded-output")
        return
    if mutation == "remove_startup_runtime_evidence":
        remove_refresh_required_evidence(data, "portable_live_sample_startup_runtimes")
        return
    if mutation == "duplicate_step_id":
        steps = data.get("steps")
        if not isinstance(steps, list) or not steps:
            raise ValueError("live sample refresh regression baseline steps must be a non-empty list")
        steps.append(copy.deepcopy(steps[0]))
        return
    if mutation == "remove_freshness_metadata_step":
        steps = data.get("steps")
        if not isinstance(steps, list):
            raise ValueError("live sample refresh regression baseline steps must be a list")
        data["steps"] = [
            item
            for item in steps
            if not (isinstance(item, dict) and item.get("id") == "update-freshness-metadata")
        ]
        return
    raise ValueError(f"unknown live sample refresh regression mutation: {mutation}")


def validate_live_sample_refresh_regressions() -> dict[str, str]:
    base_data = json.loads(read_text(ROOT / "tests/live-sample-refresh-checklist.json"))
    regressions = json.loads(read_text(ROOT / "tests/live-sample-refresh-regressions.json"))
    if not isinstance(base_data, dict):
        fail("live sample refresh regression baseline must be an object")
    if not isinstance(regressions, list) or not regressions:
        fail("tests/live-sample-refresh-regressions.json must contain a non-empty list")

    seen_names: set[str] = set()
    seen_mutations: set[str] = set()
    seen_command_targets: set[str] = set()
    seen_evidence_targets: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        if not isinstance(regression, dict):
            fail(f"live sample refresh regression {index} must be an object")
        validate_object_keys(
            f"live sample refresh regression {index}",
            regression,
            LIVE_SAMPLE_REFRESH_REGRESSION_KEYS,
            LIVE_SAMPLE_REFRESH_REGRESSION_OPTIONAL_KEYS,
        )
        name = regression.get("name")
        mutation = regression.get("mutation")
        expected_error = regression.get("expected_error")
        target_command = regression.get("target_command")
        target_evidence = regression.get("target_evidence")
        if not isinstance(name, str) or not name:
            fail(f"live sample refresh regression {index} must include a non-empty name")
        if name in seen_names:
            fail(f"duplicate live sample refresh regression name: {name!r}")
        if not isinstance(mutation, str) or mutation not in LIVE_SAMPLE_REFRESH_REGRESSION_MUTATIONS:
            fail(f"live sample refresh regression {name!r} must reference a known mutation")
        if not isinstance(expected_error, str) or not expected_error:
            fail(f"live sample refresh regression {name!r} must include a non-empty expected_error")

        command_target: str | None = None
        evidence_target: str | None = None
        if mutation == "remove_required_command":
            if not isinstance(target_command, str) or target_command not in LIVE_SAMPLE_REFRESH_REQUIRED_COMMANDS:
                fail(f"live sample refresh regression {name!r} needs a known target_command")
            command_target = target_command
        elif target_command is not None:
            fail(f"live sample refresh regression {name!r} must not include target_command")
        elif mutation == "remove_validate_package_command":
            command_target = r"python .\scripts\validate_package.py"
        elif mutation == "remove_sync_installed_command":
            command_target = r"python .\scripts\sync_installed.py"

        if mutation == "remove_required_evidence":
            if not isinstance(target_evidence, str) or target_evidence not in LIVE_SAMPLE_REFRESH_REQUIRED_EVIDENCE:
                fail(f"live sample refresh regression {name!r} needs a known target_evidence")
            evidence_target = target_evidence
        elif target_evidence is not None:
            fail(f"live sample refresh regression {name!r} must not include target_evidence")
        elif mutation == "remove_provenance_evidence":
            evidence_target = "sample_provenance=manual-current-agent-recorded-output"
        elif mutation == "remove_startup_runtime_evidence":
            evidence_target = "portable_live_sample_startup_runtimes"

        mutated_data = copy.deepcopy(base_data)
        try:
            apply_live_sample_refresh_checklist_regression_mutation(
                mutated_data,
                mutation,
                target_command=command_target,
                target_evidence=evidence_target,
            )
            check_live_sample_refresh_checklist_data(mutated_data)
        except ValueError as error:
            actual_error = str(error)
            if expected_error not in actual_error:
                fail(
                    f"live sample refresh regression {name!r} expected error {expected_error!r}, "
                    f"got {actual_error!r}"
                )
        else:
            fail(f"live sample refresh regression {name!r} should fail validation")
        seen_names.add(name)
        seen_mutations.add(mutation)
        if command_target is not None:
            seen_command_targets.add(command_target)
        if evidence_target is not None:
            seen_evidence_targets.add(evidence_target)

    missing_mutations = sorted(LIVE_SAMPLE_REFRESH_REGRESSION_MUTATIONS - seen_mutations)
    if missing_mutations:
        fail("live sample refresh regressions missing mutations: " + ", ".join(missing_mutations))
    missing_command_targets = sorted(LIVE_SAMPLE_REFRESH_REQUIRED_COMMANDS - seen_command_targets)
    if missing_command_targets:
        fail("live sample refresh regressions missing command targets: " + ", ".join(missing_command_targets))
    missing_evidence_targets = sorted(LIVE_SAMPLE_REFRESH_REQUIRED_EVIDENCE - seen_evidence_targets)
    if missing_evidence_targets:
        fail("live sample refresh regressions missing evidence targets: " + ", ".join(missing_evidence_targets))

    return {
        "live_sample_refresh_regression_commands": format_set(seen_command_targets),
        "live_sample_refresh_regression_evidence": format_set(seen_evidence_targets),
        "live_sample_refresh_checklist_regressions": str(len(regressions)),
    }


def validate_text_health() -> None:
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file():
            continue
        if path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        text = read_text(path)
        pattern = find_mojibake_pattern(text)
        if pattern is not None:
            fail(f"possible mojibake {pattern!r} in {path.relative_to(ROOT)}")
        if PLACEHOLDER_RE.search(text):
            fail(f"placeholder TODO remains in {path.relative_to(ROOT)}")


def main() -> int:
    summary: dict[str, str] = {}
    try:
        validation_date, validation_date_source = resolve_live_sample_validation_date(os.environ)
    except ValueError as error:
        fail(str(error))
    validate_required_files()
    validate_ascii_only_files()
    summary.update(validate_skill_context_budget())
    validate_referenced_resources()
    summary.update(validate_reference_navigation())
    validate_skill_frontmatter()
    summary.update(validate_alias_contracts())
    summary.update(validate_alias_regressions())
    summary.update(validate_agent_entries())
    summary.update(validate_runtime_entry_regressions())
    summary.update(validate_agent_compatibility_reference())
    summary.update(validate_agent_compatibility_regressions())
    summary.update(validate_external_agent_startup_contracts())
    summary.update(validate_external_agent_startup_regressions())
    summary.update(validate_changelog_entries())
    summary.update(validate_changelog_regressions())
    summary.update(validate_package_manifest_regressions())
    summary.update(validate_validation_date_override_regressions())
    summary.update(validate_invocation_fixtures())
    summary.update(validate_invocation_regressions())
    summary.update(validate_chinese_forward_evaluations())
    summary.update(validate_chinese_forward_regressions())
    summary.update(validate_chinese_live_output_samples(validation_date))
    summary["live_sample_validation_date"] = validation_date.isoformat()
    summary["live_sample_validation_date_source"] = validation_date_source
    summary.update(validate_chinese_live_regressions())
    summary.update(validate_portable_live_output_samples(validation_date))
    summary.update(validate_portable_live_regressions())
    summary.update(validate_live_sample_refresh_checklist())
    summary.update(validate_live_sample_refresh_regressions())
    summary.update(validate_mojibake_regressions())
    summary.update(validate_public_doc_regressions(set(summary)))
    summary.update(validate_docs_and_tests(set(summary)))
    validate_text_health()
    print("validation coverage: " + "; ".join(f"{key}={value}" for key, value in summary.items()))
    print("prompt-optimizer package validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
