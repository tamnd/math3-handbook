"""G1, Chapter 4, fig:tcon-separation. A subset of the plane and two open sets that separate it.

The set A is the union of two closed blobs A_1 and A_2, each given by r <= R(1 + 0.15 cos 3t) about its centre. The
open sets U and V are open ellipses. The program samples A and checks that A_1 lies in U and misses V, that A_2 lies
in V and misses U, and that U and V meet at a point outside A.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C1, C2, R = np.array([-1.25, -0.1]), np.array([1.25, -0.1]), 0.5
EU = (np.array([-0.75, 0.1]), 1.35, 1.0)          # centre and half axes of U
EV = (np.array([0.75, 0.1]), 1.35, 1.0)


def blob(c, t, s=1.0):
    r = s * R * (1 + 0.15 * math.cos(3 * t))
    return c + r * np.array([math.cos(t), math.sin(t)])


def inside(e, p):
    (c, a, b) = e
    return ((p[0] - c[0]) / a) ** 2 + ((p[1] - c[1]) / b) ** 2 < 1


TS = np.linspace(0, 2 * math.pi, 200, endpoint=False)
A1 = [blob(C1, t, s) for t in TS for s in (0.0, 0.5, 1.0)]
A2 = [blob(C2, t, s) for t in TS for s in (0.0, 0.5, 1.0)]
assert all(inside(EU, p) and not inside(EV, p) for p in A1)
assert all(inside(EV, p) and not inside(EU, p) for p in A2)
assert inside(EU, (0, 0.6)) and inside(EV, (0, 0.6))


def ellipse(e, n=160):
    (c, a, b) = e
    return [(c[0] + a * math.cos(t), c[1] + b * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


ALT = ("Two small filled blobs side by side, A_1 on the left and A_2 on the right. A dashed ellipse U surrounds the "
       "left blob and a dashed ellipse V the right one; the two ellipses overlap in a lens in the middle, which holds "
       "no point of either blob.")


@figure("g1-tcon-separation", size=(FULL * 0.8, 1.9), alt=ALT)
def separation(c):
    c.view(-2.2, 2.2, -1.0, 1.2)
    for e, name, x in ((EU, "U", -2.0), (EV, "V", 2.0)):
        c.path(ellipse(e), color="muted", width=0.8, dash="dashed", closed=True)
        c.label((x, 0.78), name, pos="center", size="footnotesize", color="muted")
    for ctr, name in ((C1, "A_1"), (C2, "A_2")):
        c.region([blob(ctr, t) for t in TS], color="accent", k=0.55, edge="accent")
        c.label(ctr, name, pos="center", size="footnotesize")
