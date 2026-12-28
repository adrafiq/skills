#!/usr/bin/env python3
"""Install the Obsidian project workflow skills from this checkout."""

import argparse
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


SOURCE = Path(__file__).resolve().parent / "skills"
SKILLS = (
    "obsidian-frame",
    "obsidian-research",
    "obsidian-design",
    "obsidian-ticket",
    "obsidian-validate",
)
CLIENTS = ("codex", "claude", "opencode")


def destinations(client, project):
    root = project if project else Path.home()
    paths = {
        "codex": root / ".agents/skills",
        "claude": root / ".claude/skills",
        "opencode": root / (".opencode/skills" if project else ".config/opencode/skills"),
    }
    return paths.values() if client == "all" else [paths[client]]


def contents(directory):
    """Compare the small package by relative path and file bytes."""
    files = {}
    for item in directory.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"Unexpected symlink in skill: {item}")
        if item.is_file():
            files[item.relative_to(directory)] = item.read_bytes()
    return files


def plan(roots):
    pending = []
    for name in SKILLS:
        source = SOURCE / name
        expected = contents(source)
        if Path("SKILL.md") not in expected:
            raise ValueError(f"Missing skill in package: {name}")
        if name == "obsidian-research" and Path("references/research.md") not in expected:
            raise ValueError("Missing bundled research instructions")
        for root in roots:
            target = root / name
            if not target.exists() and not target.is_symlink():
                pending.append((source, target))
            elif target.is_dir() and contents(target) == expected:
                print(f"Already installed: {target}")
            else:
                raise ValueError(f"Existing skill differs. Review it before installing: {target}")
    return pending


def install(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=target.parent, prefix=".workflow-") as staging:
        staged = Path(staging) / source.name
        shutil.copytree(source, staged)
        if target.exists() or target.is_symlink():
            raise FileExistsError(f"Destination appeared during install: {target}")
        staged.rename(target)
    print(f"Installed: {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=(*CLIENTS, "all"))
    parser.add_argument("--project", type=Path, help="Existing project root for a local install")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing")
    args = parser.parse_args()
    if args.project is not None and not args.project.is_dir():
        parser.error("--project must point to an existing directory")
    try:
        pending = plan(destinations(args.client, args.project))
        for source, target in pending:
            if args.dry_run:
                print(f"Would install: {target}")
            else:
                install(source, target)
    except (OSError, ValueError) as error:
        print(f"Install stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
