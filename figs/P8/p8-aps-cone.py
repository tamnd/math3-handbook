"""P8, Chapter 11, fig:aps-cone. Descent cones of the l1 norm in the plane at a corner and on an edge.

The cone at (1, 0) is |h_2| <= -h_1, and the cone at (1/2, 1/2) is h_1 + h_2 <= 0. The program checks on the drawn lines
that the l1 norm is greater than 1 on the first line outside the point, and less than 1 somewhere on the second one.
"""

import numpy as np

from mhb.figlib import FULL, figure

W = 1.6
FIRST, SECOND = np.array([0.35, 1.0]), np.array([1.0, -0.35])
for t in np.linspace(-1.5, 1.5, 61):
    if abs(t) > 1e-9:
        assert np.abs(np.array([1, 0]) + t * FIRST).sum() > 1
assert np.abs(np.array([0.5, 0.5]) - 0.3 * SECOND).sum() < 0.95

ALT = ("Two panels with the square of the l1 norm, which has its corners on the axes. (a) A shaded quarter plane opens to the left from the "
       "corner (1, 0), and a steep line touches it only in this corner. (b) The half-plane below the edge through "
       "(1/2, 1/2) is shaded, and a line through this point enters the square.")


@figure("p8-aps-cone", size=(0.85 * FULL, 2.1), panels=2, alt=ALT)
def cone(a, b):
    left = [(1, 0), (1 - W, W), (-W, W), (-W, -W), (1 - W, -W)]
    half = [(1 - W, W), (-W, W), (-W, -W), (W, -W), (W, 1 - W)]
    for c, region, x, d in ((a, left, (1.0, 0.0), FIRST), (b, half, (0.5, 0.5), SECOND)):
        c.view(-W, W, -W, W)
        c.region(region, color="accent")
        c.segment((-W, 0), (W, 0), color="muted", width=0.4)
        c.segment((0, -W), (0, W), color="muted", width=0.4)
        c.polygon([(1, 0), (0, 1), (-1, 0), (0, -1)], fill=None, color="ink", width=1.0)
        c.line(x, (x[0] + float(d[0]), x[1] + float(d[1])), color="accent", width=1.1)
        c.point(x, "x", pos="right" if c is a else "above right", color="ink", r=1.9)
    a.caption, b.caption = "a corner", "an edge"
