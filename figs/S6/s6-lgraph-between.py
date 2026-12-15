"""S6, Chapter 11, fig:lgraph-between. Reading between two points: on the graph of the temperature in the schoolyard,
a dashed line goes up from 11 o'clock (halfway between 10 and 12) to the line, and across to the scale. It meets
the scale at 22 degrees, halfway between 20 and 24.

Method: the reading at 11 is the mean of the readings at 10 and 12, because the piece is straight; an assert checks
it. The dashed lines are drawn at X(2.5) and Y(22).
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from s6_lgraph import frame, plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

HOURS = [6, 8, 10, 12, 14, 16, 18]
TEMP = [12, 16, 20, 24, 26, 21, 18]
MID = F(TEMP[2] + TEMP[3], 2)
assert MID == 22


@figure("s6-lgraph-between", size=(WIDE, 3.0), alt="The temperature graph with a dashed line up from 11 o'clock to the line and then across to the scale at 22 degrees.")
def between(c):
    kid(c, "normalsize")
    X, Y = frame(c, [str(h) for h in HOURS], 0, 30, 2, label_every=5, w=6.0, h=2.7, xname="time (o'clock)",
                 yname="temperature in °C")
    plot(c, X, Y, TEMP)
    x, y = X(2.5), Y(MID)
    c.path([(x, 0), (x, y)], color="ink", width=0.8, dash="dashed", arrow="->")
    c.path([(x, y), (0, y)], color="ink", width=0.8, dash="dashed", arrow="->")
    c.label((x, -0.12), "11", pos="below", size="normalsize", gap=1.0, color="accent")
    c.label((0.05, y), "22", pos="above right", size="normalsize", gap=1.0, color="accent")
