import os
import sys

COLORS = "roygbv"


def part1(prog):
    cur = 0
    total = 0
    for ch in prog:
        t = COLORS.index(ch)
        total += (t - cur - 1) % 6 + 1
        cur = t
    return total


def part2(prog):
    counts = [prog.count(c) for c in COLORS]
    cur = 0
    total = 0
    for _ in range(len(prog)):
        # farthest first: same color (6), then cur-1 (5), cur-2 (4), ...
        for d in range(6, 0, -1):
            t = (cur + d) % 6
            if counts[t]:
                counts[t] -= 1
                total += d
                cur = t
                break
    return total


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "input"
    if os.path.exists(arg):
        text = open(arg).read()
    else:
        text = arg  # allow a literal program for the examples
    prog = "".join(c for c in text if c in COLORS)
    print(f"part1: {part1(prog)}")
    print(f"part2: {part2(prog)}")


if __name__ == "__main__":
    main()
