import sys, re, heapq
from collections import deque
from functools import lru_cache

fn = sys.argv[1] if len(sys.argv) > 1 else 'input'
EXP = int(sys.argv[2]) if len(sys.argv) > 2 else 8
txt = open(fn).read()
parts = re.split(r'Room "(.)":', txt)
rec, mun = {}, {}
for i in range(1, len(parts), 2):
    name = parts[i]
    lines = [l for l in parts[i + 1].split('\n') if l.strip()]
    n = len(lines) // 2
    rec[name] = lines[:n]
    mun[name] = lines[n:]
K = len(rec['T'])
N = len(mun['T'][0])
c = N // 2
INF = float('inf')
# doors: 0=up,1=right,2=down,3=left
DPOS = [(0, c), (c, N - 1), (N - 1, c), (c, 0)]
for nm, g in mun.items():
    for (r, cc) in DPOS:
        assert g[r][cc] == '.', (nm, r, cc)


def bfs(g, s):
    n = len(g)
    d = {s: 0}
    q = deque([s])
    while q:
        r, cc = q.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, cc + dc
            if 0 <= nr < n and 0 <= nc < n and g[nr][nc] == '.' and (nr, nc) not in d:
                d[(nr, nc)] = d[(r, cc)] + 1
                q.append((nr, nc))
    return d


# info for a room: (M 4x4, A[4] from left boundary, B[4] to right boundary, AB)
@lru_cache(None)
def info(name, level):
    if level == 0:
        g = mun[name]
        M = []
        for s in DPOS:
            d = bfs(g, s)
            M.append([d.get(t, INF) for t in DPOS])
        # left boundary set: all '.' in col 0
        def multi(col):
            d = {}
            q = deque()
            for r in range(N):
                if g[r][col] == '.':
                    d[(r, col)] = 0
                    q.append((r, col))
            while q:
                r, cc = q.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, cc + dc
                    if 0 <= nr < N and 0 <= nc < N and g[nr][nc] == '.' and (nr, nc) not in d:
                        d[(nr, nc)] = d[(r, cc)] + 1
                        q.append((nr, nc))
            return d
        dl = multi(0)
        dr_ = multi(N - 1)
        A = [dl.get(t, INF) for t in DPOS]
        B = [dr_.get(t, INF) for t in DPOS]
        AB = min([dl.get((r, N - 1), INF) for r in range(N)])
        return (tuple(map(tuple, M)), tuple(A), tuple(B), AB)
    grid = rec[name]
    subs = [[info(grid[r][cc], level - 1) for cc in range(K)] for r in range(K)]
    # nodes: (r,c,door), 'S', 'T'
    def nbrs(node):
        if node == 'S':
            for r in range(K):
                M, A, B, AB = subs[r][0]
                for d in range(4):
                    if A[d] < INF:
                        yield (r, 0, d), A[d]
                if K == 1:
                    yield 'T', AB
            return
        r, cc, d = node
        M, A, B, AB = subs[r][cc]
        for e in range(4):
            if e != d and M[d][e] < INF:
                yield (r, cc, e), M[d][e]
        if cc == K - 1 and B[d] < INF:
            yield 'T', B[d]
        dr, dc = [(-1, 0), (0, 1), (1, 0), (0, -1)][d]
        nr, nc = r + dr, cc + dc
        if 0 <= nr < K and 0 <= nc < K:
            yield (nr, nc, (d + 2) % 4), 1

    def dijk(src):
        dist = {src: 0}
        pq = [(0, 0, src)]
        cnt = 1
        while pq:
            dd, _, u = heapq.heappop(pq)
            if dd > dist[u]:
                continue
            if u == 'T':
                continue
            for v, w in nbrs(u):
                nd = dd + w
                if nd < dist.get(v, INF):
                    dist[v] = nd
                    heapq.heappush(pq, (nd, cnt, v))
                    cnt += 1
        return dist
    cdoors = [(0, c_k, 0), (c_k, K - 1, 1), (K - 1, c_k, 2), (c_k, 0, 3)]
    M = []
    Bv = []
    for s in cdoors:
        d = dijk(s)
        M.append([d.get(t, INF) for t in cdoors])
        Bv.append(d.get('T', INF))
    d = dijk('S')
    A = [d.get(t, INF) for t in cdoors]
    AB = d.get('T', INF)
    return (tuple(map(tuple, M)), tuple(A), tuple(Bv), AB)


c_k = K // 2
sys.setrecursionlimit(10000)
print('part1:', info('T', EXP + 1)[3])
