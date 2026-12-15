"""S5, Chapter 3, fig:equiv-wall. The fraction wall: rows of the same length for one whole, halves, thirds, quarters,
fifths, sixths, eighths, tenths and twelfths, each row cut into equal bricks with the unit fraction on each brick.

Method: row n is a strip of the same length cut into n equal parts; the program checks that the rows have the same
length and that each brick is 1/n of it.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 9.0, 0.55
ROWS = [1, 2, 3, 4, 5, 6, 8, 10, 12]
assert all(F(1, n) * n == 1 for n in ROWS)


@figure("s5-equiv-wall", size=(FULL, 3.4), alt="A fraction wall of 9 rows of the same length. The top row is one whole brick marked 1. Under it are rows of 2 halves, 3 thirds, 4 quarters, 5 fifths, 6 sixths, 8 eighths, 10 tenths and 12 twelfths, each brick marked with its unit fraction.")
def wall(c):
    kid(c)
    for i, n in enumerate(ROWS):
        y = (len(ROWS) - 1 - i) * H
        labels = ["1"] if n == 1 else [fr(1, n, big=False)] * n
        strip(c, n, at=(0, y), length=L, h=H, labels=labels, size="normalsize")
