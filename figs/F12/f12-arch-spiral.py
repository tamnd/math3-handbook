"""F12, Chapter 4, fig:arch-spiral. The spiral of On Spirals, Definition 1 (Heath 1897, p. 165), r = a theta,
used to cut an angle into three equal parts: Q is the point of the first turn at the angle of 90 degrees; the
circle about O with radius OQ / 3 meets the first turn at R, and the angle of OR is 30 degrees. The program
checks the point R."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

a = 1 / math.pi  # half a turn reaches r = 1


def pt(theta):
    rad = a * theta
    return (rad * math.cos(theta), rad * math.sin(theta))


O = (0.0, 0.0)
th0 = math.pi / 2
Q = pt(th0)
rho = math.hypot(*Q) / 3
R = pt(th0 / 3)
assert math.isclose(math.hypot(*R), rho)
assert math.isclose(math.degrees(math.atan2(R[1], R[0])), 30)
turn = [pt(math.pi * k / 180) for k in range(181)]

ALT = ("The first half turn of a spiral that starts at O. The ray OQ points straight up, at 90 degrees from the "
       "starting line along the horizontal axis. A small circle about O, with radius one third of OQ, meets the "
       "spiral at R. The ray OR makes an angle of 30 degrees with the starting line.")


@figure("f12-arch-spiral", size=(2.6, 1.2), aspect="equal", alt=ALT)
def draw(cv):
    cv.segment((-1.05, 0.0), (0.7, 0.0), color="muted", width=style.AXIS)
    cv.curve(turn, color="ink", width=style.CURVE)
    cv.circle(O, rho, color="series2", width=style.CTRL, dash="dashed")
    cv.segment(O, Q, color="ink", width=style.VECTOR)
    cv.segment(O, (3 * R[0], 3 * R[1]), color="ink", width=style.CTRL)
    cv.angle(O, (1.0, 0.0), R, r=34)
    cv.point(O, "O", pos="below left")
    cv.point(Q, "Q", pos="below left")
    cv.point(R, "R", pos="below right")
