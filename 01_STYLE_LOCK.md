# 01 — Style lock v6: bold-line close-crop cel, dark muted grade (MANDATORY)

**This style is mandatory for every video made with this kit, no exceptions.**
Approved by the user on 2026-12-18 after four test sheets. The visual
authorities are the actual images, not this text alone:

- [Forest Stream reference sheet, 24 keyframes](reference/forest-stream-24-keyframes.webp) — the style the user wants copied.
- [Approved mushroom soup test sheet](style/anchors/approved-fixed-style-sheet.webp) — a new story in that style, user approved 2026-12-18.
- [Approved berry stream single frame](style/anchors/approved-fixed-style-sheet.webp) — full frame, user approved 2026-12-18. This is the cleanest example of the target: big firm hand lines, line detail on flat shapes, layered background with breathing room.

Attach ALL authority images as style references to every generation.
Text alone drifts. The orange-cut frame from v5 is retired as the anchor:
it is too clean, flat, and digital, and produced pastel illustration sheets
that do not match this style.

## The one-sentence rule

Bold-line forms in the foreground, softly layered painted background
behind them, every element carries drawn line curves, no plain flat element. **The user hates texture detail and busy backgrounds, not line detail.** Never detailed painterly, never flat vector. The middle balance
is the whole point.

## Line style

BOLD dark brown-black hand-drawn outlines, clearly visible on every form,
thicker on hands and the main object, interior line curves everywhere:
knuckles, nails, leaf veins, root hairs, soil clump curves, weave lines.
Never thin or timid lines, never vector clean.

## Coloring

Flat opaque cel color in the foreground, exactly two tones per object, one
hard-edged shadow shape. No gradients, no airbrush on foreground.

- Skin: warm peach base, one angular tan shadow per major form.
- Greens: deep saturated green, pale thick stems.
- Water: deep blue-teal, transparent.
- Wood: honey brown. Fire: amber orange.
- Shadows: cool and dark, bold. High contrast value range.
- Overall grade is DARKER and more muted than typical anime illustration:
  deep soil browns, dark teal-greens, film-like muted saturation. Measured
  2026-12-18: reference frame brightness ~76, saturation ~30%; a test sheet
  at brightness ~90, saturation ~43% was too bright and clean. Aim for the
  reference numbers, not brighter.
- Never pastel, never washed yellow-green, never sepia, never bright clean
  digital color.

## Background painting

Hand-painted gouache behind the cels. Large grouped shapes, layered depth:
dark teal-green far layer, mid green layer, lighter near layer. Soft painted
edges, gentle transitions, dappled light shapes, atmosphere. Backgrounds are
painted, never flat solid color, never photographic, never busy with small
detail. Forest is shady and cool: tall simple trunks, canopy as dark green
masses, a little light leaking through. Not golden hour, not bright.

## Detail level, per element

Detail in this style is LINE detail, not texture detail. The reference is
full of drawn contour curves: leaf veins and leaf edge curves, wicker weave
lines, fish scale arcs, wood grain curves, water ripple rings, stone contour
lines, hand crease lines. That linework IS the detail and must be present.
What is banned is painterly/texture detail: brush noise, micro-texture,
airbrush gradients, photographic rendering. Flat color shapes plus rich
hand-drawn line curves on top.

- Plants: large readable leaves, one shape per leaf, broad overlapping,
  pale stems, one or two vein lines. No small-leaf noise.
- Water: transparent blue, round stones visible below, white ripple rings,
  soft light shapes. Drawn, calm. No reflection detail.
- Hands: BIG in the foreground, filling the lower frame, huge adult POV
  hands with firm bold contour lines, readable fingers, knuckle and crease
  lines, nails, real physical contact with objects. Skin always peach with
  one tan shadow. Small or timid hands are a reject.
- Wicker: cross weave lines and rope rim twists. Wood: long grain curve lines and knot rings.
  Earthenware: plain, clear rim. Stones: round, one highlight.
- Food: identity consistent across panels, simple scale/vein marks only,
  glossy from one highlight shape.
- Every element carries its own line curves (see STYLE_ANALYSIS.md per-element table). No micro-texture, no noise, no sparkle.

## Composition

VERY CLOSE CROP, like the reference video frames. Hands and the main object
fill most of the frame, entering from the frame edges. Background is only
the immediate ground, water surface, or table, simple and subordinate,
slightly darker than the foreground. NO scenic vista, no waterfall panorama,
no mountains, no sky, no horizon in action shots. Establishing wides are
rare and brief. Each panel is the frozen moment BEFORE the action: whole
cake before cutting, never already cut.

## Reject on sight

Over-detailed painterly texture, busy foliage, realistic lighting, god rays
everywhere, flat vector poster, empty solid backgrounds, pastel colors,
CGI gloss, plastic food, gradients on foreground, thick black outlines,
objects changing identity between panels.

## Generation method

1. Attach all authority images as style references to every generation.
   Generate frames FULL SIZE one by one, then assemble the sheet from those
   frames with code. Asking the model for a 16-panel grid directly packs
   detail into small panels and reads busy; full frames stay clean.
2. Build the sheet prompt from the per-element rules above plus the story.
   Never write only "Ghibli style" or "cozy anime" — that is generic and
   produces the wrong rendering.
3. Generate the 16-panel sheet, inspect it against the reference sheet
   element by element, regenerate only the panels that drift.
4. Show the sheet for user verdict before spending on video generation.
