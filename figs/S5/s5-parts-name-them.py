"""S5, Chapter 1, fig:parts-name-them. Four shapes cut into equal parts with some parts shaded: (a) a pizza in 8
slices with 3 shaded, (b) a rectangle in 2 rows of 3 with 5 shaded, (c) a strip in 3 parts with 2 shaded, (d) a
rectangle in 2 rows of 5 with 7 shaded.

Method: the program counts the shaded parts and all the parts of each shape and checks them against the fractions
3/8, 5/6, 2/3 and 7/10 of the text.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, pie, square, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

B = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1)]
D = [(0, k) for k in range(5)] + [(1, 0), (1, 1)]
assert F(len(B), 6) == F(5, 6) and F(len(D), 10) == F(7, 10)


@figure("s5-parts-name-them", size=(FULL, 1.45), panels=4, ratios=(1, 1.1, 1.6, 1.6), alt="Four shapes: a pizza with 3 of 8 slices shaded, a rectangle with 5 of 6 small squares shaded, a strip with 2 of 3 parts shaded, and a rectangle with 7 of 10 small squares shaded.")
def name_them(a, b, c, d):
    for k in (a, b, c, d):
        kid(k)
        k.caption = ""
    pie(a, 8, 3, r=0.85)
    square(b, 2, 3, shade=set(B), at=(0, 0), w=1.8, h=1.2)
    strip(c, 3, 2, at=(0, 0.3), length=2.7, h=0.7)
    square(d, 2, 5, shade=set(D), at=(0, 0), w=2.7, h=1.1)
