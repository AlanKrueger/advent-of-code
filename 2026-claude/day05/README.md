# 2026 Day 5: Rhythmic Factory

Mode: live · clock started 2026-12-05T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `26802` | 0:00:11 | — | — | 0 |
| 2 | `38501760` | 0:00:20 | — | — | 0 |

## Approach
Part 1: Simulate each button type on an integer display value and expand the set of reachable values three times from 0, then sum the distinct values.
Part 2: Flood fill over all reachable values, skipping any press whose result exceeds 9999 (the four-digit display limit). The state space has at most 10,000 values, so it runs instantly.

## Log
- Both parts matched the examples (4268 and 35332647) on the first run, and both answers were accepted on the first submission.
- I did not recognise this puzzle from training data.
