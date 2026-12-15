"""S5, Chapter 6, fig:common-subtract. Why 3/4 - 1/3 = 5/12: (top) a strip in quarters with 3 shaded, (middle) a strip
in thirds with 1 hatched, (bottom) a strip in twelfths with 9 twelfths marked; the last 4 of them are hatched and
taken away, and 5 shaded twelfths are left.

Method: the program checks 3/4 = 9/12, 1/3 = 4/12 and 9/12 - 4/12 = 5/12.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 6.6, 0.65
assert F(3, 4) == F(9, 12) and F(1, 3) == F(4, 12) and F(3, 4) - F(1, 3) == F(5, 12)


@figure("s5-common-subtract", size=(FULL, 2.5), alt="Three strips of the same length. The first is in quarters with three quarters shaded. The second is in thirds with one third hatched. The third is in twelfths: 5 twelfths are shaded and the next 4 are hatched to show that they are taken away from the 9 twelfths of three quarters.")
def subtract(c):
    kid(c)
    strip(c, 4, 3, at=(0, 0), length=L, h=H)
    strip(c, 3, 0, at=(0, -0.95), length=L, h=H, hatched={0})
    xs = strip(c, 12, 5, at=(0, -1.9), length=L, h=H, hatched={5, 6, 7, 8})
    c.brace((xs[9], -1.9 - 0.08), (xs[5], -1.9 - 0.08), "taken away", math=False, size="normalsize")
    for y, t in ((0, fr(3, 4) + "=" + fr(9, 12)), (-0.95, fr(1, 3) + "=" + fr(4, 12)), (-1.9, fr(5, 12) + "\\text{ left}")):
        c.label((L + 0.3, y + H / 2), t, pos="right")
