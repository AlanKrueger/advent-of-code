# 2026 Day 10: Icy Expanse

Mode: live · clock started 2026-12-10T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `46134067200` | 0:00:21 | — | — | 0 |
| 2 | `951400800` | 0:04:10 | — | — | 0 |

## Approach
Part 1: BFS distances from each robot to each shelter, then a min-cost assignment
(`scipy.optimize.linear_sum_assignment`). Collisions are ignored, because robots
are interchangeable and any blocking can be resolved by swapping roles without
extra moves. In the input every robot sits in its own isolated compartment with
one shelter anyway.

Part 2: each robot's compartment becomes a small DFA over the four broadcast
moves (a blocked move is a self-loop). The answer is the shortest word that takes
every DFA to its shelter at the same time. Regions with one or two robots use
plain BFS over the product. Regions with more robots use A*, with the maximum
over all robot pairs of the exact pair-product distance to goal (precomputed by
reverse BFS) as the heuristic. The whole input runs in about 2 s.

## Log
- Part 1: the matching answer matched the example (48384) and was accepted on the
  first try.
- Part 2: plain product BFS matched the example (11424) but did not finish within
  the timeout on the 12-robot region (12 distinct 17-cell compartments). Switching
  to A* with the pairwise heuristic solved every region in under 2 s. On region 1
  it gave the same result as the BFS (30).
- I did not recognise this puzzle from training data.
