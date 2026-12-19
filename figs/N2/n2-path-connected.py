"""N2, Chapter 2, fig:top-path-connected.

(a) The annulus 1 < |x| < 2 with a path from p = 1.2 (cos 200, sin 200) to q = 1.8 (cos 20, sin 20) (degrees): out
along a ray to the circle of radius 1.5, along that circle, and out along a ray to q. (b) The two closed half planes
x <= -1 and x >= 1, with points p = (-2, 0.5) and q = (2, -0.5) and a dashed curve between them that must cross the
strip |x| < 1.

The method: the program checks that each point of the path in (a) has norm strictly between 1 and 2, and that the
dashed curve in (b) has a point with x = 0, outside the set.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def polar(r, deg):
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t)])


P, Q = polar(1.2, 200), polar(1.8, 20)
PATH = ([polar(r, 200) for r in np.linspace(1.2, 1.5, 5)] + [polar(1.5, d) for d in np.linspace(200, 380, 61)]
        + [polar(r, 20) for r in np.linspace(1.5, 1.8, 5)])
assert all(1 < np.linalg.norm(p) < 2 for p in PATH)
ANN_OUT = [polar(2, d) for d in np.linspace(0, 360, 145)]
ANN_IN = [polar(1, d) for d in np.linspace(360, 0, 145)]
P2, Q2 = np.array([-2.0, 0.5]), np.array([2.0, -0.5])
CROSS = [P2 + t * (Q2 - P2) + np.array([0, 0.6 * math.sin(math.pi * t)]) for t in np.linspace(0, 1, 41)]
assert any(abs(p[0]) < 1 for p in CROSS)
ALT = ("Two panels. The first shows a shaded ring between circles of radius 1 and 2, both dashed. A path starts at "
       "a point p in the lower left part of the ring, goes outward a little, follows a circle of radius 1.5 around "
       "the hole through the bottom, and goes outward to a point q in the upper right part. The second shows two "
       "shaded half planes, left of x = -1 and right of x = 1, with solid edges and an empty strip between them. A "
       "dashed curve from a point p on the left to a point q on the right crosses the empty strip.")


@figure("n2-path-connected", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.4), alt=ALT)
def path_connected(a, b):
    a.view(-2.2, 2.2, -2.2, 2.2)
    a.region(ANN_OUT + [ANN_OUT[0]] + ANN_IN + [ANN_IN[0]])
    a.circle((0, 0), 2, color="accent", width=1.0, dash="dashed")
    a.circle((0, 0), 1, color="accent", width=1.0, dash="dashed")
    a.path(PATH, color="ink", width=1.1)
    a.point(P, r"\mathbf{p}", pos="above")
    a.point(Q, r"\mathbf{q}", pos="above left")
    b.view(-3.2, 3.2, -1.8, 1.8)
    b.region([(-3.2, -1.8), (-1, -1.8), (-1, 1.8), (-3.2, 1.8)])
    b.region([(1, -1.8), (3.2, -1.8), (3.2, 1.8), (1, 1.8)])
    b.segment((-1, -1.8), (-1, 1.8), color="accent", width=1.2)
    b.segment((1, -1.8), (1, 1.8), color="accent", width=1.2)
    b.label((-1, -1.8), "-1", pos="above left", size="small")
    b.label((1, -1.8), "1", pos="above right", size="small")
    b.path(CROSS, color="muted", width=0.8, dash="dashed")
    b.point(P2, r"\mathbf{p}", pos="above left")
    b.point(Q2, r"\mathbf{q}", pos="below right")
    a.caption = "path-connected"
    b.caption = "not path-connected"
