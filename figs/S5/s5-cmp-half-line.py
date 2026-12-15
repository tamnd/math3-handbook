"""S5, Chapter 4, fig:cmp-half-line. The number line from 0 to 1 with one half marked, and four fractions placed on
it: 3/8 and 2/5 to the left of 1/2, and 4/7 and 5/9 to the right.

Method: each dot sits at its fraction of the unit; the program checks the half test, 2 x numerator < denominator for
the dots on the left and 2 x numerator > denominator for the dots on the right.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LEFT = [F(3, 8), F(2, 5)]
RIGHT = [F(5, 9), F(4, 7)]
assert all(2 * q.numerator < q.denominator for q in LEFT) and all(2 * q.numerator > q.denominator for q in RIGHT)
assert all(q < F(1, 2) for q in LEFT) and all(q > F(1, 2) for q in RIGHT)
U = 8.0


@figure("s5-cmp-half-line", size=(FULL, 1.5), alt="A number line from 0 to 1 with a long tick at one half. Three eighths and two fifths are to the left of the half; five ninths and four sevenths are to the right.")
def half_line(c):
    kid(c)
    X = numline(c, 0, 1, 2, unit=U, below="none")
    c.segment((X(F(1, 2)), -0.3), (X(F(1, 2)), 0.3), color="ink", width=1.2)
    c.label((X(F(1, 2)), 0.3), fr(1, 2), pos="above", gap=1.0, size="large")
    for q in (LEFT[0], RIGHT[0]):
        dot(c, X(q), 0.0, label=fr(q), pos="above")
    for q in (LEFT[1], RIGHT[1]):
        dot(c, X(q), 0.0, label=fr(q), pos="below")
