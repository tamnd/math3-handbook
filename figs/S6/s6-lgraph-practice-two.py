"""S6, Chapter 11, fig:lgraph-practice-two. A picture for the exercises: the temperature at noon for one week in two
towns, drawn on one grid. Hilltown is the solid line, Seaside the dashed line. The scale starts at 14 after a zigzag
break and has a line at each degree.

Method: two lists of Fractions on one frame(); the second line is dashed and has hollow points so the two lines
differ in grey. Asserts check the facts that the exercises use: the lines cross between Wednesday and Thursday, and
the largest gap is on Saturday.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from s6_lgraph import frame  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
HILL = [F(v) for v in (18, 20, 23, 22, 19, 17, 19)]
SEA = [F(v) for v in ("15", "16.5", "19", "24", "25.5", "24", "23")]
GAP = [abs(a - b) for a, b in zip(HILL, SEA)]
assert all(HILL[i] > SEA[i] for i in range(3)) and all(SEA[i] > HILL[i] for i in range(3, 7))
assert GAP.index(max(GAP)) == 5 and max(GAP) == 7


@figure("s6-lgraph-practice-two", size=(WIDE, 3.0), alt="Two line graphs on one grid: the noon temperature for a week in Hilltown, a solid line, and in Seaside, a dashed line. The lines cross between Wednesday and Thursday.")
def two(c):
    kid(c, "normalsize")
    X, Y = frame(c, DAYS, 14, 26, 1, label_every=2, w=6.0, h=2.6, xname="day", yname="temperature in °C",
                 brk=True, xmath=False)
    hp = [(X(i), Y(v)) for i, v in enumerate(HILL)]
    sp = [(X(i), Y(v)) for i, v in enumerate(SEA)]
    c.path(hp, color="accent", width=1.4)
    c.path(sp, color="ink", width=1.2, dash="dashed")
    for p in hp:
        c.point(p, color="accent", r=2.4)
    for p in sp:
        c.point(p, color="ink", r=2.4, hollow=True)
    c.text((hp[-1][0] + 0.2, hp[-1][1]), "Hilltown", pos="right", size="normalsize")
    c.text((sp[-1][0] + 0.2, sp[-1][1]), "Seaside", pos="right", size="normalsize")
