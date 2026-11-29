Solutions for [Advent of Code](https://adventofcode.com/)

`2023/` and `2024/` are my own solutions. The `<year>-claude/` folders are runs by
Claude Code, driven by [`tools/aoc.py`](tools/aoc.py).

## Automation

`tools/aoc.py` follows the [automation guidelines](https://www.reddit.com/r/adventofcode/wiki/faqs/automation)
on the /r/adventofcode community wiki:

- Requests are throttled in `throttle()`: one at a time across all processes, at
  least 3 s apart, or 1 s for a request that directly follows the previous one (the
  input after the puzzle page). It runs only when a puzzle is being solved, never
  on a polling schedule, and it doesn't use the private leaderboard API.
- Inputs are cached after the first download in `cmd_fetch()` and never fetched
  again. To get a fresh copy, delete the day's `input` file and run `fetch`.
- The `User-Agent` in `USER_AGENT` names this repo and its maintainer's contact.
- Puzzle text and inputs are gitignored and aren't redistributed here.
