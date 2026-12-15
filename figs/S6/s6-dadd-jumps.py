"""S6, Chapter 4, fig:dadd-jumps. A bar model for the long jump: Kim's bar is 2.85 m long; Ben's bar is shorter by a
hatched piece of 0.4 m, and its length is the question.

Method: the bars are drawn from the lengths as Fractions; the program checks 2.85 - 0.4 = 2.45.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import SHADE, dec, hatch, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

KIM, LESS = F("2.85"), F("0.4")
BEN = KIM - LESS
assert dec(BEN) == "2.45"
U = 1.2


@figure("s6-dadd-jumps", size=(WIDE, 1.7), alt="Two bars. Kim's bar is 2.85 metres long. Ben's bar is shorter by a hatched piece of 0.4 metres, and its length is marked with a question mark.")
def jumps(c):
    kid(c)
    xk, xb = float(KIM) * U, float(BEN) * U
    rect(c, 0, 0.9, xk, 1.5, fill=SHADE)
    c.text((-0.15, 1.2), "Kim", pos="left")
    c.label((xk / 2, 1.2), dec(KIM) + r"\ \text{m}", pos="center", size="normalsize")
    rect(c, 0, 0, xb, 0.6, fill="white")
    rect(c, xb, 0, xk, 0.6, fill="white", dash="dashed")
    hatch(c, xb, 0, xk, 0.6, step=0.1)
    c.text((-0.15, 0.3), "Ben", pos="left")
    c.label((xb / 2, 0.3), "?", pos="center")
    c.brace((xk, -0.1), (xb, -0.1), dec(LESS) + r"\ \text{m}", size="normalsize")
