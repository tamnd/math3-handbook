"""S5, Chapter 2, fig:line-between-wholes. The number line from 0 to 3 in thirds, with only the whole numbers named, and
a dot at 7/3: one step of one third past 2.

Method: 7/3 = 6/3 + 1/3 = 2 + 1/3; the program checks that 7/3 lies between 2 and 3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 2.6
P = F(7, 3)
assert 2 < P < 3 and P - 2 == F(1, 3)


@figure("s5-line-between-wholes", size=(FULL, 1.3), alt="A number line from 0 to 3 marked in thirds, with only the whole numbers named. A dot sits one third past 2, named seven thirds.")
def between(c):
    kid(c)
    X = numline(c, 0, 3, 3, unit=U, below="none")
    dot(c, X(P), 0.0)
    c.label((X(P), -0.2), fr(P), pos="below", gap=1.0)
