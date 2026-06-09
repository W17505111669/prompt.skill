#!/usr/bin/env python3
"""Build a deterministic prompt-optimizer release archive and manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "prompt-optimizer"
MANIFEST_FORMAT = "zip+sha256-manifest"
EXCLUDED_DIR_NAMES = {".git", "reports", "__pycache__", "dist"}
EXCLUDED_SUFFIXES = {".pyc"}
FIXED_ZIP_TIMESTAMP = (2026, 1, 1, 0, 0, 0)
MANIFEST_ENTRY_KEYS = {"path", "size", "sha256"}
HEX_DIGITS = set("0123456789abcdef")


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def should_skip(relative: Path) -> bool:
    if any(part in EXCLUDED_DIR_NAMES for part in relative.parts):
        return True
    return relative.suffix in EXCLUDED_SUFFIXES


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def iter_package_files(extra_excluded: set[Path]) -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        resolved = path.resolve()
        if resolved in extra_excluded:
            continue
        relative = path.relative_to(ROOT)
        if should_skip(relative):
            continue
        files.append(path)
    return sorted(files, key=lambda item: item.relative_to(ROOT).as_posix())


def archive_name(path: Path) -> str:
    return f"{SKILL_NAME}/{path.relative_to(ROOT).as_posix()}"


def build_manifest(files: list[Path]) -> dict[str, object]:
    entries = []
    for path in files:
        data = path.read_bytes()
        entries.append(
            {
                "path": archive_name(path),
                "size": len(data),
                "sha256": sha256_bytes(data),
            }
        )
    return {
        "name": SKILL_NAME,
        "format": MANIFEST_FORMAT,
        "file_count": len(entries),
        "files": entries,
    }


def write_archive(files: list[Path], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            data = path.read_bytes()
            info = zipfile.ZipInfo(archive_name(path), FIXED_ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o644 & 0xFFFF) << 16
            archive.writestr(info, data)


def write_manifest(manifest: dict[str, object], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def is_safe_archive_path(name: str) -> bool:
    return not (name.startswith("/") or "\\" in name or ".." in Path(name).parts)


def check_manifest_data(manifest: object) -> dict[str, dict[str, object]]:
    if not isinstance(manifest, dict):
        fail("manifest must be an object")
    if manifest.get("name") != SKILL_NAME:
        fail(f"manifest name must be {SKILL_NAME!r}")
    if manifest.get("format") != MANIFEST_FORMAT:
        fail(f"manifest format must be {MANIFEST_FORMAT!r}")
    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        fail("manifest files must be a non-empty list")
    file_count = manifest.get("file_count")
    if not isinstance(file_count, int) or isinstance(file_count, bool):
        fail("manifest file_count must be an integer")
    if file_count != len(files):
        fail("manifest file_count does not match files length")

    expected: dict[str, dict[str, object]] = {}
    for index, entry in enumerate(files, start=1):
        if not isinstance(entry, dict):
            fail(f"manifest file entry {index} must be an object")
        keys = set(entry)
        missing = sorted(MANIFEST_ENTRY_KEYS - keys)
        unexpected = sorted(keys - MANIFEST_ENTRY_KEYS)
        if missing:
            fail(f"manifest file entry {index} missing required key {missing[0]!r}")
        if unexpected:
            fail(f"manifest file entry {index} has unexpected key {unexpected[0]!r}")
        path = entry["path"]
        size = entry["size"]
        digest = entry["sha256"]
        if not isinstance(path, str) or not path:
            fail(f"manifest file entry {index} path must be a non-empty string")
        if not path.startswith(f"{SKILL_NAME}/") or not is_safe_archive_path(path):
            fail(f"unsafe manifest path: {path}")
        if path in expected:
            fail(f"manifest contains duplicate path: {path}")
        if not isinstance(size, int) or isinstance(size, bool) or size < 0:
            fail(f"manifest file entry {index} size must be a non-negative integer")
        if not isinstance(digest, str) or len(digest) != 64 or any(char not in HEX_DIGITS for char in digest):
            fail(f"manifest file entry {index} sha256 must be a lowercase hex digest")
        expected[path] = entry
    return expected


def verify_archive(archive_path: Path, manifest_path: Path) -> int:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    expected = check_manifest_data(manifest)
    with zipfile.ZipFile(archive_path, "r") as archive:
        names = sorted(archive.namelist())
        if names != sorted(expected):
            fail("archive file list does not match manifest")
        for name in names:
            if not is_safe_archive_path(name):
                fail(f"unsafe archive path: {name}")
            data = archive.read(name)
            entry = expected[name]
            if len(data) != entry["size"]:
                fail(f"archive size mismatch for {name}")
            if sha256_bytes(data) != entry["sha256"]:
                fail(f"archive hash mismatch for {name}")
    return len(expected)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build a deterministic prompt-optimizer release archive.")
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "dist" / f"{SKILL_NAME}.zip",
        help="Zip archive path. Defaults to dist/prompt-optimizer.zip.",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=ROOT / "dist" / "package-manifest.json",
        help="JSON manifest path. Defaults to dist/package-manifest.json.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify the built archive against the manifest.",
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Verify an existing archive against an existing manifest without rebuilding.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the package plan without writing files.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output = args.output.resolve()
    manifest_path = args.manifest.resolve()
    if args.verify_only:
        if args.dry_run:
            fail("--verify-only cannot be combined with --dry-run")
        file_count = verify_archive(output, manifest_path)
        print(
            "package complete: "
            f"files={file_count} "
            f"output={output} "
            f"manifest={manifest_path} "
            "dry_run=False "
            "verified=True"
        )
        return 0

    extra_excluded = {output, manifest_path}
    files = iter_package_files(extra_excluded)
    manifest = build_manifest(files)

    if not args.dry_run:
        write_archive(files, output)
        write_manifest(manifest, manifest_path)
        if args.check:
            verify_archive(output, manifest_path)

    print(
        "package complete: "
        f"files={manifest['file_count']} "
        f"output={output} "
        f"manifest={manifest_path} "
        f"dry_run={args.dry_run} "
        f"verified={bool(args.check and not args.dry_run)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
