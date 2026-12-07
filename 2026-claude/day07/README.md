# 2026 Day 7: Lava Flows

Mode: live · clock started 2026-12-07T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `14478,11722` | 0:00:12 | — | — | 0 |
| 2 | `15654,19830` | 0:01:00 | — | — | 0 |

## Approach
Each instruction line is a linear equation on 2D points: a fixed position, an offset
from another point, or a midpoint (`2Z - A - B = 0`). `solve.py` builds the whole system
and runs exact sparse Gauss–Jordan elimination with `Fraction`, using one coefficient
matrix and a two-component right-hand side (x, y).

Part 1: read off `SHOVEL`. (The first submission used plain memoised recursion over
one rule per name, which happened to give the same value.)
Part 2: `X` is never placed directly and names can have several definitions, so
propagation alone can't reach it. The full linear solve determines `X` uniquely.

## Log
- Part 1: recursive lookup matched the example (`10185,13797`) and was accepted.
- Part 2: found that `X` is only ever referenced, and that about 20 names are defined
  more than once. Constraint propagation that solves one unknown at a time
  left 612 of 915 names unknown, including `X`.
- Switched to exact linear elimination (814 independent equations, none conflicting).
  Part 2 has no example, so the check was that the same solve reproduces the
  accepted part 1 `SHOVEL` value. Accepted first try.
- I did not recognise the puzzle.
