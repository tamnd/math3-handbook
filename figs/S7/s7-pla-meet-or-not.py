"""S7, Chapter 1, fig:pla-meet-or-not. Three pairs of lines: (a) perpendicular lines cross at a right angle;
(b) parallel lines keep the same distance, shown by two equal dashed gaps, and never meet; (c) two lines that are
not parallel come closer, and when we draw them on (dotted) they meet.

Method: in (b) the gap is measured at right angles to the lines, at two places, and an assert checks the two gaps
are equal; in (c) the meeting point is computed.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TILT, GAP = 12, 0.9
P0 = (4.2, 0.2)
Q0 = polar(P0, GAP, TILT + 90)
# (c): line 1 through (8.6, 0.1) at 8 degrees, line 2 through (8.6, 1.3) at -14 degrees
L1, L2 = ((8.6, 0.1), 8.0), ((8.6, 1.3), -14.0)
t1, t2 = math.tan(math.radians(L1[1])), math.tan(math.radians(L2[1]))
MX = L1[0][0] + (L2[0][1] - L1[0][1]) / (t1 - t2)
MEET = (MX, L1[0][1] + t1 * (MX - L1[0][0]))
assert abs(MEET[1] - (L2[0][1] + t2 * (MX - L2[0][0]))) < 1e-9 and 11.5 < MX < 12.5


@figure("s7-pla-meet-or-not", size=(FULL, 1.3), alt="Three pairs of lines. Two lines that cross at a right angle. Two lines that run side by side with the same gap between them. Two lines that come closer and meet when they are drawn longer.")
def pla_meet_or_not(c):
    kid(c, "normalsize")
    v = (1.3, 0.7)
    c.path([polar(v, 1.3, 200), polar(v, 1.3, 20)], width=1.1, arrow="<->")
    c.path([polar(v, 0.9, 290), polar(v, 0.9, 110)], width=1.1, color="accent", arrow="<->")
    c.right_angle(v, polar(v, 1, 20), polar(v, 1, 110), s=6, color="accent")
    c.text((1.3, -0.55), "perpendicular", pos="center", size="normalsize")
    c.path([polar(P0, 0.6, TILT + 180), polar(P0, 3.0, TILT)], width=1.1, arrow="<->")
    c.path([polar(Q0, 0.6, TILT + 180), polar(Q0, 3.0, TILT)], width=1.1, color="accent", arrow="<->")
    for s in (0.4, 2.0):
        p = polar(P0, s, TILT)
        q = polar(p, GAP, TILT + 90)
        assert abs(math.dist(p, q) - GAP) < 1e-9 and abs(q[0] - polar(Q0, s, TILT)[0]) < 1e-9
        c.segment(p, q, color="muted", width=0.7, dash="dashed")
    c.text((5.4, -0.55), "parallel", pos="center", size="normalsize")
    for (p, d), col in ((L1, "ink"), (L2, "accent")):
        end = (10.6, p[1] + math.tan(math.radians(d)) * (10.6 - p[0]))
        c.segment(p, end, width=1.1, color=col)
        c.segment(end, MEET, width=0.9, color=col, dash="dotted")
    c.point(MEET, r=1.8)
    c.text((10.2, -0.55), "not parallel: they meet", pos="center", size="normalsize")
