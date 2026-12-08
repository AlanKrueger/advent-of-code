import sys
from math import isqrt


def parse(path):
    d = {}
    for line in open(path):
        if ':' in line:
            k, v = line.split(':', 1)
            d[k.strip()] = v.strip()
    return d['Seed'], int(d['Password start']), int(d['Password length'])


def extend(seed, need):
    s = list(seed)
    n = 1
    while len(s) < need:
        s.extend(reversed(s[n - 1:2 * n - 1]))
        n += 1
    return s


def char_at(seed, p):
    # p is 0-indexed. Length after step k is L0 + k(k+1)/2.
    L0 = len(seed)
    while p >= L0:
        q = p - L0  # offset into the appended region
        k = (isqrt(8 * q + 1) - 1) // 2  # steps fully before q: k(k+1)/2 <= q
        while k * (k + 1) // 2 > q:
            k -= 1
        while (k + 1) * (k + 2) // 2 <= q:
            k += 1
        step = k + 1
        j = q - k * (k + 1) // 2  # offset within step's block
        p = 2 * step - 2 - j
    return seed[p]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'input'
    seed, start, length = parse(path)
    s = extend(seed, start - 1 + length)
    print('part1:', ''.join(s[start - 1:start - 1 + length]))
    # sanity: recursive lookup agrees with the built string
    assert all(char_at(seed, i) == s[i] for i in range(len(s)))
    st = start + 100000000000000 - 1
    print('part2:', ''.join(char_at(seed, st + i) for i in range(length)))


main()
