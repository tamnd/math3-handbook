"""S5, Chapter 8, fig:of-game-cards. Cards for the game Fraction of my number: three fraction cards (1/2, 2/3, 3/4)
and three number cards (12, 18, 20). The program lists which pairs give a whole number.

Method: a/b of n is a whole number when b divides n; the program checks the example of the text, 3/4 of 20 = 15.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, fr, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

FRACS = [F(1, 2), F(2, 3), F(3, 4)]
NUMS = [12, 18, 20]
assert F(3, 4) * 20 == 15
assert [(f, n) for f in FRACS for n in NUMS if (f * n).denominator != 1] == [(F(2, 3), 20), (F(3, 4), 18)]
CW, CH = 1.4, 1.8


@figure("s5-of-game-cards", size=(FULL, 1.2), alt="Six game cards: three shaded cards with the fractions one half, two thirds and three quarters, and three white cards with the numbers 12, 18 and 20.")
def game_cards(c):
    kid(c)
    labels = [fr(f) for f in FRACS] + [str(n) for n in NUMS]
    for i, lab in enumerate(labels):
        x = i * (CW + 0.3) + (0.4 if i >= 3 else 0)
        rect(c, x, 0, x + CW, CH, fill=LIGHT if i < 3 else "white", width=0.9)
        c.label((x + CW / 2, CH / 2), lab, pos="center", size="LARGE")
