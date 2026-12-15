"""S5, Chapter 7, fig:mixed-game. The board of the game "Race to five": a number line from 0 to 5 in quarters, with
two counters on it, and the cards 3/4, 5/4, 6/4, 7/4 and 9/4 under it.

Method: the program checks that each card is a whole number of quarters and that the counters sit on quarter ticks;
the full counter at 7/4 = 1 3/4 and the ring at 3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import counters, fr, kid, numline, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CARDS = [3, 5, 6, 7, 9]
POS = [F(7, 4), F(3)]
assert all((p * 4).denominator == 1 for p in POS) and POS[0] == 1 + F(3, 4)
CW, CH = 1.0, 1.2


@figure("s5-mixed-game", size=(FULL, 2.6), alt="A number line from 0 to 5 with a tick at each quarter. A full counter sits at one and three quarters and an empty counter sits at 3. Under the line are five cards: three quarters, five quarters, six quarters, seven quarters and nine quarters.")
def game(c):
    kid(c)
    X = numline(c, 0, 5, 4, unit=1.45, below="none", above="none")
    for w in range(6):
        c.label((X(w), -0.2), str(w), pos="below", gap=1.0)
    counters(c, 1, 1, at=(X(POS[0]), 0.4), r=0.2)
    counters(c, 1, 0, at=(X(POS[1]), 0.4), r=0.2)
    for i, a in enumerate(CARDS):
        x = 0.6 + i * (CW + 0.45)
        rect(c, x, -2.3, x + CW, -2.3 + CH, fill="white", width=0.9)
        c.label((x + CW / 2, -2.3 + CH / 2), fr(a, 4), pos="center", size="LARGE")
