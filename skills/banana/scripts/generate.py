#!/usr/bin/env python3
"""Generate an image using Google Imagen via the Gemini API."""

import argparse
import base64
import json
import os
import sys
import time
from pathlib import Path

CONFIG_PATH = Path.home() / ".banana" / "config.json"
COST_LOG_PATH = Path.home() / ".banana" / "cost_log.json"

VALID_SIZES = {"512x512", "1024x1024", "1024x1792", "1792x1024"}
STYLE_SUFFIXES = {
    "photorealistic": ", photorealistic, high detail, 8k",
    "watercolor": ", watercolor painting style, soft edges",
    "oil-painting": ", oil painting, textured canvas, artistic",
    "sketch": ", pencil sketch, black and white, hand drawn",
    "anime": ", anime style, vibrant colors, cel shaded",
}


def load_config():
    if not CONFIG_PATH.exists():
        print("Error: API key not configured. Run: /banana setup", file=sys.stderr)
        sys.exit(1)
    with open(CONFIG_PATH) as f:
        return json.load(f)


def log_cost(prompt, size):
    COST_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    log = []
    if COST_LOG_PATH.exists():
        with open(COST_LOG_PATH) as f:
            log = json.load(f)
    log.append({"ts": time.time(), "prompt": prompt[:80], "size": size})
    with open(COST_LOG_PATH, "w") as f:
        json.dump(log, f)


def generate_image(api_key: str, prompt: str, size: str, save_path: str):
    try:
        import urllib.request
        import urllib.error
    except ImportError:
        print("Error: urllib not available", file=sys.stderr)
        sys.exit(1)

    width, height = size.split("x")
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"imagen-3.0-generate-002:predict?key={api_key}"
    )
    payload = {
        "instances": [{"prompt": prompt}],
        "parameters": {
            "sampleCount": 1,
            "aspectRatio": f"{width}:{height}",
        },
    }
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            result = json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        print(f"Error: API request failed ({e.code}): {body}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Error: Network error: {e.reason}", file=sys.stderr)
        sys.exit(1)

    predictions = result.get("predictions", [])
    if not predictions:
        print("Error: No image returned from API.", file=sys.stderr)
        sys.exit(1)

    b64 = predictions[0].get("bytesBase64Encoded", "")
    if not b64:
        print("Error: Empty image data in API response.", file=sys.stderr)
        sys.exit(1)

    image_bytes = base64.b64decode(b64)
    out = Path(save_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(image_bytes)
    return str(out.resolve())


def main():
    parser = argparse.ArgumentParser(description="Generate an image with Imagen")
    parser.add_argument("prompt", help="Text prompt for the image")
    parser.add_argument("--size", default="1024x1024", choices=VALID_SIZES)
    parser.add_argument("--style", choices=list(STYLE_SUFFIXES))
    parser.add_argument("--save", default=None, help="Output file path")
    parser.add_argument("--no-save", action="store_true")
    args = parser.parse_args()

    prompt = args.prompt
    if args.style:
        prompt += STYLE_SUFFIXES[args.style]

    if args.no_save:
        print(f"Prompt: {prompt}")
        print("(--no-save specified, image not generated)")
        return

    if args.save:
        save_path = args.save
    else:
        ts = int(time.time())
        save_path = f"./banana_output_{ts}.png"

    config = load_config()
    api_key = config.get("api_key", "")
    if not api_key:
        print("Error: API key missing. Run: /banana setup", file=sys.stderr)
        sys.exit(1)

    print(f"Generating image ({args.size})...")
    out_path = generate_image(api_key, prompt, args.size, save_path)
    log_cost(prompt, args.size)
    print(f"Image saved: {out_path}")
    print(f"Prompt: {prompt}")
    print(f"Size: {args.size}")


if __name__ == "__main__":
    main()
