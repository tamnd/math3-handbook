"""S7, Chapter 8, fig:circum-wheel-turns. A wheel goes one circumference for each turn. A wheel 50 cm across rolls
three turns along the ground. Each time the chalk mark touches the ground, the wheel has gone another 157 cm: after
1, 2 and 3 turns it is at 157 cm, 314 cm and 471 cm.

Method: one drawing unit is 10 cm; the wheel has radius 2.5, and the marks are at 15.7 k for k = 0 to 3. The
asserts check the labels against k x 3.14 x 50.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import PI, kid, wheel  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

D = 50
R = 2.5
STEP = PI * D / 10                              # one turn in drawing units
LAB = ["157 cm", "314 cm", "471 cm"]
assert all(f"{round((k + 1) * PI * D)} cm" == LAB[k] for k in range(3))


@figure("s7-circum-wheel-turns", size=(FULL, 1.45), alt="A wheel 50 cm across at the start of a road and after one, two and three turns. The chalk mark touches the ground at 0, 157, 314 and 471 cm.")
def circum_wheel_turns(c):
    kid(c)
    c.segment((-R - 0.5, 0), (3 * STEP + R + 0.5, 0), color="ink", width=1.0)
    for k in range(4):
        x = k * STEP
        wheel(c, (x, R), R, mark=-90, fill="white" if k < 3 else None, spokes=6)
        c.segment((x, 0), (x, -0.35), color="ink", width=0.8)
    c.text((0, -0.4), "0", pos="below")
    for k in range(3):
        y = 2 * R + 0.5
        c.path([(k * STEP, y), ((k + 1) * STEP, y)], color="ink", width=0.6, arrow="<->")
        c.text(((k + 0.5) * STEP, y), f"turn {k + 1}", pos="above")
        c.text(((k + 1) * STEP, -0.4), LAB[k], pos="below")
