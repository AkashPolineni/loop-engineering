#!/usr/bin/env python3
"""Mirror .agents/skills (source) into .claude/skills.

Usage: sync_skills.py          update the mirror
       sync_skills.py --check  change nothing; exit 1 if the folders differ
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".agents" / "skills"
DST = ROOT / ".claude" / "skills"


def files(base):
    return {
        p.relative_to(base): p.read_bytes()
        for p in base.rglob("*")
        if p.is_file() and p.name != ".DS_Store"
    }


def main():
    args = sys.argv[1:]
    if args not in ([], ["--check"]):
        sys.exit(__doc__)
    src, dst = files(SRC), files(DST)
    if not src:
        sys.exit(f"No skills found in {SRC}")
    changed = sorted(p for p in src.keys() | dst.keys() if src.get(p) != dst.get(p))
    if not changed:
        print("Skills are in sync.")
        return
    for path in changed:
        print(f"differs: {path}")
    if args:
        sys.exit("Run: python3 scripts/sync_skills.py")
    if DST.exists():
        shutil.rmtree(DST)
    shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns(".DS_Store"))
    print(f"Updated {len(changed)} file(s) in .claude/skills.")


if __name__ == "__main__":
    main()
