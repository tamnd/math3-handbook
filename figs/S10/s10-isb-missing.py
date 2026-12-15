"""S10, Chapter 4, fig:isb-missing. The difference a - b is the move from b to a: (a) 7 - 3 = 4, (b) 2 - 5 = -3,
(c) -1 - (-4) = 3."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line
from s10kit_isb import tag

U = 0.4
ROWS = [(7, 3), (2, 5), (-1, -4)]


@figure("s10-isb-missing", size=(FULL, 3.0), alt="Three number lines from -5 to 8. On the first an arrow +4 goes from 3 to 7. On the second a dashed arrow -3 goes from 5 to 2. On the third an arrow +3 goes from -4 to -1. Each arrow starts at a hollow dot and ends at a filled dot.")
def missing(c):
    for i, (a, b) in enumerate(ROWS):
        y = -i * 1.05
        X = signed_line(c, -5, 8, unit=U, y=y)
        end = move(c, X, b, Fraction(a) - b, y=y, rise=0.5)
        assert end == a
        dot(c, X, b, y=y, hollow=True)
        dot(c, X, a, y=y)
        tag(c, (X(-5) - 0.4, y + 0.15), f"({'abc'[i]})")
