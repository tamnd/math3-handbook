"""N7, Chapter 7, fig:wtop-mazur. Averages of unit vectors in l^2.

The convex combinations of e_1, e_2, e_3 in R^3 form a triangle. Its point nearest to 0 is the centre (e_1 + e_2 +
e_3)/3, of the norm 1/sqrt(3). In l^2 the average of e_1, ..., e_n has the norm 1/sqrt(n), while each e_n has the norm
1. The left panel draws the triangle in an oblique projection. The right panel draws the two norms for n = 1 to 30.
The program checks the norms and that the centre is the nearest point of the triangle on a grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NMAX = 30
C = np.ones(3) / 3
assert abs(np.linalg.norm(C) - 1 / math.sqrt(3)) < 1e-15
for i in range(21):
    for j in range(21 - i):
        w = np.array([i, j, 20 - i - j]) / 20
        assert np.linalg.norm(w) >= np.linalg.norm(C) - 1e-15
for n in range(1, NMAX + 1):
    y = np.ones(n) / n
    assert abs(np.linalg.norm(y) - 1 / math.sqrt(n)) < 1e-14

D1, D2, D3 = np.array([-0.55, -0.45]), np.array([1.0, 0.0]), np.array([0.0, 1.0])


def proj(v):
    return tuple(v[0] * D1 + v[1] * D2 + v[2] * D3)


ALT = ("Two panels. Left: three coordinate axes in an oblique view, the unit vectors e_1, e_2, e_3 at distance 1 on "
       "them, the shaded triangle of their convex combinations, and its centre marked with a dot and joined to the "
       "origin. Right: for n from 1 to 30, dots at height 1 for the norms of e_n, and dots that fall like 1 over the "
       "square root of n for the norms of the averages.")


@figure("n7-wtop-mazur", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1.3), alt=ALT)
def mazur(left, right):
    left.view(-0.9, 1.5, -0.7, 1.35)
    o = proj(np.zeros(3))
    E = [proj(v) for v in np.eye(3)]
    for k, v in enumerate(np.eye(3)):
        left.arrow(o, proj(1.3 * v), color="muted", width=0.4)
    left.region(E, color="accent", k=0.75, edge="accent")
    for k, p in enumerate(E):
        left.point(p, r=1.4)
        left.label(p, f"e_{k + 1}", pos=("below" if k == 0 else "above right"), size="scriptsize", gap=2)
    left.segment(o, proj(C), color="accent", width=0.8, dash="dashed")
    left.point(proj(C), r=1.5, color="accent")
    left.segment(proj(C), (0.6, 0.9), color="muted", width=0.3)
    left.label((0.6, 0.9), r"\tfrac13 (e_1 + e_2 + e_3)", pos="right", size="scriptsize", color="accent", gap=2)
    left.label(o, "0", pos="left", size="scriptsize", gap=2)
    left.caption = r"the triangle of convex combinations"
    right.axes(0, NMAX + 1, 0, 1.25, xlabel="n", ylabel="", xticks=[1, 10, 20, 30], yticks=[0.5, 1], over=0.4,
               zero="")
    for n in range(1, NMAX + 1):
        right.point((n, 1), r=1.2, color="ink")
        right.point((n, 1 / math.sqrt(n)), r=1.3, color="accent", hollow=True)
    right.label((22, 1), r"\lVert e_n \rVert", pos="above", size="scriptsize", color="ink", gap=2)
    right.label((12, 1 / math.sqrt(12)), r"\lVert y_n \rVert = 1/\sqrt{n}", pos="above right", size="scriptsize",
                color="accent", gap=3)
    right.caption = r"norms of $e_n$ and of the averages $y_n$"
