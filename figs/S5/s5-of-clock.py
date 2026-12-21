"""S5, Chapter 8, fig:of-clock. A clock face with the three quarters of the hour from 12 to 9 shaded: 3 x 15 = 45
minutes. The hour marks are ticks, the quarter marks longer, with 12, 3, 6 and 9 written.

Method: one quarter of 60 minutes is 15 minutes; the shaded sector runs clockwise from 12 through 3 quarters, that is
through 270 degrees; the program checks 3/4 x 60 = 45.
"""

import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import SHADE, kid  # noqa: E402

import numpy as np  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

assert F(3, 4) * 60 == 45
R = 1.2


@figure("s5-of-clock", size=(HALF, 2.0), alt="A clock face. The part from 12 clockwise to 9, three quarters of the face, is shaded.")
def clock(c):
    kid(c)
    t = np.radians(np.linspace(90 - 270, 90, 90))
    c.polygon([(0, 0)] + [(R * math.cos(x), R * math.sin(x)) for x in t], color=None, fill=SHADE)
    c.circle((0, 0), R, color="ink", width=1.2)
    for h in range(12):
        a = math.radians(90 - 30 * h)
        r0 = R * (0.82 if h % 3 == 0 else 0.88)
        c.segment((r0 * math.cos(a), r0 * math.sin(a)), (R * math.cos(a), R * math.sin(a)), color="ink", width=0.8)
    # 12 and 9 lie on the edges of the shaded part; they move a little into the white quarter, clear of the edge.
    shift = {0: (-0.13, 0.0), 9: (0.0, 0.1)}
    for h, lab in ((0, "12"), (3, "3"), (6, "6"), (9, "9")):
        a = math.radians(90 - 30 * h)
        dx, dy = shift.get(h, (0.0, 0.0))
        c.label((0.62 * R * math.cos(a) + dx, 0.62 * R * math.sin(a) + dy), lab, pos="center")
