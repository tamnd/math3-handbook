"""S12, Chapter 7, fig:sqr-fraction. Squares of numbers less than 1 inside a unit square: (a) the unit square cut
into 3 by 3 parts, with a square of side 2/3 shaded, which is 4 of the 9 parts; (b) the unit square cut into 10 by
10 parts, with a square of side 0.3 shaded, which is 9 of the 100 parts.

Method: the shaded square of side p/q covers p rows of p cells of the q by q grid. The code counts the cells with
exact fractions and checks (2/3)^2 = 4/9 and 0.3^2 = 9/100, and that each square is smaller than its side.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import MID, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

CASES = [(2, 3), (3, 10)]
L = 3.0
for p, q in CASES:
    assert F(p * p, q * q) == F(p, q) ** 2 and F(p, q) ** 2 < F(p, q)
assert F(2, 3) ** 2 == F(4, 9) and F(3, 10) ** 2 == F(9, 100)


@figure("s12-sqr-fraction", size=(WIDE, 2.4), panels=2, share=True, alt="Two unit squares. In the first, cut into 9 parts, a square of side two thirds is shaded and covers 4 parts. In the second, cut into 100 parts, a square of side 0.3 is shaded and covers 9 parts.")
def fraction(a, b):
    for c, (p, q), side in ((a, CASES[0], r"\tfrac{2}{3}"), (b, CASES[1], "0.3")):
        u = L / q
        square(c, 0, 0, L, fill="white", grid=u)
        square(c, 0, 0, p * u, fill=MID, grid=u)
        c.label((p * u / 2, 0), side, pos="below")
        c.label((L / 2, L), "1", pos="above")
    a.caption = r"$\left(\frac{2}{3}\right)^2 = \frac{4}{9}$"
    b.caption = r"$0.3^2 = 0.09$"
