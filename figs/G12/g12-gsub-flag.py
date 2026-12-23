"""G12, Chapter 3, fig:gsub-flag.

(a) A line E_1 in a plane E_2 through 0 in R^3, with the plane z = 1. (b) The plane z = 1 with the point p of E_1 and the
line of E_2.

The program checks that p is in both, and that E_1 lies in E_2.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

P = np.array([0.35, 0.25, 1.0])
U = np.array([1.0, 0.45, 0.0])
NORMAL = np.cross(P, U)
assert abs(NORMAL @ P) < 1e-12 and abs(NORMAL @ U) < 1e-12 and P[2] == 1 and U[2] == 0
for t in (-1, 0.5, 1):
    q = P + t * U
    assert abs(NORMAL @ q) < 1e-12 and q[2] == 1
ALT = ("On the left a tilted plane through 0 that contains a line, and a horizontal plane above 0 that cuts both. On the "
       "right the horizontal plane from above, with a line and a point on it.")
LO, HI = -1.15, 1.75


def end(s):
    """The value t at which P + t U leaves the square, for the sign s."""
    ts = [(c - P[i]) / U[i] for i in (0, 1) for c in (LO, HI)]
    return min(t for t in ts if t > 0) if s > 0 else max(t for t in ts if t < 0)


T0, T1 = end(-1), end(1)


@figure("g12-gsub-flag", size=(FULL, 2.6), panels=2, ratios=(1.25, 1.0), share=False, view=(-62, 20), alt=ALT)
def flag(l, r):
    l.polygon3([(LO, LO, 1), (HI, LO, 1), (HI, HI, 1), (LO, HI, 1)], fill="ink", k=0.88, opacity=0.8)
    l.polygon3([-0.45 * P + T0 * U, -0.45 * P + T1 * U, 1.7 * P + T1 * U, 1.7 * P + T0 * U], fill="accent", k=0.8,
               opacity=0.8)
    l.segment3(P + T0 * U, P + T1 * U, color="accent", width=1.4)
    l.segment3(-0.7 * P, 2.0 * P, color="ink", width=1.3)
    l.label(2.0 * P, "E_1", pos="above", gap=3)
    l.label(-0.45 * P + T1 * U, "E_2", pos="right", gap=4, color="accent")
    l.label((LO, LO, 1), "z = 1", pos="left", gap=4)
    l.point((0, 0, 0), "0", pos="below right", gap=5)
    l.point(P, r=1.9)
    r.path([(LO, LO), (HI, LO), (HI, HI), (LO, HI)], closed=True, color="muted", width=0.6, fill=tint("ink", 0.94))
    r.path([(P + T0 * U)[:2], (P + T1 * U)[:2]], color="accent", width=1.4)
    r.point(P[:2], "p", pos="above left", gap=4)
    r.label((P + 0.75 * T1 * U)[:2], r"\ell", pos="below right", gap=4, color="accent")
