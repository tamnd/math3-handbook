"""D12, Chapter 6, fig:gra-floyd-warshall. The distance tables D(0) to D(4) of the Floyd-Warshall algorithm.

The graph has the vertices 1 to 4 and the arcs 12, 13, 23, 24, 32, 41 of weights 6, -2, 5, 2, 3, 0. The program runs
alg:gra-floyd-warshall, keeps the table after each round k, and marks the entries that round k lowers. It checks the
tables against the values stated in the text, checks the counts 2, 2, 3, 3 of lowered entries, and checks D(4) against
the least weight of all paths, found by trying every path.
"""

import math
from itertools import permutations

from mhb.figlib import FULL, figure, style, tint

N = 4
W = {(1, 2): 6, (1, 3): -2, (2, 3): 5, (2, 4): 2, (3, 2): 3, (4, 1): 0}
INF = math.inf


def floyd_warshall():
    D = [[0 if i == j else W.get((i, j), INF) for j in range(1, N + 1)] for i in range(1, N + 1)]
    tables, lowered = [[row[:] for row in D]], [set()]
    for k in range(N):
        low = set()
        for i in range(N):
            for j in range(N):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
                    low.add((i, j))
        tables.append([row[:] for row in D])
        lowered.append(low)
    return tables, lowered


def least_path(s, t):
    if s == t:
        return 0
    best = INF
    for k in range(N - 1):
        for mid in permutations([v for v in range(1, N + 1) if v not in (s, t)], k):
            p = (s,) + mid + (t,)
            if all(e in W for e in zip(p, p[1:])):
                best = min(best, sum(W[e] for e in zip(p, p[1:])))
    return best


TABLES, LOWERED = floyd_warshall()
I = INF
assert TABLES[0] == [[0, 6, -2, I], [I, 0, 5, 2], [I, 3, 0, I], [0, I, I, 0]]
assert TABLES[1] == [[0, 6, -2, I], [I, 0, 5, 2], [I, 3, 0, I], [0, 6, -2, 0]]
assert TABLES[2] == [[0, 6, -2, 8], [I, 0, 5, 2], [I, 3, 0, 5], [0, 6, -2, 0]]
assert TABLES[3] == [[0, 1, -2, 3], [I, 0, 5, 2], [I, 3, 0, 5], [0, 1, -2, 0]]
assert TABLES[4] == [[0, 1, -2, 3], [2, 0, 0, 2], [5, 3, 0, 5], [0, 1, -2, 0]]
assert [len(s) for s in LOWERED[1:]] == [2, 2, 3, 3]
assert all(TABLES[4][i - 1][j - 1] == least_path(i, j) for i in range(1, N + 1) for j in range(1, N + 1))

ALT = ("Left: a graph on the vertices 1 to 4 with the arrows 1 to 2 of weight 6, 1 to 3 of weight -2, 2 to 3 of "
       "weight 5, 3 to 2 of weight 3, 2 to 4 of weight 2 and 4 to 1 of weight 0. Right: five 4 by 4 tables D0 to D4. "
       "D0 holds the arc weights, with 0 on the diagonal and infinity where there is no arc. Small grey numbers "
       "name the rows and the columns. In each later table the entries that the round lowers are shaded. The last "
       "table has the rows 0 1 -2 3, then 2 0 0 2, then 5 3 0 5, then 0 1 -2 0.")

R = 0.19
POS = {1: (0, 0.55), 2: (1.7, 0.55), 3: (0.85, 1.5), 4: (0.85, -0.4)}
BEND = {(2, 3): 0.15, (3, 2): 0.15}
WPOS = {(1, 2): "below", (1, 3): "above left", (2, 3): "left", (3, 2): "above right", (2, 4): "below right",
        (4, 1): "below left"}
X0, GAP, CELL = 2.75, 2.05, 0.38


def bent(p, q, h, n=40):
    """Points of the quadratic curve from p to q bulging h times the length to the left, cut off at the circles."""
    (x0, y0), (x1, y1) = p, q
    cx, cy = (x0 + x1) / 2 - 2 * h * (y1 - y0), (y0 + y1) / 2 + 2 * h * (x1 - x0)
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1
        if math.dist((x, y), p) > R + 0.04 and math.dist((x, y), q) > R + 0.04:
            pts.append((x, y))
    return pts


def show(x):
    return r"\infty" if x == INF else str(x)


@figure("d12-gra-floyd-warshall", size=(FULL, 1.5), alt=ALT)
def floyd(c):
    for (u, v), w in W.items():
        pts = bent(POS[u], POS[v], BEND.get((u, v), 0.0))
        c.path(pts, color="ink", width=style.CTRL, arrow="->", smooth=True)
        c.label(pts[len(pts) // 2], str(w), pos=WPOS[(u, v)], size="scriptsize", gap=1.5)
    for v, p in POS.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill="white")
        c.label(p, str(v), pos="center", size="footnotesize")
    top = 1.15
    for k, T in enumerate(TABLES):
        x0 = X0 + k * GAP
        c.label((x0 + 2 * CELL, top + 0.55), rf"D^{{({k})}}", pos="center", size="footnotesize")
        for i in range(N):
            c.label((x0 + (i + 0.5) * CELL, top + 0.15), str(i + 1), pos="center", size="tiny", color="muted")
            c.label((x0 - 0.15, top - (i + 0.5) * CELL), str(i + 1), pos="center", size="tiny", color="muted")
        for i in range(N):
            for j in range(N):
                x, y = x0 + j * CELL, top - i * CELL
                fill = tint("accent", 0.75) if (i, j) in LOWERED[k] else "white"
                c.path([(x, y), (x + CELL, y), (x + CELL, y - CELL), (x, y - CELL)], closed=True, fill=fill,
                       color="muted", width=style.CONSTR)
                c.label((x + CELL / 2, y - CELL / 2), show(T[i][j]), pos="center", size="scriptsize")
