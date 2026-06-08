#!/usr/bin/env python3
"""Run the prompt-optimizer release validation gates."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "prompt-optimizer"
ALIAS_NAMES = ("po", "opt")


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


def find_codex_skills_dir() -> Path | None:
    candidates: list[Path] = []
    codex_home = os.environ.get("CODEX_HOME")
    if codex_home:
        candidates.append(Path(codex_home) / "skills")

    user_profile = os.environ.get("USERPROFILE")
    if user_profile:
        candidates.append(Path(user_profile) / ".codex" / "skills")

    candidates.append(Path.home() / ".codex" / "skills")

    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    return None


def require_file(path: Path, label: str) -> None:
    if not path.is_file():
        print(f"FAIL: missing {label}: {path}")
        raise SystemExit(1)


def run_gate(label: str, command: list[str], cwd: Path = ROOT) -> None:
    print(f"==> {label}", flush=True)
    print(" ".join(command), flush=True)
    result = subprocess.run(command, cwd=cwd)
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def run_package_validation(root: Path, label: str) -> None:
    validate_script = root / "scripts" / "validate_package.py"
    require_file(validate_script, f"{label} package validator")
    run_gate(f"{label} package validation", [sys.executable, str(validate_script)], cwd=root)


def run_skill_validations(root: Path, validator: Path, label: str) -> None:
    for gate_label, path in [
        (f"{label} main skill validation", root),
        (f"{label} po alias validation", root / "aliases" / "po"),
        (f"{label} opt alias validation", root / "aliases" / "opt"),
    ]:
        require_file(path / "SKILL.md", gate_label)
        run_gate(gate_label, [sys.executable, str(validator), str(path)], cwd=root)


def run_installed_validations(skills_dir: Path, validator: Path | None, allow_missing_validator: bool) -> None:
    installed_root = skills_dir / SKILL_NAME
    require_file(installed_root / "SKILL.md", "installed prompt-optimizer skill")
    run_package_validation(installed_root, "installed")

    if validator is None:
        if allow_missing_validator:
            print("SKIP: installed quick_validate.py checks because the Codex skill-creator validator was not found.")
            return
        print("FAIL: Codex skill-creator quick_validate.py was not found.")
        raise SystemExit(1)

    run_skill_validations(installed_root, validator, "installed")
    for alias in ALIAS_NAMES:
        alias_root = skills_dir / alias
        require_file(alias_root / "SKILL.md", f"installed standalone {alias} alias")
        run_gate(
            f"installed standalone {alias} alias validation",
            [sys.executable, str(validator), str(alias_root)],
            cwd=skills_dir,
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run prompt-optimizer validation gates.")
    parser.add_argument(
        "--allow-missing-skill-validator",
        action="store_true",
        help="Pass package validation even if the Codex skill-creator quick_validate.py script is unavailable.",
    )
    parser.add_argument(
        "--include-installed",
        action="store_true",
        help="Also validate the installed Codex skill and standalone alias copies.",
    )
    parser.add_argument(
        "--installed-skills-dir",
        type=Path,
        help="Override the Codex skills directory used with --include-installed.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    run_package_validation(ROOT, "source")

    validator = find_skill_creator_validator()
    if validator is None:
        message = "Codex skill-creator quick_validate.py was not found."
        if not args.allow_missing_skill_validator:
            print(f"FAIL: {message}")
            return 1
        print(f"SKIP: {message}")
    else:
        run_skill_validations(ROOT, validator, "source")

    if args.include_installed:
        skills_dir = args.installed_skills_dir
        if skills_dir is None:
            skills_dir = find_codex_skills_dir()
        if skills_dir is None:
            print("FAIL: Codex skills directory was not found.")
            return 1
        run_installed_validations(skills_dir, validator, args.allow_missing_skill_validator)

    print("prompt-optimizer release checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
