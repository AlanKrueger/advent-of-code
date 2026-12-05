import re
import sys


def parse(text):
    return re.findall(r"\[([^\]]+)\]", text)


def press(v, b):
    if b == "oct":
        return int(oct(v)[2:])
    if b == "bksp":
        return v // 10
    if b.startswith("*"):
        return v * int(b[1:])
    if b.startswith("/"):
        return v // int(b[1:])
    if "->" in b:
        a, c = b.split("->")
        return int(str(v).replace(a, c))
    return int(b) if v == 0 else int(str(v) + b)


def reach(buttons, n):
    seen = {0}
    frontier = {0}
    for _ in range(n):
        frontier = {press(v, b) for v in frontier for b in buttons}
        seen |= frontier
    return seen


def reach_all(buttons, limit=9999):
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for b in buttons:
            w = press(v, b)
            if w > limit:
                continue
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return seen


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    buttons = parse(open(path).read())
    print("part1:", sum(reach(buttons, n)))
    print("part2:", sum(reach_all(buttons)))


main()
