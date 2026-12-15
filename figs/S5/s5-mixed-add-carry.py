"""S5, Chapter 7, fig:mixed-add-carry. Adding 1 3/4 and 1 2/4: the wholes make 2 and the quarters make 5/4. Four of
the 5 quarters fill a new whole, so the sum is 3 1/4.

Method: the program checks 3/4 + 2/4 = 5/4 = 1 + 1/4 and 1 3/4 + 1 2/4 = 3 1/4; the bottom row draws the 3 shaded and
the first hatched quarter in one strip, the new whole.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, mixed, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = 4
S = 1 + F(3, 4) + 1 + F(2, 4)
assert F(3, 4) + F(2, 4) == F(5, 4) == 1 + F(1, 4) and S == 3 + F(1, 4)
L, H, GAP = 1.7, 0.55, 0.15


@figure("s5-mixed-add-carry", size=(FULL, 2.5), alt="Top row: a whole strip and a strip in quarters with 3 quarters shaded. Middle row: a whole strip and a strip with 2 quarters hatched. Bottom row: two whole strips, then a strip with 3 shaded quarters and 1 hatched quarter, which is a new whole, then a strip with 1 hatched quarter. The sum is three and one quarter.")
def add_carry(c):
    kid(c)
    strip(c, 1, 1, at=(0, 0), length=L, h=H)
    strip(c, N, 3, at=(L + GAP, 0), length=L, h=H)
    strip(c, 1, 1, at=(0, -0.85), length=L, h=H)
    strip(c, N, 0, at=(L + GAP, -0.85), length=L, h=H, hatched={0, 1})
    y = -1.95
    for i in range(2):
        strip(c, 1, 1, at=(i * (L + GAP), y), length=L, h=H)
    xs = strip(c, N, 3, at=(2 * (L + GAP), y), length=L, h=H, hatched={3})
    strip(c, N, 0, at=(3 * (L + GAP), y), length=L, h=H, hatched={0})
    c.brace((xs[-1], y - 0.08), (xs[0], y - 0.08), "\\text{a new whole}", size="normalsize")
    xr = 4 * (L + GAP) + 0.1
    for yy, t in ((0, mixed(1 + F(3, 4))), (-0.85, mixed(1 + F(2, 4)).replace(fr(1, 2), fr(2, 4))), (y, mixed(S))):
        c.label((xr, yy + H / 2), t, pos="right")
    c.segment((0, -1.15), (4 * (L + GAP) - GAP, -1.15), color="ink", width=0.6)
