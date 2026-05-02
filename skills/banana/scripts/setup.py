#!/usr/bin/env python3
"""Interactive setup: store Google AI Studio API key."""

import json
import os
import stat
import sys
from pathlib import Path

CONFIG_PATH = Path.home() / ".banana" / "config.json"


def main():
    print("Banana Image Generation — Setup")
    print("Get a free API key at: https://aistudio.google.com/apikey")
    print()

    existing = ""
    if CONFIG_PATH.exists():
        try:
            with open(CONFIG_PATH) as f:
                existing = json.load(f).get("api_key", "")
        except Exception:
            pass

    if existing:
        masked = existing[:4] + "****" + existing[-4:] if len(existing) > 8 else "****"
        print(f"Current key: {masked}")
        ans = input("Replace it? [y/N] ").strip().lower()
        if ans != "y":
            print("Setup cancelled.")
            return

    api_key = input("Paste your Google AI Studio API key: ").strip()
    if not api_key:
        print("Error: No key entered.", file=sys.stderr)
        sys.exit(1)

    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    config = {"api_key": api_key}
    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f)
    os.chmod(CONFIG_PATH, stat.S_IRUSR | stat.S_IWUSR)

    print(f"Key saved to {CONFIG_PATH}")
    print("Run: /banana generate \"your prompt here\"")


if __name__ == "__main__":
    main()
