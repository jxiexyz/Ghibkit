# 03 The 16-Panel Sheet: every panel is BEFORE the action

## THE RULE, READ THIS FIRST

Every panel shows the moment BEFORE anything happens.
Nothing has happened yet in any panel. The action only happens
later, inside the video. The sheet never shows the action,
and it never shows the result.

- Cutting a cake: panel = WHOLE uncut cake, knife touching the top.
  Video = the knife cuts. WRONG panel = cake already sliced.
- Pouring tea: panel = EMPTY cup, teapot upright beside it.
  Video = tea streams in. WRONG panel = cup already full.
- Baking: panel = PALE raw dough. Video = it turns golden.
  WRONG panel = already golden and baked.
- Picking fruit: panel = fruit still ON the plant, hand reaching,
  not touching. Video = the hand picks it.
  WRONG panel = fruit already in the basket.
- Opening food: panel = whole, closed, unopened.
  Video = it opens. WRONG panel = already open showing the filling.

If a panel shows the action in progress or already finished,
the panel is WRONG. Regenerate that panel. Do not make the video from it.

## Why sheets keep failing, and how to stop it

Image models draw what the prompt says. If the sheet prompt contains
action words like "cutting", "pouring", "baked", "sliced", "picked",
the model draws the action already done. That is the bug.

So the sheet prompt must contain ONLY the frozen before-state.
The action belongs in the video prompt only. Never mix them.

## Mandatory process, in this order

1. Write the scene table first, with three separate columns per scene:
   - `SHEET SHOWS` - the frozen before-state, static, nothing happening.
   - `VIDEO DOES` - the action. This text NEVER goes into the sheet prompt.
   - `NEVER IN SHEET` - the result that must not be visible yet.
2. Check every `SHEET SHOWS` line: it must contain no action verb
   and no result word. Banned in sheet text: cutting, sliced, pouring,
   poured, full cup, baked, golden, cooked, opened, split, picked,
   washed, folded, melted, steaming finished dish.
   Rewrite any line that contains them into its before-state.
3. Build the sheet image prompt ONLY from the `SHEET SHOWS` lines
   plus the style lock. Do not paste the story summary,
   do not paste the `VIDEO DOES` column, do not describe the plot.
4. Generate the sheet. Inspect all 16 panels one by one against
   `NEVER IN SHEET`. Any panel showing the action or the result
   is rejected and regenerated before any video work starts.

## How to write a before-state line

Formula: [static composition] + [object untouched and intact] +
[hand or tool positioned, not yet acting] + [nothing has happened yet]

- Tool touches or hovers, it does not act: "knife blade resting on top
  of the whole uncut cake", never "knife cutting the cake".
- Container is empty or closed: "empty cup, teapot upright with lid on",
  never "pouring tea into the cup".
- Food is raw, pale, whole, closed: "pale raw dough in the pan",
  never "golden baked bread".
- Ingredient is still in place: "three strawberries still on the plant,
  hand reaching toward one, fingers not touching it yet".
- Tray, logs, ingredients are still outside: "tray of pale dough
  in front of the open oven, not inside yet".

## Sheet image prompt template

    Create one clean 4x4 storyboard sheet, 16 landscape 16:9 panels,
    read left to right, top to bottom, no text, no numbers, no watermark.
    Style: cozy-ghibli-detailed-v2. [paste 01_STYLE_LOCK.md]
    CRITICAL: every panel is a frozen moment BEFORE the action.
    Nothing has happened yet in any panel. No action in progress,
    no finished result, no cut food, no poured drink, no baked color,
    no picked fruit, no opened food. Objects are whole, intact,
    untouched, raw or empty. Hands are positioned but not yet acting.
    Same house, same window, same landscape, same hands,
    same [sleeve color] sweater sleeves in every panel.
    Panel 1: [SHEET SHOWS line 1, before-state only]
    Panel 2: [SHEET SHOWS line 2, before-state only]
    ... Panel 16: [SHEET SHOWS line 16, before-state only]

## Sheet format

- One sheet image, 4x4 grid, 16 panels, landscape 16:9 each.
- Clean sheet: no text, no numbers, no watermark.
  A labeled version for humans is a separate file.
- Cut the 16 panels from this same sheet into start frames.
  Do not regenerate panels one by one, or house, hands, and colors drift.
- Same house, window, landscape, hands, sleeve color, companion animal,
  and prop counts in every panel. Exactly the counts from the brief.
- Shot sizes keep changing: wide, medium, close-up, extreme close-up.
- One small background motion is planned per scene for the video
  (rain, ripples, fire, steam, curtain), but the panel itself is still.

## Hand rule, count them panel by panel

Hands are the easiest place for a sheet to turn into slop.

- Plan in the scene table exactly which panels contain hands.
  Hands appear only in panels where a hand is needed for the next motion.
  Every other panel has zero hands.
- No panel ever shows more than 2 hands. No extra or partial third hand
  at any edge, no extra fingers, no hands passing through objects.
- In the sheet prompt, state the hand count for every panel explicitly,
  for example `Panel 7: ... Exactly 2 hands.` and
  `Panel 8: ... Zero hands.`
- After generating, count the hands in all 16 panels one by one before
  showing the sheet. A panel with 3 hands is rejected and regenerated,
  even if everything else in the panel looks good.
- Count hero props the same way, panel by panel. If the brief says
  exactly 3 apples, 5 shrimp, or 6 croissants on a tray, every panel
  that shows them shows exactly that count.

## Reference sheets are not start-frame sheets

A shot-reference sheet is extracted keyframes from a finished video.
Its panels show actions in progress, and it may carry labels,
timestamps, and watermarks. Copy its style, detail level, color,
shot sizes, and sequence rhythm only.

Never copy a reference panel's action state, labels, or watermark
into the clean sheet. Convert every reference beat into its frozen
before-state first, then write the sheet prompt from those
before-state lines only.

## Quick test before generating any video

For every panel ask: "What is about to happen next?"
- Clear answer, and it has not happened yet: panel is correct.
- It is already happening, or already finished: panel is wrong.
  Regenerate it. Do not proceed to video with a wrong panel.
