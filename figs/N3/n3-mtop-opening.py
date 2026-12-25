"""N3, Chapter 2, fig:mtop-opening.

An open set U of the plane, bounded by a smooth closed curve that is not part of U, and four points of U each with a
ball inside U. The balls shrink near the edge.

The method: U is the set of the points (rho cos t, rho sin t) with rho < R(t) = 1.3 + 0.3 cos 3t + 0.12 sin 2t. Each
radius is 0.85 times the least distance from the point to a fine sample of the edge, and the program checks that
each sample point of each circle lies in U.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def R(t):
    return 1.3 + 0.3 * math.cos(3 * t) + 0.12 * math.sin(2 * t)


EDGE = np.array([(R(t) * math.cos(t), R(t) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 721)])


def inside(p):
    return math.hypot(*p) < R(math.atan2(p[1], p[0]))


PTS = [(-0.2, 0.1), (0.75, 0.45), (1.25, 0.05), (-0.55, -0.75)]
RAD = [0.85 * float(np.min(np.linalg.norm(EDGE - np.array(p), axis=1))) for p in PTS]
for p, r in zip(PTS, RAD):
    assert inside(p)
    for a in np.linspace(0, 2 * math.pi, 180):
        assert inside((p[0] + r * math.cos(a), p[1] + r * math.sin(a)))
assert RAD[2] < RAD[0]
ALT = ("A rounded three-lobed region labelled U, shaded, with a dashed edge. Four points of U are marked, each "
       "with a circle about it that lies inside U. The circle about the central point is large, and the circle "
       "about the point near the right edge is small.")


@figure("n3-mtop-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    c.view(-1.5, 1.8, -1.6, 1.5)
    c.region([tuple(p) for p in EDGE])
    c.path([tuple(p) for p in EDGE], color="accent", width=0.8, dash="dashed", closed=True)
    for p, r in zip(PTS, RAD):
        c.circle(p, r, color="ink", width=0.5)
        c.point(p, color="ink", r=1.4)
    c.label(PTS[0], "x", pos="below right", size="footnotesize")
    c.label((-0.45, 1.05), "U", pos="center")
