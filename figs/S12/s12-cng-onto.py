"""S12, Chapter 5, fig:cng-onto. Two moves take the triangle ABC onto the triangle DEF: first the half turn about O
gives the dashed triangle, then the flip in the line m puts it on DEF.

Method: A, B, C are fixed points. The half turn about O = (3, 1) gives A1, B1, C1, and the flip in the vertical line
m at x = 7 gives D, E, F. The code checks that both moves keep the three sides, so ABC and DEF have equal sides.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import PALE, P, dist, draw_tri, flip, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ABC = [P(0, 0), P(2.5, 0), P(0.6, 1.8)]
O = P(3, 1)
M0, M1 = P(7, -0.6), P(7, 2.6)
MID = [turn(p, O, 180) for p in ABC]
DEF = [flip(p, M0, M1) for p in MID]
for i in range(3):
    j = (i + 1) % 3
    assert abs(dist(ABC[i], ABC[j]) - dist(DEF[i], DEF[j])) < 1e-9
    assert abs(dist(ABC[i], ABC[j]) - dist(MID[i], MID[j])) < 1e-9


@figure("s12-cng-onto", size=(WIDE, 1.5), alt="A triangle ABC on the left. A half turn about a point O takes it to a dashed triangle in the middle. A flip in a vertical line m takes the dashed triangle to a triangle DEF on the right.")
def onto(a):
    draw_tri(a, ABC)
    draw_tri(a, MID, fill=None, dash="dashed")
    draw_tri(a, DEF)
    a.segment(M0, M1, color="muted", dash="dashed")
    a.label(M1, "m", pos="above")
    a.point(O, "O", pos="below")
    a.points(ABC, ["A", "B", "C"], pos=["below left", "below right", "above"])
    a.points(DEF, ["D", "E", "F"], pos=["above right", "above left", "below"])
    a.arc(O, 0.6, 100, 260, arrow="->", color="accent")
    a.text((4.6, 2.3), "half turn", math=False)
    a.text((8.9, 2.75), "flip", math=False)
