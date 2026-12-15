"""S12, Chapter 6, fig:simf-shadow. A tree and a stick in the sun. The stick is 1.5 m high and its shadow is 2 m
long. The shadow of the tree is 12 m long. The rays of the sun are parallel, so the two right triangles have the
same angles, and the tree is 9 m high.

Method: the sun rays have the slope 1.5 / 2 = 0.75. The code checks that the ray over the tree has the same slope
and that the height of the tree is 12 x 0.75 = 9.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, START, P  # noqa: E402

from mhb.figlib import WIDE, figure, tint  # noqa: E402

TB, TT, TS = P(0, 0), P(0, 9), P(12, 0)
SB, ST, SS = P(15, 0), P(15, 1.5), P(17, 0)
assert abs((TT[1] - TB[1]) / (TS[0] - TB[0]) - (ST[1] - SB[1]) / (SS[0] - SB[0])) < 1e-9
assert abs(12 * 1.5 / 2 - 9) < 1e-9


@figure("s12-simf-shadow", size=(WIDE, 2.2), alt="A tall tree on the left and a short upright stick on the right, on level ground. A dashed sun ray goes from the top of the tree to the end of its shadow, 12 metres away. A parallel dashed ray goes from the top of the stick, 1.5 metres high, to the end of its shadow, 2 metres away. The height of the tree is marked h.")
def simf_shadow(a):
    a.segment(P(-1, 0), P(18, 0), color="ink")
    a.polygon([TB, TT, TS], fill=START, color="muted", width=0.5)
    a.polygon([SB, ST, SS], fill=IMAGE, color="muted", width=0.5)
    a.segment(TB, TT, color="ink", width=1.6)
    a.circle(TT + P(0, 0.2), 1.3, fill=tint("accent", 0.5), color="ink", width=0.6)
    a.segment(SB, ST, color="ink", width=1.4)
    for top, end in ((TT, TS), (ST, SS)):
        a.segment(top + 0.15 * (top - end), end, color="accent", dash="dashed")
    a.right_angle(TB, TS, TT)
    a.right_angle(SB, SS, ST)
    a.angle(TS, TT, TB, r=12)
    a.angle(SS, ST, SB, r=12)
    a.label(P(-0.2, 4.5), "h", pos="left")
    a.label(P(6, 0), "12\\text{ m}", pos="below")
    a.label(P(16, 0), "2\\text{ m}", pos="below")
    a.label(P(15, 0.75), "1.5\\text{ m}", pos="left")
