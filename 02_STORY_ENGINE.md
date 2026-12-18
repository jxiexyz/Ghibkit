# 02 Story Engine: many stories, no repetition

Goal: every video is a new story, but the feeling and rhythm stay the same.
Style and camera are locked. The story is completely free.

Stories are NOT only cooking. Any small rural life activity works:
pulling vegetables and washing them in the river, harvesting, fishing,
collecting eggs, laundry before a storm, repairing a bicycle or a fence,
feeding ducks, planting seedlings, beachcombing, kite flying, fireflies.
Cooking is one option among many, never the default every time.
What matters is one clear activity chain with cause and effect:
start a task, carry it through step by step, finish with a payoff.
Example chain: pull daikon from the soil, basket them, wash them
in the clear river, slice and pickle them, hold the jar up to the light.

## Picking a story, use one method only

Fast method, run the script:

    python3 engine/pick_story.py
    python3 engine/pick_story.py --commit

The script picks one story seed from `engine/story_bank.json` whose food,
setting, and accent were not used in the last 5 stories in
`templates/rotation_log.csv`. `--commit` records the pick in the log
so the next story does not repeat it.

Manual method: read the log, pick an unused seed, write its brief
with `templates/story_brief.md`.

## Anti-repetition rules

- Never repeat the same main food within the last 5 stories.
- Never repeat a setting + food combination that was already used.
- Change at least 3 of these every story: setting, activity, main
  ingredient or material, food or finished result, drink, accent
  flower/color, companion animal, sweater sleeve color.
- Never run the same activity type twice in a row: cooking, harvesting,
  washing, repairing, animal care, and play must rotate.
- The opening is not always a stormy rice field. Rotate: rice fields,
  tea fields, village river, bamboo forest, cloudy coast, village road,
  farmhouse roof, flower meadow.
- The payoff is not always lifting food to camera. Rotate: split in half,
  stretchy pull, sauce pour, topping sprinkle, steam rising, first bite
  held back, first spoon lifted. Always stop before it is eaten up.
- Record every finished story in `templates/rotation_log.csv`.
  Without the log, the engine repeats itself. The log is its memory.

## The structure never changes

About 26 seconds, 16 scenes, hard cuts, uneven durations of 1.1-2.2 seconds.

This is a rhythm, not a fixed plot. Adapt the beats to the activity:
- Scene 1: establishing wide shot, house, garden, river, or fields.
- Scenes 2-5: the task begins outdoors, weather may turn,
  ingredient or material is gathered, picked, caught, or found.
- Scenes 6-12: the activity chain, one step per scene, in order:
  wash, carry, chop, repair, plant, feed, build, cook, assemble.
  Each scene's end state is the next scene's starting point.
- Scene 13: transformation or quiet moment, cheese melts, water
  ripples, steam rises, rain on the window, animal watching.
- Scenes 14-15, payoff: finished result close-up, jar held to light,
  dish served, kite climbing, ducklings in a row, cheese pull.
- Scene 16: reaction or closing shot, cat at the table, dog on the path,
  finished work in the landscape. Stop before the moment is used up.

Cause and effect must connect: the ingredient picked in the early scenes
is the ingredient cooked in the middle and eaten at the end.
The same props reappear at least 3 times so 16 fast cuts feel like one story.

## One story = one locked brief

Lock these in the brief before making the sheet. They never change midway:

- Title, setting, opening weather
- Main ingredient and its exact count, for example exactly 3 strawberries,
  1 hero daifuku
- Final food and companion drink
- Sweater sleeve color, companion animal if any
- House, window, landscape outside the window
- The red accent: torii, bridge, flower, fruit, umbrella, lantern

If the brief is not locked, do not generate the sheet.
A sheet that keeps changing midway is the main source of AI slop.
