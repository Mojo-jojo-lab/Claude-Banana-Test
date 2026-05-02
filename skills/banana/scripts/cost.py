#!/usr/bin/env python3
"""Show API usage and cost estimate."""

import json
import time
from pathlib import Path

COST_LOG_PATH = Path.home() / ".banana" / "cost_log.json"

# Imagen 3 pricing (approximate, per image)
COST_PER_IMAGE = {
    "512x512": 0.02,
    "1024x1024": 0.04,
    "1024x1792": 0.06,
    "1792x1024": 0.06,
}
DEFAULT_COST = 0.04


def main():
    if not COST_LOG_PATH.exists():
        print("No usage recorded yet.")
        return

    with open(COST_LOG_PATH) as f:
        log = json.load(f)

    if not log:
        print("No usage recorded yet.")
        return

    now = time.time()
    session_cutoff = now - 3600  # last hour = "session"
    session = [e for e in log if e["ts"] >= session_cutoff]

    total_cost = sum(COST_PER_IMAGE.get(e.get("size", ""), DEFAULT_COST) for e in log)
    session_cost = sum(COST_PER_IMAGE.get(e.get("size", ""), DEFAULT_COST) for e in session)

    print(f"Total images generated : {len(log)}")
    print(f"Estimated total cost   : ${total_cost:.4f}")
    print(f"Session (last 1h)      : {len(session)} images, ${session_cost:.4f}")
    print()
    print("Last 5 generations:")
    for entry in log[-5:][::-1]:
        ts = time.strftime("%Y-%m-%d %H:%M", time.localtime(entry["ts"]))
        size = entry.get("size", "?")
        prompt = entry.get("prompt", "")[:50]
        cost = COST_PER_IMAGE.get(size, DEFAULT_COST)
        print(f"  [{ts}] {size} ${cost:.2f}  {prompt}")


if __name__ == "__main__":
    main()
