# Retention Scriptwriting

> Writes human, high-retention narration scripts with hooks, open loops, rhythm and beat ids.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Writing, voice and audio). Version 1.2.0.

Writes human-sounding, high-retention narration scripts for YouTube videos and Shorts from an approved outline: cold-open hooks, open loops, rhythm, signposting, payoffs and an honest CTA, with beat ids [B01] that link script to voice and storyboard. Lints drafts for AI cliches, sentence-length monotony and runtime against WPM targets (explainer 150-165, documentary 130-145, Shorts 170-190). Use when the user says "write the script", "voiceover script", "narration", "make it more engaging", "improve retention", "better hook", "punch up this script", "it sounds like AI", "Shorts script", "60-second script", "8-15 minute script" or "rewrite in my voice".

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/retention-scriptwriting.git ~/.claude/skills/retention-scriptwriting
```

Project-only install: clone into `<your-project>/.claude/skills/retention-scriptwriting` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `retention-scriptwriting` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the retention-scriptwriting skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  phantom-traffic-jam.md
references/
  banned-phrases.md
  hook-formulas.md
  rhythm-and-formats.md
scripts/
  script_lint.py
templates/
  script-short.md
  script.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
