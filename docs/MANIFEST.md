# Manifest format
UTF-8 JSON. See both worked examples. Use seconds, with end exclusive for panel timestamps.

Top-level `mode` is reference or original; `title`, `duration`, `aspect` (width/height numeric), `style`, `continuity`, optional `audio`, and non-empty `shots`. For reference, `source` relative to manifest, `crop` [x,y,width,height] from verified active picture. Defaults to full frame if not specified. For original images the source is not required.

For original mode, optional `style_profile` defaults to `traditional-cel-v5` (the bundled approved anchor and style recipe). The manifest `style` adds story-specific lighting, palette and material context; it does not override the default drawing technique. Set `style_profile` to `custom` only if the user explicitly wants another style; in that case supply separately approved image references. Reference mode ignores this profile and preserves its observed source style. The prompt generator exports `approved_style_anchor.webp` and `style_inputs.json` for original-mode default profile.

Each shot: unique `id`, `start`, `end`, `camera`, `cut`, `action`, `motion`, `state_in`, `state_out`, non-empty ordered `panels`. Intervals contiguous (tolerance 0.05s); first start 0 and final end equals duration. The state strings must match exactly across boundaries; meaning must still be audited. A cut may skip elapsed time only when stated in action/state transition.

Panel: unique safe `id`, `time`, `label`, short `caption`, detailed current `composition`, `role`. Reference role always sample. Original mode requires exactly one start at each shot boundary and optional action/result anchors; each has a unique relative `image` path. The exact frame composition should specify hand count and visible relevant props; no future result in START descriptions. Maintain chronology, do not force identical intervals or count.

Example:
```json
{
  "mode":"original","title":"TEA AT THE WINDOW","duration":2,
  "aspect":1.7777777778,"style":"fine organic dark cel outlines, warm wood",
  "continuity":"one beige cup and brown teapot on wooden table",
  "shots":[{"id":"S01","start":0,"end":2,"camera":"oblique table close-up",
  "cut":"opening","action":"tilt teapot and pour until cup is half full",
  "motion":"coherent stream, hand contact, steam and ripples",
  "state_in":"Empty cup, upright teapot","state_out":"Half-full cup, upright teapot",
  "panels":[{"id":"P01","time":0,"label":"START","caption":"Empty cup",
  "composition":"One right hand grips upright teapot; empty beige cup below.",
  "role":"start","image":"frames/P01.png"},{"id":"P02","time":1.5,"label":"POUR",
  "caption":"Tea flows","composition":"Same hand tilts pot over cup, amber tea stream reaches half-full cup.",
  "role":"action","image":"frames/P02.png"}]}]
}
```
Run `python kit.py validate PLAN`. Run `python kit.py prompts PLAN --out OUT` to write video prompt and original frame prompts. Run `python kit.py build PLAN --out OUT` as soon as source or approved images are available. No generated image will be fabricated when missing. Use `--cols` to change sheet layout.
