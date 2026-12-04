import sys


def min_period(s):
    n = len(s)
    for p in range(1, n + 1):
        ok = True
        for r in range(p):
            seen = None
            for i in range(r, n, p):
                c = s[i]
                if c == '?':
                    continue
                if seen is None:
                    seen = c
                elif seen != c:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return p
    return n


def main():
    fn = sys.argv[1] if len(sys.argv) > 1 else 'input'
    lines = [l.strip() for l in open(fn) if l.strip()]
    print('part1:', sum(min_period(l) for l in lines))
    print('part2:', min_period(''.join(lines)))


main()
