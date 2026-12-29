"""C17, Chapter 6, fig:vrnl-normals. The inward corner and its limiting normals at 0.

C = R^2 minus the open quadrant (0, inf)^2, drawn in the window [-1.4, 1.4]^2. Near (t, 0) with t > 0 the set is the
half plane x_2 <= 0, with the normals R_+(0, 1); near (0, t) it is x_1 <= 0, with R_+(1, 0). The program checks these
half planes on small discs around the drawn points, and that no v != 0 is a Frechet normal at 0: the four directions
(+-1, 0), (0, +-1) of C at 0 give some <v, d> > 0 for each unit v.
"""

import math

import numpy as np

from mhb.figlib import figure

H = 1.4
REGION = [(-H, -H), (H, -H), (H, 0.0), (0.0, 0.0), (0.0, H), (-H, H)]
FOOT = [0.45, 0.9]
SMALL = 0.32
BIG = 0.8


def in_c(x):
    return not (x[0] > 0 and x[1] > 0)


rng = np.random.default_rng(6)
for t in FOOT:
    for _ in range(400):
        d = rng.uniform(-0.2, 0.2, 2)
        p = np.array([t, 0.0]) + d
        assert in_c(p) == (p[1] <= 0)
        q = np.array([0.0, t]) + d
        assert in_c(q) == (q[0] <= 0)
DIRS = [np.array(d, float) for d in ((1, 0), (-1, 0), (0, 1), (0, -1))]
for a in np.linspace(0, 2 * math.pi, 361):
    v = np.array([math.cos(a), math.sin(a)])
    assert max(v @ d for d in DIRS) > 0.5

ALT = ("A shaded region that fills the picture except the upper right quadrant, so its boundary is a right angle "
       "that turns inward at the origin. Short grey arrows stand on the two boundary rays and point into the empty "
       "quadrant. At the origin two thick arrows point along the two rays, to the right and upward.")


@figure("c17-vrnl-normals", size=(2.9, 2.6), alt=ALT)
def normals(c):
    c.view(-H, H, -H, H)
    c.region(REGION, color="accent")
    c.path([(H, 0.0), (0.0, 0.0), (0.0, H)], color="ink", width=0.6)
    for t in FOOT:
        c.arrow((t, 0.0), (t, SMALL), color="muted", width=0.6)
        c.arrow((0.0, t), (SMALL, t), color="muted", width=0.6)
    c.arrow((0.0, 0.0), (BIG, 0.0), color="accent", width=1.4)
    c.arrow((0.0, 0.0), (0.0, BIG), color="accent", width=1.4)
    c.label((BIG, 0.0), "(1, 0)", pos="below", size="footnotesize", gap=3)
    c.label((0.0, BIG), "(0, 1)", pos="left", size="footnotesize", gap=3)
    c.point((0.0, 0.0), r=1.4)
    c.label((0.0, 0.0), "0", pos="below left", size="footnotesize", gap=3)
    c.label((-0.75, -0.75), "C", pos="center")
