import sys


def parse(path):
    rows = [l for l in open(path).read().split('\n') if l.strip()]
    return rows


def bits(rows):
    out = []
    for r in rows:
        v = 0
        for i, ch in enumerate(r):
            if ch == '#':
                v |= 1 << i
        out.append(v)
    return out


def part1(rows):
    b = bits(rows)
    n = len(b)
    total = 0
    for r in range(n):
        for d in range(1, n - r):
            x = b[r] & b[r + d]
            if x:
                total += bin(x & (x >> d)).count('1')
    return total


def sh(x, k):
    # bit c of result = bit c+k of x
    return x >> k if k >= 0 else x << (-k)


def part2(rows):
    # Each square counted once via its unique edge vector (a, b) with a >= 1, b >= 0
    # (column step a, row step b); corners: (r,c), (r+b,c+a), (r+a+b,c+a-b), (r+a,c-b).
    B = bits(rows)
    n = len(B)
    total = 0
    for a in range(1, n):
        for b in range(0, n - a):
            for r in range(n - a - b):
                x = B[r] & sh(B[r + b], a)
                if not x:
                    continue
                x &= sh(B[r + a + b], a - b)
                if not x:
                    continue
                x &= sh(B[r + a], -b)
                if x:
                    total += bin(x).count('1')
    return total


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'input'
    rows = parse(path)
    print(f"part1: {part1(rows)}")
    print(f"part2: {part2(rows)}")


if __name__ == '__main__':
    main()
