"""S6, Chapter 9, fig:pcent-over. Kim's class collects bottles. The goal is 100 bottles, one full hundred square. They
collect 130 bottles: one full square and 30 cells of a second square, 130 % of the goal.

Method: two hundred_square() calls with n = 100 and n = 30; 130 / 100 = 1.3 is checked with dec().
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, hundred_square, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

GOT = 130
assert dec(F(GOT, 100)) == "1.3"
W = 2.2


@figure("s6-pcent-over", size=(WIDE, 2.0), alt="Two hundred squares: the first is full, the second has 3 columns shaded. Together they show 130 bottles for a goal of 100.")
def over(c):
    kid(c)
    hundred_square(c, 100, w=W)
    hundred_square(c, GOT - 100, at=(W + 0.4, 0), w=W)
    c.brace((0, W + 0.1), (W, W + 0.1), "100\\,\\% \\text{ (the goal)}", size="normalsize")
    c.brace((2 * W + 0.4, -0.15), (0, -0.15), "130\\,\\% \\text{ (all the bottles)}", size="normalsize")
