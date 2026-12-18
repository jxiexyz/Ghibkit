# 05 QC Reject: reject if even one box is true

Check the sheet before generating video. Check the video before sending.
If one point hits, fix only that scene. Do not redo everything.

## Reject the sheet if

- [ ] Any panel shows the action in progress or already finished:
      cake already cut or being cut, tea already poured or pouring,
      food already baked or golden, fruit already picked,
      food already opened. The panel must be the frozen moment
      BEFORE anything happens. Regenerate that panel, no video yet.
- [ ] The sheet prompt contained action words from the VIDEO DOES column.
      Sheet text is before-state only, always.
- [ ] The style misses: photographic grass detail, realistic water
      reflections, droplet-covered leaves, dense rain, gritty texture,
      neon colors.
- [ ] The rendering is too detailed: dense foliage texture, leaf veins,
      individual grass blades, detailed wood grain, textured brushstrokes,
      gradient-heavy or glossy shading, busy backgrounds. The target is
      clean cel: big flat color shapes, 2-tone shading, readable at
      thumbnail size. Rich painterly detail is a reject, not a bonus.
- [ ] House, window, landscape, hands, or sleeve color change between panels.
- [ ] Prop counts change: fruit, hero food, cups, animals.
- [ ] A face, full person, text, numbers, logo, or watermark
      appears on the clean sheet.
- [ ] Any panel shows more than 2 hands, a partial extra hand at an
      edge, or hands in a panel the scene table planned with zero hands.
      Count hands panel by panel; do not eyeball the whole sheet.
- [ ] A reference sheet's labels, timestamps, watermark, or
      action-in-progress state was copied into the clean sheet.
- [ ] A panel does not make the next motion obvious.

## Reject a video scene if

- [ ] The camera moves: pan, tilt, zoom, dolly, shake. Background shifts.
- [ ] The action is already finished in the first frame,
      so nothing transforms.
- [ ] There is more than one main action, or the motion is too fast or busy.
- [ ] Objects morph, melt, appear, disappear, or pass through hands.
- [ ] Fingers change, hands multiply, a face, person, or new animal appears.
- [ ] Color or style drifts from the sheet: green turns neon,
      the interior turns cold, shading turns realistic, or the scene
      gains painterly detail and texture the clean cel sheet did not have.
- [ ] Rain stops or starts for no reason mid-story.
- [ ] The scene duration misses the table badly,
      or there is a dissolve or fade transition.

## Reject the final video if

- [ ] Total duration is not about 26 seconds, or scenes are not 16.
- [ ] There are black bars, a watermark, text, or a logo.
- [ ] Artificial per-action sound effects sound synthesized,
      or the music covers the natural audio.
- [ ] The mandatory music audio/music-background-15pct.mp3 is missing,
      substituted, or not at 15% volume under the natural audio.
- [ ] The story repeats a food or setting from the last 5 stories in the log.
- [ ] There is no payoff: the food is never opened, cut, poured over,
      or lifted in the final scenes.
