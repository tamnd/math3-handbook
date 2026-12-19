"""S12, Chapter 4, fig:mov-quarter-turn. The quarter turn about the origin O takes P(4, 2) to P'(-2, 4). The walk
from O to P, 4 to the right to E(4, 0) and then 2 up, turns into the walk 4 up to E'(0, 4) and then 2 to the left.

Method: the images are computed with the formula of a turn through 90 degrees. The code checks them against the
rule (x, y) to (-y, x), that both walks have a right angle at the corner, and that the angle POP' is a right angle.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import close, dist, plane, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O, E, P = (0, 0), (4, 0), (4, 2)
E1, P1 = turn(E, O, 90), turn(P, O, 90)
assert close(E1, (0, 4)) and close(P1, (-2, 4))
assert abs((P[0] - E[0]) * (O[0] - E[0]) + (P[1] - E[1]) * (O[1] - E[1])) < 1e-9
assert abs((P1[0] - E1[0]) * (O[0] - E1[0]) + (P1[1] - E1[1]) * (O[1] - E1[1])) < 1e-9
assert abs(P[0] * P1[0] + P[1] * P1[1]) < 1e-9 and abs(dist(O, P) - dist(O, P1)) < 1e-9


@figure("s12-mov-quarter-turn", size=(WIDE, 2.4), alt="A coordinate plane. A walk goes from the origin 4 to the right to E and then 2 up to P(4, 2). After a quarter turn about the origin it goes 4 up to E prime and then 2 to the left to P prime(-2, 4). A dashed arc goes from P to P prime, and the angle at the origin is a right angle.")
def mov_quarter_turn(c):
    plane(c, -3, 5, -1, 5, bare=("y4",))
    c.segment(O, P, color="muted")
    c.segment(O, P1, color="muted")
    c.right_angle(O, P, P1)
    c.path([O, E, P], color="ink", width=1.4)
    c.path([O, E1, P1], color="accent", width=1.4)
    c.right_angle(E, O, P)
    c.right_angle(E1, O, P1)
    c.arc(O, dist(O, P), 26.57, 116.57, color="muted", dash="dashed", arrow="->")
    c.point(E, "E", pos="above right")
    c.point(P, "P", pos="right")
    c.point(E1, "E'", pos="right")
    c.point(P1, "P'", pos="above left")
