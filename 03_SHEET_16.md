# 03 — Adaptive shot-reference sheet (legacy filename)

IMPORTANT: this file supersedes the old rule "16 panels, all BEFORE action." Sheet count is adaptive. A shot reference and an I2V start frame are different artifacts.

## A. Video analysis — extracted reference
1. Run `kit.py inspect VIDEO --out outputs/review --fps 1.5` to probe resolution, fps, duration, detect likely black bars/cuts and create review pages. Inspect the actual moving clip using a video-capable tool. Sample in smaller windows and at higher fps around rapid actions. Frame difference can flag a cut but also fast motion, lightning or lighting changes. Verify each event against the video. Preserve original aspect/crop; override incorrect black-bar detection with `--crop x,y,width,height`.
2. Identify camera setups and boundaries. Note what changes in foreground and background. Create action anchors from interesting moments (before contact, contact, motion peak, changed result). Include additional samples from the same camera setup if necessary. Do not extract at fixed intervals alone or redraw any panels. Do not mislabel mid-action samples as start frames.
3. For each selected real timestamp, write a panel with role `sample`, label, caption and composition. Record source path/crop and shot ranges in manifest. Use `kit.py build` to extract source pixels with FFmpeg and place them in ordered Pillow grid. Only remove confirmed black bars; retain the source watermark in analytical extraction if present, but do not generate it in new frames/video.
4. Deliver a sheet with image panels, labels/time below each panel, title and concise footer. Individual frames are saved separately. Grid reads left-to-right/top-to-bottom. 4 columns works for sequential 16:9 references but can adapt. Distinguish 24 panels vs 16 setups, for example. Format never overrides semantic selection.
5. Capture style (line, local values, textures, shading, light, anatomy, environment, lens/composition); match the reference rather than generic style words. Describe source audio only if actually reviewed, otherwise propose audio explicitly.

## B. Original story — planned frame roles
START: the true first image for one camera shot, with relevant prior actions already resolved. The frame can be in medias res, but must not show the FUTURE result of the action that is supposed to occur during this shot.
ACTION: chosen moment during that same action, e.g. vegetables lifted with roots, continuous clear water flowing, knife mid-cut. Describe the exact visible state, not every action.
RESULT: the useful final state/texture/pose, e.g. fish settled in basket, greens rinsed, finished dish. May be used as end-frame if provider supports it. Final finished-dish panel is valid.

One START per original shot at shot start, optional later ACTION/RESULT anchors. No automatic extra hard cuts between these anchors. For a static environmental insert a start frame can already show wind/rain. If planning a clip with a single overall start image plus textual transitions, still identify internal camera setups and states.

## C. Original image generation
- Fill a shot manifest first; use `kit.py prompts` for per-panel image prompts, video prompt, the approved_style_anchor.webp and style_inputs.json (default original mode). Attach the anchor image as an actual style-reference input for each generation, not as a literal universal start frame. Approve one standalone proof before the full sheet.
- Use approved visual style anchor(s) and location/character/prop master images. Generate each image individually at full aspect. For repeated angle/objects use prior approved image and change only what the state requires. Never rely on the full collage as the only source of usable start frames.
- The image prompt contains camera, exact moment, hand count where relevant, objects and current state. Exclude future results from a START description. The animated motion and full outcome belong in the video prompt; ACTION and RESULT frames themselves are legitimate.
- Inspect each frame at native size, repair local failures. Save images as relative paths from manifest. The script enforces target aspect and refuses missing images. Assemble labeled sheet with `kit.py build`. Optionally share the individual clean PNGs with provider that accepts single-frame images.
- If an image generator supports only grid output, use it as a draft board to critique. Generate approved high-resolution individual frames afterwards. Do not pass tiny thumbnails to video as if they were full-res master images.

## Sheet QC
Check all panels in reading order; same shot anchors must keep framing and prop identities. Check hand counts, finger contact, spatial placement, weather/state progression, ingredients, style and timestamps. Do not reject a reference sample or planned action/result simply for showing motion. Reject inconsistencies with its own frame role.
