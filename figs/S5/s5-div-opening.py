"""S5, Chapter 10, fig:fdiv-opening. Lan's 3 pizzas, each cut into 2 halves, the halves numbered 1 to 6: there are 6
halves in 3 pizzas.

Method: 3 pizzas of 2 halves each give 3 x 2 = 6 halves; the program checks 3 / (1/2) = 6 and numbers the halves.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, pie  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

PIZZAS, R, GAP = 3, 1.1, 2.8
assert F(PIZZAS) / F(1, 2) == PIZZAS * 2 == 6


@figure("s5-div-opening", size=(WIDE, 1.6), alt="Three round pizzas side by side, each cut into two halves. The six halves are numbered 1 to 6.")
def opening(c):
    kid(c)
    n = 0
    for i in range(PIZZAS):
        x = i * GAP
        pie(c, 2, 2, at=(x, 0), r=R)
        for dx in (-0.45 * R, 0.45 * R):
            n += 1
            c.label((x + dx, 0), str(n), pos="center")
