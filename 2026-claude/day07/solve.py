"""2026 day 7: every instruction line is a linear constraint on 2D locations.

Names may be defined several times, and X is never placed directly, so solve the
whole system exactly (Fractions, sparse Gauss-Jordan). x and y share the same
coefficient matrix, so each row carries a two-component right-hand side.
"""
import re
import sys
from fractions import Fraction


def parse(path):
    rows = []  # (coeffs {name: c}, rhs [x, y])
    for line in open(path).read().splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line)
        if m:
            rows.append(({m[1]: Fraction(1)}, [Fraction(int(m[2])), Fraction(int(m[3]))]))
            continue
        m = re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line)
        if m:
            d = {m[1]: Fraction(1)}
            d[m[4]] = d.get(m[4], 0) - 1
            rows.append(({k: v for k, v in d.items() if v}, [Fraction(int(m[2])), Fraction(int(m[3]))]))
            continue
        m = re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line)
        if m:
            d = {}
            for n, v in ((m[1], 2), (m[2], -1), (m[3], -1)):
                d[n] = d.get(n, 0) + Fraction(v)
            rows.append(({k: v for k, v in d.items() if v}, [Fraction(0), Fraction(0)]))
            continue
        raise ValueError(line)
    return rows


def solve(rows):
    """Return {name: (x, y)} for every name the system fully determines."""
    pivots = {}
    for d, r in rows:
        d, r = dict(d), list(r)
        while True:
            hit = next((v for v in d if v in pivots), None)
            if hit is None:
                break
            pd, pr = pivots[hit]
            f = d[hit]
            for k, val in pd.items():
                nv = d.get(k, 0) - f * val
                if nv:
                    d[k] = nv
                else:
                    d.pop(k, None)
            r = [r[0] - f * pr[0], r[1] - f * pr[1]]
        if not d:
            if r != [0, 0]:
                print("inconsistent constraint", file=sys.stderr)
            continue
        v = next(iter(d))
        f = d[v]
        d = {k: val / f for k, val in d.items()}
        r = [r[0] / f, r[1] / f]
        for pd, pr in pivots.values():
            if v in pd:
                g = pd[v]
                for k, val in d.items():
                    nv = pd.get(k, 0) - g * val
                    if nv:
                        pd[k] = nv
                    else:
                        pd.pop(k, None)
                pr[0] -= g * r[0]
                pr[1] -= g * r[1]
        pivots[v] = (d, r)
    return {v: tuple(r) for v, (d, r) in pivots.items() if len(d) == 1}


def fmt(p):
    return ",".join(str(v.numerator) if v.denominator == 1 else str(v) for v in p)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input"
    known = solve(parse(path))
    print("part1:", fmt(known["SHOVEL"]) if "SHOVEL" in known else None)
    print("part2:", fmt(known["X"]) if "X" in known else None)


if __name__ == "__main__":
    main()
