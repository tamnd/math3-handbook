"""S5, Chapter 3, fig:equiv-game. The game Same amount pairs: 12 cards face down in 3 rows of 4. Two cards are face up,
2/3 and 8/12, which name the same amount, so they are a pair.

Method: the cards that are face up are 2/3 and 8/12; the program checks that they are equal.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, fr, hatch, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

UP = {(0, 1): F(2, 3), (2, 2): (8, 12)}
assert F(*UP[(2, 2)]) == UP[(0, 1)]
W, H, GX, GY = 1.3, 1.0, 0.35, 0.3


@figure("s5-equiv-game", size=(FULL, 2.6), alt="Twelve cards in 3 rows of 4. Ten cards are face down, with lines on their backs. Two cards are face up: one shows two thirds and the other shows eight twelfths.")
def game(c):
    kid(c)
    for r in range(3):
        for k in range(4):
            x, y = k * (W + GX), (2 - r) * (H + GY)
            if (r, k) in UP:
                rect(c, x, y, x + W, y + H, fill="white", color="accent", width=1.2)
                v = UP[(r, k)]
                a, b = (v.numerator, v.denominator) if isinstance(v, F) else v
                c.label((x + W / 2, y + H / 2), fr(a, b), pos="center", size="Large")
            else:
                rect(c, x, y, x + W, y + H, fill=LIGHT, width=0.8)
                hatch(c, x + 0.12, y + 0.12, x + W - 0.12, y + H - 0.12, step=0.22, width=0.3)
