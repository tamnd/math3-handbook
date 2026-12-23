"""G12, Chapter 8, fig:mtor-weyl.

The plane i t of SU(3) with three mirrors, the orbit of a point H under the Weyl group, and the chamber
theta_1 > theta_2 > theta_3.

The program checks that the orbit has one point in each of the six chambers and that each edge of the hexagon is
perpendicular to a mirror and is cut in half by it.
"""

import math

import numpy as np

from _mtor import PERM, flat
from mhb.figlib import FULL, figure, tint

H = np.array([2.2, -0.6, -1.6])
ORBIT = sorted((H[p] for p in PERM), key=lambda v: math.atan2(*flat(v)[::-1]))
assert len({tuple(np.argsort(v)) for v in ORBIT}) == 6
ROOTS = [np.array(r, float) for r in ([1, -1, 0], [0, 1, -1], [1, 0, -1])]
MIRROR = [flat(m) / np.linalg.norm(flat(m)) for m in ([1, 1, -2], [2, -1, -1], [1, -2, 1])]
for r, m in zip(ROOTS, MIRROR):
    assert abs(flat(r) @ m) < 1e-12
for v, w in zip(ORBIT, ORBIT[1:] + ORBIT[:1]):
    r = [k for k in range(3) if np.linalg.norm(np.cross(v - w, ROOTS[k])) < 1e-9]
    assert len(r) == 1 and abs(ROOTS[r[0]] @ (v + w)) < 1e-9
ALT = ("Three lines through one point cut the plane into six equal sectors, one of them shaded. Each sector contains one "
       "dot, and a dashed hexagon joins the six dots.")


@figure("g12-mtor-weyl", size=(0.65 * FULL, 2.9), alt=ALT)
def picture(c):
    L = 3.7
    c.path([(0, 0), L * MIRROR[0], L * MIRROR[1]], closed=True, color=None, fill=tint("accent", 0.8), layer=1)
    for m, name, pos in zip(MIRROR, (r"\theta_1 = \theta_2", r"\theta_2 = \theta_3", r"\theta_1 = \theta_3"),
                            ("above", "right", "right")):
        c.path([-L * m, L * m], color="ink", width=0.8)
        c.label(L * m, name, pos=pos, gap=4, size="footnotesize")
    pts = [flat(v) for v in ORBIT]
    c.path(pts, closed=True, color="muted", width=0.6, dash="dashed")
    for v, p in zip(ORBIT, pts):
        own = np.allclose(v, H)
        c.point(p, color="accent", r=2.2)
        if own:
            c.label(p, "H", pos="above right", gap=3)
