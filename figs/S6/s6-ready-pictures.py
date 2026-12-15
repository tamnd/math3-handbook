"""S6, front matter, fig:s6-ready-pictures. Two pictures for "Are you ready?": (a) a square cut into 10 equal columns
with 3 shaded (question 5), (b) a number line from 0 to 1 cut into 5 equal steps, with only 0 and 1 written and a dot
on the third tick (question 6).

Method: (a) is the S5 square with 1 row and 10 columns; (b) puts the dot at 3/5 of the unit, computed as a Fraction.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import cells, dot, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

COLS, SHADED = 10, 3
STEPS, AT = 5, 3
assert SHADED < COLS and AT < STEPS


@figure("s6-ready-pictures", size=(FULL, 1.6), panels=2, ratios=(1, 2.2), share=False, alt="A square cut into 10 equal columns with 3 shaded, and a number line from 0 to 1 cut into 5 equal steps with a dot on the third tick.")
def ready_pictures(a, b):
    kid(a)
    kid(b)
    square(a, 1, COLS, shade=cells(range(1), range(SHADED)), w=2.2)
    b.path([(-0.2, 0), (6.4, 0)], color="ink", width=0.7, arrow="->")
    u = 6.0
    for k in range(STEPS + 1):
        b.segment((u * k / STEPS, -0.17), (u * k / STEPS, 0.17), color="ink", width=0.8)
    for k in (0, STEPS):
        b.label((u * k / STEPS, -0.2), str(k // STEPS), pos="below", gap=1.0)
    dot(b, u * F(AT, STEPS), 0.0)
    a.caption = ""
    b.caption = ""
