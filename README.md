# Cozy Rainy Iyashikei Cel Kit

A kit for a Muse agent to make cozy rainy-day anime videos with a consistent
style, minimal AI-slop motion, and stories that do not repeat themselves.
Style codename: `cozy-ghibli-detailed-v2`
This style is MANDATORY for every video made with this kit.

## Workflow: only 3 steps. Do not overthink.

1. **Pick a story** with `02_STORY_ENGINE.md` or run `engine/pick_story.py`.
   One new story. Never repeat a food or setting that was just used.
2. **Make the sheet first, 16 panels.** Follow `03_SHEET_16.md`.
   Every panel is the frozen moment BEFORE the action. Nothing has happened
   yet: not cut, not poured, not baked, not opened, not picked.
   The action happens only in the video, never in the sheet.
   Action words are banned from sheet text, or the image model
   will draw the action already finished.
3. **Generate the video** scene by scene from the sheet panels,
   following `04_VIDEO_GENERATE.md`. Locked camera, one simple motion
   per scene, hard cuts, about 26 seconds total.

Before sending the result, check `05_QC_REJECT.md`. If anything hits the
reject list, fix only that scene. Do not redo everything.

## Reading order for the agent

1. `AGENT_PROMPT.txt` - paste this as the agent's main instruction.
2. `01_STYLE_LOCK.md` - style, palette, detail level per element. Never changes.
3. `02_STORY_ENGINE.md` - how to pick a new story that is not repetitive.
4. `03_SHEET_16.md` - how to make a consistent 16-panel sheet.
5. `04_VIDEO_GENERATE.md` - per-scene video prompts, audio, final assembly.
6. `05_QC_REJECT.md` - reject checklist for slop and hallucination.

## Non-negotiable rules

- The style is identical in every scene and every story. Only the story changes.
- The camera is totally locked. No pan, tilt, zoom, dolly, tracking, handheld.
  The background in the first and last frame of a scene is identical, 0px shift.
- A sheet panel is the state before the action. The cake is still whole
  before it is cut. NOT already cut. The tea is not poured yet.
  The dough is not baked yet.
- One scene, one main motion, plus one small background motion
  (rain, ripples, fire, steam, curtain). Nothing else moves.
- No watermark, text, logo, face, full person, or black bars.
- Natural native clip audio only. Never add artificial sound effects per action.
- MANDATORY MUSIC: after editing and joining, mix
  `audio/music-background-15pct.mp3` at exactly 15% volume under the
  natural audio, trimmed to the final duration. This exact track,
  every video, no substitute.
