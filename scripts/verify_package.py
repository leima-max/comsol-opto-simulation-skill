#!/usr/bin/env python3
"""Verify the standalone comsol-opto-simulation skill package."""

from __future__ import annotations

import json
import re
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "comsol-opto-simulation"
SKILL_DIR = REPO_ROOT / "skills" / SKILL_NAME
FORBIDDEN_ROOT_FILES = {
    "AGENTS.md",
    "AGENT_COORDINATION.md",
    "DEVICE_CONFIG.md",
    "MEMORY.md",
    "PACKAGING_REPORT.md",
    "PROJECT_VARIABLES.md",
    "README_INSTALL.md",
}
FORBIDDEN_DIR_NAMES = {"vendor", "__pycache__", ".pytest_cache", ".venv", "output", "tmp_test_sweep"}
FORBIDDEN_SUFFIXES = {".pyc", ".pyo", ".log", ".mph", ".mphbin", ".mphlock"}


def parse_frontmatter(skill_md: Path) -> tuple[str | None, str | None]:
    text = skill_md.read_text(encoding="utf-8-sig")
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not match:
        return None, None
    frontmatter = match.group(1)
    name = re.search(r"^name:\s*(.+?)\s*$", frontmatter, re.MULTILINE)
    description = re.search(r"^description:\s*(.+?)\s*$", frontmatter, re.MULTILINE)
    return (name.group(1).strip() if name else None, description.group(1).strip() if description else None)


def main() -> int:
    errors: list[str] = []

    for required in ["README.md", "LICENSE", "NOTICE.md", "manifest.json"]:
        if not (REPO_ROOT / required).is_file():
            errors.append(f"Missing root file: {required}")

    for forbidden in sorted(FORBIDDEN_ROOT_FILES):
        if (REPO_ROOT / forbidden).exists():
            errors.append(f"Agent-level root file should not be present: {forbidden}")

    if not SKILL_DIR.is_dir():
        errors.append(f"Missing skill directory: skills/{SKILL_NAME}")
    else:
        skill_md = SKILL_DIR / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"Missing SKILL.md: skills/{SKILL_NAME}")
        else:
            name, description = parse_frontmatter(skill_md)
            if name != SKILL_NAME or not description:
                errors.append(f"Invalid SKILL.md frontmatter: skills/{SKILL_NAME}")
        if not (SKILL_DIR / "agents" / "openai.yaml").is_file():
            errors.append(f"Missing agents/openai.yaml: skills/{SKILL_NAME}")
        for path in SKILL_DIR.rglob("*"):
            if path.is_dir() and path.name in FORBIDDEN_DIR_NAMES:
                errors.append(f"Generated directory should not be committed: {path.relative_to(REPO_ROOT)}")
            if path.is_file() and path.suffix in FORBIDDEN_SUFFIXES:
                errors.append(f"Generated file should not be committed: {path.relative_to(REPO_ROOT)}")

    manifest_path = REPO_ROOT / "manifest.json"
    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            skills = manifest.get("skills", [])
            if [item.get("name") for item in skills] != [SKILL_NAME]:
                errors.append("manifest.json must list exactly comsol-opto-simulation")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid manifest.json: {exc}")

    if errors:
        print("Verification failed:")
        for error in errors:
            print(f" - {error}")
        return 1

    print(f"Verification passed: {REPO_ROOT}")
    print(f"Skill found: {SKILL_NAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
