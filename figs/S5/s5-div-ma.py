"""S5, Chapter 10, fig:fdiv-ma. 1 3/4 divided by 1/2 (the example of Liping Ma): one whole strip in quarters and a
second strip of the same size with 3 quarters shaded; braces under them mark halves: 3 full halves (1, 2, 3) and the
last quarter, which is 1/2 of a half.

Method: 1 3/4 = 7 quarters; a half is 2 quarters; 7 / 2 = 3 1/2 halves; the program checks (7/4) / (1/2) = 7/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

L, H = 4.4, 0.8
assert (1 + F(3, 4)) / F(1, 2) == F(7, 2)


@figure("s5-div-ma", size=(WIDE, 1.5), alt="Two strips of one whole end to end, each cut into quarters. The first strip is all shaded and the second has three quarters shaded. Braces under them mark three halves, numbered 1 to 3, and one half of a half.")
def ma(c):
    kid(c)
    a = strip(c, 4, 4, length=L, h=H)
    b = strip(c, 4, 3, at=(L, 0), length=L, h=H)
    c.segment((L, 0), (L, H + 0.15), color="ink", width=1.8)
    xs = a[:-1] + b
    for g in range(3):
        c.brace((xs[2 * g + 2], -0.1), (xs[2 * g], -0.1), str(g + 1))
    c.brace((xs[7], -0.1), (xs[6], -0.1), fr(1, 2))
    c.brace((xs[0], H + 0.1), (xs[7], H + 0.1), r"1\tfrac{3}{4}")
