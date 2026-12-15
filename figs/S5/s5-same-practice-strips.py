"""S5, Chapter 5, fig:same-practice-strips. Three strips for exercises: (a) 5 parts, 3 shaded and 2 hatched;
(b) 8 parts, 2 shaded and 3 hatched; (c) 6 parts, 4 shaded and 1 hatched.

Method: each strip shows a sum of two fractions with the same denominator; the program checks 3/5 + 2/5 = 1,
2/8 + 3/8 = 5/8 and 4/6 + 1/6 = 5/6.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CASES = [(5, 3, 2), (8, 2, 3), (6, 4, 1)]
assert [F(a, n) + F(b, n) for n, a, b in CASES] == [1, F(5, 8), F(5, 6)]
L, H = 3.0, 0.6


@figure("s5-same-practice-strips", size=(FULL, 1.0), panels=3, share=True, alt="Three strips. Strip a has five parts, three shaded and two hatched. Strip b has eight parts, two shaded and three hatched. Strip c has six parts, four shaded and one hatched.")
def practice_strips(a, b, c):
    for k, (n, s, h) in zip((a, b, c), CASES):
        kid(k)
        strip(k, n, s, at=(0, 0), length=L, h=H, hatched=set(range(s, s + h)))
        k.caption = ""
