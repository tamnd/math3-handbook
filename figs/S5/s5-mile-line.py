"""S5, milestone check, fig:s5-mile-line. A number line from 0 to 2 in thirds, with the whole numbers over it and
three points A, B and C at 2/3, 4/3 and 5/3.

Method: the points sit on ticks k/3; the program checks that each is in [0, 2].
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

POINTS = {"A": F(2, 3), "B": F(4, 3), "C": F(5, 3)}
assert all(0 <= v <= 2 and (v * 3).denominator == 1 for v in POINTS.values())


@figure("s5-mile-line", size=(FULL, 1.1), alt="A number line from 0 to 2 with a tick at each third and the numbers 0, 1 and 2 over the whole ticks. Three dots: A at the second tick after 0, B at the first tick after 1, and C at the second tick after 1.")
def mile_line(c):
    kid(c)
    X = numline(c, 0, 2, 3, unit=5.0, below="none", above="whole")
    for name, v in POINTS.items():
        dot(c, X(v), 0.0, label=r"\text{" + name + "}", pos="below")
