#!/usr/bin/env python3
"""Validate that the banana skill is correctly installed."""

import sys
from pathlib import Path

SKILL_DIR = Path.home() / ".claude" / "skills" / "banana"
REQUIRED_FILES = [
    "skill.md",
    "scripts/generate.py",
    "scripts/setup.py",
    "scripts/presets.py",
    "scripts/cost.py",
]

ok = True
for rel in REQUIRED_FILES:
    path = SKILL_DIR / rel
    if path.exists():
        print(f"  [OK] {rel}")
    else:
        print(f"  [MISSING] {rel}", file=sys.stderr)
        ok = False

config = Path.home() / ".banana" / "config.json"
if config.exists():
    print(f"  [OK] API key configured (~/.banana/config.json)")
else:
    print(f"  [WARN] API key not yet configured — run: /banana setup")

if not ok:
    print("\nValidation failed. Re-run install.sh.", file=sys.stderr)
    sys.exit(1)

print("\nValidation passed.")
