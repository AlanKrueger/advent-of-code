# 2026 Day 12: Unfathomable Workshop

Mode: live · clock started 2026-12-12T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `877580941424508` | 0:01:26 | — | — | 0 |
| 2 | `0` | 0:01:30 | — | — | 0 |

## Approach
Part 1: The map is room `T` expanded recursively 9 levels deep (8 expansions plus the starting template), then every name is replaced by a 19x19 mundane maze. For each (room, level) pair the solver memoizes a summary: the 4x4 distance matrix between the room's four center doors, the distance from the left boundary to each door, from each door to the right boundary, and left boundary to right boundary. A level-L summary comes from running Dijkstra over the 19x19 grid of level-(L-1) summaries. Mundane rooms are handled with BFS. The answer is the left-boundary-to-right-boundary value for `T` at the top level.
Part 2: Free final star, claimed with answer 0.

## Log
- The summaries only track the center door of each composite side, so they could miss shortest paths that cross between sub-rooms through off-center doors. To check this I wrote `brute.py`, a full-grid BFS. It agreed with the solver on the 25x25 example (40), the example after 1 expansion (222) and the real input with 0 expansions (1232). The solver also reproduced the example's 8-expansion answer (19472200). Part 1 was correct on the first submit.
- I don't recognize this puzzle from training data.
