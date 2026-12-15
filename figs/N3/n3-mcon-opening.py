"""N3, Chapter 6, fig:mcon-opening.

On the left a connected set A, one piece. On the right a set B of two pieces, with two disjoint open sets U and V
(dashed) that each contain one piece. The pair U and V splits B, so B is not connected.

The method: the pieces of B are discs, and U and V are larger discs about the same centres. The program checks
that U and V are disjoint and that each piece lies inside its open set.
"""

import math

from mhb.figlib import FULL, figure

A0 = (1.0, 0.75)
B1, R1, U1 = (3.55, 0.75), 0.42, 0.62
B2, R2, V2 = (4.95, 0.75), 0.36, 0.55
assert math.dist(B1, B2) > U1 + V2
assert R1 < U1 and R2 < V2


def blob(c, r, n=240):
    pts = []
    for k in range(n):
        t = 2 * math.pi * k / n
        rr = r * (1 + 0.16 * math.cos(3 * t) + 0.08 * math.sin(2 * t))
        pts.append((c[0] + rr * math.cos(t), c[1] + 0.8 * rr * math.sin(t)))
    return pts


ALT = ("Two panels. On the left, one shaded blob labelled A. On the right, two shaded blobs, each inside its own "
       "dashed circle, labelled U and V. The dashed circles do not meet.")


@figure("n3-mcon-opening", size=(FULL, 1.8), alt=ALT)
def opening(c):
    c.view(-0.1, 5.75, -0.05, 1.55)
    a = blob(A0, 0.75)
    c.region(a, color="series1")
    c.path(a, color="series1", width=0.8, closed=True)
    c.label((A0[0], A0[1]), "A", pos="center", size="footnotesize")
    for ctr, r, big, name, col in ((B1, R1, U1, "U", "series1"), (B2, R2, V2, "V", "series2")):
        b = blob(ctr, r)
        c.region(b, color=col)
        c.path(b, color=col, width=0.8, closed=True)
        c.circle(ctr, big, color=col, width=0.6, dash="dashed")
        c.label((ctr[0] + big * 0.72, ctr[1] + big * 0.72), name, pos="above right", size="footnotesize", color=col)
    c.label(((B1[0] + B2[0]) / 2, 0.05), "B", pos="center", size="footnotesize")
