"""S7, Chapter 1, fig:pla-angle-kinds. The four kinds of angle of Section 3, drawn with arms of one length: an acute
angle (50 degrees, less than a right angle), a right angle (90), an obtuse angle (130, between a right angle and a
straight angle) and a straight angle (180, the arms make one line).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import arc, arms, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R = 1.6
KINDS = [("acute", (0.0, 0.0), 50), ("right", (3.0, 0.0), 90), ("obtuse", (6.9, 0.0), 130),
         ("straight", (11.3, 0.0), 180)]
assert polar(KINDS[2][1], R, 130)[0] > KINDS[1][1][0] + R + 0.4     # the obtuse arm stays clear of the right angle


@figure("s7-pla-angle-kinds", size=(FULL, 1.2), alt="Four angles with arms of the same length: an acute angle that opens less than a square corner, a right angle with a square mark, an obtuse angle that opens more, and a straight angle whose arms make one line.")
def pla_angle_kinds(c):
    kid(c, "normalsize")
    for name, v, turn in KINDS:
        if turn == 180:
            c.segment(v, polar(v, R, 0), width=0.9)
            c.segment(v, polar(v, R, 180), width=0.9)
            c.path(arc(v, 0.45, 0, 180), color="accent", width=0.9)
            c.point(v, r=1.6)
        else:
            arms(c, v, 0, turn, r=R, mark=0.45 if turn != 90 else 0.5, right=(turn == 90))
        c.text((v[0] + (0.8 if turn < 130 else 0.0), -0.45), name, pos="center", size="normalsize")
