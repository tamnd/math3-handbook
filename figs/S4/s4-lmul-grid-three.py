"""S4, Chapter 5, fig:s4-lmul-grid-three. 3 x 246 two ways. (a) The grid: a rectangle 3 high, cut into parts for
200, 40 and 6, with the products 600, 120 and 18 in the parts. (b) The same product in columns, with the carried
tens and hundreds in the accent: 738.

Method: area() writes each part as 3 times the part of 246, and long_mult() takes its carries from carries(246, 3);
the program checks 600 + 120 + 18 = 738 = 3 x 246.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import area, carries, check, long_mult  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

TOP, D = 246, 3
PARTS = [200, 40, 6]
check("parts", sum(PARTS), TOP)
check("3 x 246", sum(D * p for p in PARTS), 738)


@figure("s4-lmul-grid-three", size=(FULL, 2.0), panels=2, ratios=(1.7, 1), share=False, alt="Left: a grid for 3 times 246 with three parts, 3 times 200 is 600, 3 times 40 is 120, 3 times 6 is 18, and 600 + 120 + 18 = 738. Right: 3 times 246 in columns with the carried digits, 738.")
def grid_three(a, b):
    kid(a)
    kid(b)
    area(a, PARTS, [D], [2.6, 1.4, 0.9], [1.0], at=(0.0, 1.0))
    a.label((2.45, -0.45), "600 + 120 + 18 = 738", pos="center")
    a.caption = "the grid"
    long_mult(b, TOP, D, carries=carries(TOP, D))
    b.caption = "in columns"
