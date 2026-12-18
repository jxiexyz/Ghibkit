# 05 — Quality gates: compare, reject, repair

A valid JSON manifest is not visual approval. The CLI checks structure; a model/human checks every real frame and clip.

## A Source analysis gate
- [ ] Actual video visually reviewed from first to last frame; rapid sections inspected again.
- [ ] Active image crop confirmed, not arbitrary removal of dark art.
- [ ] Cut candidates checked against motion; camera setups and keyframe count reported separately.
- [ ] Selected frames actual source pixels and sampled timestamps; label sample as sample, never claim start without evidence.
- [ ] Full shot progression clear, including intermediate state and payoff; no redundant grid fillers.
- [ ] Audio observation distinguished from proposed sound design.

## B New story plan gate
- [ ] User's plot honored; each beat has causal in/out state, concrete physical action and intended camera.
- [ ] Geography, asset identity, screen direction, hand/tool contact, weather and ingredient state locked.
- [ ] Exact one START per shot; action/result anchors selected where useful; previous consequences retained.
- [ ] Shot durations chosen for actual action, no hard-coded 16 panels/26s.
- [ ] No missing preparation, transport, pickup/drop, ingredient handoff, heat or cooking steps important to story.

## C Image gate (inspect full-size / thumbnail)
- [ ] Original-mode proof frame compared to the user-approved style anchor; every later frame checked against it plus relevant approved location/prop anchors.
- [ ] Thin warm organic contours, flat peach/tan hand shading, simplified organic food/plant forms, restrained material lines and subordinate painted background. Reject photorealistic grain, vector-perfect food shapes, dense foliage texture, cinematic HDR and airbrushed foreground.
- [ ] Actual style reference image used as input; no forced orange props, cloned reference composition or generic text-only substitution. Authorization to use a custom style must come from the user.
- [ ] Foreground cel lines and shadow treatment match approved visual anchors; background painterly depth/control consistent.
- [ ] No false flat style, arbitrary texture, 3D gloss, changed anatomy, outlines, colors or drift.
- [ ] Correct prop counts, hand counts/finger anatomy, contacts, crop, state, landmarks; no copied watermark.
- [ ] START hasn't performed its own future outcome; ACTION/RESULT shows exactly planned moment; finished-food payoff allowed.
- [ ] Neighboring images of same shot preserve layout and object identities; no multi-panel master or low-res crop as only source.
- [ ] All images approved individually before generating video.

## D Motion gate
- [ ] Beginning → contact → action → outcome, with no teleportation, hand clipping, duplicate tools/ingredients or random resets.
- [ ] Intermediate/result anchors reached physically; same-setup anchors are continuous, not repeated jump cuts.
- [ ] Stable intended camera; reject unwanted shake/zoom or noisy texture, not every motivated movement.
- [ ] Rain/wind/fire/steam, water and cloth respond consistently; raw/cooked progression correct.
- [ ] Actual edit ranges, aspect and sound checked. No collage, title, unwanted text, logo or watermark.
- [ ] Finished film has clear payoff, no mandatory arbitrary length/count; use requested music preference if applicable.

Fix only failed sections; rerender/reinspect those and adjacent boundaries. Never claim visual QC passed if clips were not generated.
