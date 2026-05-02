#!/usr/bin/env python3
"""Manage saved prompt presets."""

import json
import sys
from pathlib import Path

PRESETS_DIR = Path.home() / ".banana" / "presets"


def load_presets():
    PRESETS_DIR.mkdir(parents=True, exist_ok=True)
    presets = {}
    for f in PRESETS_DIR.glob("*.json"):
        try:
            presets[f.stem] = json.loads(f.read_text())["prompt"]
        except Exception:
            pass
    return presets


def save_preset(name, prompt):
    PRESETS_DIR.mkdir(parents=True, exist_ok=True)
    path = PRESETS_DIR / f"{name}.json"
    path.write_text(json.dumps({"prompt": prompt}))
    print(f"Preset '{name}' saved.")


def use_preset(name):
    path = PRESETS_DIR / f"{name}.json"
    if not path.exists():
        print(f"Error: Preset '{name}' not found.", file=sys.stderr)
        sys.exit(1)
    data = json.loads(path.read_text())
    print(data["prompt"])


def delete_preset(name):
    path = PRESETS_DIR / f"{name}.json"
    if not path.exists():
        print(f"Error: Preset '{name}' not found.", file=sys.stderr)
        sys.exit(1)
    path.unlink()
    print(f"Preset '{name}' deleted.")


def list_presets():
    presets = load_presets()
    if not presets:
        print("No presets saved. Use: /banana presets save <name> <prompt>")
        return
    for name, prompt in sorted(presets.items()):
        print(f"  {name}: {prompt[:60]}")


def main():
    args = sys.argv[1:]
    if not args or args[0] == "list":
        list_presets()
    elif args[0] == "save":
        if len(args) < 3:
            print("Usage: presets save <name> <prompt>", file=sys.stderr)
            sys.exit(1)
        save_preset(args[1], " ".join(args[2:]))
    elif args[0] == "use":
        if len(args) < 2:
            print("Usage: presets use <name>", file=sys.stderr)
            sys.exit(1)
        use_preset(args[1])
    elif args[0] == "delete":
        if len(args) < 2:
            print("Usage: presets delete <name>", file=sys.stderr)
            sys.exit(1)
        delete_preset(args[1])
    else:
        print(f"Unknown subcommand: {args[0]}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
