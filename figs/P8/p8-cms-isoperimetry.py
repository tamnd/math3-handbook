"""P8, Chapter 3, fig:cms-isoperimetry. Three sets of Gaussian measure 1/2 in the plane and their 1/2-neighborhoods.

All sets depend only on x_1, so their measures are values of the distribution function of N(0, 1). The program checks
the number 0.674 and the three measures of the caption.
"""

import math
from statistics import NormalDist

from mhb.figlib import FULL, figure, tint

PHI = NormalDist().cdf
A = NormalDist().inv_cdf(0.75)
T = 0.5
assert math.isclose(A, 0.674, abs_tol=6e-4)
assert math.isclose(PHI(T), 0.691, abs_tol=6e-4)
assert math.isclose(2 * PHI(A + T) - 1, 0.760, abs_tol=6e-4)
assert math.isclose(2 * (1 - PHI(A - T)), 0.861, abs_tol=1.1e-3)
W = 2.4

ALT = ("Three squares with vertical stripes. (a) The left half is dark, and a lighter strip is next to it. (b) A dark "
       "strip in the middle has a lighter strip on each side. (c) The left and the right part are dark, and only a "
       "narrow strip in the middle is white. Each square has the two axes and dashed circles of the radii 1 and 2 "
       "around the origin.")


@figure("p8-cms-isoperimetry", size=(FULL, 1.75), panels=3, alt=ALT)
def isoperimetry(a, b, c):
    def box(p, x0, x1, k):
        p.polygon([(x0, -W), (x1, -W), (x1, W), (x0, W)], fill=tint("accent", k), color=None)

    dark, light = 0.45, 0.8
    for p, sets in ((a, [(-W, 0)]), (b, [(-A, A)]), (c, [(-W, -A), (A, W)])):
        p.view(-W, W, -W, W)
        for x0, x1 in sets:
            box(p, max(x0 - T, -W), min(x1 + T, W), light)
        for x0, x1 in sets:
            box(p, x0, x1, dark)
        p.segment((-W, 0), (W, 0), color="muted", width=0.4)
        p.segment((0, -W), (0, W), color="muted", width=0.4)
        for r in (1, 2):
            p.circle((0, 0), r, color="ink", width=0.4, dash="dashed")
    a.caption, b.caption, c.caption = "half-plane", "strip", "two half-planes"
