# Scene Engine — how the reference video works, shot by shot

Analyzed 2026-12-18 from the user's approved reference video
(36.18s, 720x1280, 30fps, wide cinematic band, 18 shots, hard cuts).
This is the engine for building start frames. Style rules live in
STYLE_ANALYSIS.md and 01_STYLE_LOCK.md. This file is about MOTION and
STATE: what each shot does, and what its start frame must show.

## The one rule

Every shot = ONE action, ONE locked camera. Duration is FREE: the
video does not need to be 36 seconds or 18 shots. Structure matters,
not length. A story can be 12 shots or 24 shots, 20 seconds or 60.
What must hold: cause-effect chain, one action per shot, start frame
before the action, final meal hold.
The start frame shows the state BEFORE the action completes:
ingredient whole, hand just touching, pot empty, shrimp still gray.
The video then performs exactly that one action and hard-cuts.
Never two actions in one shot. Never camera movement.

## Shot table (reference video)

| # | Time | Shot | Start frame shows | Action in video | End state |
|---|------|------|-------------------|-----------------|-----------|
| 1 | 0.0–1.2 | Water garden | Hand holding wooden ladle of water over carrot tops, soil close crop | Ladle tilts, water pours in one arc onto leaves | Leaves wet, droplets |
| 2 | 1.2–2.6 | Pick tomato | Hand reaching to red tomato on vine, green tomatoes behind | Fingers close, twist, tomato detaches | Tomato in hand |
| 3 | 2.6–3.6 | Basket tomato | Basket with 1 tomato, hand entering with second | Hand lowers tomato into basket | 2 tomatoes in basket |
| 4 | 3.6–5.0 | Pull onions | Two hands gripping green onion stalks in dark soil | Hands pull up, bulbs and roots emerge with soil | Onions free, roots dangling |
| 5 | 5.0–6.2 | Pull herbs | Hands gripping herb bunch and small onion | Pull up, shake soil off roots | Herbs free |
| 6 | 6.2–7.3 | Fill basket | Basket with tomatoes, hands adding onions and herbs | Items placed in, arranged | Full basket: tomato, onion, herb, eggplant |
| 7 | 7.3–10.4 | Wash in stream | Two hands holding eggplant over clear stream, basket on rock left | Hands rub and turn eggplant under water, then tomato, then herbs; ripples spread | Vegetables clean, dripping |
| 8 | 10.4–13.3 | Cut on board | Whole eggplant and tomato on wooden board on flat rock | Knife slices eggplant rounds, then tomato slices, then chops green onion | Neat piles: eggplant rounds, tomato slices, chopped onion |
| 9 | 13.3–17.6 | Fry eggplant | Empty iron pot over fire between stones, oil poured | Eggplant chunks added, stirred with chopsticks, edges turn golden | Eggplant softening in oil |
| 10 | 17.6–20.9 | Add tomato + water | Pot of eggplant, board of tomato slices entering | Tomato slices slide in, water poured from ladle, soy sauce drizzled | Pot full, broth forming |
| 11 | 20.9–24.2 | Simmer | Hand placing wooden lid on pot | Lid on, steam, lid lifted, bubbling stew, chopped onion sprinkled, ladle stirs | Finished stew steaming |
| 12 | 24.2–25.3 | Serve stew | Wooden bowl held beside pot, ladle full | Ladle pours stew into bowl | Bowl full |
| 13 | 25.3–26.8 | Grill shrimp raw | 5 gray raw shrimp on wire grill over charcoal, hands holding grill | Shrimp begin to curl, first pink spots | Shrimp half pink |
| 14 | 26.8–29.1 | Turn shrimp | Tongs gripping one shrimp, others pink-orange | Tongs flip each shrimp | All shrimp orange, curled |
| 15 | 29.1–31.2 | Lemon squeeze | Hand holding lemon half over grilled shrimp | Lemon squeezed, droplets fall | Shrimp glistening |
| 16 | 31.2–32.0 | Remove shrimp | Tongs lifting shrimp off grill | Shrimp moved one by one | Grill nearly empty |
| 17 | 32.0–33.0 | Plate shrimp | Large green leaf on rock, tongs placing shrimp | Shrimp arranged on leaf | 4 shrimp on leaf |
| 18 | 33.0–36.2 | Final meal | Rock table: onigiri on leaf, stew bowl steaming, shrimp on leaf, glass of ice water | Nothing moves except steam curls and stream ripples | Hold 3s, end |

## How the video works (mechanics)

1. **Cause-effect chain, no gaps.** Water, harvest, basket, wash, cut,
   cook, serve, grill, plate, eat. Every shot's end state is the next
   shot's start state. The basket fills item by item and stays filled.
   Tomato count, onion count, shrimp count never change without an
   on-screen action.
2. **State change is the story.** Raw gray shrimp become orange.
   Whole tomato becomes slices. Empty pot becomes stew. Each shot
   exists to change exactly one state. If nothing changes, the shot
   does not exist, except the final hold.
3. **Hands enter, act, exit.** Hands come from frame edges, do the
   action with real contact (grip, twist, rub, slice), then leave or
   hold still. No floating objects. Tools appear only when used:
   ladle, knife, chopsticks, tongs, lemon.
4. **Camera locked, subject centered, close crop.** The action fills
   the band. Background is the immediate surface: soil, stream stones,
   board, pot rim. No establishing vista inside action shots.
5. **Secondary motion only.** Ripples, steam, flame, drips, bubbling.
   Everything else is still. This is what keeps it from AI slop.
6. **Timing (flexible).** Harvest shots short, about 1–1.5s. Wash and
   cut longer, about 3s (three items, same action repeated). Cooking
   3–4s. Final hold about 3s. Total length follows the story, never
   force a fixed duration or shot count.
7. **Repetition with variation.** Wash eggplant, tomato, herbs in one
   shot. Cut three items in one shot. Same action, different item,
   no new camera. Efficient and calm.
8. **Payoff composition.** Final shot shows every dish made in the
   video together on the rock: stew, shrimp, onigiri, ice water.
   Steam and ripples only. This shot is the thumbnail.

## Start frame engine (for sheet generation)

For each shot, write three columns before generating anything:

- **SHEET SHOWS** (the start frame): state before action. Whole
  ingredient, hand just touching or gripping, tool in position,
  counts exact, background surface only.
- **VIDEO DOES**: the single action, direction, and end state.
  One verb. Pull, pour, slice, stir, flip, squeeze, place.
- **NEVER IN SHEET**: the completed action. No already-cut slices
  before the knife shot, no orange shrimp before grilling, no full
  basket before harvest, no steam before cooking.

Sheet rules:
- 16–18 panels, one per shot, in story order.
- Each panel is a full frame composition, not a thumbnail of a scene.
- Panel 1 is the opening action (water, pick, gather), never a vista.
- Last panel is the final meal hold with all dishes.
- Counts locked across panels: write the count in the brief
  (2 tomatoes, 5 shrimp, 3 onigiri) and check every panel.
- Generate panels as separate full frames, assemble sheet with code.
- Attach the fixed style example to every generation.

## Story template (any new story)

1. Opening care action: water, feed, gather, open, light fire.
2. Harvest or collect 2–4 ingredients, one shot each, basket fills.
3. Wash or clean in stream or basin, one shot, items repeated.
4. Cut or prepare on board, one shot, piles form.
5. Cook main dish: pot or pan, add items in order, lid, steam.
6. Serve into bowl.
7. Second dish or side: grill, fry, bake, state color change.
8. Season or finish: lemon, herbs, sauce drizzle.
9. Plate on leaf or dish.
10. Final meal hold: all dishes together, steam and ripples, 3s.

Cooking is the core. The opening lead-in rotates: fishing, harvesting,
washing, foraging, market, garden. Ingredients and setting rotate via
02_STORY_ENGINE.md so stories never repeat.


## Animation method (how to animate each shot)

- **Camera: NO zoom, NO pan, NO tilt, NO dolly, NO shake. Locked.**
  The frame does not move at all. Only things inside the frame move.
  Zoom of any kind is a reject.
- **One action per clip.** Animate exactly the VIDEO DOES column:
  hands enter from the edge, perform the action with real contact,
  then hold or exit. Nothing else starts moving.
- **Secondary motion only:** water ripples, steam curls, flame flicker,
  drips, bubbling, leaf sway. Small and slow.
- **State change must be visible:** raw to cooked color, whole to cut,
  empty to full. Animate the change, do not cut to the result inside
  the same shot.
- **Hard cuts between shots.** No transitions, no morphing, no fade.
  The next shot starts from the previous end state.
- **Start frame is the first frame.** Feed the sheet panel as the
  start frame image. The prompt describes only the one action and
  the secondary motion. Never describe the next shot.
- **Reject:** zoom, camera drift, morphing objects, extra hands,
  changing counts, background coming alive, style drift.
