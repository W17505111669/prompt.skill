#!/usr/bin/env python3
"""Validate the prompt-optimizer package beyond basic Codex Skill checks."""

from __future__ import annotations

import json
import re
import sys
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
    "tests/prompt-quality-tests.md",
    "README.md",
    "README.zh-CN.md",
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

MOJIBAKE_PATTERNS = [
    "\ufffd",
    "\u9359",
    "\u9239",
    "\u951b",
    "\u7b09",
]
FRONTMATTER_RE = re.compile(r"\A---\r?\n(?P<body>.*?)\r?\n---\r?\n", re.DOTALL)
PLACEHOLDER_RE = re.compile(r"\[" + "TODO" + r"\]|" + "TODO" + r":")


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


def validate_required_files() -> None:
    missing = [rel for rel in REQUIRED_FILES if not (ROOT / rel).exists()]
    if missing:
        fail("missing required files: " + ", ".join(missing))


def validate_referenced_resources() -> None:
    skill_text = read_text(ROOT / "SKILL.md")
    missing = [rel for rel in REQUIRED_REFERENCED_RESOURCES if not (ROOT / rel).is_file()]
    if missing:
        fail("missing referenced resources: " + ", ".join(missing))
    unlinked = [rel for rel in REQUIRED_REFERENCED_RESOURCES if rel not in skill_text]
    if unlinked:
        fail("referenced resources are not linked from SKILL.md: " + ", ".join(unlinked))


def validate_skill_frontmatter() -> None:
    skill = parse_frontmatter(ROOT / "SKILL.md")
    if set(skill) != {"name", "description"}:
        fail("SKILL.md frontmatter must contain only name and description")
    if skill["name"] != "prompt-optimizer":
        fail("SKILL.md name must be prompt-optimizer")
    if len(skill["description"]) > 1024:
        fail("SKILL.md description exceeds 1024 characters")
    for alias, expected in [("aliases/po/SKILL.md", "po"), ("aliases/opt/SKILL.md", "opt")]:
        data = parse_frontmatter(ROOT / alias)
        if data.get("name") != expected:
            fail(f"{alias} name must be {expected}")
        assert_contains(ROOT / alias, ["prompt-optimizer", "# Execution Result", "compact", "prompt-only"])


def validate_agent_entries() -> None:
    assert_contains(ROOT / "AGENTS.md", ["SKILL.md", "references/agent-compatibility.md"])
    assert_contains(ROOT / "CLAUDE.md", ["@SKILL.md", "@references/agent-compatibility.md"])

    assert_contains(
        ROOT / "agents/openai.yaml",
        [
            "interface:",
            'display_name: "Prompt Optimizer"',
            'short_description: "Cross-agent prompt optimization and execution."',
            'default_prompt: "Use $prompt-optimizer to optimize and execute this rough request."',
            "policy:",
            "allow_implicit_invocation: true",
        ],
    )
    assert_contains(
        ROOT / "aliases/po/agents/openai.yaml",
        [
            'display_name: "PO"',
            'short_description: "Short alias for Prompt Optimizer."',
            'default_prompt: "Use $po to optimize and execute this rough request."',
            "allow_implicit_invocation: true",
        ],
    )
    assert_contains(
        ROOT / "aliases/opt/agents/openai.yaml",
        [
            'display_name: "Prompt Opt"',
            'short_description: "Alias for optimize-then-execute prompting."',
            'default_prompt: "Use $opt to optimize and execute this rough request."',
            "allow_implicit_invocation: true",
        ],
    )

    cursor_rule = ROOT / ".cursor/rules/prompt-optimizer.mdc"
    cursor_text = read_text(cursor_rule)
    if "description:" not in cursor_text or "alwaysApply:" not in cursor_text:
        fail(".cursor/rules/prompt-optimizer.mdc must include description and alwaysApply frontmatter")

    data = json.loads(read_text(ROOT / "opencode.json"))
    instructions = data.get("instructions")
    if not isinstance(instructions, list):
        fail("opencode.json instructions must be a list")
    missing = [item for item in REQUIRED_OPENCODE_INSTRUCTIONS if item not in instructions]
    if missing:
        fail("opencode.json missing instructions: " + ", ".join(missing))


def validate_docs_and_tests() -> None:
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


def validate_text_health() -> None:
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file():
            continue
        if path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        text = read_text(path)
        for pattern in MOJIBAKE_PATTERNS:
            if pattern in text:
                fail(f"possible mojibake {pattern!r} in {path.relative_to(ROOT)}")
        if PLACEHOLDER_RE.search(text):
            fail(f"placeholder TODO remains in {path.relative_to(ROOT)}")


def main() -> int:
    validate_required_files()
    validate_referenced_resources()
    validate_skill_frontmatter()
    validate_agent_entries()
    validate_docs_and_tests()
    validate_text_health()
    print("prompt-optimizer package validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
