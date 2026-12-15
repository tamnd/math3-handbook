"""S5, Chapter 5, fig:same-story-bar. A bar model of a ribbon of 9/10 m in tenths of a metre. The first 4 tenths are
shaded (the part Lan cuts off); the other 5 tenths are white and marked with a question mark. A brace over the bar
says 9/10.

Method: the bar has 9 equal units of 1/10; the program checks 9/10 - 4/10 = 5/10.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import bar_model, fr, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, WHOLE, CUT = 10, 9, 4
assert F(WHOLE, N) - F(CUT, N) == F(5, 10)


@figure("s5-same-story-bar", size=(FULL, 1.6), alt="A bar of nine equal units, with a brace over it that says nine tenths. The first four units are shaded, with a brace under them that says four tenths. A brace under the other five units says question mark.")
def story_bar(c):
    kid(c)
    parts = [1] * WHOLE
    bar_model(c, parts, at=(0, 0), unit=0.8, h=0.7, shade=set(range(CUT)), total=fr(WHOLE, N),
              under=[(0, CUT, fr(CUT, N)), (CUT, WHOLE, "?")])
