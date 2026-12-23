"""D7, Chapter 5, fig:rmvl-counting. A scheme of three sets X, Y, Z, one vertex x with its neighbors in Y and in Z, and
the edges between these two sets of neighbors. The scheme is not computed from a graph.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from rmvlkit import R, cut  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

X, Y, Z, RAD = (0.0, 0.0), (3.2, 1.15), (3.2, -1.15), 0.85
x = (0.15, 0.25)
ALT = ("Three circles: X at the left, Y at the upper right, Z at the lower right. The lower cap of X is hatched. From a "
       "dot x in X two pairs of lines run to shaded parts of Y and Z. A gray band joins the two shaded parts, and one "
       "triangle with the corner x is drawn thick.")


@figure("d7-rmvl-counting", size=(0.8 * FULL, 2.6), alt=ALT)
def counting(c):
    ny, nz = cut(Y, RAD, (215, 0.1)), cut(Z, RAD, (145, 0.1))
    c.region([(2.75, 1.0), (3.05, 1.0), (3.05, -1.0), (2.75, -1.0)], color="ink", k=0.82)
    c.region(ny, color="accent", k=0.72)
    c.region(nz, color="accent", k=0.72)
    for center, sign in ((Y, 1), (Z, -1)):
        for a in (127, 303):
            t = math.radians(a)
            c.segment(x, (center[0] + RAD * math.cos(t), center[1] + sign * RAD * math.sin(t)), color="muted",
                      width=style.CTRL)
    for k in range(-9, 10):
        # hatching of the cap y <= -0.62 RAD of X by lines of slope 1
        s = 0.11 * k
        pts = [(u, u + s) for u in [i / 200 for i in range(-200, 201)]
               if u * u + (u + s) ** 2 <= RAD ** 2 and u + s <= -0.62 * RAD]
        if len(pts) > 5:
            c.segment(pts[0], pts[-1], color="muted", width=style.CTRL)
    h = math.sqrt(1 - 0.62 ** 2) * RAD
    c.segment((-h, -0.62 * RAD), (h, -0.62 * RAD), color="muted", width=style.CTRL)
    for center, name, p in ((X, "X", (-1.1, 0.0)), (Y, "Y", (4.3, 1.15)), (Z, "Z", (4.3, -1.15))):
        c.circle(center, RAD, color="ink", width=style.VECTOR)
        c.label(p, name, pos="center")
    y, z = (2.9, 0.82), (2.9, -0.82)
    assert all(math.hypot(p[0] - q[0], p[1] - q[1]) < RAD for p, q in ((x, X), (y, Y), (z, Z)))
    c.path([x, y, z], color="series1", width=1.6, closed=True)
    c.point(x, "x", pos="left", r=R)
    c.point(y, r=R)
    c.point(z, r=R)
