# 2026 Day 4: Perilous Pier

Mode: live · clock started 2026-12-04T05:00:00+00:00

| Part | Answer | Time from start | Local queue | Site cooldown | Wrong attempts |
|------|--------|-----------------|-------------|---------------|----------------|
| 1 | `7993` | 0:00:09 | — | — | 0 |
| 2 | `1709` | 0:00:18 | — | — | 0 |

## Approach
Part 1: For each barcode, find the smallest period p such that every residue class mod p has at most one distinct known color (`?` matches anything). Sum the periods.
Part 2: Same function on all lines concatenated into one string (24k chars). It runs in under a second because wrong periods fail early.

## Log
- Both examples matched on the first try (16 and 16), and both answers were accepted on the first submit.
