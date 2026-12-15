"""S5, Chapter 7, fig:mixed-practice. Three pictures for the exercises: (a) 3 pies in thirds with 7 thirds shaded;
(b) 2 strips in sixths with 11 sixths shaded; (c) 4 squares in quarters with 14 quarters shaded.

Method: the program shades the first k parts and checks 7/3 = 2 1/3, 11/6 = 1 5/6 and 14/4 = 3 2/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, pie, square, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert F(7, 3) == 2 + F(1, 3) and F(11, 6) == 1 + F(5, 6) and F(14, 4) == 3 + F(2, 4)
QUARTERS = [(0, 0), (0, 1), (1, 1), (1, 0)]


@figure("s5-mixed-practice", size=(FULL, 1.6), panels=3, ratios=(1.25, 1, 1.25), alt="(a) Three pies cut into thirds: two pies are fully shaded and one third of the third pie is shaded. (b) Two strips cut into sixths: the first is fully shaded and 5 sixths of the second are shaded. (c) Four squares cut into quarters: three are fully shaded and 2 quarters of the fourth are shaded.")
def practice(a, b, c):
    for k in (a, b, c):
        kid(k)
        k.caption = ""
    for i in range(3):
        pie(a, 3, 3 if i < 2 else 1, at=(i * 1.25, 0), r=0.55)
    strip(b, 6, 6, at=(0, 0.25), length=2.6, h=0.5)
    strip(b, 6, 5, at=(0, -0.55), length=2.6, h=0.5)
    for i in range(4):
        sh = set(QUARTERS) if i < 3 else set(QUARTERS[:2])
        square(c, 2, 2, shade=sh, at=(i * 0.95, -0.4), w=0.8)
