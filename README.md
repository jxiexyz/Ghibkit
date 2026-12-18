# Ghibkit — Reference-to-Animation Pipeline v5

A practical two-mode workflow for cinematic cozy hand-drawn animation. Reference analysis preserves actual source keyframes; original stories default to the user-approved traditional-cel-v5 visual anchor. A shot is a camera setup/time segment; a keyframe is a moment in a shot. They are NOT interchangeable.

## Start here

Read `AGENT_PROMPT.txt`, then `01_STYLE_LOCK.md`, `02_STORY_ENGINE.md`, `03_SHEET_16.md` (the name is legacy; the sheet is adaptive), `04_VIDEO_GENERATE.md` and `05_QC_REJECT.md`. Existing story rotation utilities remain available in the Git repo; they provide ideas, not a forced plot.

### Mode A — analyze a supplied reference video

Use a video-capable model to inspect the actual motion, before and after every edit. CLI detects possible cuts, extracts original pixels and builds a contact sheet. The model must interpret actions and style; an automatic cut list is not the finished analysis.

Requirement: Python 3.10+, Pillow and FFmpeg + ffprobe on PATH.

```bash
python -m pip install -r requirements.txt
python kit.py inspect examples/reference_forest/input/source.mp4 --out outputs/review --fps 1.5
python kit.py validate examples/reference_forest/manifest.json
python kit.py build examples/reference_forest/manifest.json --out outputs/forest
python kit.py prompts examples/reference_forest/manifest.json --out outputs/forest
```

For your own video, replace the input path and author a new manifest based on the review, including confirmed crop, duration and sampled timestamps. The sample's 16 camera setups and 24 keyframes come from a 24.63 s forest-cooking clip, not a universal rule. `outputs/forest/shot_reference.png` is built from actual video frames. The private ZIP also includes the original example sheet and a fully authored 26k-character detailed video prompt.

If using the public GitHub repo, supply your own authorized `examples/reference_forest/input/source.mp4` to reproduce this exact analysis; the user-provided video and extracted images are not re-published. Work with a different source by creating a matching manifest.

### Mode B — make a NEW story

**Default visual style: traditional-cel-v5.** [View the approved original frame](style/anchors/approved-orange-cut.webp). It anchors thin organic lines, flat peach/tan cel shading, controlled hand-drawn material detail, and painted blue-green depth. The full rule is in [style/profile.json](style/profile.json). Generate a single original proof frame first, with the actual anchor as a style-only image input. Do not treat the orange-cut example as a universal START frame. The prompt command copies the anchor and writes `style_inputs.json` so generation agents have a concrete reference rather than a style name alone. The manifest's `style` describes story-specific color/lighting and remains subordinate to the approved drawing technique. Explicitly use `"style_profile": "custom"` only for an intentional user-requested departure.

```bash
python kit.py validate examples/original_garden/manifest.json
python kit.py prompts examples/original_garden/manifest.json --out outputs/garden
# Generate ORIGINAL images externally using the visual anchor(s) and individual prompt files.
# Put each approved PNG in the manifest's relative image path:
# examples/original_garden/frames/P01.png ... P25.png
python kit.py build examples/original_garden/manifest.json --out outputs/garden
```

The 29.5 s garden-before-rain example is a complete new shot plan with one start frame per shot plus selected intermediate/result anchors. It is NOT a pre-rendered image sheet. Generate each full-size keyframe using your chosen image model, compare against the approved style anchors, review each shot, then assemble with the script. Never generate an entire low-resolution grid as the only master asset.

The manifest is the source of truth. See `docs/MANIFEST.md`. Use `kit.py validate` after every timing or state change, and `kit.py prompts` after every accepted shot change. Per-shot video prompts are generated from the plan, then refine motion and transitions based on the actual approved frames.

## Output deliverables
- Original frame contact sheet or original storyboard sheet (with headings and timestamps for reference).
- Individual full-resolution frames for I2V; these are not grid crops.
- Manifest recording shot, frame role, action/state chain, composition and timing.
- Detailed English film prompt and individual image prompts in original mode.
- Optional edited video only after running your external video generator, reviewing and assembling clips.

The CLI does not call an image/video generation API, infer semantic content, check hand anatomy, or guarantee model fidelity. It handles repeatable extraction, metadata/candidate cuts, structure validation, prompt composition and assembly. Use the agent for creative analysis, image/video generation and visual QC.

## Tests
```bash
python -m unittest discover -s tests -v
```

Reference media supplied privately must remain private unless you have permission to publish it.
