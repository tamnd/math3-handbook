"""S12, Chapter 4, fig:mov-turn-def. The turn about O through an angle of 70 degrees, counterclockwise. P goes to
P' with OP' = OP, and the angle from OP to OP' is 70 degrees. P moves along a circle with centre O.

Method: P' is computed with the formula of a turn. The code checks that OP' = OP and that the angle from OP to OP'
is 70 degrees, counterclockwise.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import dist, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O, P, DEG = (0.0, 0.0), (3.0, 0.8), 70
P1 = turn(P, O, DEG)
A0 = math.degrees(math.atan2(P[1], P[0]))
assert abs(dist(O, P) - dist(O, P1)) < 1e-9
assert abs(math.degrees(math.atan2(P1[1], P1[0])) - A0 - DEG) < 1e-9


@figure("s12-mov-turn-def", size=(WIDE, 2.2), alt="A point O, a point P to its right and the image P prime above. The segments OP and OP prime have equal marks, the angle between them is marked 70 degrees, and a dashed arc with an arrow goes from P to P prime counterclockwise.")
def mov_turn_def(c):
    c.segment(O, P)
    c.segment(O, P1)
    c.equal_marks(O, P, 1)
    c.equal_marks(O, P1, 1)
    c.angle(O, P, P1, label="70^\\circ", r=16)
    c.arc(O, dist(O, P), A0, A0 + DEG, color="muted", dash="dashed", arrow="->")
    c.point(O, "O", pos="below left")
    c.point(P, "P", pos="right")
    c.point(P1, "P'", pos="above")
