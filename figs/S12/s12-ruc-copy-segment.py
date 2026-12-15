"""S12, Chapter 3, fig:ruc-copy-segment. To copy a segment: (a) the given segment AB, with the compasses opened to
its length; (b) on a line through P, the compasses with the same opening mark the point Q, so PQ = AB.

Method: Q is the crossing of the circle about P with the radius AB and the line, to the right of P. The code checks
that PQ = AB.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import dist, meet_line, polar, trace  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = (0.0, 0.0), polar((0.0, 0.0), 2.3, 25)
P = (0.0, 0.0)
L0, L1 = (-0.6, 0.0), (3.4, 0.0)
Q = meet_line(P, dist(A, B), L0, L1)[1]
assert Q[0] > P[0] and abs(dist(P, Q) - dist(A, B)) < 1e-9


@figure("s12-ruc-copy-segment", size=(WIDE, 1.8), panels=2, alt="Two panels. In the first, a segment AB is drawn, and an arc about A passes through B. In the second, a line goes through a point P, and an arc about P with the same opening crosses the line at Q.")
def copy_segment(a, b):
    a.segment(A, B, color="ink", width=1.0)
    a.arc(A, dist(A, B), 10, 40, color="accent", width=0.6)
    a.points([A, B], ["A", "B"], pos=["below left", "above right"])
    a.caption = "open the compasses to AB"

    b.segment(L0, L1, color="ink")
    b.segment(P, Q, color="ink", width=1.4)
    trace(b, P, dist(A, B), Q, span=30)
    b.points([P, Q], ["P", "Q"], pos=["below", "below right"])
    b.caption = "mark PQ with the same opening"
