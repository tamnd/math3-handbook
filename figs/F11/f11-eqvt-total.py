"""F11, Chapter 3, fig:eqvt-total. A family of maps over a base with three points and its total map.

The base is {0, 1, 2}. The columns P(x) have 2, 3 and 1 points and the columns Q(x) have 2, 2 and 1 points. The
maps are g_0 = (1, 0), g_1 = (0, 0, 1) and g_2 = (0). Above each point x of the base the program draws the column
P(x) on the left and the column Q(x) on the right, and an arrow from each point u of P(x) to g_x(u) in Q(x).
Together the arrows draw tot(g), which keeps x. The program computes tot(g) from the g_x and marks the fiber of
tot(g) over (1, 0). It checks that this fiber has the points (1, 0) and (1, 1), that its size is the size of the
fiber of g_1 over 0, that for every point (x, v) the two fibers have the same size, and that no arrow passes
closer than 0.08 to a point that is not one of its ends.
"""

import numpy as np

from mhb.figlib import figure, tint

W, H = 4.8, 2.5
P, Q = [2, 3, 1], [2, 2, 1]
G = [[1, 0], [0, 0, 1], [0]]
TOT = {(x, u): (x, G[x][u]) for x in range(3) for u in range(P[x])}
for x in range(3):
    for v in range(Q[x]):
        assert sum(1 for w in TOT.values() if w == (x, v)) == sum(1 for u in range(P[x]) if G[x][u] == v)
MARK = (1, 0)
FIBER = [w for w, img in TOT.items() if img == MARK]
assert FIBER == [(1, 0), (1, 1)] and len(FIBER) == G[1].count(0)
CX = [0.9, 2.4, 3.9]
HALF = 0.36
BASE, Y0, DY = 0.35, 0.95, 0.45


def ppos(x, u):
    return np.array([CX[x] - HALF, Y0 + DY * u])


def qpos(x, v):
    return np.array([CX[x] + HALF, Y0 + DY * v])


def seg_dist(p, a, b):
    t = np.clip(np.dot(p - a, b - a) / np.dot(b - a, b - a), 0, 1)
    return np.linalg.norm(p - (a + t * (b - a)))


DOTS = [ppos(x, u) for x in range(3) for u in range(P[x])] + [qpos(x, v) for x in range(3) for v in range(Q[x])]
for (x, u), (y, v) in TOT.items():
    a, b = ppos(x, u), qpos(y, v)
    for d in DOTS:
        if not (np.allclose(d, a) or np.allclose(d, b)):
            assert seg_dist(d, a, b) > 0.08, (x, u, d)
ALT = ("A base of three points 0, 1, 2 in a row. Above each point stand two columns of dots: the column P(x) on the "
       "left and the column Q(x) on the right. P(0), P(1), P(2) have 2, 3 and 1 dots, and Q(0), Q(1), Q(2) have 2, "
       "2 and 1 dots. In each pair an arrow goes from each dot of P(x) to a dot of Q(x). Above 1 the bottom dot of "
       "Q(1) is marked, and the two dots of P(1) whose arrows end there are marked in the same color.")


@figure("f11-eqvt-total", size=(W, H), alt=ALT)
def total(c):
    c.view(0, W, 0, H)
    c.segment((CX[0] - 0.7, BASE), (CX[2] + 0.7, BASE), color="muted", width=0.5)
    top = Y0 + DY * (max(P) - 1)
    for x in range(3):
        c.point((CX[x], BASE), str(x), pos="below", color="muted", size="footnotesize")
        for x0, n in ((CX[x] - HALF, P[x]), (CX[x] + HALF, Q[x])):
            c.rounded_rect(x0 - 0.13, Y0 - 0.17, x0 + 0.13, Y0 + DY * (n - 1) + 0.17, 0.1, color="muted",
                           width=0.4, fill=tint("light", 0.6))
        c.label((CX[x] - HALF, top + 0.3), f"P({x})", pos="center", size="scriptsize")
        c.label((CX[x] + HALF, top + 0.3), f"Q({x})", pos="center", size="scriptsize")
    for (x, u), (y, v) in TOT.items():
        p, q = ppos(x, u), qpos(y, v)
        d = (q - p) / np.linalg.norm(q - p)
        c.path([p + 0.07 * d, q - 0.09 * d], color="series2" if (y, v) == MARK else "series1", width=0.6,
               arrow="->")
    for x in range(3):
        for u in range(P[x]):
            c.point(ppos(x, u), color="series2" if (x, u) in FIBER else "ink")
        for v in range(Q[x]):
            c.point(qpos(x, v), color="series2" if (x, v) == MARK else "ink")
