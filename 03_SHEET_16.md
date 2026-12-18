# 03 The 16-Panel Sheet: make this first, before any video

The sheet is the visual contract. The video only animates the sheet.
If the sheet is consistent, the video almost certainly is too.
If the sheet is already slop, do not generate video. Fix the sheet.

## Sheet format

- One sheet image, 4x4 grid, 16 panels, read left to right, top to bottom.
- Every panel is landscape 16:9. The clean sheet has no text, no numbers,
  no watermark, so it can be attached to the video model.
- If a labeled version is needed for humans, make it a separate file.
  Never mix labels into the clean sheet.
- Cut the sheet panels into 16 start frames, one per scene, for
  image-to-video. Cut them from the same sheet. Do not regenerate them
  one by one, or the house, hands, and colors will drift between scenes.

## THE MOST IMPORTANT RULE: panel = before the action

Every panel shows the state BEFORE the action happens.
The video performs the transformation inside the shot:
initial state, then action, then result, then hard cut.

RIGHT examples:
- The cake is still WHOLE, the knife just touches the surface,
  then the knife cuts through.
- The teapot stands upright beside an EMPTY cup,
  then it tilts and tea streams in.
- The dough is still PALE in the oven, then it bakes golden.
- The tray is still OUTSIDE the oven, then it is pushed in.
- Hands hold logs OUTSIDE the stove, then the logs are placed
  and the hands withdraw.
- The fruit is still on the plant, the hand reaches without touching,
  then it picks.
- The daifuku is still a WHOLE round ball, the thread just touches
  the top, then it is split open.

WRONG examples, reject the panel:
- The cake is already cut in the panel. No action is left to animate.
- The tea is already in the cup. The bread is already golden.
  The fruit is already in the basket in the picking scene.
- The end state of the previous scene is reused as the next panel
  with no new initial state.

Quick test for every panel: ask "what motion will happen from this image?"
If the answer is unclear, or the action is already finished,
the panel is wrong.

## Sheet consistency

- Same house, window, and landscape outside the window in every indoor panel.
- Same POV hands, same sweater sleeve color, never a face.
- Same companion animal, only in the panels where it is planned.
- Prop counts stay fixed: if the brief says 3 strawberries and 1 hero
  daifuku, no panel may show 5 strawberries or 2 daifuku.
- One red accent per outdoor panel. Keep it quiet.
- Shot sizes keep changing: wide, medium, close-up, extreme close-up,
  back to wide.
- Every panel has one action about to happen, plus one small background
  motion: rain, ripples, fire, steam, curtain, clouds.

## A scene table must accompany the sheet

Fill in `templates/scene_table.md` before generating video. Columns:
number, duration, shot, initial state in the panel, action in the video,
end state. If a row cannot be filled in clearly, that scene is not ready.
