"""S6, Chapter 9, fig:pcent-practice-squares. Four hundred squares for exercise exr:pcent-read-squares: (a) 45 cells,
(b) 8 cells, (c) all 100 cells, (d) 70 cells.

Method: hundred_square(n) with n = 45, 8, 100 and 70; the answers are n %.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import hundred_square, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = (45, 8, 100, 70)


@figure("s6-pcent-practice-squares", size=(FULL, 1.6), panels=4, share=False, alt="Four hundred squares with 45, 8, 100 and 70 cells shaded.")
def practice_squares(a, b, c, d):
    for k, n in zip((a, b, c, d), N):
        kid(k)
        hundred_square(k, n, w=2.2)
        k.caption = ""
