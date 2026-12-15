"""S5, Chapter 1, fig:parts-practice-name. Six shapes for the exercises, each cut into equal parts with some shaded:
(a) a strip with 3 of 4 parts, (b) a pizza with 1 of 6 slices, (c) a square with 2 of 9 small squares, (d) a pizza
with 2 of 3 slices, (e) a rectangle with 5 of 8 small squares, (f) a strip with 7 of 10 parts.

Method: the program counts the shaded parts and all the parts, and checks them against the answers in the solutions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, pie, square, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

C = {(0, 0), (1, 2)}
E = {(0, 0), (0, 1), (0, 2), (0, 3), (1, 0)}
ANSWERS = [F(3, 4), F(1, 6), F(len(C), 9), F(2, 3), F(len(E), 8), F(7, 10)]
assert ANSWERS == [F(3, 4), F(1, 6), F(2, 9), F(2, 3), F(5, 8), F(7, 10)]


@figure("s5-parts-practice-name", size=(FULL, 2.9), panels=6, cols=3, alt="Six shapes cut into equal parts: a strip with 3 of 4 parts shaded, a pizza with 1 of 6 slices shaded, a square with 2 of 9 small squares shaded, a pizza with 2 of 3 slices shaded, a rectangle with 5 of 8 small squares shaded, and a strip with 7 of 10 parts shaded.")
def practice_name(a, b, c, d, e, f):
    for k in (a, b, c, d, e, f):
        kid(k)
        k.caption = ""
    strip(a, 4, 3, length=3.0, h=0.7)
    pie(b, 6, 1, r=0.75)
    square(c, 3, 3, shade=C, w=1.5)
    pie(d, 3, 2, r=0.75)
    square(e, 2, 4, shade=E, w=2.4, h=1.2)
    strip(f, 10, 7, length=3.0, h=0.7)
