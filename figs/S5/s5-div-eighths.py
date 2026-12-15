"""S5, Chapter 10, fig:fdiv-eighths. 6/8 divided by 2/8: a strip cut into 8 equal parts with 6 shaded; braces under
the shaded parts mark 3 groups of 2 eighths, numbered 1, 2, 3.

Method: 6 eighths in groups of 2 eighths make 6 / 2 = 3 groups; the program checks (6/8) / (2/8) = 3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N, A, B, L, H = 8, 6, 2, 8.0, 0.8
assert F(A, N) / F(B, N) == F(A, B) == 3


@figure("s5-div-eighths", size=(WIDE, 1.4), alt="A strip cut into eight equal parts with the first six shaded. Three braces under the shaded parts each hold two eighths and are numbered 1, 2 and 3.")
def eighths(c):
    kid(c)
    xs = strip(c, N, A, length=L, h=H, labels="unit")
    for g in range(A // B):
        c.brace((xs[(g + 1) * B], -0.1), (xs[g * B], -0.1), str(g + 1))
