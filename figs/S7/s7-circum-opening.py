"""S7, Chapter 8, fig:circum-opening. The opening story: Ben's bicycle wheel, 50 cm across, with a chalk mark on the
tyre, rolls one whole turn along the ground. The mark touches the ground at the start and again after 157 cm,
which is about 3.14 times the 50 cm across the wheel.

Method: one drawing unit is 10 cm, so the wheel has radius 2.5. The chalk mark follows a cycloid,
x = r (t - sin t), y = r (1 - cos t); the asserts check that it lands back on the ground after one turn at 2 pi r,
which is 15.7 units, the 157 cm of the label.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import PI, kid, span, wheel  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R = 2.5                                   # 25 cm
TURN = 2 * math.pi * R                    # one turn of the wheel, in drawing units
TRAIL = [(R * (t - math.sin(t)), R * (1 - math.cos(t))) for t in (2 * math.pi * k / 120 for k in range(121))]
assert abs(TRAIL[-1][0] - TURN) < 1e-9 and abs(TRAIL[-1][1]) < 1e-9
assert round(PI * 50) == 157 and abs(TURN * 10 - 157) < 1.0


@figure("s7-circum-opening", size=(FULL, 1.75), alt="A bicycle wheel 50 cm across with a chalk mark at the bottom. It rolls one whole turn along the ground. The chalk mark goes up over the wheel and comes down again 157 cm further on.")
def circum_opening(c):
    kid(c)
    c.segment((-3.2, 0), (TURN + 3.2, 0), color="ink", width=1.0)
    for k in range(-6, 38):
        x = 0.5 * k
        c.segment((x, 0), (x - 0.25, -0.25), color="muted", width=0.3)
    wheel(c, (0, R), R, mark=-90, fill="white")
    c.path(TRAIL, color="accent", width=0.8, dash="dashed")
    wheel(c, (TURN, R), R, mark=-90)
    span(c, (-R, R), (R, R), "50 cm", off=(0, R + 0.45), pos="above")
    c.text((0, -0.35), "start", pos="below")
    c.text((TURN, -0.35), "after one turn", pos="below")
    span(c, (0, 0), (TURN, 0), "157 cm", off=(0, -1.55), pos="below")
    c.text((TURN / 2 + 0.6, 2 * R + 0.05), "the path of the chalk mark", pos="above")
