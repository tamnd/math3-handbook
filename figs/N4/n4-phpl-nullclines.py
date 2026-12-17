"""N4, Chapter 11, fig:phpl-nullclines. The competing species x' = x(3 - x - 2y), y' = y(2 - x - y).

The nullclines x + 2y = 3 (dashed) and x + y = 2 (dotted) meet at the saddle (1, 1). In each of the four regions of
the quadrant the arrow has the signs of (x', y') at a test point, which the program computes. The separatrices that
enter the saddle (accent) come by backward steps from points 1e-5 away from it along the eigenvector of
-1 - sqrt 2; one comes from the node (0, 0), the other from far away. Grey orbits from points on the edges of the
window run to the stable nodes (3, 0) and (0, 2), which the program checks.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame
from phplkit import jacobian, orbit, separatrices, tolist

from mhb.figlib import WIDE, figure, style

BOX = (0.0, 3.6, 0.0, 2.6)


def comp(p):
    return np.array([p[0] * (3 - p[0] - 2 * p[1]), p[1] * (2 - p[0] - p[1])])


ev = sorted(np.linalg.eigvals(jacobian(comp, (1, 1))).real)
assert abs(ev[0] + 1 + math.sqrt(2)) < 1e-6 and abs(ev[1] + 1 - math.sqrt(2)) < 1e-6
for q in ((3, 0), (0, 2)):
    assert np.all(np.linalg.eigvals(jacobian(comp, q)).real < 0)

STABLE, _ = separatrices(comp, (1, 1), (-0.01, 8, -0.01, 8), h=0.01, n=3000, eps=1e-6)
assert min(np.hypot(*s[0]) for s in STABLE) < 0.01      # one of them comes out of the origin
STARTS = [(x, 2.6) for x in (0.3, 0.9, 1.6, 2.4, 3.2)] + [(3.6, y) for y in (0.5, 1.2, 1.9)] \
    + [(x, 0.02) for x in (0.15, 0.6)] + [(0.02, y) for y in (0.3, 1.0)] + [(0.3, 0.06), (0.06, 0.3)]
ORBITS = [orbit(comp, p, 0.01, 4000, 1e-3, (0, 3.61, 0, 2.61)) for p in STARTS]
for o in ORBITS:
    end = o[-1]
    assert min(np.hypot(end[0] - 3, end[1]), np.hypot(end[0], end[1] - 2)) < 0.05, end
TESTS = [(0.5, 0.5), (2.55, 0.18), (0.18, 1.72), (2.6, 2.0)]
SIGNS = [tuple(np.sign(comp(np.array(p)))) for p in TESTS]
assert SIGNS == [(1, 1), (1, -1), (-1, 1), (-1, -1)], SIGNS

ALT = ("A quadrant with two straight lines that cross at (1, 1): a dashed one from (0, 1.5) to (3, 0) and a dotted "
       "one from (0, 2) to (2, 0). Short arrows in the four regions point up and right near the origin, down and "
       "right in the thin wedge on the x axis, up and left in the thin wedge on the y axis, and down and left far out. Grey orbits run to the points (3, 0) and "
       "(0, 2), and an accent curve through (1, 1) separates them.")


@figure("n4-phpl-nullclines", size=(WIDE, 2.5), alt=ALT)
def nullclines(c):
    c.view(*BOX)
    c.axes(0, 3.6, 0, 2.6, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2])
    for o in ORBITS:
        draw_orbit(c, tolist(o), BOX, at=0.3, color="muted", width=style.CONSTR)
    c.segment((0, 1.5), (3.6, -0.3), color="ink", width=style.CTRL, dash="dashed")
    c.segment((0, 2), (2.6, -0.6), color="ink", width=style.CTRL, dash="dotted")
    for s in STABLE:
        draw_orbit(c, tolist(s), BOX, at=0.5, color="accent", width=style.CURVE)
    for p, (sx, sy) in zip(TESTS, SIGNS):
        d = 0.1
        c.arrow((p[0] - sx * d, p[1] - sy * d), (p[0] + sx * d, p[1] + sy * d), color="ink", width=style.VECTOR)
    for q in ((3, 0), (0, 2), (0, 0)):
        c.point(q, color="ink", r=2.0)
    c.point((1, 1), hollow=True, r=2.0)
