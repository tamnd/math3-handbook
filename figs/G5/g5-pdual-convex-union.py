"""G5, Chapter 11, fig:pdual-convex-union. Three convex open sets in the plane and the intersections that the
induction uses.

U_1 and U_2 are the ellipses with centres (-+0.8, 0.5) and half axes 1.0 and 0.7; U_3 is the ellipse with centre
(0, -0.2) and half axes 2.0 and 0.5. The sets U_1 cap U_3 and U_2 cap U_3 are shaded; they overlap in U_1 cap U_2
cap U_3, which is darker. The program checks, on a grid of step 0.02, that both intersections are not empty, that
(U_1 cup U_2) cap U_3 is their union, and that the ellipses have positive half axes, so that they are convex.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.linspace(0, 2 * math.pi, 240, endpoint=False)
E = {1: (-0.8, 0.5, 1.0, 0.7), 2: (0.8, 0.5, 1.0, 0.7), 3: (0.0, -0.2, 2.0, 0.5)}
assert all(e[2] > 0 and e[3] > 0 for e in E.values())


def ell(e):
    return np.stack([e[0] + e[2] * np.cos(A), e[1] + e[3] * np.sin(A)], axis=1)


def inside(p, e):
    return ((p[0] - e[0]) / e[2]) ** 2 + ((p[1] - e[1]) / e[3]) ** 2 < 1


def meet(*keys):
    """The intersection of convex ellipses: the boundary points of each that lie in all the others, by angle."""
    pts = [p for k in keys for p in ell(E[k]) if all(inside(p, E[j]) for j in keys if j != k)]
    pts = np.array(pts)
    m = pts.mean(axis=0)
    return pts[np.argsort(np.arctan2(pts[:, 1] - m[1], pts[:, 0] - m[0]))]


G = [(x, y) for x in np.arange(-2.2, 2.2, 0.02) for y in np.arange(-1.0, 1.3, 0.02)]
S13 = {p for p in G if inside(p, E[1]) and inside(p, E[3])}
S23 = {p for p in G if inside(p, E[2]) and inside(p, E[3])}
assert S13 and S23
assert {p for p in G if (inside(p, E[1]) or inside(p, E[2])) and inside(p, E[3])} == S13 | S23

ALT = ("Two ovals U one and U two side by side and overlapping, and a long flat oval U three below them that crosses "
       "both. The parts where U three meets U one and where U three meets U two are shaded, and their small common "
       "part, where all three meet, is darker.")


@figure("g5-pdual-convex-union", size=(FULL * 0.7, 1.75), alt=ALT)
def plot(c):
    c.region(meet(1, 3), color="accent", k=0.7)
    c.region(meet(2, 3), color="accent", k=0.7)
    c.region(meet(1, 2, 3), color="accent", k=0.45)
    for k in (1, 2, 3):
        c.path(ell(E[k]), color="ink", width=0.8, dash="dashed", closed=True)
    c.label((-1.25, 0.75), "U_1", pos="center", size="footnotesize")
    c.label((1.25, 0.75), "U_2", pos="center", size="footnotesize")
    c.label((0.0, -0.48), "U_3", pos="center", size="footnotesize")
    c.view(-2.2, 2.2, -1.0, 1.3)
