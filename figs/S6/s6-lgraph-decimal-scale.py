"""S6, Chapter 11, fig:lgraph-decimal-scale. Kim has a fever. Her temperature is taken every two hours from 8 to 18
o'clock: 37.2, 38.4, 38.8, 38.6, 37.8 and 37.0 degrees. The scale starts at 36 with a zigzag break, has a line at each
0.2 degree, and a number only at each whole degree.

Method: the readings are Fractions; frame() draws 15 steps of 0.2 from 36 to 39 with label_every=5. Asserts check
that each reading lies on a grid line, so a child can read it exactly.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from s6_lgraph import frame, plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

HOURS = [8, 10, 12, 14, 16, 18]
T = [F(v) for v in ("37.2", "38.4", "38.8", "38.6", "37.8", "37.0")]
STEP = F(1, 5)
assert all(((v - 36) / STEP).denominator == 1 for v in T) and max(T) == F("38.8")


@figure("s6-lgraph-decimal-scale", size=(WIDE, 3.0), alt="A line graph of Kim's temperature from 8 to 18 o'clock. The scale starts at 36 after a zigzag break, with a line at each 0.2 degree and numbers at 36, 37, 38 and 39.")
def decimal_scale(c):
    kid(c, "normalsize")
    X, Y = frame(c, [str(h) for h in HOURS], 36, 39, STEP, label_every=5, w=5.4, h=2.7, xname="time (o'clock)",
                 yname="temperature in °C", brk=True)
    plot(c, X, Y, T)
