#!/bin/bash
# Entry point for /banana skill.
# Claude Code passes user args as $@.

SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"

subcmd="${1:-help}"
shift || true

case "$subcmd" in
    generate)
        python3 "$SKILL_DIR/scripts/generate.py" "$@"
        ;;
    setup)
        python3 "$SKILL_DIR/scripts/setup.py" "$@"
        ;;
    presets)
        python3 "$SKILL_DIR/scripts/presets.py" "$@"
        ;;
    cost)
        python3 "$SKILL_DIR/scripts/cost.py" "$@"
        ;;
    help|--help|-h)
        cat "$SKILL_DIR/skill.md"
        ;;
    *)
        echo "Unknown subcommand: $subcmd" >&2
        echo "Run: /banana help" >&2
        exit 1
        ;;
esac
