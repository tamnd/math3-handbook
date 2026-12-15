"""S12, Chapter 3, fig:ruc-tools. The two moves of a construction: (a) the straightedge draws the line through two
points P and Q that we have; (b) the compasses draw the circle with the centre O through a point A, so every point
of it is as far from O as A is.

Method: the circle is drawn about O with the radius OA. The code checks that the points B and C marked on the
circle are at the distance OA from O.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import dist, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

P, Q = (0.6, 0.5), (2.6, 1.6)
O = (0.0, 0.0)
R = 1.2
A = polar(O, R, 20)
B, C = polar(O, R, 140), polar(O, R, 250)
for X in (A, B, C):
    assert abs(dist(O, X) - R) < 1e-9


@figure("s12-ruc-tools", size=(WIDE, 2.0), panels=2, share=False, alt="Two panels. In the first, a straight line is drawn through two points P and Q. In the second, a circle is drawn with the centre O through the point A, and two more points B and C on the circle are joined to O by dashed segments of the same length.")
def tools(a, b):
    d = (Q[0] - P[0], Q[1] - P[1])
    a.segment((P[0] - 0.4 * d[0], P[1] - 0.4 * d[1]), (Q[0] + 0.4 * d[0], Q[1] + 0.4 * d[1]), color="ink")
    a.points([P, Q], ["P", "Q"], pos=["below right", "below right"])
    a.caption = "a line through two points"

    b.circle(O, R, color="accent", width=0.8)
    b.segment(O, A, color="ink")
    for X in (B, C):
        b.segment(O, X, color="muted", dash="dashed")
    b.point(O, "O", pos="below right")
    b.point(A, "A", pos="right")
    b.point(B, "B", pos="above left")
    b.point(C, "C", pos="below")
    b.caption = "a circle with centre O through A"
