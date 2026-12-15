"""S6, Chapter 6, fig:ddiv-share-tenths. Six tenths shared by 3: a strip of one whole in 10 tenths with 6 shaded, and a
brace under each group of 2 tenths, 0.2.

Method: 6 tenths / 3 = 2 tenths; the braces cover the parts 0 to 1, 2 to 3 and 4 to 5, and the label is dec(6/10 / 3).
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TENTHS, SHARES = 6, 3
EACH = TENTHS // SHARES
assert EACH * SHARES == TENTHS
L = 7.0


@figure("s6-ddiv-share-tenths", size=(WIDE, 1.5), alt="A strip of one whole cut into ten tenths with six tenths shaded. Braces under the shaded part show three groups of two tenths, each 0.2.")
def share_tenths(c):
    kid(c)
    xs = strip(c, 10, TENTHS, length=L, h=0.7)
    c.brace((xs[0], 0.8), (xs[TENTHS], 0.8), dec(F(TENTHS, 10)))
    for g in range(SHARES):
        c.brace((xs[(g + 1) * EACH], -0.1), (xs[g * EACH], -0.1), dec(F(EACH, 10)))
    c.label((xs[10], 0.35), "1", pos="right")
