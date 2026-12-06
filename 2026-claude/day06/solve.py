import sys
from collections import defaultdict, deque


def parse(path):
    adj = defaultdict(set)
    for line in open(path).read().split('\n'):
        line = line.strip()
        if not line:
            continue
        a, rest = line.split('-', 1)
        for b in rest.split(','):
            b = b.strip()
            if b:
                adj[a].add(b)
                adj[b].add(a)
    return adj


def bfs(adj, s):
    d = {s: 0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)
    return d


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'input'
    adj = parse(path)
    corners = [u for u in adj if len(adj[u]) == 2]
    assert len(corners) == 4, corners
    ds = [bfs(adj, c) for c in corners]
    n = int(round(len(adj) ** 0.5))
    assert n * n == len(adj) and n % 2 == 1, (n, len(adj))
    h = n - 1
    mids = [u for u in adj if all(d[u] == h for d in ds)]
    assert len(mids) == 1, mids
    print(f"part1: {mids[0]}")

    # part 2: grid coordinates from distances to two adjacent corners
    d0 = ds[0]
    d1 = next(d for d in ds[1:] if d[corners[0]] == h)
    pos = {}
    for u in adj:
        a, b = d0[u], d1[u]
        pos[u] = ((a + b - h) // 2, (a - b + h) // 2)
    # args: anchors as "id=x,y" and query id
    anchors = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
    query = '2026'
    for arg in sys.argv[2:]:
        if '=' in arg:
            k, v = arg.split('=')
            anchors[k] = tuple(map(int, v.split(',')))
        else:
            query = arg
    mats = []
    for a, b in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        mats.append(((a, -b), (b, a)))
        mats.append(((a, b), (b, -a)))
    found = []
    for scale in range(1, 200):
        for M in mats:
            def tr(p, t=(0, 0)):
                return (scale * (M[0][0] * p[0] + M[0][1] * p[1]) + t[0],
                        scale * (M[1][0] * p[0] + M[1][1] * p[1]) + t[1])
            k0 = next(iter(anchors))
            q0 = tr(pos[k0])
            t = (anchors[k0][0] - q0[0], anchors[k0][1] - q0[1])
            if all(tr(pos[k], t) == v for k, v in anchors.items()):
                found.append(tr(pos[query], t))
        if found:
            break
    assert len(found) == 1, found
    print(f"part2: {found[0][0]},{found[0][1]}")


main()
