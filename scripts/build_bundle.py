#!/usr/bin/env python3

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OUTPUT = DIST / "GDD_BUNDLE.md"


def parse_args():
    parser = argparse.ArgumentParser(description="Build the modular GDD bundle.")
    parser.add_argument(
        "--scope",
        choices=("all", "mechanics", "lore", "world", "data"),
        default="all",
        help="Select the documentation scope to bundle.",
    )
    return parser.parse_args()


def is_in_scope(path, scope):
    relative = path.relative_to(ROOT).as_posix()
    if scope == "all":
        return True
    if scope == "mechanics":
        return relative.startswith("docs/mechanics/")
    if scope == "lore":
        return relative.startswith("docs/lore/")
    if scope == "world":
        return relative.startswith("docs/world/")
    if scope == "data":
        return relative.startswith("data/")
    return False


def source_files(scope):
    candidates = []
    for path in (ROOT / "AGENTS.md",):
        if scope == "all" and path.is_file():
            candidates.append(path)

    for base in (ROOT / "docs", ROOT / "data"):
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if not path.is_file():
                continue
            if path.suffix not in (".md", ".json"):
                continue
            relative = path.relative_to(ROOT).as_posix()
            if any(part in (".obsidian", ".git", "dist") for part in path.parts):
                continue
            if is_in_scope(path, scope):
                candidates.append(path)

    return sorted(set(candidates), key=lambda path: path.relative_to(ROOT).as_posix())


def line_count(path):
    return len(path.read_text(encoding="utf-8").splitlines())


def main():
    args = parse_args()
    files = source_files(args.scope)
    DIST.mkdir(parents=True, exist_ok=True)

    lines = [
        "# GDD Bundle",
        "",
        f"Scope: `{args.scope}`",
        "",
        "## Содержание",
        "",
    ]
    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        lines.append(f"- [{relative}](#file-{relative.lower().replace('/', '-').replace('.', '-').replace('_', '-')}) — {line_count(path)} строк")

    lines.extend(["", "---", ""])
    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        lines.append(f"<!-- FILE: {relative} -->")
        lines.append(f"## FILE: {relative}")
        lines.append("")
        text = path.read_text(encoding="utf-8").rstrip()
        if path.suffix == ".json":
            json.loads(text)
            lines.append("```json")
            lines.append(text)
            lines.append("```")
        else:
            lines.append(text)
        lines.extend(["", "---", ""])

    OUTPUT.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Created {OUTPUT.relative_to(ROOT)} with {len(files)} files.")


if __name__ == "__main__":
    main()
