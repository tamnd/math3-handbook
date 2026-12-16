"""G1, Chapter 6, fig:sax-sorgenfrey-plane. The antidiagonal of the Sorgenfrey plane is closed and discrete.

L is the line y = -x. At the points (x, -x) for x in XS the program draws the basic square [x, x + S) x [-x, -x + S):
its left and lower edges belong to it (solid), its upper and right edges do not (dashed). A point (u, v) of the
square has u >= x and v >= -x, so u + v >= 0, with equality only at the corner. The program checks this on a grid of
each square, and checks that the squares drawn do not meet, so that the picture is not crowded.
"""

import numpy as np

from mhb.figlib import FULL, figure

S = 0.42
XS = [-1.5, -0.75, 0.0, 0.75, 1.5]
for x in XS:
    for u in np.linspace(x, x + S, 30, endpoint=False):
        for v in np.linspace(-x, -x + S, 30, endpoint=False):
            assert u + v >= 0 and (u + v > 1e-12 or (u, v) == (x, -x))
assert all(b - a > S for a, b in zip(XS, XS[1:]))

ALT = ("Axes in the plane with the line y = -x drawn from the upper left to the lower right and marked L. At five "
       "points of the line a small square is drawn with its lower left corner at the point. The left and lower edges "
       "of each square are solid and the upper and right edges dashed. Each square lies above and to the right of the "
       "line and touches it only at its corner.")


@figure("g1-sax-sorgenfrey-plane", size=(FULL * 0.62, 2.6), alt=ALT)
def plane(c):
    c.view(-2.2, 2.4, -2.2, 2.4)
    c.arrow((-2.2, 0), (2.4, 0), width=0.5, color="muted")
    c.arrow((0, -2.2), (0, 2.4), width=0.5, color="muted")
    c.segment((-2.1, 2.1), (2.1, -2.1), color="accent", width=1.0)
    c.label((-1.95, 1.95), "L", pos="left", size="footnotesize", color="accent")
    for x in XS:
        p = (x, -x)
        c.region([p, (x + S, -x), (x + S, -x + S), (x, -x + S)], color="muted", k=0.75)
        c.segment(p, (x + S, -x), width=0.7)
        c.segment(p, (x, -x + S), width=0.7)
        c.path([(x + S, -x), (x + S, -x + S), (x, -x + S)], width=0.6, dash="dashed")
        c.point(p, r=1.4, color="accent")
    c.label((0.75, -0.75), "(x, -x)", pos="below left", size="scriptsize", gap=2)
