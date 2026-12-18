# 04 — Animation and edit

## Build the prompt from actual storyboard
Use English, detailed where useful. Start with style and aspect, then identify shot ranges AND panel roles/timestamps, framing, foreground/subject action, material behavior, camera movement, continuity, entry/result state, cut logic, audio and negative constraints. The reference sheet is a temporal guide; never render the sheet layout.

For each shot: show the correct start state, purposeful motion, contact and intermediate movement, resulting state; preserve environment, color, linework, object identity and size. If there are two or more anchors in one shot, explain the transition physically instead of requesting separate cuts for each anchor. A longer compound action can be in one continuous camera setup (e.g. pouring water, adding greens, ladle); break it into contiguous generated clips if necessary for reliable I2V and hide a justified time cut.

## Provider adapter — do not assume all features exist
- Multi-shot reference-sheet model: give labeled sheet + full prompt; ask for full-screen chronological shots and no grid. Confirm provider duration/aspect limits; split into sensible sequence groups if required.
- Start-frame-only I2V: use the corresponding original START PNG, not a reference thumbnail from mid-action, and concise motion-specific prompt. Select intended duration if supported. Use actual start frame, not random later point. If re-creating a reference from a sampled moment, obtain or plan a true start for the shot separately.
- Start+end model: provide matched START and RESULT from the same camera setup if supported, plus physical pathway. Do not use end-frame from a different angle.
- Multi-keyframe model: provide the available supported timing controls and ACTION anchors. Do not claim any model supports this unless verified.
- Generate clips and choose actual segment preserving contact and result. Longer generation is fine, but do not blindly trim first N seconds: inspect and trim by action.

## Motion recipe
Primary action has object, contact, direction, speed, acceleration, follow-through and resulting state. Secondary motions can include rain, water, fire, foliage, steam. Several naturally related sub-actions are allowed; no arbitrary limit of one verb. Camera stable for tactile work; selective motivated move for walking, setup reveal, or continuation matching style. Don't add shake/zoom to compensate for frozen bodies. Show environment responding to action, such as roots leaving holes or drips creating rings.

Per-shot prompt structure:
```
Make one full-screen 16:9 shot, using attached approved START as the initial image.
Camera: [shot size, direction, stable or motivated movement].
Current state: [object placement, exact hand/tool contact, material].
From t=0: [anticipation or action already underway]; [primary movement].
Then: [contact reaction and outcome]; finish [state matching next shot].
Keep style, camera geography, hands, local color, background landmarks, prop scale.
Secondary motion: [specific natural movement]. Sound: [if supported].
No grid, watermark, extra hands, prop teleportation, impossible intersection,
unprompted transitions, frozen slideshow or morphing.
```

## Assembly and audio
Prefer direct purposeful cuts. Match action direction and next shot's state. Preserve aspect without black bars and join consistently encoded clips. Review sound synchronization. Native natural audio is preferred; use subtle ambience and optional appropriate action sound only if needed, not invented source observations. Existing kit music `audio/music-background-15pct.mp3` at 15% is the final-video default when available and authorized, unless user asks otherwise; keep under ambience. No narration unless requested. Avoid claiming final audio or render exists if only prompts were delivered.

Deliver one joined video if requested/actually generated, otherwise the reference sheet and detailed prompt. Do not present a generated storyboard as a rendered animation.

## Mandatory music mix, exact command

After joining the scenes into `joined.mp4` (natural audio already in it),
the kit track `audio/music-background-15pct.mp3` MUST be mixed at exactly
15%. Do not improvise the filter: `amix` normalizes by default and would
also lower the natural audio, so `normalize=0` is required.

```bash
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 joined.mp4)
FADE_OUT=$(awk "BEGIN{print $DUR-1.5}")
ffmpeg -i joined.mp4 -i audio/music-background-15pct.mp3 \
  -filter_complex "[1:a]atrim=0:$DUR,asetpts=PTS-STARTPTS,volume=0.15,afade=t=in:st=0:d=0.8,afade=t=out:st=$FADE_OUT:d=1.5[music];[0:a][music]amix=inputs=2:duration=first:normalize=0[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k final.mp4
```

Music starts at 0:00, trimmed to final duration, fade in 0.8s, fade out
over the last 1.5s. Natural audio level stays untouched.
