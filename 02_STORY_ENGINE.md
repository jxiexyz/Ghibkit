# 02 Story Engine: many stories, no repetition

Goal: every video is a new story, but the feeling and structure stay the same.
Style, camera, and rhythm are locked. The story is what changes.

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
- Change at least 3 of these every story: setting, main ingredient, food,
  drink, accent flower/color, companion animal, sweater sleeve color.
- The opening is not always a stormy rice field. Rotate: rice fields,
  tea fields, village river, bamboo forest, cloudy coast, village road,
  farmhouse roof, flower meadow.
- The payoff is not always lifting food to camera. Rotate: split in half,
  stretchy pull, sauce pour, topping sprinkle, steam rising, first bite
  held back, first spoon lifted. Always stop before it is eaten up.
- Record every finished story in `templates/rotation_log.csv`.
  Without the log, the engine repeats itself. The log is its memory.

## The structure never changes

About 22 seconds, 16 scenes, hard cuts, uneven durations of 1.0-1.9 seconds.

- Scenes 1-6, outside: weather arrives, red accent, main ingredient
  is found or picked.
- Scenes 7-12, inside: ingredient is prepared, cooking process,
  the food transforms.
- Scene 13: the breath. Rainy window, companion animal, steam.
  The smallest motion in the video.
- Scenes 14-16, payoff: food is opened or cut, drink is poured,
  close-up of the food being lifted. Stop before it is eaten up.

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
