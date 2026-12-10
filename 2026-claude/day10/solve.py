import sys
from collections import deque
from scipy.optimize import linear_sum_assignment
import numpy as np


def bfs(grid, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != '#' and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return dist


def region_cost(grid):
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == '@']
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == 'S']
    INF = 10**9
    m = np.full((len(robots), len(shelters)), INF, dtype=np.int64)
    for i, rb in enumerate(robots):
        d = bfs(grid, rb)
        for j, s in enumerate(shelters):
            if s in d:
                m[i, j] = d[s]
    ri, ci = linear_sum_assignment(m)
    assert len(ri) == len(robots)
    total = int(m[ri, ci].sum())
    assert total < INF
    return total


DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def automaton(grid, start):
    cells = sorted(bfs(grid, start))
    idx = {p: i for i, p in enumerate(cells)}
    trans = []
    for r, c in cells:
        row = []
        for dr, dc in DIRS:
            n = (r + dr, c + dc)
            row.append(idx.get(n, idx[(r, c)]))
        trans.append(tuple(row))
    acc = frozenset(i for i, (r, c) in enumerate(cells) if grid[r][c] == 'S')
    return idx[start], tuple(trans), acc


def pair_dist(ta, aa, tb, ab):
    # exact distance-to-goal for every state of the product of two automata
    na, nb = len(ta), len(tb)
    rev = [[] for _ in range(na * nb)]
    for a in range(na):
        for b in range(nb):
            s = a * nb + b
            for d in range(4):
                rev[ta[a][d] * nb + tb[b][d]].append(s)
    INF = 10**9
    dist = [INF] * (na * nb)
    q = deque()
    for a in aa:
        for b in ab:
            dist[a * nb + b] = 0
            q.append(a * nb + b)
    while q:
        s = q.popleft()
        for p in rev[s]:
            if dist[p] == INF:
                dist[p] = dist[s] + 1
                q.append(p)
    return dist


def astar(starts, trs, accs):
    import heapq
    k = len(starts)
    sizes = [len(t) for t in trs]
    pairs = []
    for i in range(k):
        for j in range(i + 1, k):
            pairs.append((i, j, sizes[j], pair_dist(trs[i], accs[i], trs[j], accs[j])))

    def h(st):
        return max(pd[st[i] * nb + st[j]] for i, j, nb, pd in pairs)

    best = {starts: 0}
    heap = [(h(starts), 0, starts)]
    while heap:
        f, g, st = heapq.heappop(heap)
        if g > best.get(st, 1 << 60):
            continue
        if f == g:  # h == 0 means every pair (hence every robot) is in a shelter
            return g
        for d in range(4):
            ns = tuple(trs[i][st[i]][d] for i in range(k))
            if g + 1 < best.get(ns, 1 << 60):
                best[ns] = g + 1
                heapq.heappush(heap, (g + 1 + h(ns), g + 1, ns))
    raise ValueError('unreachable')


def broadcast_cost(grid):
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == '@']
    autos = list({automaton(grid, rb) for rb in robots})
    starts = tuple(a[0] for a in autos)
    trs = [a[1] for a in autos]
    accs = [a[2] for a in autos]
    k = len(autos)
    if k > 2:
        return astar(starts, trs, accs)
    seen = {starts}
    frontier = [starts]
    steps = 0
    while frontier:
        for st in frontier:
            if all(st[i] in accs[i] for i in range(k)):
                return steps
        nxt = []
        for st in frontier:
            for d in range(4):
                ns = tuple(trs[i][st[i]][d] for i in range(k))
                if ns not in seen:
                    seen.add(ns)
                    nxt.append(ns)
        frontier = nxt
        steps += 1
    raise ValueError('unreachable')


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'input'
    blocks = open(path).read().strip().split('\n\n')
    p1 = 1
    for b in blocks:
        p1 *= region_cost(b.splitlines())
    print(f'part1: {p1}')
    p2 = 1
    for b in blocks:
        p2 *= broadcast_cost(b.splitlines())
    print(f'part2: {p2}')


main()
