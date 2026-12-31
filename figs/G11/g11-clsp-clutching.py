"""G11, Chapter 1, fig:clsp-clutching. Clutching a bundle from two trivial pieces over the discs D_+ and D_-.

The discs are drawn as vertical intervals that meet the equator at a point x, and each trivial piece D x F^k as a rectangle with the
base vertical and the fibre horizontal, for k = 1. Over x the point v of the fibre of the lower piece is glued to the point f(x) v of
the fibre of the upper piece, here with f(x) = -1, so the arrows cross. The program checks that the arrows join v to -v and that they
all meet at the middle, the image of 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

FX = -1.0                     # the matrix f(x) for k = 1
HW = 1.4                      # the half width of a drawn fibre
GAP = 0.32                    # the half distance between the two pieces
TOP = 1.25                    # the far end of each piece
VS = [-0.9, -0.45, 0.45, 0.9]
ARROWS = [((v, -GAP), (FX * v, GAP)) for v in VS]
for (p, q), v in zip(ARROWS, VS):
    assert q[0] == -p[0] == -v
    m = (np.array(p) + np.array(q)) / 2
    assert np.allclose(m, (0, 0))

ALT = ("Two rectangles, one above the other with a small gap. The upper one is D plus times F to the k, the lower one D minus times F "
       "to the k. Each has a vertical base interval at its left side. The two intervals end at two dots, joined by a dotted line, "
       "which are the same point x of the equator. "
       "Across the gap, arrows go from points of the top edge of the lower rectangle to the points on the opposite side of the "
       "bottom edge of the upper rectangle, and they cross in the middle. The gluing is f of x equal to minus 1.")


@figure("g11-clsp-clutching", size=(FULL, 2.2), alt=ALT)
def clutching(a):
    for sgn, col, name in ((1, "series1", r"D_+ \times \mathbb{F}^k"), (-1, "series2", r"D_- \times \mathbb{F}^k")):
        y0, y1 = sgn * GAP, sgn * TOP
        a.region([(-HW, y0), (HW, y0), (HW, y1), (-HW, y1)], color=col, k=0.88, edge=col)
        a.segment((0, y0), (0, y1), color=col, width=0.6, dash="dashed")             # the zero section
        a.segment((-HW - 0.55, y0), (-HW - 0.55, y1), color=col, width=1.5)           # the base disc
        a.label((-HW - 0.55, (y0 + y1) / 2), "D_+" if sgn > 0 else "D_-", pos="left", color=col, gap=4)
        a.label((HW, (y0 + y1) / 2), name, pos="right", color=col, gap=5)
        a.point((-HW - 0.55, y0), color="ink")
    a.segment((-HW - 0.55, -GAP), (-HW - 0.55, GAP), color="ink", width=0.6, dash="dotted")   # one point of the sphere
    a.label((-HW - 0.55, 0), "x", pos="left", gap=4)
    for p, q in ARROWS:
        a.arrow(p, q, color="ink", width=0.7)
    a.label((HW, 0), "f(x) = -1", pos="right", gap=5)
    a.label((0, GAP), "0", pos="above left", size="footnotesize", gap=2)
