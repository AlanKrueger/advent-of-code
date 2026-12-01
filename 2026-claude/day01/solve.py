import sys
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "input"
ids = [int(x) for x in open(path).read().split()]
c = Counter(ids)
top = c.most_common()
p = 1
for v, _ in top[:3]:
    p *= v
print("debug top:", top[:5], file=sys.stderr)
print(f"part1: {p}")
low = sorted(c.items(), key=lambda kv: kv[1])
print("debug low:", low[:5], file=sys.stderr)
q = 1
for v, _ in low[:3]:
    q *= v
print(f"part2: {q}")
