"""F11, Chapter 3, fig:eqvt-total. A family of maps over a base with three points and its total map.

The base is {0, 1, 2}. The columns P(x) have 2, 3 and 1 points and the columns Q(x) have 2, 2 and 1 points. The
maps are g_0 = (1, 0), g_1 = (0, 0, 1) and g_2 = (0). The left block draws the columns of P, the right block the
columns of Q, each column above its point of the base. Arrows from the left block to the right block draw tot(g).
The program computes tot(g) from the g_x, and marks the fiber of tot(g) over (1, 0). It checks that this fiber
has the points (1, 0) and (1, 1), that it has the size of the fiber of g_1 over 0, and that for every point
(x, v) the fiber of tot(g) has the size of the fiber of g_x over v.
"""

import numpy as np

from mhb.figlib import figure

W, H = 5.3, 2.6
P, Q = [2, 3, 1], [2, 2, 1]
G = [[1, 0], [0, 0, 1], [0]]
TOT = {(x, u): (x, G[x][u]) for x in range(3) for u in range(P[x])}
for x in range(3):
    for v in range(Q[x]):
        assert sum(1 for w in TOT.values() if w == (x, v)) == sum(1 for u in range(P[x]) if G[x][u] == v)
MARK = (1, 0)
FIBER = [w for w, img in TOT.items() if img == MARK]
assert FIBER == [(1, 0), (1, 1)] and len(FIBER) == G[1].count(0)
LX, RX, DX = 0.6, 3.4, 0.6
BASE, Y0, DY = 0.3, 0.95, 0.45


def ppos(x, u):
    return np.array([LX + DX * x, Y0 + DY * u])


def qpos(x, v):
    return np.array([RX + DX * x, Y0 + DY * v])


ALT = ("Two blocks of columns over the same base of three points 0, 1, 2. The left block P has columns of 2, 3 and "
       "1 points, the right block Q has columns of 2, 2 and 1 points. Arrows go from each point of the left block to "
       "a point of the same column number in the right block. The point (1, 0) of the right block is marked, and the "
       "two points (1, 0) and (1, 1) of the left block that go to it are marked in the same color.")


@figure("f11-eqvt-total", size=(W, H), alt=ALT)
def total(c):
    c.view(0, W, 0, H)
    for x0, sizes, name in ((LX, P, "P"), (RX, Q, "Q")):
        c.segment((x0 - 0.3, BASE), (x0 + 2 * DX + 0.3, BASE), color="muted", width=0.5)
        for x in range(3):
            c.point((x0 + DX * x, BASE), str(x), pos="below", color="muted", size="scriptsize")
            c.segment((x0 + DX * x, BASE + 0.12), (x0 + DX * x, Y0 + DY * (sizes[x] - 1) + 0.15), color="light",
                      width=0.5)
        c.label((x0 - 0.3, Y0 + DY), name, pos="left", size="footnotesize")
    for (x, u), (y, v) in TOT.items():
        p, q = ppos(x, u), qpos(y, v)
        d = (q - p) / np.linalg.norm(q - p)
        col = "series2" if (y, v) == MARK else "light"
        c.path([p + 0.08 * d, q - 0.08 * d], color=col, width=0.6, arrow="->")
    for x in range(3):
        for u in range(P[x]):
            c.point(ppos(x, u), color="series2" if (x, u) in FIBER else "ink")
        for v in range(Q[x]):
            c.point(qpos(x, v), color="series2" if (x, v) == MARK else "ink")
    c.label(qpos(*MARK), "(1, 0)", pos="below right", color="series2", size="scriptsize")
    c.label(((LX + RX) / 2 + DX, 2.4), r"\mathrm{tot}(g)", pos="center", size="footnotesize")
