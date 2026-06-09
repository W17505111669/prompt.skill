#!/usr/bin/env python3
"""Run the prompt-optimizer release validation gates."""

from __future__ import annotations

import argparse
import copy
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "prompt-optimizer"
ALIAS_NAMES = ("po", "opt")
PACKAGE_MANIFEST_REGRESSION_KEYS = {"name", "mutation", "expected_error"}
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


def run_captured(command: list[str], cwd: Path = ROOT) -> subprocess.CompletedProcess[str]:
    print(" ".join(command), flush=True)
    result = subprocess.run(command, cwd=cwd, text=True, capture_output=True)
    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)
    return result


def run_sync_smoke_test() -> None:
    print("==> sync script smoke test", flush=True)
    sync_script = ROOT / "scripts" / "sync_installed.py"
    require_file(sync_script, "sync script")

    with tempfile.TemporaryDirectory(prefix="prompt-optimizer-sync-") as tmp:
        skills_dir = Path(tmp) / "skills"
        skills_dir.mkdir()

        dry_run = run_captured([sys.executable, str(sync_script), "--skills-dir", str(skills_dir), "--dry-run"])
        if dry_run.returncode != 0:
            raise SystemExit(dry_run.returncode)
        if any(skills_dir.iterdir()):
            print("FAIL: sync dry-run wrote files into the temporary skills directory")
            raise SystemExit(1)

        sync = run_captured([sys.executable, str(sync_script), "--skills-dir", str(skills_dir)])
        if sync.returncode != 0:
            raise SystemExit(sync.returncode)
        for rel in [
            f"{SKILL_NAME}/SKILL.md",
            "po/SKILL.md",
            "opt/SKILL.md",
        ]:
            require_file(skills_dir / rel, f"synced {rel}")

        stale_file = skills_dir / SKILL_NAME / "stale-target-file.txt"
        stale_file.write_text("stale", encoding="utf-8")
        stale_check = run_captured(
            [sys.executable, str(sync_script), "--skills-dir", str(skills_dir), "--check-stale", "--dry-run"]
        )
        if stale_check.returncode == 0:
            print("FAIL: stale-file check should fail when an extra target file exists")
            raise SystemExit(1)
        if "stale-target-file.txt" not in stale_check.stdout:
            print("FAIL: stale-file check did not report the expected target file")
            raise SystemExit(1)


def validate_manifest_regression_schema(regression: object, index: int, seen_names: set[str]) -> tuple[str, str, str]:
    if not isinstance(regression, dict):
        print(f"FAIL: package manifest regression {index} must be an object")
        raise SystemExit(1)
    keys = set(regression)
    missing = sorted(PACKAGE_MANIFEST_REGRESSION_KEYS - keys)
    unexpected = sorted(keys - PACKAGE_MANIFEST_REGRESSION_KEYS)
    if missing:
        print(f"FAIL: package manifest regression {index} missing required key {missing[0]!r}")
        raise SystemExit(1)
    if unexpected:
        print(f"FAIL: package manifest regression {index} has unexpected key {unexpected[0]!r}")
        raise SystemExit(1)
    name = regression["name"]
    mutation = regression["mutation"]
    expected_error = regression["expected_error"]
    if not isinstance(name, str) or not name:
        print(f"FAIL: package manifest regression {index} must include a non-empty name")
        raise SystemExit(1)
    if name in seen_names:
        print(f"FAIL: duplicate package manifest regression name: {name!r}")
        raise SystemExit(1)
    if not isinstance(mutation, str) or mutation not in PACKAGE_MANIFEST_REGRESSION_MUTATIONS:
        print(f"FAIL: package manifest regression {name!r} must reference a known mutation")
        raise SystemExit(1)
    if not isinstance(expected_error, str) or not expected_error:
        print(f"FAIL: package manifest regression {name!r} must include a non-empty expected_error")
        raise SystemExit(1)
    seen_names.add(name)
    return name, mutation, expected_error


def manifest_files(manifest: dict[str, object]) -> list[dict[str, object]]:
    files = manifest.get("files")
    if not isinstance(files, list) or not files or not all(isinstance(entry, dict) for entry in files):
        print("FAIL: package manifest regression baseline files must be a non-empty object list")
        raise SystemExit(1)
    return files


def apply_manifest_regression_mutation(manifest: dict[str, object], mutation: str) -> None:
    files = manifest_files(manifest)
    first_entry = files[0]
    if mutation == "duplicate_path":
        files.append(copy.deepcopy(first_entry))
        manifest["file_count"] = len(files)
    elif mutation == "mismatch_file_count":
        file_count = manifest.get("file_count")
        if not isinstance(file_count, int):
            print("FAIL: package manifest regression baseline file_count must be an integer")
            raise SystemExit(1)
        manifest["file_count"] = file_count + 1
    elif mutation == "mismatch_size":
        size = first_entry.get("size")
        if not isinstance(size, int):
            print("FAIL: package manifest regression baseline size must be an integer")
            raise SystemExit(1)
        first_entry["size"] = size + 1
    elif mutation == "missing_entry_hash":
        first_entry.pop("sha256", None)
    elif mutation == "unsafe_path":
        first_entry["path"] = f"{SKILL_NAME}/../unsafe.txt"
    elif mutation == "wrong_format":
        manifest["format"] = "zip"
    elif mutation == "wrong_hash":
        first_entry["sha256"] = "0" * 64
    elif mutation == "wrong_name":
        manifest["name"] = "promptoptimizer"
    else:
        print(f"FAIL: unknown package manifest regression mutation: {mutation}")
        raise SystemExit(1)


def run_package_manifest_regressions(build_script: Path, archive_path: Path, manifest_path: Path, tmp_root: Path) -> None:
    print("==> package manifest regression fixtures", flush=True)
    regressions_path = ROOT / "tests" / "package-manifest-regressions.json"
    require_file(regressions_path, "package manifest regression fixtures")
    base_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(base_manifest, dict):
        print("FAIL: package manifest regression baseline must be an object")
        raise SystemExit(1)
    regressions = json.loads(regressions_path.read_text(encoding="utf-8"))
    if not isinstance(regressions, list) or not regressions:
        print("FAIL: package manifest regression fixtures must be a non-empty list")
        raise SystemExit(1)

    seen_names: set[str] = set()
    for index, regression in enumerate(regressions, start=1):
        name, mutation, expected_error = validate_manifest_regression_schema(regression, index, seen_names)
        mutated_manifest = copy.deepcopy(base_manifest)
        apply_manifest_regression_mutation(mutated_manifest, mutation)
        mutated_manifest_path = tmp_root / f"package-manifest-regression-{index}.json"
        mutated_manifest_path.write_text(json.dumps(mutated_manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        result = run_captured(
            [
                sys.executable,
                str(build_script),
                "--output",
                str(archive_path),
                "--manifest",
                str(mutated_manifest_path),
                "--verify-only",
            ]
        )
        combined_output = result.stdout + result.stderr
        if result.returncode == 0:
            print(f"FAIL: package manifest regression {name!r} should fail verification")
            raise SystemExit(1)
        if expected_error not in combined_output:
            print(
                f"FAIL: package manifest regression {name!r} expected error "
                f"{expected_error!r}, got {combined_output!r}"
            )
            raise SystemExit(1)


def run_package_smoke_test() -> None:
    print("==> package archive smoke test", flush=True)
    build_script = ROOT / "scripts" / "build_package.py"
    require_file(build_script, "package build script")

    with tempfile.TemporaryDirectory(prefix="prompt-optimizer-package-") as tmp:
        tmp_root = Path(tmp)
        archive_path = tmp_root / "prompt-optimizer.zip"
        manifest_path = tmp_root / "package-manifest.json"
        result = run_captured(
            [
                sys.executable,
                str(build_script),
                "--output",
                str(archive_path),
                "--manifest",
                str(manifest_path),
                "--check",
            ]
        )
        if result.returncode != 0:
            raise SystemExit(result.returncode)
        require_file(archive_path, "release archive")
        require_file(manifest_path, "release manifest")
        run_package_manifest_regressions(build_script, archive_path, manifest_path, tmp_root)

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        files = manifest.get("files")
        if not isinstance(files, list) or len(files) < 30:
            print("FAIL: release manifest has too few files")
            raise SystemExit(1)
        paths = {entry.get("path") for entry in files if isinstance(entry, dict)}
        for required in [
            f"{SKILL_NAME}/SKILL.md",
            f"{SKILL_NAME}/scripts/build_package.py",
            f"{SKILL_NAME}/scripts/sync_installed.py",
            f"{SKILL_NAME}/aliases/po/SKILL.md",
            f"{SKILL_NAME}/aliases/opt/SKILL.md",
        ]:
            if required not in paths:
                print(f"FAIL: release manifest missing {required}")
                raise SystemExit(1)

        extract_dir = tmp_root / "extracted"
        with zipfile.ZipFile(archive_path, "r") as archive:
            archive.extractall(extract_dir)
        extracted_root = extract_dir / SKILL_NAME
        require_file(extracted_root / "SKILL.md", "extracted main skill")
        if (extracted_root / "dist").exists():
            print("FAIL: release archive must not contain dist/")
            raise SystemExit(1)
        extracted_validation = run_captured(
            [sys.executable, str(extracted_root / "scripts" / "validate_package.py")],
            cwd=extracted_root,
        )
        if extracted_validation.returncode != 0:
            raise SystemExit(extracted_validation.returncode)

        installed_skills_dir = tmp_root / "installed-skills"
        installed_skills_dir.mkdir()
        extracted_sync = run_captured(
            [
                sys.executable,
                str(extracted_root / "scripts" / "sync_installed.py"),
                "--skills-dir",
                str(installed_skills_dir),
            ],
            cwd=extracted_root,
        )
        if extracted_sync.returncode != 0:
            raise SystemExit(extracted_sync.returncode)
        installed_root = installed_skills_dir / SKILL_NAME
        for rel in [
            f"{SKILL_NAME}/SKILL.md",
            "po/SKILL.md",
            "opt/SKILL.md",
        ]:
            require_file(installed_skills_dir / rel, f"archive-installed {rel}")
        installed_validation = run_captured(
            [sys.executable, str(installed_root / "scripts" / "validate_package.py")],
            cwd=installed_root,
        )
        if installed_validation.returncode != 0:
            raise SystemExit(installed_validation.returncode)
        installed_stale_check = run_captured(
            [
                sys.executable,
                str(extracted_root / "scripts" / "sync_installed.py"),
                "--skills-dir",
                str(installed_skills_dir),
                "--dry-run",
                "--check-stale",
            ],
            cwd=extracted_root,
        )
        if installed_stale_check.returncode != 0:
            raise SystemExit(installed_stale_check.returncode)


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
    run_sync_smoke_test()
    run_package_smoke_test()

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
