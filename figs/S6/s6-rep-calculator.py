"""S6, Chapter 7, fig:rep-calculator. Two calculator screens: 1 / 3 shows 0.3333333 and 2 / 3 shows 0.6666667. The
screen has room for 8 digits, so the second one is rounded.

Method: each screen shows the decimal of the fraction rounded to 7 decimal places (8 digits with the 0), computed
with Fractions and the rule "round half up".
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import GREY, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PLACES = 7


def screen(q):
    n = int(q * 10 ** PLACES + F(1, 2))
    s = str(n).rjust(PLACES + 1, "0")
    return s[:-PLACES] + "." + s[-PLACES:]


CASES = [(1, 3), (2, 3)]
SHOW = [screen(F(a, b)) for a, b in CASES]
assert SHOW == ["0.3333333", "0.6666667"]


@figure("s6-rep-calculator", size=(FULL, 1.1), alt="Two calculator screens. The first, for 1 divided by 3, shows 0.3333333. The second, for 2 divided by 3, shows 0.6666667.")
def calculator(c):
    kid(c)
    for i, ((a, b), s) in enumerate(zip(CASES, SHOW)):
        x = i * 6.2
        c.label((x, 0.45), f"{a} \\div {b}", pos="right", size="large")
        rect(c, x + 1.6, 0, x + 5.2, 0.9, fill=GREY)
        c.text((x + 5.05, 0.45), s, pos="left", size="Large")
