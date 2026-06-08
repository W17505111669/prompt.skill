#!/usr/bin/env python3
"""Synchronize prompt-optimizer into the local Codex skills directory."""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "prompt-optimizer"
ALIAS_NAMES = ("po", "opt")
EXCLUDED_DIR_NAMES = {".git", "reports", "__pycache__", "dist"}
EXCLUDED_SUFFIXES = {".pyc"}


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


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


def is_relative_to(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
    except ValueError:
        return False
    return True


def should_skip(path: Path) -> bool:
    if any(part in EXCLUDED_DIR_NAMES for part in path.parts):
        return True
    return path.suffix in EXCLUDED_SUFFIXES


def iter_copyable_files(source: Path) -> list[Path]:
    return sorted(path for path in source.rglob("*") if path.is_file() and not should_skip(path.relative_to(source)))


def relative_file_set(root: Path) -> set[Path]:
    if not root.is_dir():
        return set()
    return {
        path.relative_to(root)
        for path in root.rglob("*")
        if path.is_file() and not should_skip(path.relative_to(root))
    }


def find_stale_files(source: Path, destination: Path) -> list[Path]:
    source_files = set(path.relative_to(source) for path in iter_copyable_files(source))
    destination_files = relative_file_set(destination)
    return sorted(destination_files - source_files)


def sync_tree(source: Path, destination: Path, dry_run: bool) -> int:
    source = source.resolve()
    destination = destination.resolve()
    if not source.is_dir():
        fail(f"source directory does not exist: {source}")
    if source == destination or is_relative_to(destination, source):
        fail(f"destination must not be inside source: {destination}")

    files = iter_copyable_files(source)
    for source_file in files:
        relative = source_file.relative_to(source)
        target_file = destination / relative
        if dry_run:
            continue
        target_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_file, target_file)
    return len(files)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Sync prompt-optimizer into Codex skills without deleting target extras.")
    parser.add_argument(
        "--skills-dir",
        type=Path,
        help="Codex skills directory. Defaults to CODEX_HOME/skills, USERPROFILE/.codex/skills, or ~/.codex/skills.",
    )
    parser.add_argument(
        "--no-aliases",
        action="store_true",
        help="Only sync the main prompt-optimizer skill, not standalone po/opt aliases.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print planned copy counts without writing files.",
    )
    parser.add_argument(
        "--check-stale",
        action="store_true",
        help="Report destination files that are not present in the source and exit non-zero; never deletes them.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    skills_dir = args.skills_dir or find_codex_skills_dir()
    if skills_dir is None:
        fail("Codex skills directory was not found; pass --skills-dir")

    skills_dir = skills_dir.resolve()
    targets: list[tuple[str, Path, Path]] = [(SKILL_NAME, ROOT, skills_dir / SKILL_NAME)]
    if not args.no_aliases:
        for alias in ALIAS_NAMES:
            targets.append((alias, ROOT / "aliases" / alias, skills_dir / alias))

    total = 0
    stale_total = 0
    for label, source, destination in targets:
        count = sync_tree(source, destination, args.dry_run)
        total += count
        action = "would sync" if args.dry_run else "synced"
        print(f"{action} {label}: {count} files -> {destination}")
        if args.check_stale:
            stale_files = find_stale_files(source, destination)
            stale_total += len(stale_files)
            print(f"stale check {label}: {len(stale_files)} files")
            for relative in stale_files[:20]:
                print(f"stale {label}: {relative.as_posix()}")
            if len(stale_files) > 20:
                print(f"stale {label}: ... {len(stale_files) - 20} more")

    print(f"sync complete: targets={len(targets)} files={total} dry_run={args.dry_run} stale={stale_total}")
    if args.check_stale and stale_total:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
