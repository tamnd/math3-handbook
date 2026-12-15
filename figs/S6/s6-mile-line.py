"""S6, milestone check, fig:s6-mile-line. Two number lines for question 2. The first goes from 0 to 1 with a tick at
each tenth; A is at 0.3 and B is at 0.65, halfway between two ticks. The second goes from 4.2 to 4.3 with a tick at
each hundredth; C is at 4.27.

Method: dnumline() twice, with labels only at the ends; the points are placed by the map that dnumline() returns.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TOP = {"A": F(3, 10), "B": F(65, 100)}
LOW = {"C": F(427, 100)}
assert all(0 < v < 1 for v in TOP.values()) and all(F(42, 10) < v < F(43, 10) for v in LOW.values())
U = 5.0


@figure("s6-mile-line", size=(WIDE, 1.7), alt="Two number lines. The first goes from 0 to 1 in tenths, with points A and B. The second goes from 4.2 to 4.3 in hundredths, with point C.")
def line(c):
    kid(c)
    X = dnumline(c, "0", "1", "0.1", y=1.4, unit=U, label_every=10)
    for k, v in TOP.items():
        dot(c, X(v), 1.4, label=k)
    Y = dnumline(c, "4.2", "4.3", "0.01", y=0.0, unit=U * 10, label_every=10, major="0.1")
    for k, v in LOW.items():
        dot(c, Y(v), 0.0, label=k)
