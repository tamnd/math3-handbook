"""S5, Chapter 4, fig:cmp-practice-strips. Three pairs of strips for the exercises, each pair of the same length:
(a) 3/7 and 5/7, (b) 2/3 and 2/5, (c) 3/4 and 5/8.

Method: the program checks the answers: 5/7 > 3/7, 2/3 > 2/5, 3/4 > 5/8 (6/8 > 5/8).
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PAIRS = [((3, 7), (5, 7)), ((2, 3), (2, 5)), ((3, 4), (5, 8))]
assert F(5, 7) > F(3, 7) and F(2, 3) > F(2, 5) and F(3, 4) > F(5, 8)
L, H = 3.0, 0.55


@figure("s5-cmp-practice-strips", size=(FULL, 1.3), panels=3, share=True, alt="Three pairs of strips. Pair a: three sevenths and five sevenths. Pair b: two thirds and two fifths. Pair c: three quarters and five eighths.")
def practice_strips(a, b, c):
    for k, pair in zip((a, b, c), PAIRS):
        kid(k)
        for row, (p, q) in enumerate(pair):
            strip(k, q, p, at=(0, -row * 0.8), length=L, h=H)
        k.caption = ""
