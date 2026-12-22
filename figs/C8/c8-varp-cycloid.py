"""C8, Chapter 3, fig:varp-cycloid. The rolling circle, the cycloid and the brachistochrones to three points.

The circle of radius 1 rolls below the line y = 0 (depth y is downward), and the point at the angle theta is
(theta - sin theta, 1 - cos theta). The arc to (a, b) is the scaled cycloid with r from b(theta - sin theta) =
a(1 - cos theta). The program asserts (theta_1, r) = (pi, 1) for (pi, 2), (2.412011, 0.572917) for (1, 1) and
(4.594586, 0.894830) for (5, 1), the greatest depth 1.789660 of the last one, and that the drawn rim point lies on
the circle and on the cycloid.
"""

import math

from varpkit import cycloid, cycloid_arc, down

from mhb.figlib import figure, style

ENDS = [(1.0, 1.0), (math.pi, 2.0), (5.0, 1.0)]
ARCS = [cycloid_arc(*p) for p in ENDS]
for (t, r), (t0, r0) in zip(ARCS, [(2.412011, 0.572917), (math.pi, 1.0), (4.594586, 0.894830)]):
    assert abs(t - t0) < 5e-7 and abs(r - r0) < 5e-7
assert abs(2 * ARCS[2][1] - 1.789660) < 5e-7
TH = 4.4
P = cycloid(1.0, TH)
assert abs(math.dist(P, (TH, 1.0)) - 1) < 1e-12

ALT = ("A horizontal line with a circle that hangs below it. A marked point of the rim draws a cycloid, a wide arch "
       "that starts at the origin, goes down to the depth 2 and comes up at 2 pi. Two smaller cycloids of the same "
       "shape start at the origin: one goes to the point (1, 1), the other dips below the point (5, 1) and rises "
       "to it.")


@figure("c8-varp-cycloid", size=(5.3, 2.4), alt=ALT)
def rolling(c):
    c.arrow((0, 0), (6.9, 0), color="ink", width=style.AXIS)
    c.arrow((0, 0), (0, -2.3), color="ink", width=style.AXIS)
    c.label((6.9, 0), "x", pos="right")
    c.label((0, -2.3), "y", pos="below")
    c.tick((2 * math.pi, 0), (0, 1))
    c.label((2 * math.pi, 0), r"2\pi", pos="above", size="footnotesize")
    c.circle((TH, -1), 1.0, color="muted", width=style.CONSTR)
    c.segment((TH, -1), down(P), color="muted", width=style.CONSTR)
    c.point((TH, -1), color="muted", r=1.3)
    c.curve([down(cycloid(1.0, 2 * math.pi * k / 300)) for k in range(301)], color="series1")
    c.point(down(P), color="series1", r=2.4)
    for (t, r), p, col, pos in ((ARCS[0], ENDS[0], "series2", "right"), (ARCS[2], ENDS[2], "series3", "above")):
        c.curve([down(cycloid(r, t * k / 200)) for k in range(201)], color=col)
        c.point(down(p), "(%d, %d)" % p, pos=pos, color="ink", size="footnotesize")
    c.point((math.pi, -2), r"(\pi, 2)", pos="below", color="ink", size="footnotesize")
