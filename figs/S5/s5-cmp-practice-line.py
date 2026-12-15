"""S5, Chapter 4, fig:cmp-practice-line. The number line from 0 to 2 with a tick at each third, and three dots A,
B and C at 2/3, 4/3 and 5/3.

Method: the dots sit on third ticks; the program checks their order and that B and C are more than 1.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PTS = {"A": F(2, 3), "B": F(4, 3), "C": F(5, 3)}
assert PTS["A"] < 1 < PTS["B"] < PTS["C"]


@figure("s5-cmp-practice-line", size=(FULL, 1.1), alt="A number line from 0 to 2 with a tick at each third and the whole numbers 0, 1 and 2 above it. Three dots are named A, B and C.")
def practice_line(c):
    kid(c)
    X = numline(c, 0, 2, 3, unit=4.0, below="none")
    for name, q in PTS.items():
        dot(c, X(q), 0.0, label=name, pos="below")
