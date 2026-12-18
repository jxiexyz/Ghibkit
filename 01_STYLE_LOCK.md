# 01 — Traditional cel style lock (v5)

**Default for new stories: traditional-cel-v5.** The actual [approved orange-cut frame](style/anchors/approved-orange-cut.webp) is the visual target, approved by the user on 2026-12-18. The canonical production prompt, negatives, and reference instructions live in [style/profile.json](style/profile.json), and the CLI automatically inserts them into original-mode prompts and copies the anchor into the output directory. This is a style-only reference, not a required setting, object, framing, or start frame. The source-analysis mode still follows its own source imagery.

![Approved traditional-cel visual anchor](style/anchors/approved-orange-cut.webp)

## The approved rendering recipe

- **Foreground:** opaque flat local color; simple readable cel contours in warm dark brown/charcoal with slight thickness variation. Hands have a warm peach base and a single angular tan shadow per major form, sparse crease and nail lines; avoid over-smoothing and mechanical geometry.
- **Environment:** grouped painted shapes and restrained atmospheric depth. A subdued, softly painted background supports the tactile action rather than competing with it. Use detail selectively by scale, material and focus.
- **Props/food:** illustrative irregular shapes, discrete shade planes, sparse meaningful surface marks. Draw wood grain by hand, use broad foliage masses, simple readable cut-food cross-sections and graphic water shapes. No realistic micro-texture, CGI shine, photographic lighting or concept-art finish.
- **Color:** warm natural local colors against cool shadows where appropriate; keep moderate controlled saturation, no global orange/brown filter. The approved anchor is one lighting example, not a mandatory palette.
- **Composition:** practical framing and visible hand/prop contacts. Keep the film-frame look even when the story changes. Do not reuse the anchor composition to force visual consistency.

The approved frame is a successful style calibration, not proof every composition or animation is solved. Some orange cross-sections remain more geometric and outlines cleaner than the source; new shots should avoid additional vector-like simplification.

Do not treat "cozy" or a preset name as a style specification. Compare to the approved frames at native resolution. The best reference has two visual layers, not a globally flat image: crisp hand-drawn foreground cels placed on a more atmospheric painted environment. A busy highly textured foreground also misses the target.

## Reference calibration before generating

For reference analysis, select 3–6 representative source frames. For new stories, start from the approved bundled style anchor, then calibrate additional original views as needed: wide landscape, a dark/light weather state, adult hand and hero object close-up, preparation surface, food/cookware close-up and payoff. Use the real images as visual anchors, not only text. Record the observed rendering below. Style anchors are visual evidence; do not reuse their exact setting or content in an original sheet unless called for.

| Element | What to measure and reproduce |
|---|---|
| Background | Depth layers; larger irregular painted shapes with selective small detail, atmospheric color transitions, distinct silhouettes. No generic watercolor wash, excessive noise or entirely flat geometry. |
| Linework | Thin organic dark brown, dark gray or deep green contours; slightly stronger silhouettes, finer inside lines, controlled construction lines. No thick black marker/vector outline. |
| Cel shading | Hands and objects use distinct flat shapes for base and shadows, occasional highlight plane where material demands. Do not impose exactly two values on every material. |
| Hands | Warm peach base, angular tan shadows, readable knuckles/nails, simplified realistic adult proportions, same hands and cuffs across scene. |
| Plants | Broad legible green silhouettes, pale stem faces and sparse meaningful veins, layered foliage. Wide shots have lower detail than close-ups. |
| Wood/wicker | Honey/umber material-specific grain, weave and edge construction at close range. Suppress tiny detail at distance; do not forbid meaningful detail. |
| Water | Blue/teal transparent surfaces, visible rocks where clear, selective reflections, highlights, contact ripples and gravity-driven drips. |
| Weather | Directional wind, cloud progression, slanted rain streaks where visible, lightning used as a short insert. Slate shadows outside, warm inside. |
| Food | Recognizable raw/cooked forms, local sear marks, moist highlights and texture, restrained steam. Preserve ingredient identity. |
| Light | Separate local values and dappled daylight; cool shadows vs amber cooking fire. Avoid uniform brown, excessive HDR or pastel bleaching. |

Color palette is sampled per source/story, not a universal hex chart. Observe dominant color, secondary color, accent, shadow temperature and highlight. Keep those relationships consistent. The reference forest uses saturated natural greens, cool teal-blue depths, warm honey wood, tan skin, orange embers and silver-blue fish. The rainy garden story instead uses cool slate-blue storm values with amber indoor warmth. The ratio of clean cels to painted environments is the lock.

## Generation method

1. Attach the bundled approved anchor to one original full-size calibration frame before producing the entire sheet. For new lighting, locations or material categories, also compare an establishing view, hand contact and payoff as needed.
2. Confirm the new image retains the approved rendering recipe, then build original location and prop/hand anchors. Record coordinates, colors, identity and shape constraints in the manifest.
3. Feed the approved visual references to every new frame. Where a setup is repeated, feed its prior approved frame and request only the specified state change. Keep model configuration/seed where possible, but do not assume seed alone ensures consistency.
4. Generate at intended output aspect (typically 16:9) individually. Review at thumbnail and full size: silhouette, line treatment, local colors, shadows, foreground vs background detail, hand anatomy and physical state.
5. Repair the offending panel, not the entire sheet. Do not hide drift with a low-resolution grid.

## Camera
Prefer stable intentional framing inside short shots, with variation in angle and shot size. Pan, dolly, embodied POV tracking or slight push-ins are allowed selectively when motivated by the action and consistent with the source/brief. No blanket zero-pixel movement rule or random camera motion. Do not force a cat, red accent, storm, or any character into every story.

Negative constraints: no copied watermark, typography, pasted reference grid, CGI gloss, photorealism, vector-like cartoon outlines, excessive brush effects on foreground, smeared textures, neon greens, cloned objects, false depth blur, random style drift.
