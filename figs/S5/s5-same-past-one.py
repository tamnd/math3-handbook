"""S5, Chapter 5, fig:same-past-one. Two bars of the same size, each in 8 equal parts, side by side. 5 parts of the
first bar are shaded; 6 more parts are hatched, 3 in the first bar and 3 in the second. A brace over the first bar
says 1, and a brace over the 3 hatched parts of the second bar says 3/8.

Method: 5 + 6 = 11 eighths fill one bar (8 eighths) and 3 more; the program checks 5/8 + 6/8 = 11/8 = 1 + 3/8.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, A, B = 8, 5, 6
L, H, GAP = 5.2, 0.7, 0.6
assert F(A, N) + F(B, N) == F(11, 8) == 1 + F(3, 8)
OVER = A + B - N


@figure("s5-same-past-one", size=(FULL, 1.3), alt="Two bars of the same size side by side, each cut into eight equal parts. In the first bar five parts are shaded and three are hatched, so it is full. In the second bar three parts are hatched. A brace over the first bar says one, and a brace over the three hatched parts of the second bar says three eighths.")
def past_one(c):
    kid(c)
    strip(c, N, A, at=(0, 0), length=L, h=H, hatched=set(range(A, N)))
    xs = strip(c, N, 0, at=(L + GAP, 0), length=L, h=H, hatched=set(range(OVER)))
    c.brace((0, H + 0.1), (L, H + 0.1), "1")
    c.brace((xs[0], H + 0.1), (xs[OVER], H + 0.1), fr(OVER, N))
