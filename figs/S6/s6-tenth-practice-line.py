"""S6, Chapter 1, fig:tenth-practice-line. Two number lines for exercise exr:tenth-read-lines. (a) From 0 to 2 in
tenths, with only 0, 1 and 2 written, and the points A at 0.4, B at 1.1 and C at 1.9. (b) From 2.6 to 2.7 in
hundredths, with only the ends written, and the points D at 2.63 and E at 2.68.

Method: dnumline with labels at the long ticks only (label_every large, major 1 or 0.1); the points are Fractions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TOP = {"A": F(4, 10), "B": F(11, 10), "C": F(19, 10)}
BOT = {"D": F(263, 100), "E": F(268, 100)}


@figure("s6-tenth-practice-line", size=(WIDE, 2.0), alt="Two number lines. The first goes from 0 to 2 in tenths with points A, B and C. The second goes from 2.6 to 2.7 in hundredths with points D and E.")
def practice_line(c):
    kid(c)
    X = dnumline(c, 0, 2, "0.1", unit=3.6, label_every=10)
    for k, v in TOP.items():
        dot(c, X(v), 0.0, label="\\text{" + k + "}")
    Y = -1.6
    Z = dnumline(c, "2.6", "2.7", "0.01", y=Y, unit=72.0, label_every=10, major="0.1")
    for k, v in BOT.items():
        dot(c, Z(v), Y, label="\\text{" + k + "}")
