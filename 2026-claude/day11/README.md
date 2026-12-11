# 2026 Day 11: Sprawling Warehouse

Mode: live · clock started 2026-12-11T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `13916630` | 0:45:42 | — | — | 0 |
| 2 | `193503100371580` | 0:48:35 | — | — | 0 |

**These times are not comparable with the other days.** The scheduled run failed at
20:55 PT because the `claude` CLI's sign-in had expired, so nothing started at the
unlock. The puzzle was fetched about 45 minutes late, from an interactive session
after the owner saw the alert. Solving took about 3 minutes from the fetch.

## Approach
Part 1: run the program; every instruction is `acc + k` or `k - acc`, with an
optional `acc < Y` / `acc > Y` condition.

Part 2: count every integer the program sends to 2026. The reflections fold the
number line repeatedly, so there are about 1.9e14 of them. Push all integers
through as disjoint value intervals, each carrying how many starting values reach
each point in it; split at each condition's threshold and merge overlapping
intervals by adding counts. Only about 40 intervals exist at any step.

## Log
- Part 1 matched the example (3545) and was accepted.
- Part 2: tracking `x -> ±x + c` pieces of the domain matched the example's 40
  IDs exactly, but on the input the number of pieces doubled at every fold and it
  timed out. Counting backwards from 2026 value by value blew up the same way.
- Switched to weighted intervals over the accumulator's values. Checks: it gives
  40 on the example, the count doesn't change with the search bound, and it agrees
  with the piece enumeration on the first 10, 20, 30 and 40 input instructions.
  Accepted first try.
- I did not recognise the puzzle.
