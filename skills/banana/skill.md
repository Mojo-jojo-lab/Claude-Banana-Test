# Banana - AI Image Generation for Claude Code

Generate images using Google's Imagen model directly from Claude Code.

## Usage

```
/banana [subcommand] [args]
```

## Subcommands

### setup
Configure your Google AI Studio API key.
```
/banana setup
```

### generate
Generate an image from a text prompt.
```
/banana generate "a cat astronaut in space"
/banana generate "sunset over mountains" --size 1024x1024
/banana generate "abstract art" --style photorealistic --save ./output.png
```

Options:
- `--size` — output dimensions: `512x512`, `1024x1024` (default), `1024x1792`, `1792x1024`
- `--style` — style hint appended to prompt: `photorealistic`, `watercolor`, `oil-painting`, `sketch`, `anime`
- `--save` — file path to save the image (default: `./banana_output_<timestamp>.png`)
- `--no-save` — display info only, do not save

### presets
Manage saved prompt presets.
```
/banana presets list
/banana presets save "my-preset" "a golden retriever on the moon"
/banana presets use my-preset
/banana presets delete my-preset
```

### cost
Show API usage and cost estimate for this session.
```
/banana cost
```

### help
Show this help.
```
/banana help
```

## Setup

1. Get a free API key at https://aistudio.google.com/apikey
2. Run `/banana setup` and enter your key
3. Run `/banana generate "your prompt"`

## How it works

This skill uses the Claude Code skill system to invoke Python scripts that call
the Google Gemini API (Imagen model) for image generation. Generated images are
saved locally and the file path is reported back.

API keys are stored in `~/.banana/config.json` (chmod 600).
