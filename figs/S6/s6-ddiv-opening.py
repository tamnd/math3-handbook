"""S6, Chapter 6, fig:ddiv-opening. Two questions about one jug of 1.5 L of juice: (a) the bar of 1.5 L shared fairly by
3 friends, 0.5 L each; (b) the same bar cut into cups of 0.25 L, 6 cups.

Method: both bars have the length of 1.5 L. The part sizes are 1.5 / 3 and 0.25, and the number of cups is
1.5 / 0.25; the program checks that both give whole numbers of parts.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import bar_model, dec, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

JUG = F(3, 2)
FRIENDS = 3
CUP = F(1, 4)
SHARE = JUG / FRIENDS
CUPS = JUG / CUP
assert SHARE == F(1, 2) and CUPS == 6
U = 3.6  # drawing units for 1 L


@figure("s6-ddiv-opening", size=(FULL, 1.8), alt="Two bars of 1.5 litres. The first is cut into 3 equal shares of 0.5 litres. The second is cut into 6 cups of 0.25 litres.")
def opening(c):
    kid(c)
    bar_model(c, [SHARE] * FRIENDS, labels=[dec(SHARE) + r"\ \text{L}"] * FRIENDS, at=(0, 1.4), unit=U,
              total=dec(JUG) + r"\ \text{L}")
    c.text((-0.25, 1.75), "3 friends", pos="left", size="normalsize")
    bar_model(c, [CUP] * int(CUPS), labels=[str(k + 1) for k in range(int(CUPS))], at=(0, 0), unit=U,
              under=[(0, 1, dec(CUP) + r"\ \text{L}")])
    c.text((-0.25, 0.35), "cups", pos="left", size="normalsize")
