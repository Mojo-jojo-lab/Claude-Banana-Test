#!/usr/bin/env python3
"""Configure MCP server for banana skill (called by install.sh --with-mcp)."""

import argparse
import json
import os
import sys
from pathlib import Path

CLAUDE_SETTINGS = Path.home() / ".claude" / "settings.json"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--key", required=True, help="Google AI Studio API key")
    args = parser.parse_args()

    settings = {}
    if CLAUDE_SETTINGS.exists():
        try:
            with open(CLAUDE_SETTINGS) as f:
                settings = json.load(f)
        except Exception:
            pass

    settings.setdefault("mcpServers", {})
    settings["mcpServers"]["banana-imagen"] = {
        "command": "python3",
        "args": [str(Path.home() / ".claude" / "skills" / "banana" / "scripts" / "generate.py")],
        "env": {"GOOGLE_API_KEY": args.key},
    }

    CLAUDE_SETTINGS.parent.mkdir(parents=True, exist_ok=True)
    with open(CLAUDE_SETTINGS, "w") as f:
        json.dump(settings, f, indent=2)

    print(f"MCP server configured in {CLAUDE_SETTINGS}")


if __name__ == "__main__":
    main()
