"""S5, Chapter 7, fig:mixed-add. Adding 1 2/5 and 2 1/5: the wholes together (1 + 2 = 3) and the fifths together
(2/5 + 1/5 = 3/5) make 3 3/5.

Method: the program checks 1 + 2 = 3, 2/5 + 1/5 = 3/5 and that the sum of the two mixed numbers is 3 3/5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, mixed, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = 5
A, B = (1, 2), (2, 1)
S = A[0] + B[0] + F(A[1] + B[1], N)
assert S == F(18, 5) and mixed(S) == mixed(A[0] + B[0] + F(3, 5))
L, H, GAP = 1.8, 0.55, 0.15


def row(c, y, wholes, parts, hatched=False):
    for i in range(wholes):
        strip(c, N, N, at=(i * (L + GAP), y), length=L, h=H)
    x = wholes * (L + GAP)
    if hatched:
        strip(c, N, 0, at=(x, y), length=L, h=H, hatched=set(range(parts)))
    else:
        strip(c, N, parts, at=(x, y), length=L, h=H)


@figure("s5-mixed-add", size=(FULL, 2.4), alt="Top row: one whole strip and a strip in fifths with 2 fifths shaded, one and two fifths. Middle row: two whole strips and a strip with 1 fifth hatched, two and one fifth. Bottom row: three whole strips and a strip with 2 fifths shaded and 1 hatched, three and three fifths.")
def add(c):
    kid(c)
    row(c, 0, A[0], A[1])
    row(c, -0.85, B[0], B[1], hatched=True)
    for i in range(3):
        strip(c, N, N, at=(i * (L + GAP), -1.9), length=L, h=H)
    strip(c, N, A[1], at=(3 * (L + GAP), -1.9), length=L, h=H, hatched={2})
    xr = 4 * (L + GAP) + 0.2
    for y, t in ((0, mixed(A[0] + F(A[1], N))), (-0.85, mixed(B[0] + F(B[1], N))), (-1.9, mixed(S))):
        c.label((xr, y + H / 2), t, pos="right")
    c.segment((0, -1.15), (4 * (L + GAP) - GAP, -1.15), color="ink", width=0.6)
