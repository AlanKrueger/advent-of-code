# 2026 Day 2: Fulminating Farmland

Mode: live · clock started 2026-12-02T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `3840` | 0:00:10 | — | — | 0 |
| 2 | `6493` | 0:00:19 | — | — | 0 |

## Approach
Part 1: The waypoints cycle through six colors, so the distance from color `c` to the next waypoint of color `t` is `(t - c - 1) mod 6 + 1`. Sum it over the program.
Part 2: Count each color, then simulate greedily. At each step take the remaining color that is farthest ahead: the current color (distance 6) first, then the color before it (5), and so on.

## Log
- Both parts matched every example on the first try and were accepted on the first submit. I did not recognise the puzzle.
- The example programs are short strings given in the puzzle text, so `solve.py` takes a literal program as its argument when no file with that name exists (e.g. `python3 solve.py obbvb`).
