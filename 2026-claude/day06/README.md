# 2026 Day 6: Obscured Airfield

Mode: live · clock started 2026-12-06T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `987` | 0:00:11 | — | — | 0 |
| 2 | `31,53` | 0:00:27 | — | — | 0 |

## Approach
Part 1: The input is an adjacency list of an n×n grid graph (n odd). The four degree-2 nodes are the corners. BFS from each corner, and the centre is the node at distance n−1 from all four.

Part 2: Recover each node's grid position (r, c) from its BFS distances to two adjacent corners, then try all 8 rotations/reflections (and integer scale factors) with a translation fixed by light 1 until lights 1, 2 and 3 all land on their given coordinates. Then map light 2026 the same way.

## Log
- Both parts matched the example (6, and 12,22 with the example anchors) and were accepted on the first try.
- I didn't recognise this puzzle from training data.
