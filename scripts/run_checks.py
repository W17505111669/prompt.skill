#!/usr/bin/env python3
"""Run the prompt-optimizer release validation gates."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def find_skill_creator_validator() -> Path | None:
    candidates: list[Path] = []
    codex_home = os.environ.get("CODEX_HOME")
    if codex_home:
        candidates.append(Path(codex_home) / "skills" / ".system" / "skill-creator" / "scripts" / "quick_validate.py")

    user_profile = os.environ.get("USERPROFILE")
    if user_profile:
        candidates.append(Path(user_profile) / ".codex" / "skills" / ".system" / "skill-creator" / "scripts" / "quick_validate.py")

    candidates.append(Path.home() / ".codex" / "skills" / ".system" / "skill-creator" / "scripts" / "quick_validate.py")

    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def run_gate(label: str, command: list[str]) -> None:
    print(f"==> {label}", flush=True)
    print(" ".join(command), flush=True)
    result = subprocess.run(command, cwd=ROOT)
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run prompt-optimizer validation gates.")
    parser.add_argument(
        "--allow-missing-skill-validator",
        action="store_true",
        help="Pass package validation even if the Codex skill-creator quick_validate.py script is unavailable.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    run_gate("package validation", [sys.executable, str(ROOT / "scripts" / "validate_package.py")])

    validator = find_skill_creator_validator()
    if validator is None:
        message = "Codex skill-creator quick_validate.py was not found."
        if args.allow_missing_skill_validator:
            print(f"SKIP: {message}")
            return 0
        print(f"FAIL: {message}")
        return 1

    for label, path in [
        ("main skill validation", ROOT),
        ("po alias validation", ROOT / "aliases" / "po"),
        ("opt alias validation", ROOT / "aliases" / "opt"),
    ]:
        run_gate(label, [sys.executable, str(validator), str(path)])

    print("prompt-optimizer release checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
