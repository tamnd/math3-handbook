"""S5, Chapter 5, fig:same-race-track. The board of the game Race to 2: the number line from 0 to 2 in sixths. A
counter sits at 5/6; the die shows 4, so the counter hops 4/6 to 9/6. A die with 4 pips is drawn to the right.

Method: a throw of k moves the counter k sixths; the program checks 5/6 + 4/6 = 9/6, which is less than 2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, hop, kid, numline, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

AT, THROW = F(5, 6), 4
TO = AT + F(THROW, 6)
assert TO == F(9, 6) and TO < 2


@figure("s5-same-race-track", size=(FULL, 2.0), alt="A number line from 0 to 2 with a tick at each sixth. A counter sits at five sixths and hops four sixths to nine sixths. To the right is a die that shows four.")
def race_track(c):
    kid(c)
    X = numline(c, 0, 2, 6, unit=5.2)
    hop(c, X(AT), X(TO), height=1.05, label=fr(THROW, 6))
    dot(c, X(AT))
    dot(c, X(TO), hollow=True)
    x0, y0, s = X(2) + 0.9, 0.15, 1.0
    rect(c, x0, y0, x0 + s, y0 + s, fill="white", width=1.0)
    for px, py in ((0.27, 0.27), (0.73, 0.27), (0.27, 0.73), (0.73, 0.73)):
        c.circle((x0 + px * s, y0 + py * s), 0.08, color="ink", fill="ink")
