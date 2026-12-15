"""S6, Chapter 3, fig:rnd-practice-line. A number line from 5 to 6 with a tick at each 0.05 and a label at each
tenth. The points A, B, C and D are at 5.05, 5.3, 5.45 and 5.85.

Method: dnumline() with step 1/20 and label_every=2; the points are Fractions on the ticks, checked to be multiples
of 1/20.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

POINTS = [("A", F(505, 100)), ("B", F(53, 10)), ("C", F(545, 100)), ("D", F(585, 100))]
assert all((v * 20).denominator == 1 and 5 <= v <= 6 for _, v in POINTS)


@figure("s6-rnd-practice-line", size=(WIDE, 1.3), alt="A number line from 5 to 6, with a tick at each 0.05 and a label at each tenth. The points A, B, C and D are on ticks.")
def practice_line(c):
    kid(c)
    X = dnumline(c, 5, 6, "0.05", unit=9.0, label_every=2, size="normalsize", small="normalsize", over=0.3)
    for name, v in POINTS:
        dot(c, X(v), 0.0, label=name)
