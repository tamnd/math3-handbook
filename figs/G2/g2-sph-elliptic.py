"""G2, Chapter 7, fig:sph-elliptic. The elliptic plane.

(a) A point of the elliptic plane is a pair x, -x of antipodal points of the sphere. Two great circles meet at u and
-u, which is one point of the elliptic plane, so two lines meet in exactly one point. (b) Each pair has a point in
the closed upper half, and on the equator both points of a pair are there. Seen from above, the elliptic plane is a
disc with opposite points of its rim glued, as P and P'. A line is half of a great circle and runs from a point of the
rim to the opposite point; two lines meet once. The program computes the lines as images of great circles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from sphkit import View, circle, sph, unit

V = View(20, 25)
n, m = unit(sph(60, -30)), unit(sph(50, 80))
u = unit(np.cross(n, m))
if not V.front(u):
    u = -u
x = sph(-15, 40)

Top = View(90, 0)


def upper(pole):
    """The half of the great circle with the given pole that lies in z >= 0, seen from above."""
    pts = [p for p in circle(pole, 0, 721) if p[2] >= -1e-12]
    k = max(range(len(pts)), key=lambda i: np.linalg.norm(pts[i] - pts[i - 1]))
    pts = pts[k:] + pts[:k]
    return [Top.P(p) for p in pts]


p1, p2 = unit([0.9, 0.2, 0.35]), unit([-0.3, 0.9, 0.4])
l1, l2 = upper(p1), upper(p2)
meet = unit(np.cross(p1, p2))
meet = meet if meet[2] > 0 else -meet
assert np.linalg.norm(np.array(l1[0]) + np.array(l1[-1])) < 1e-6

ALT = ("Two panels. Left: a sphere with two great circles that cross at a front point u and at the hidden point minus "
       "u, and a point x joined to its antipode minus x by a dotted line through the centre. Right: a disc, the "
       "upper half of the sphere seen from above. Two opposite points P and P prime of its rim are joined by a "
       "dotted line to show that they are glued. Two lines, each a curve from a point of the rim to the opposite "
       "point, cross once inside the disc.")


@figure("g2-sph-elliptic", size=(FULL, 2.3), panels=2, alt=ALT)
def elliptic(a, b):
    V.outline(a)
    V.curve(a, circle(n), color="accent", width=1.0)
    V.curve(a, circle(m), color="ink", width=1.0)
    V.point(a, u, "u", pos="above right")
    V.point(a, -u, "-u", pos="above right")
    a.segment(V.P(x), V.P(-x), color="muted", width=0.6, dash="dotted")
    V.point(a, x, "x", pos="below")
    V.point(a, -x, "-x", pos="above")

    b.circle((0, 0), 1, color="ink", width=0.8)
    b.path(l1, color="accent", width=1.1)
    b.path(l2, color="ink", width=1.1)
    b.point(Top.P(meet))
    P = np.array([math.cos(math.radians(235)), math.sin(math.radians(235))])
    b.segment(P, -P, color="muted", width=0.6, dash="dotted")
    b.point(P, "P", pos="left")
    b.point(-P, "P'", pos="right", halo=True)
