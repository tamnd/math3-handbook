"""S5, Chapter 7, fig:mixed-division. Eleven thirds in a row, put in groups of 3: each group of 3 thirds is one
whole. There are 3 groups and 2 thirds left, so 11/3 = 3 2/3, as 11 = 3 x 3 + 2.

Method: divmod(11, 3) gives the number of groups and the remainder; the program checks 11 = q x 3 + r and
11/3 = q + r/3, and draws one strip of thirds per whole.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, mixed, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B = 11, 3
q, r = divmod(A, B)
assert A == q * B + r and 0 <= r < B and F(A, B) == q + F(r, B) and (q, r) == (3, 2)
L, H, GAP = 2.1, 0.7, 0.25


@figure("s5-mixed-division", size=(FULL, 1.9), alt="Eleven thirds as four strips of thirds side by side. The first three strips are fully shaded, and a brace under each says 1. The fourth strip has 2 of its 3 thirds shaded. Under the row: 11 thirds make 3 wholes and 2 thirds.")
def division(c):
    kid(c)
    for i in range(q + 1):
        x = i * (L + GAP)
        strip(c, B, B if i < q else r, at=(x, 0), length=L, h=H, labels="unit")
        c.brace((x + L, -0.1), (x, -0.1), "1" if i < q else fr(r, B), size="large")
    c.label(((q + 1) * (L + GAP) / 2, -0.95), fr(A, B) + "=" + mixed(F(A, B)), pos="below")
