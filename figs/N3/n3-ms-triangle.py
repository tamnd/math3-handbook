"""N3, Chapter 1, fig:ms-triangle.

The triangle inequality as a detour: (a) in the plane the straight path from x to z is no longer than the path through
a third point y; (b) the detour costs nothing when y lies on the segment from x to z.

The method: the program computes the three Euclidean distances in each panel, checks the strict inequality in (a)
and the equality in (b).
"""

import math

from mhb.figlib import FULL, figure

X, Y, Z = (0.0, 0.0), (1.6, 1.4), (3.2, 0.2)
YB = (1.2, 0.075)                    # on the segment from X to Z: X + 0.375 (Z - X)


def d(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


assert d(X, Z) < d(X, Y) + d(Y, Z) - 0.5
assert abs(d(X, YB) + d(YB, Z) - d(X, Z)) < 1e-12
ALT = ("Two panels. In the first, three points x, y and z form a triangle; the side from x to z is drawn solid and "
       "labelled d(x, z), and the two other sides are drawn dashed, labelled d(x, y) and d(y, z), as a detour through "
       "y. In the second, the point y lies on the segment from x to z, and the two parts of the segment add up to "
       "the whole.")


def tri(c, y, labels):
    c.view(-0.3, 3.5, -0.4, 1.8)
    c.segment(X, Z, color="accent", width=1.2)
    c.segment(X, y, color="muted", dash="dashed")
    c.segment(y, Z, color="muted", dash="dashed")
    c.points([X, y, Z], ["x", "y", "z"], pos=["left", "above", "right"])
    for p, q, s, pos in labels:
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), s, pos=pos, size="footnotesize")


@figure("n3-ms-triangle", size=(FULL, 1.6), panels=2, alt=ALT)
def triangle(a, b):
    tri(a, Y, [(X, Z, "d(x, z)", "below"), (X, Y, "d(x, y)", "above left"), (Y, Z, "d(y, z)", "above right")])
    tri(b, YB, [(X, YB, "d(x, y)", "above"), (YB, Z, "d(y, z)", "above"), (X, Z, "d(x, z)", "below")])
    a.caption = "a detour through y"
    b.caption = "y on the segment"
