"""D12, Chapter 6, fig:gra-difference-constraints. Five difference constraints and their constraint graph.

The constraints are x2 - x1 <= 3, x3 - x2 <= -2, x4 - x3 <= 1, x1 - x4 <= 0 and x4 - x2 <= -3. The constraint x_j - x_i
<= b gives the arc (v_i, v_j) of weight b, and the extra vertex v0 has an arc of weight 0 to each v_i. The program runs
Bellman-Ford from v0, checks the solution x = delta(v0, v_i) = (-3, 0, -2, -3) and that every constraint holds, four of
them with equality, and checks that lowering the last bound to -4 leaves no solution: Bellman-Ford then reports a
negative cycle.
"""

import math

from mhb.figlib import FULL, figure, style

CONS = [(1, 2, 3), (2, 3, -2), (3, 4, 1), (4, 1, 0), (2, 4, -3)]   # (i, j, b) for x_j - x_i <= b
N = 4


def bellman_ford(cons):
    arcs = [(i, j, b) for i, j, b in cons] + [(0, i, 0) for i in range(1, N + 1)]
    D = [0] + [math.inf] * N
    for _ in range(N + 1):
        changed = False
        for i, j, b in arcs:
            if D[i] + b < D[j]:
                D[j], changed = D[i] + b, True
        if not changed:
            return D
    return None


DELTA = bellman_ford(CONS)
assert DELTA == [0, -3, 0, -2, -3]
assert all(DELTA[j] - DELTA[i] <= b for i, j, b in CONS)
assert sum(DELTA[j] - DELTA[i] == b for i, j, b in CONS) == 4
assert bellman_ford(CONS[:-1] + [(2, 4, -4)]) is None

ALT = ("Left: the five constraints x2 - x1 at most 3, x3 - x2 at most -2, x4 - x3 at most 1, x1 - x4 at most 0 and "
       "x4 - x2 at most -3. Right: the vertices v1, v2, v3, v4 in a row, with arrows v1 to v2 of weight 3, v2 to v3 of "
       "weight -2, v3 to v4 of weight 1, a curved arrow over the top from v4 back to v1 of weight 0, and a curved "
       "arrow from v2 to v4 of weight -3. Below the row is v0, with dashed arrows of weight 0 to all four. The "
       "values -3, 0, -2, -3 of delta stand beside v1 to v4.")

R = 0.22
POS = {i: (1.6 * (i - 1), 0.0) for i in range(1, N + 1)}
POS[0] = (2.4, -1.5)
HEIGHT = {(4, 1): 0.75, (2, 4): 0.42}


def bent(p, q, h, n=40):
    """Points of the quadratic curve from p to q rising h above the line, cut off at the circles."""
    (x0, y0), (x1, y1) = p, q
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 2 * h
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1
        if math.dist((x, y), p) > R + 0.04 and math.dist((x, y), q) > R + 0.04:
            pts.append((x, y))
    return pts


@figure("d12-gra-difference-constraints", size=(FULL * 0.9, 1.75), alt=ALT)
def difference(c):
    for k, (i, j, b) in enumerate(CONS):
        c.label((-3.2, 0.9 - 0.5 * k), rf"x_{j} - x_{i} \le {b}", pos="right", size="footnotesize")
    for i, j, b in CONS:
        pts = bent(POS[i], POS[j], HEIGHT.get((i, j), 0.0))
        c.path(pts, color="ink", width=style.CTRL, arrow="->", smooth=True)
        c.label(pts[len(pts) // 2], str(b), pos="above", size="scriptsize", gap=1.5)
    for i in range(1, N + 1):
        pts = bent(POS[0], POS[i], 0.0)
        c.path(pts, color="muted", width=style.CTRL, dash="dashed", arrow="->")
    for v, p in POS.items():
        c.circle(p, R, color="ink", width=style.CTRL, fill="white")
        c.label(p, rf"v_{v}", pos="center", size="footnotesize")
        if v:
            c.label(p, str(DELTA[v]), pos="below left" if p[0] < POS[0][0] else "below right",
                    size="scriptsize", color="accent", gap=7)
