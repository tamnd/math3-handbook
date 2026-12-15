"""S6, Chapter 7, fig:rep-practice. A number line from 0.6 to 0.7 in hundredths with three points A, B and C at 0.62,
2/3 and 0.69, for the exercises.

Method: the points are placed from Fractions; the program checks that 2/3 lies between 0.66 and 0.67.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, dot, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PTS = [("A", F(62, 100)), ("B", F(2, 3)), ("C", F(69, 100))]
assert F(66, 100) < PTS[1][1] < F(67, 100)


@figure("s6-rep-practice", size=(FULL, 1.0), alt="A number line from 0.6 to 0.7 in hundredths. Three points A, B and C sit on the line.")
def practice(c):
    kid(c)
    X = dnumline(c, "0.6", "0.7", "0.01", unit=95.0, label_every=5, major="0.1", small="normalsize")
    for name, v in PTS:
        dot(c, X(v), 0.0, label=name)
