"""S6, Chapter 7, fig:rep-game-cards. Eight fraction cards for the game "Ends or repeats?": 3/4, 2/3, 7/20, 5/6, 9/25,
4/7, 11/40 and 7/12. The shaded cards have a decimal that repeats.

Method: the shade of each card is computed: a fraction in simplest form ends when its denominator has no prime factor
but 2 and 5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, fr, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def ends(q):
    d = F(q).denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


CARDS = [F(3, 4), F(2, 3), F(7, 20), F(5, 6), F(9, 25), F(4, 7), F(11, 40), F(7, 12)]
assert [ends(q) for q in CARDS] == [True, False, True, False, True, False, True, False]
W, H, GAP = 1.05, 1.1, 0.2


@figure("s6-rep-game-cards", size=(FULL, 1.0), alt="Eight fraction cards: 3 quarters, 2 thirds, 7 twentieths, 5 sixths, 9 twenty-fifths, 4 sevenths, 11 fortieths and 7 twelfths. The cards for 2 thirds, 5 sixths, 4 sevenths and 7 twelfths are shaded.")
def game_cards(c):
    kid(c)
    for i, q in enumerate(CARDS):
        x = i * (W + GAP)
        rect(c, x, 0, x + W, H, fill="white" if ends(q) else LIGHT)
        c.label((x + W / 2, H / 2), fr(q), pos="center", size="large")
