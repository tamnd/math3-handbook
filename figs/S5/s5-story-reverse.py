"""S5, Chapter 11, fig:fst-reverse. Ben reads 2/5 of a book on Monday and 1/3 of the rest on Tuesday; 40 pages are
left. A bar of 5 units: 2 shaded (Monday), 1 hatched (Tuesday), 2 white with a brace 40 under them; a brace ? over the
bar.

Method: the rest is 3/5, and 1/3 of it is 1/5; 2 units are 40, so the book has 100 pages.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

L, H = 7.0, 0.7
assert F(1, 3) * F(3, 5) == F(1, 5)
assert 100 - F(2, 5) * 100 - F(1, 3) * (F(3, 5) * 100) == 40


@figure("s5-story-reverse", size=(FULL, 1.8), alt="A bar of five equal units. The first two are shaded, the third is hatched, and the last two are white with a brace under them that says 40. A brace over the whole bar says question mark.")
def reverse(c):
    kid(c)
    xs = strip(c, 5, shade={0, 1}, hatched={2}, at=(0, 0), length=L, h=H)
    c.brace((0, H + 0.1), (L, H + 0.1), "?")
    c.brace((xs[5], -0.1), (xs[3], -0.1), "40")
