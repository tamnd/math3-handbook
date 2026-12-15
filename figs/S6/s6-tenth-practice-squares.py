"""S6, Chapter 1, fig:tenth-practice-squares. Four hundred squares for exercise exr:tenth-read-squares: (a) 6
columns, (b) 6 cells, (c) 4 columns and 2 cells, (d) 9 columns and 9 cells.

Method: hundred_square(n) with n = 60, 6, 42 and 99; the answers in the solutions are dec(n/100).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import hundred_square, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = (60, 6, 42, 99)


@figure("s6-tenth-practice-squares", size=(FULL, 1.6), panels=4, share=False, alt="Four hundred squares with 60, 6, 42 and 99 cells shaded.")
def practice_squares(a, b, c, d):
    for k, n in zip((a, b, c, d), N):
        kid(k)
        hundred_square(k, n, w=2.2)
        k.caption = ""
