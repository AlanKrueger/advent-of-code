"""2026 day 11. Each instruction maps acc to acc + k or k - acc, optionally only
when acc is above or below a threshold.

Part 1 runs the program. Part 2 counts the integers the program sends to 2026.
The reflections fold the number line many times over, so there are about 1.9e14
of them. Instead of listing them, push every integer through the program as a
set of disjoint value intervals, each with a count of how many starting values
land on every point in it, and read off the count at 2026.
"""
import re
import sys

LINE = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?$")
BIG = 10 ** 30  # stands in for "all integers"; the count must not depend on it


def parse(path):
    prog = []
    for line in open(path).read().splitlines():
        if not line.strip():
            continue
        m = LINE.match(line.strip())
        assert m, line
        add, sub, op, y = m.groups()
        prog.append((int(add) if add is not None else None,
                     int(sub) if sub is not None else None,
                     op, int(y) if y is not None else None))
    return prog


def run(prog, acc):
    for add, sub, op, y in prog:
        if op == "<" and not acc < y:
            continue
        if op == ">" and not acc > y:
            continue
        acc = acc + add if add is not None else sub - acc
    return acc


def count_preimages(prog, target, big=BIG):
    ivs = [(-big, big, 1)]  # disjoint [a, b]: each value in it is reached w times
    for add, sub, op, y in prog:
        ev = {}

        def put(a, b, w):
            if a <= b:
                ev[a] = ev.get(a, 0) + w
                ev[b + 1] = ev.get(b + 1, 0) - w

        for a, b, w in ivs:
            if op is None:
                yes, no = (a, b), (1, 0)
            elif op == "<":
                yes, no = (a, min(b, y - 1)), (max(a, y), b)
            else:
                yes, no = (max(a, y + 1), b), (a, min(b, y))
            put(*no, w)
            if yes[0] <= yes[1]:
                if add is not None:
                    put(yes[0] + add, yes[1] + add, w)
                else:
                    put(sub - yes[1], sub - yes[0], w)
        # Sweep the start/end events back into disjoint weighted intervals.
        ivs, w, prev = [], 0, None
        for k in sorted(ev):
            if w:
                ivs.append((prev, k - 1, w))
            w += ev[k]
            prev = k
    return sum(w for a, b, w in ivs if a <= target <= b)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input"
    item = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
    prog = parse(path)
    print(f"part1: {run(prog, item)}")
    n = count_preimages(prog, item)
    assert n == count_preimages(prog, item, BIG * 10 ** 10), "count depends on the bound"
    print(f"part2: {n}")


if __name__ == "__main__":
    main()
