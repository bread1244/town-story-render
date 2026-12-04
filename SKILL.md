---
name: town-story-engine
description: Make finished vertical "In this town..." Roblox-style story Shorts with the Town Story Engine (Python + Blender). Use when the user wants an "in this town / in this world" story video, gives a script for one, says "make a town video", "render it", "set up the town engine", or wants ideas/characters for this style. The agent runs every command; the user only makes choices.
---

# Town Story Engine (OpenCode skill)

This folder is a complete, free "In this town..." Shorts engine. It writes the script, stages it, voices it,
checks every frame and renders with Blender. You (the agent) run all commands. Talk to the user like a beginner:
short, friendly lines, no code dumps, never ask for a password/key/cookie in chat.

**Working directory:** this skill folder (`C:\Users\User\.config\opencode\skills\town-story-engine`).
Run every command from here.

## 0. Is it set up?
If `settings.json` is missing, or any command says something is missing, do the setup first:

```
python setup_check.py            # read the [OK]/[MISSING]/[OPTIONAL] lines
python setup_check.py --fix      # install Python packages, FFmpeg, Blender
```

`--fix` installs: Python packages via pip, FFmpeg via winget, Blender via winget (about 400 MB, slow).
If winget is unavailable, walk the user through the manual installers (see `.claude/skills/setup/SKILL.md`).
Run `python setup_check.py` again until it says **ALL READY**. Then make the test video:

```
python make_video.py demo        # -> bounce/clips/demo/out.mp4
```

Look at `bounce/clips/demo/sheet_01.jpg` yourself. You cannot hear audio — ask the user to listen.

## 1. Make a video
1. **Script:** if the user pasted one, use it word for word. If they gave an idea, write it with the
   `town-story-scripts` skill (`.claude/skills/town-story-scripts/SKILL.md`) and show it for approval.
   First video: suggest 45–60 s. Default ~90 s.
2. **Start:**
   ```
   python make_video.py new <name> --text "<whole script>"
   python make_video.py cast
   ```
   Pick characters from `assets/cast_lineup.jpg` (33 included). Need a new one: `new_character.py`
   (see `CHARACTERS.md` / `.claude/skills/new-character/SKILL.md`).
3. **Stage `plan.json`:** read `bounce/STORY_PIPELINE.md`, the docstring at the top of
   `bounce/tools/plan_story.py`, and `examples/demo/plan.json` before the first video. Fill every beat:
   `set`, `place` `[x,y,yaw]`, `do` actions on words (`"at": "w3"`). Beat 1 is the hook with big motion.
   Every named object/place/action must be on screen.
4. **Voice:**
   ```
   python make_video.py voice <name> --target <seconds>
   ```
   Free Microsoft voice by default; Kokoro (offline) or ElevenLabs optional (keys in `keys.env` only).
5. **Check and fix until 0 problems:**
   ```
   python make_video.py check <name>
   ```
   Fix every PICTURE/BACK/BLOCK/INSIDE/EDGE/TINY/CLIP/HOOK item in `plan.json` (rules in STORY_PIPELINE §5).
6. **Preview and look:**
   ```
   python make_video.py preview <name>
   ```
   Inspect `bounce/clips/<name>/sheet_01.jpg`, `sheet_02.jpg`, ... Fix, re-check, re-preview (1–2 rounds normal).
7. **Final:**
   ```
   python make_video.py final <name>
   ```
   Full 1080×1920 -> `bounce/clips/<name>/out.mp4`. Slow (5–30 min). Run in background if possible;
   set `"render_jobs": 1` in `settings.json` if the PC struggles.
8. **Done:** give the exact path, say what you checked (pictures) and that you can't hear it. Optional music:
   save an instrumental to `bounce/clips/<name>/audio/music.mp3`, then `python make_video.py post <name>`.

## Notes
- Full staging rules: `bounce/STORY_PIPELINE.md`. Plan format: `bounce/tools/plan_story.py` docstring.
- Detailed beginner flows: `.claude/skills/setup/SKILL.md`, `.claude/skills/make-town-video/SKILL.md`.
- This engine is separate from the `roblox-shorts` skill; use it when the user asks for this "town" style.
- Never print `keys.env` or `settings.json` secrets. Never ask for a Roblox cookie.