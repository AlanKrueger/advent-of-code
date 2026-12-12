import sys, re
from collections import deque
fn = sys.argv[1]; EXP = int(sys.argv[2])
txt = open(fn).read()
parts = re.split(r'Room "(.)":', txt)
rec, mun = {}, {}
for i in range(1, len(parts), 2):
    lines = [l for l in parts[i + 1].split('\n') if l.strip()]
    n = len(lines) // 2
    rec[parts[i]] = lines[:n]; mun[parts[i]] = lines[n:]
m = rec['T']
for _ in range(EXP):
    m = [''.join(rec[ch][i] for ch in row) for row in m for i in range(len(rec['T']))]
g = [''.join(mun[ch][i] for ch in row) for row in m for i in range(len(mun['T']))]
n = len(g)
d = [[-1] * n for _ in range(n)]
q = deque()
for r in range(n):
    if g[r][0] == '.':
        d[r][0] = 0; q.append((r, 0))
while q:
    r, c = q.popleft()
    if c == n - 1:
        print(d[r][c]); break
    for nr, nc in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
        if 0 <= nr < n and 0 <= nc < n and g[nr][nc] == '.' and d[nr][nc] < 0:
            d[nr][nc] = d[r][c] + 1; q.append((nr, nc))
