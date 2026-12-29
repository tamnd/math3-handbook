"""G26, Chapter 9, fig:jhne-two. Two discs, their hull, and a larger ellipse in the hull.

The discs have the radius 1 and the centers (-1/2, 0) and (1/2, 0). Their hull K is the set of points at distance at
most 1 from the segment between the centers. The program checks that the ellipse x^2/(9/4) + y^2 <= 1 lies in K and
touches its boundary, and that its area 3 pi/2 is larger than the area pi of each disc.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

s = np.linspace(0, 2 * math.pi, 600)
ELL = np.stack([1.5 * np.cos(s), np.sin(s)], axis=1)


def dist_to_segment(p):
    x = np.clip(p[:, 0], -0.5, 0.5)
    return np.hypot(p[:, 0] - x, p[:, 1])


D = dist_to_segment(ELL)
assert np.all(D <= 1 + 1e-12) and abs(D.max() - 1) < 1e-9
assert math.isclose(math.pi * 1.5 * 1.0, 3 * math.pi / 2) and 3 * math.pi / 2 > math.pi
t1 = np.linspace(math.pi / 2, 3 * math.pi / 2, 200)
t2 = np.linspace(-math.pi / 2, math.pi / 2, 200)
HULL = np.vstack([np.stack([-0.5 + np.cos(t1), np.sin(t1)], axis=1),
                  np.stack([0.5 + np.cos(t2), np.sin(t2)], axis=1)])
assert np.allclose(dist_to_segment(HULL), 1)

ALT = ("Two overlapping unit circles drawn dashed, with their centers on the horizontal axis at distance 1 from each "
       "other. A solid stadium shape around them is their convex hull. A shaded ellipse, wider than high, fills "
       "the hull and touches it at the top, the bottom and the two ends.")


@figure("g26-jhne-two", size=(FULL, 2.2), alt=ALT)
def two(c):
    for x0 in (-0.5, 0.5):
        c.circle((x0, 0), 1.0, color="muted", dash="dashed", width=0.6)
        c.point((x0, 0))
    c.polygon(HULL, color="ink")
    c.region(ELL, color="accent", edge="accent")
    c.label((0, 0.35), r"\mathcal{E}", pos="center")
    c.label((-1.62, 0.75), "K", pos="center")
