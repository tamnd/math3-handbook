"""S5, Chapter 10, fig:fdiv-practice-bars. Strips for the exercises: (a) a strip in eighths with 6 shaded (3/4 as
eighths); (b) a strip in fifths with 4 shaded (4/5).

Method: (a) (3/4) / (1/8) = 6; (b) (4/5) / 2 = 2/5; the program checks both answers of the solutions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert F(3, 4) / F(1, 8) == 6 and F(4, 5) / 2 == F(2, 5)


@figure("s5-div-practice-bars", size=(FULL, 1.0), panels=2, share=True, alt="Left: a strip in eight equal parts with six shaded. Right: a strip in five equal parts with four shaded.")
def practice_bars(a, b):
    for k in (a, b):
        kid(k)
        k.caption = ""
    strip(a, 8, 6, length=4.0, h=0.7)
    strip(b, 5, 4, length=4.0, h=0.7)
