import sys

SHAPES = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL'}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
DIRS = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
OPP = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}


def propagate(grid):
    H, W = len(grid), len(grid[0])
    dom = {}
    for r in range(H):
        for c in range(W):
            ch = grid[r][c]
            if ch == '#':
                continue
            dom[(r, c)] = {ch} if ch in SHAPES else set(SHAPES)

    def neighbor_can(pos, d, want):
        # can neighbor in direction d have connection toward us == want?
        r, c = pos
        dr, dc = DIRS[d]
        n = (r + dr, c + dc)
        if n not in dom:
            return not want
        return any((OPP[d] in SHAPES[t]) == want for t in dom[n])

    changed = True
    while changed:
        changed = False
        for pos, ds in dom.items():
            keep = {s for s in ds
                    if all(neighbor_can(pos, d, d in SHAPES[s]) for d in 'UDLR')}
            if keep != ds:
                dom[pos] = keep
                changed = True
    return dom


class Contra(Exception):
    pass


def solve_loop(grid):
    H, W = len(grid), len(grid[0])
    cells = [(r, c) for r in range(H) for c in range(W) if grid[r][c] != '#']
    cid = {p: i for i, p in enumerate(cells)}
    N = len(cells)
    edges = []  # (a, b)
    inc = [[] for _ in range(N)]  # list of (edge, dir)
    for (r, c), i in cid.items():
        for d, (dr, dc) in (('D', (1, 0)), ('R', (0, 1))):
            j = cid.get((r + dr, c + dc))
            if j is not None:
                e = len(edges)
                edges.append((i, j))
                inc[i].append((e, d))
                inc[j].append((e, OPP[d]))
    E = len(edges)
    # state: est (0 unknown, 1 on, -1 off), on count, end
    est = [0] * E
    on = [0] * N
    end = list(range(N))
    non = [0]

    def other(e, i):
        a, b = edges[e]
        return b if a == i else a

    def set_edge(st, e, v, q):
        est, on, end, non = st
        if est[e] == v:
            return
        if est[e] != 0:
            raise Contra
        est[e] = v
        a, b = edges[e]
        q.append(a)
        q.append(b)
        if v == 1:
            on[a] += 1
            on[b] += 1
            if on[a] > 2 or on[b] > 2:
                raise Contra
            ea, eb = end[a], end[b]
            non[0] += 1
            if ea == b:
                if non[0] != N:
                    raise Contra
                return
            end[ea] = eb
            end[eb] = ea
            # forbid closing the new path early
            if non[0] < N - 1:
                for f, _ in inc[ea]:
                    if est[f] == 0 and other(f, ea) == eb:
                        set_edge(st, f, -1, q)

    def prop(st, q):
        est, on, end, non = st
        while q:
            i = q.pop()
            unk = [f for f, _ in inc[i] if est[f] == 0]
            if on[i] == 2:
                for f in unk:
                    set_edge(st, f, -1, q)
            elif on[i] + len(unk) < 2:
                raise Contra
            elif on[i] + len(unk) == 2:
                for f in unk:
                    set_edge(st, f, 1, q)

    st = (est, on, end, non)
    q = []
    for (r, c), i in cid.items():
        ch = grid[r][c]
        if ch in SHAPES:
            for f, d in inc[i]:
                set_edge(st, f, 1 if d in SHAPES[ch] else -1, q)
            # shape needs both directions to exist
            dirs = {d for _, d in inc[i]}
            if not set(SHAPES[ch]) <= dirs:
                raise Contra
        q.append(i)
    prop(st, q)

    sys.setrecursionlimit(100000)
    nodes = [0]

    def search(st):
        nodes[0] += 1
        est, on, end, non = st
        if non[0] == N:
            return st
        best = None
        for i in range(N):
            if on[i] < 2:
                unk = [f for f, _ in inc[i] if est[f] == 0]
                k = (on[i] == 0, len(unk))
                if best is None or k < best[0]:
                    best = (k, unk)
                    if k == (False, 2):
                        break
        for f in best[1]:
            st2 = (est[:], on[:], end[:], non[:])
            try:
                q = []
                set_edge(st2, f, 1, q)
                prop(st2, q)
            except Contra:
                continue
            res = search(st2)
            if res:
                return res
        return None

    res = search(st)
    print('search nodes', nodes[0], file=sys.stderr)
    est = res[0]
    total = 0
    for i, (r, c) in enumerate(cells):
        ds = ''.join(sorted(d for f, d in inc[i] if est[f] == 1))
        s = next(k for k, v in SHAPES.items() if ''.join(sorted(v)) == ds)
        total += COST[s] * (1 + r + 1000 * c)
    return total


def main():
    fn = sys.argv[1] if len(sys.argv) > 1 else 'input'
    grid = [l for l in open(fn).read().split('\n') if l]
    dom = propagate(grid)
    total = 0
    for (r, c), ds in dom.items():
        if len(ds) == 1:
            s = next(iter(ds))
            total += COST[s] * (1 + r + 1000 * c)
    print('part1:', total)
    print('part2:', solve_loop(grid))


main()
