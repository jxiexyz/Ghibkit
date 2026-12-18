# Adaptive shot and keyframe worksheet
Duplicate rows as needed; do not force a 16-panel count.
Use one shot row per continuous camera setup. Each shot may contain multiple anchors. Fill the manifest after planning.

| Shot ID | Start–end | Camera/transition | Entry state | Physical action and secondary motion | Exit state |
|---|---|---|---|---|---|
| S01 | 0–1.5 | Wide, opening | ... | ... | ... |
| S02 | 1.5–3 | POV close, hard cut | equals S01 exit | ... | ... |

| Shot ID | Panel ID | Time | Role | Exact visible composition (hand count, current props, position and state) |
|---|---|---|---|---|
| S01 | P01 | 0 | START | ... |
| S02 | P02 | 1.5 | START | ... |
| S02 | P03 | 2.8 | RESULT | ... |

For reference mode use SAMPLE instead, actual timestamps and observations, not invented before-state. For original mode every shot has a START at its boundary; future results must not appear in the start frame of that action. A later shot can begin with prior finished state visible. Generate imagery one frame at a time, not all panels in a single grid.
