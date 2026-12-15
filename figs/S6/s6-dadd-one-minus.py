"""S6, Chapter 4, fig:dadd-one-minus. 1 - 0.37 on a hundred square: the first 37 cells (3 columns and 7 cells) are
hatched, the part taken away; the other 63 cells are shaded, the part that is left.

Method: square() with 10 x 10 cells; the cells are counted down each column, and cell i is hatched when i < 37; the
program checks 100 - 37 = 63.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid, square  # noqa: E402

from mhb.figlib import figure  # noqa: E402

TAKE = 37
assert 100 - TAKE == 63
ALL = [(i % 10, i // 10) for i in range(100)]


@figure("s6-dadd-one-minus", size=(2.2, 2.2), alt="A hundred square. The first 37 cells are hatched and the other 63 cells are shaded.")
def one_minus(c):
    kid(c)
    square(c, 10, 10, shade=set(ALL[TAKE:]), hatched=set(ALL[:TAKE]), w=2.0)
