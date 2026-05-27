#!/usr/bin/env python3
"""Install the comsol-opto-simulation skill into a Codex/OpenAI-style project."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "comsol-opto-simulation"
SOURCE_SKILL = REPO_ROOT / "skills" / SKILL_NAME
IGNORED_COPY_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv", "env", "vendor", "output", "tmp_test_sweep"}
IGNORED_COPY_SUFFIXES = {".pyc", ".pyo", ".log", ".mph", ".mphbin", ".mphlock"}


def ensure_inside(path: Path, parent: Path) -> None:
    resolved = path.resolve()
    resolved_parent = parent.resolve()
    if resolved != resolved_parent and resolved_parent not in resolved.parents:
        raise SystemExit(f"Refusing to write outside target skills directory: {resolved}")


def copy_ignore(directory: str, names: list[str]) -> set[str]:
    ignored: set[str] = set()
    for name in names:
        path = Path(directory) / name
        if path.is_dir() and name in IGNORED_COPY_DIRS:
            ignored.add(name)
        elif path.is_file() and Path(name).suffix in IGNORED_COPY_SUFFIXES:
            ignored.add(name)
    return ignored


def main() -> int:
    parser = argparse.ArgumentParser(description="Install the comsol-opto-simulation skill.")
    parser.add_argument("--target", default=".", help="Target Codex/OpenAI-style project directory. Default: current directory.")
    parser.add_argument("--force", action="store_true", help="Replace an existing installed skill folder.")
    parser.add_argument("--dry-run", action="store_true", help="Print the destination without copying files.")
    args = parser.parse_args()

    if not (SOURCE_SKILL / "SKILL.md").is_file():
        raise SystemExit(f"Missing source skill: {SOURCE_SKILL}")

    target_root = Path(args.target).expanduser().resolve()
    target_skills = target_root / "skills"
    destination = target_skills / SKILL_NAME
    target_skills.mkdir(parents=True, exist_ok=True)
    ensure_inside(destination, target_skills)

    if args.dry_run:
        print(f"Would install {SKILL_NAME} -> {destination}")
        return 0

    if destination.exists():
        if not args.force:
            raise SystemExit(f"Skill already exists: {destination} (use --force to replace)")
        shutil.rmtree(destination)

    shutil.copytree(SOURCE_SKILL, destination, ignore=copy_ignore)
    print(f"Installed {SKILL_NAME} -> {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
