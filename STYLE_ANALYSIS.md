# Full style analysis — reference video (garden stream cooking, 36.2s)

Source: user-supplied reference video, analyzed 2026-12-18 frame by frame.
This document is the complete copy spec. If text and reference images ever
conflict, the images win.

## Format and structure

- Vertical file, picture is a wide cinematic band in the middle (letterbox).
  The active picture is roughly 2.4:1. Compose for that band.
- About 36 seconds, roughly 18 shots, 1.5-2.5 seconds per shot, hard cuts.
- Story chain is causal: water garden, pick tomato/eggplant, pull onions and
  herbs, basket, wash in stream, cut on board on a rock, pot over fire,
  eggplant in, tomato on top, water, soy sauce, lid, simmer, garnish,
  ladle into bowl, grill shrimp, lemon, plate on leaf, final meal on rock.
- One primary action per shot. Secondary motion only: water ripples, steam,
  flame flicker, dripping water, leaves swaying slightly.
- Camera is locked in almost every shot. No zoom, no pan. The action moves,
  the frame does not. Occasional very slow push is invisible; treat as static.
- No faces, no characters. POV hands only. Final shot is the meal, no cat
  required, steam rising.

## Composition (the part most copies get wrong)

- VERY CLOSE CROP in action shots. Hands and the main object fill most of
  the frame and enter from the frame edges, often cut off by the edge.
- Background is only the immediate surface: soil, stream water, rock, board,
  pot. No vista, no panorama, no mountains, no sky, no horizon in action
  shots. Establishing context comes from the objects themselves.
- Background is subordinate and slightly darker than the foreground object.
- Object is centered or slightly off-center, large, readable at thumbnail size.
- Negative space is minimal. The frame is full but not busy, because shapes
  are large and simple.

## Line style (the signature)

- BOLD dark brown-black outlines on EVERY form, clearly visible at thumbnail
  size, thicker on hands and the main object, thinner but present inside.
- Detail is LINE detail: drawn contour curves on flat color shapes.
  Leaf veins and wavy leaf edges, carrot root lines, daikon fiber lines,
  onion root hairs, soil clump curves, basket weave cross lines and rope
  rim twists, fish/shrimp segment arcs, wood grain curves, tomato seed
  chamber lines, ripple rings, stone contour and moss edge lines, hand
  knuckle/crease/nail lines.
- Lines are hand-drawn, slightly irregular, never vector-perfect, never
  mechanically straight except board edges and grill bars.
- No line-less painterly areas in the foreground. Background masses may
  soften, but stones, leaves and water shapes keep contour lines.

## Coloring and grade

- Flat opaque cel color, two tones per object, one hard-edged shadow shape.
  No gradients on foreground except water and metal highlights drawn as shapes.
- Overall grade DARK and muted, film-like. Measured reference frames:
  brightness about 67-79, saturation about 30%. Brighter cleaner digital
  color (brightness ~90, saturation ~43%) is a reject.
- Palette relationships: dark brown soil, deep green leaves with pale stems,
  teal-blue transparent stream water over gray-green round stones, red tomato,
  deep purple eggplant with pale flesh, orange carrot and cooked shrimp,
  honey wood, black iron pot, amber fire glow under the pot only.
- Skin warm peach, one angular tan shadow. Hands are never pale washed.
- Highlights are drawn shapes: white ripple lines, water sparkle shapes,
  tomato gloss spot, eggplant gloss streak, lemon segment lines.
- Dappled light appears as soft light shapes on rocks and leaves, never as
  photographic glow or bloom.

## Background painting

- Hand-painted gouache in large grouped shapes behind the cels: layered
  greens, teal shadow, soft edges, atmosphere.
- In close shots the background is the surface itself: soil with clump
  contour lines, stream bed stones under transparent water with ripple
  rings and light shapes, big rock with moss spots and contour lines.
- Background detail is also line-based: stone contours, moss edges, grass
  blade lines at frame edges. No texture noise, no brush speckle.
- Water: transparent blue-teal, round stones visible below in muted
  gray-green, white ripple rings, a few pale light shapes. Drawn, calm.

## Hands

- BIG in the foreground, entering from edges, fingers wrapping objects with
  real contact and slight finger bend. Knuckle, crease and nail lines drawn.
- Same hands across shots. One tan shadow shape per hand form.
- Hands do one clear action: grip, pull, hold, pour, cut, place, squeeze.
  No floating hands, no extra fingers, no timid small hands.

## Props and food identity

- Same basket (rope rim, cross weave lines), same black iron pot with handle
  ring, same wooden board, same big rock across shots.
- Vegetables keep identity and color state changes only by cooking:
  eggplant purple to pale flesh chunks to golden edges, shrimp gray-blue
  raw to orange grilled, tomato red slices with seed chambers.
- Steam is soft white shapes. Fire is amber shapes under pot/grill, coals
  gray with orange glow lines.

## Motion rules for video generation

- Static camera, hard cuts between shots, one action per shot, 1.5-2.5s.
- Sheet/start frame shows the moment BEFORE the action. Video performs it.
- Minimal secondary motion: ripples, steam, flame, drips. Nothing else moves.
- No zoom, no pan, no morphing objects, no style drift between shots.
- Natural audio per action plus mandatory kit music at exactly 15% after
  joining, using the exact command in 04_VIDEO_GENERATE.md.

## Reject checklist

Vista/panorama/sky in action shot; thin timid lines; small hands; bright
clean digital color; pastel; texture/painterly detail instead of line
detail; gradients on foreground; busy small foliage; object identity
change; camera zoom or pan; action already done in the start frame.

## Grade correction step (mandatory if generation comes out bright)

Image models drift bright/clean even when told dark muted. After generating
frames or sheet, measure and correct: target brightness about 67-79 and
saturation about 30%. A correction of saturation x0.78 and brightness x0.82
brought a test sheet from 93/39% to reference range. Apply the same grade
to every frame of one video so shots match. Never ship the bright version.

## Per-element line detail (mandatory, check every element)

No element may be a plain flat shape. Every element carries its own drawn
line curves, visible at panel size:
- Cabbage/leafy greens: vein lines on every leaf layer, wavy edge lines,
  shred strands each outlined with a center vein line.
- Carrot/root veg: horizontal root ring lines, root hair lines, top stem lines.
- Tomato: stem star lines, seed chamber lines when sliced, gloss shape.
- Eggplant: gloss streak shape, flesh seed dot lines when cut.
- Onion/green onion: vertical fiber lines, root hair lines.
- Fish: scale arc rows, fin ray lines, gill curve, eye ring.
- Shrimp: segment arc lines, tail fan lines, leg lines.
- Rice: individual grain oval outlines. Onigiri: rice grain lines, nori edge.
- Soup/broth: ingredient outlines, oil ring lines, steam curve lines.
- Wood board/lid: long grain curve lines, knot rings.
- Basket: cross weave lines, rope rim twist lines.
- Pot/grill: rim lines, handle ring, grate bar lines, coal contour lines.
- Stone: contour lines, crack lines, moss edge lines.
- Soil: clump contour curves, small root lines.
- Water: ripple rings, stone outlines below, light shape edges.
- Hands: knuckle, crease, nail lines.
- Lemon/citrus: segment lines, rind dot lines.
- Bowl/cup: rim lines, pattern lines, foot ring.
If an element reads as a plain colored blob, it is a reject, regenerate.

## Anti-realism (the other failure mode)

Generated frames drift semi-realistic: 3D-render shading, photographic
texture, realistic skin/food surfaces. Every prompt must state: "2D cel
animation frame, flat two-tone shading, drawn line art, limited palette,
posterized color shapes, NOT 3D render, NOT photorealistic, NOT realistic
texture, NOT CGI, NOT digital painting with soft gradients". If a frame
reads realistic, reject even if composition is right.

## Measured palette (coco-stylecard, 2026-12-18)

Tool installed at ~/workspace/tools/coco-stylecard. Measured on reference
frames (letterbox black excluded): dark teal #23343B, gray-green #445454,
deep shadow #251B24, skin highlight #E3AF8A / #E1A984, skin shadow #AA7C64 /
#B27757, leaf green #5C6A53 / #557254, accent green #6D9647, water blue
#5292AE / #4B7C8B, soil brown #724D3B / #59220D, tomato red #C93A2A.
Labels: Dark, High contrast, Low saturation. Shadow share about 45%,
highlight only about 11%, vivid share only about 1%. Use these hexes as
palette anchors in prompts and grade checks.

## Measured sheet analysis (coco-stylecard on 24-keyframe sheet, 2026-12-18)

Labels: Mid-key, High contrast, Medium saturation, Warm.
Palette: main #232929 (17.5%), skin shadow #B58464, wood/soil #84725C and
#735442, teal water #345463, leaf green #34552A, skin highlight #ECB98C,
accent blue #4196BB. Shadow 43%, mid 48%, highlight 9%, vivid 8.6%,
warm 63% vs cool 25%.
Composition metrics: edge density 0.222 and strong edge fraction 0.215
(dense drawn linework everywhere), quiet/empty fraction only 1.1% (frame
is full, almost no empty space), activity/chroma/bright centers all near
frame center (subject centered, hands enter from edges), grid luma even
0.33-0.37 (no blown highlights, no dead black areas), detail even across
all grid cells (line detail distributed, not concentrated).

## Background detail budget (anti AI-slop)

The generator over-decorates backgrounds: small foliage noise, leaf litter
speckle, fern detail, moss texture, extra plants. That reads AI slop and
kills the Ghibli feel. Background rule: LARGE soft painted masses only,
3-5 big shapes per panel, soft edges, atmosphere, dappled light as a few
large light shapes. NO small leaf noise, NO speckle, NO detailed ferns,
NO leaf litter detail, NO extra invented plants or objects. Detail budget
belongs to the foreground object and hands (line curves); background stays
quiet and simple so the cel foreground pops. If background competes with
foreground, reject.
