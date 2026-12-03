# 2026 Day 3: Foggy Forest

Mode: live · clock started 2026-12-03T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `411` | 0:00:14 | — | — | 0 |
| 2 | `2730` | 0:00:32 | — | — | 0 |

## Approach
Part 1: Count axis-aligned squares whose four corners are trees. Each row is a bitmask; for
every pair of rows `d` apart, AND them and count bits `c` where `c` and `c+d` are both set.

Part 2: Squares at any rotation. Each square is counted once by its unique edge vector
`(a, b)` with `a >= 1, b >= 0`; for each vector and starting row, AND the four shifted row
bitmasks for the corners and popcount the result. Runs in about 0.1 s.

## Log
- Both parts matched every example with a stated answer on the first run, and both
  answers were accepted first try.
- I didn't recognise this puzzle from training data.
