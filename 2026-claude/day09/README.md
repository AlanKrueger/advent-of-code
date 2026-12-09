# 2026 Day 9: Peaceful Parlor

Mode: live · clock started 2026-12-09T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `8020142987` | 0:00:25 | — | — | 0 |
| 2 | `8785514260` | 0:01:09 | — | — | 0 |

## Approach
Part 1: Each non-obstruction cell gets a domain of the six pipe shapes. Repeated arc
consistency removes any shape whose connection in some direction can't be matched by
the neighbor (an edge or `#` counts as "no connection"). Cells left with a single shape
are scored.

Part 2: The board becomes a Hamiltonian-cycle problem on edges between adjacent cells.
Each cell needs exactly two "on" edges. The solver also tracks path endpoints and turns
off any edge that would close a loop before every cell is included. A backtracking search
was written as a fallback, but propagation alone solved the whole input (1 search node).

## Log
- Both parts matched every example on the first run and were accepted on the first submission.
- I didn't recognise this puzzle from training data.
