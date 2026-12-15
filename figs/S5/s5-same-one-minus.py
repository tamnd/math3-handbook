"""S5, Chapter 5, fig:same-one-minus. A strip that is one whole, cut into 8 equal parts. The last 3 parts are hatched
(taken away) and 5 parts stay shaded. A brace over the strip says 1 = 8/8; braces under it say 5/8 and 3/8.

Method: one whole is 8 eighths; the program checks 1 - 3/8 = 8/8 - 3/8 = 5/8.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, TAKE = 8, 3
L, H = 7.5, 0.8
assert 1 - F(TAKE, N) == F(N, N) - F(TAKE, N) == F(N - TAKE, N)


@figure("s5-same-one-minus", size=(FULL, 1.8), alt="A strip cut into eight equal parts. A brace over the whole strip says one equals eight eighths. The first five parts are shaded, with a brace under them that says five eighths. The last three parts are hatched, with a brace under them that says three eighths.")
def one_minus(c):
    kid(c)
    xs = strip(c, N, N - TAKE, at=(0, 0), length=L, h=H, hatched=set(range(N - TAKE, N)))
    c.brace((0, H + 0.1), (L, H + 0.1), "1 = " + fr(N, N))
    c.brace((xs[N - TAKE], -0.1), (xs[0], -0.1), fr(N - TAKE, N))
    c.brace((xs[N], -0.1), (xs[N - TAKE], -0.1), fr(TAKE, N))
