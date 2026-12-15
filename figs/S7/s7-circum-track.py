"""S7, Chapter 8, fig:circum-track. A running track: two straights of 85 m and two semicircles at the ends. The inner
line of lane 1 has semicircles with a diameter of 70 m, so it is 2 x 85 + 3.14 x 70 = 389.8 m round. Lane 2 starts
1 m further out, with a diameter of 72 m, so its line is 396.08 m round, 6.28 m longer. So the runner in lane 2
starts 6.28 m further on.

Method: one drawing unit is 10 m. The lanes are drawn wider than to scale, so the two lines can be seen; the numbers
come from the real sizes, and the asserts check them and the drawn length of the inner line.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, PALE, PI, circ, kid, length  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

S = 85.0
D1, D2 = 70.0, 72.0
L1, L2 = 2 * S + PI * D1, 2 * S + PI * D2
assert abs(L1 - 389.8) < 1e-9 and abs(L2 - 396.08) < 1e-9 and abs(L2 - L1 - 6.28) < 1e-9


def oval(d, u=10.0):
    """The line round the track with end semicircles of diameter d (metres), in drawing units of u metres."""
    s, r = S / u, d / u / 2
    right = circ((s / 2, 0), r, -90, 90, n=120)
    left = circ((-s / 2, 0), r, 90, 270, n=120)
    return right + left


IN = oval(D1)
assert abs(length(IN, closed=True) - (2 * S + math.pi * D1) / 10) < 1e-3
LANE = 0.7                                    # drawing width of a lane, not to scale
MID = oval(D1 + 2 * 10 * LANE)
OUTER = oval(D1 + 4 * 10 * LANE)


@figure("s7-circum-track", size=(FULL, 2.3), alt="A running track, with lanes drawn wider than to scale, with two straights of 85 m and a semicircle at each end. The inner line of lane 1 goes round semicircles with a diameter of 70 m. Lane 2 is outside it, and its start line is further on than the start line of lane 1.")
def circum_track(c):
    kid(c)
    c.polygon(OUTER, fill=PALE, width=1.0)
    c.polygon(MID, color="ink", width=0.7)
    c.polygon(IN, fill=LIGHT, width=1.2, color="accent")
    r1 = D1 / 20
    c.segment((-S / 20, 0), (S / 20, 0), color="muted", width=0.5, dash="dashed")
    c.segment((S / 20, -r1), (S / 20, r1), color="ink", width=0.7, dash="dashed")
    c.text((S / 20 + 0.1, 0.5), "70 m", pos="right")
    c.text((0, 0.05), "85 m", pos="above")
    x1 = -S / 20 + 1.0                          # start of lane 1, on the lower straight
    x2 = x1 + (L2 - L1) / 10                    # lane 2 starts 6.28 m further on
    c.segment((x1, -r1), (x1, -r1 - LANE), color="ink", width=1.8)
    c.segment((x2, -r1 - LANE), (x2, -r1 - 2 * LANE), color="ink", width=1.8)
    c.text((x1 - 0.05, -r1 - 2 * LANE - 0.05), "start of lane 1", pos="below left")
    c.text((x2 + 0.05, -r1 - 2 * LANE - 0.05), "start of lane 2", pos="below right")
    c.path([(4.0, -r1 - 2 * LANE - 0.45), (6.0, -r1 - 2 * LANE - 0.45)], color="accent", width=0.9, arrow="->")
    c.text((6.1, -r1 - 2 * LANE - 0.45), "run this way", pos="right")
