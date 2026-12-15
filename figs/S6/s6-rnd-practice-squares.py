"""S6, Chapter 3, fig:rnd-practice-squares. Three hundred squares with 45, 50 and 39 cells shaded, labelled (a), (b)
and (c): the decimals 0.45, 0.5 and 0.39, with no numbers written.

Method: hundred_square() with the counts of cells; the program checks that the three counts are different.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import hundred_square, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

COUNTS = [45, 50, 39]
assert len(set(COUNTS)) == 3
W = 2.6


@figure("s6-rnd-practice-squares", size=(WIDE, 1.9), alt="Three hundred squares, labelled a, b and c, with some cells shaded in each.")
def practice_squares(c):
    kid(c)
    for i, n in enumerate(COUNTS):
        x = i * 3.6
        hundred_square(c, n, at=(x, 0), w=W)
        c.text((x + W / 2, -0.1), f"({'abc'[i]})", pos="below", size="normalsize")
