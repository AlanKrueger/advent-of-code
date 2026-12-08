# 2026 Day 8: Word Pass

Mode: live · clock started 2026-12-08T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `kpthpshfkpscgfkp` | 0:00:12 | — | — | 0 |
| 2 | `cgfkspthcgffhscg` | 0:00:25 | — | — | 0 |

## Approach
Part 1: Build the string directly. Step N appends `s[N-1:2N-1]` reversed, until the string covers the requested range (1-indexed start).
Part 2: The start position is about 1e14, too far to build. After k steps the length is `L0 + k(k+1)/2`, so for a position past the seed I find the step that wrote it with `isqrt`, then map it back to the source position `2*step - 2 - j`, where j is the offset inside that step's block. I repeat until the position falls inside the seed. Each lookup needs only a few iterations.

## Log
- I didn't recognise the puzzle.
- Both examples matched on the first run. A built-in assertion checks that the recursive lookup agrees with the directly built string for part 1. Both answers were correct on the first submit.
