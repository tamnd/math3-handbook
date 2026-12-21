"""G2, Chapter 7, fig:sph-great-circles. Two great circles and the distance of two points.

(a) The great circles with the poles n and m lie in two planes through 0. The planes meet in a line through 0, which
meets the sphere at the antipodal points u and -u, with u = (m x n) / |m x n|. (b) The distance of two points x and y
is the angle between them at the centre 0, the length of the shorter arc of the great circle through them. The
program checks that u lies on both circles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from sphkit import View, circle, slerp, sph, unit

n, m = unit(sph(62, -20)), unit(sph(55, 75))
u = unit(np.cross(m, n))
assert abs(u @ n) < 1e-12 and abs(u @ m) < 1e-12
V = View(20, 30)

x, y = sph(20, -5), sph(40, 70)
d = math.acos(x @ y)

ALT = ("Two panels. Left: a sphere with two great circles, drawn in two colours, that cross at a front point u and "
       "at the hidden antipodal point minus u; their poles n and m are marked. Right: a sphere with two points x "
       "and y, the shorter arc of the great circle through them, and the two radii from the centre 0 to x and to y "
       "with the angle between them marked d.")


@figure("g2-sph-great-circles", size=(FULL, 2.3), panels=2, alt=ALT)
def great_circles(p, q):
    V.outline(p)
    V.curve(p, circle(n), color="accent", width=1.1)
    V.curve(p, circle(m), color="ink", width=1.1)
    V.point(p, n, "n", pos="above left")
    V.point(p, m, "m", pos="above right", halo=True)
    assert V.front(u)
    V.point(p, u, "u", pos="above")
    V.point(p, -u, "-u", pos="above right")

    V.outline(q)
    V.curve(q, circle(np.cross(x, y) / np.linalg.norm(np.cross(x, y))), color="muted", width=0.5)
    V.curve(q, slerp(x, y), color="accent", width=1.4, back=False)
    O = np.zeros(3)
    q.segment(V.P(O), V.P(x), color="ink", width=0.6)
    q.segment(V.P(O), V.P(y), color="ink", width=0.6)
    arc = [0.28 * w for w in slerp(x, y, 30)]
    q.path([V.P(w) for w in arc], color="ink", width=0.6)
    q.label(V.P(arc[15]), "d", pos="above")
    q.point(V.P(O), "0", pos="below")
    V.point(q, x, "x", pos="left")
    V.point(q, y, "y", pos="above right")
    assert 0 < d < math.pi
