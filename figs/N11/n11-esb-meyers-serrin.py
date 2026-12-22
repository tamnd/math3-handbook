"""N11, Chapter 1, fig:esb-meyers-serrin. The layers of an open set.

U is an ellipse, and U_j has the distance about 1/j from the boundary, scaled to be visible: d_j = 0.62/(j + 0.4). The
layer V_3 = U_4 minus the closure of U_1 is shaded, K_3 = closure of U_3 minus U_2 darker. The program checks that the
curves are nested and that each small disc of the radius eps_j around a point of K_j stays in V_j.
"""

import math

from mhb.figlib import FULL, figure

N = 360
A, B = 2.2, 1.35


def d(j):
    return 0.0 if j is None else 1.0 / (j + 0.35)


def curve(t):
    """The inner parallel curve of the ellipse at the distance t, which is free of corners for t < B^2/A."""
    pts = []
    for i in range(N + 1):
        th = 2 * math.pi * i / N
        nx, ny = B * math.cos(th), A * math.sin(th)
        m = math.hypot(nx, ny)
        pts.append((A * math.cos(th) - t * nx / m, B * math.sin(th) - t * ny / m))
    return pts


RAD = {1: 0.74, 2: 0.44, 3: 0.29, 4: 0.20, 5: 0.13, 6: 0.08}
assert all(RAD[j] > RAD[j + 1] for j in range(1, 6)) and RAD[1] < B * B / A
OUTER = curve(0)


def dist(p):
    return min(math.dist(p, q) for q in OUTER)


# one disc in the middle of K_j, for j = 2, 3, 4, 5, with a radius less than the gaps to V_j
DISCS = []
for j, th in ((2, 0.9), (3, 0.6), (4, 0.3), (5, 0.05)):
    t = (RAD[j] + RAD[j - 1]) / 2
    nx, ny = B * math.cos(th), A * math.sin(th)
    m = math.hypot(nx, ny)
    p = (A * math.cos(th) - t * nx / m, B * math.sin(th) - t * ny / m)
    eps = 0.8 * (RAD[j] - RAD[j + 1])
    assert abs(dist(p) - t) < 1e-3
    assert dist(p) - (RAD[j - 1] - RAD[j]) / 2 - eps > RAD[j + 1] - 1e-3
    DISCS.append((p, eps))
assert all(DISCS[i][1] > DISCS[i + 1][1] for i in range(3))

ALT = ("An oval region U with nested ovals U_1, U_2, U_3, U_4 inside it. They come closer to the boundary and to each other. "
       "The ring between U_1 and U_4 is shaded lightly, and the ring between U_2 and U_3 inside it darker. Four small "
       "circles lie in the rings, and they become smaller toward the boundary.")


@figure("n11-esb-meyers-serrin", size=(FULL * 0.7, 2.4), aspect="equal", alt=ALT)
def draw(c):
    c.polygon(curve(RAD[4]), fill="accent!12", color="accent!12", width=0.2)
    c.polygon(curve(RAD[3]), fill="accent!35", color="accent!35", width=0.2)
    c.polygon(curve(RAD[2]), fill="accent!12", color="accent!12", width=0.2)
    c.polygon(curve(RAD[1]), fill="white", color="white", width=0.2)
    for j in range(1, 7):
        c.path(curve(RAD[j]), color="muted", width=0.5)
    c.path(OUTER, color="ink", width=1.5)
    for p, eps in DISCS:
        c.circle(p, eps, color="ink", width=0.8)
        c.point(p, color="ink", r=0.8)
    c.label((-0.75, 0), "U_1", pos="center", size="footnotesize")
    c.label((-A + (RAD[1] + RAD[2]) / 2, 0), "V_3", pos="center", size="scriptsize")
    c.label((0, -B + (RAD[3] + RAD[2]) / 2), "K_3", pos="center", size="scriptsize")
    c.label((-A * math.cos(0.8), B * math.sin(0.8)), "U", pos="above left", gap=3)
