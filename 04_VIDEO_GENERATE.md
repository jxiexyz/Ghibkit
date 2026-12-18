# 04 Generate the Video: minimal-slop motion

## Formula

Locked camera + one simple motion per scene + fast hard cuts.
Depth comes from objects moving toward or away from the camera,
never from the camera moving.

- Generate image-to-video, 3-5 seconds per scene, from the sheet panel.
- Trim the best part to the table duration, 1.1-2.2 seconds per scene.
- Join everything with hard cuts. No dissolve, no fade between scenes.
- About 26 seconds total, 16 scenes.
- Important or two-stage actions get 1.7-1.9 seconds.
  Quick inserts get about 1.0 second. Uneven durations are deliberate.

## Allowed motions, pick ONE per scene

Clouds rolling, leaves blowing, rain falling, a drip falling and ripples
expanding, a flower swaying slightly, a hand picking, a hand cutting,
pouring, stirring slowly, folding, pushing a tray in, pulling a tray out,
fire flickering, food changing color as it bakes, steam rising,
a curtain swaying, an animal walking a short distance or blinking,
food being lifted toward the camera.

One small background motion may run under the main action:
rain, ripples, fire, steam, clouds, curtain. That is all.

## Forbidden motions, this is where AI slop comes from

- Any camera movement: pan, tilt, zoom, dolly, tracking, handheld, push-in.
- Two main actions in one scene.
- Objects morphing, melting, appearing, disappearing, or changing color,
  other than the planned baking transformation.
- Extra hands, changing finger counts, hands passing through objects.
- A person, face, or new animal appearing mid-scene.
- Fast, spinning, jumping, or anti-gravity motion.
- The background changing shape, the window shifting,
  the landscape becoming a different place.

If the model starts hallucinating, do not write a longer prompt.
Simplify the motion: one verb, one object, one clear direction.

## Per-scene video prompt template

    Animate this exact start frame in cozy-ghibli-detailed-v2 style.
    Locked-off static camera, no zoom, no pan, no camera movement.
    The scene begins in the BEFORE state shown in the frame.
    Only this motion: [ONE MOTION, for example: the knife slowly cuts
    through the whole cake and the two halves separate slightly].
    Secondary motion only: [rain / ripples / fire / steam / curtain].
    Keep the same clean cel shading, same colors, same composition,
    same hands and sleeve color, same number of objects.
    No new objects, no face, no text, no watermark, no morphing,
    no style change, no photorealism.

## Audio

- Use the natural native audio of the clips as the main sound:
  wind, rain, room tone, and the action sounds already in the clip.
- Never add artificial or synthesized sound effects per action in post.
  They sound fake.
- Only gentle level-matching across cuts and tiny anti-click fades
  at the cut points.
- MANDATORY MUSIC: after the scenes are edited and joined into one
  video, mix in `audio/music-background-15pct.mp3` at exactly 15%
  volume under the natural audio. This exact track, every video,
  no substitute. The file is about 100 seconds: trim it to the final
  video duration, gentle fade in and out, never covering the
  natural audio. A finished video without this music at 15%
  is not finished.
- No dialogue, no narration.
- If the generated clips are completely silent, use one natural rain
  ambience bed running from start to finish. Still never add
  artificial per-action effects one by one.

## Final assembly

- One joined finished video file, never separate parts.
- 16:9 full-frame, no black bars, no watermark, no text.
- Verify: about 26 seconds, 16 scenes, locked backgrounds,
  identical style, rain continuity, natural audio audible above the music.
