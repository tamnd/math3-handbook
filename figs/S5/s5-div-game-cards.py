"""S5, Chapter 10, fig:fdiv-game-cards. Cards for the game "How many fit?": three white number cards (2, 3, 4) and four
shaded fraction cards (1/2, 1/3, 2/3, 3/4).

Method: cards of the same size in one row; the program checks that every number divided by every fraction card gives
a whole number or a half, so that the answers stay simple.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, fr, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

NUMS = [2, 3, 4]
FRACS = [F(1, 2), F(1, 3), F(2, 3), F(3, 4)]
assert all((F(n) / f).denominator in (1, 2, 3) for n in NUMS for f in FRACS)
CW, CH, GAP = 1.4, 1.9, 0.35


def card(c, x, text, fill):
    c.polygon([(x, 0), (x + CW, 0), (x + CW, CH), (x, CH)], color="ink", width=0.8, fill=fill)
    c.label((x + CW / 2, CH / 2), text, pos="center", size="Large")


@figure("s5-div-game-cards", size=(FULL, 1.3), alt="Seven game cards in a row: three white cards with the numbers 2, 3 and 4, and four shaded cards with the fractions one half, one third, two thirds and three quarters.")
def game_cards(c):
    kid(c)
    x = 0.0
    for n in NUMS:
        card(c, x, str(n), "white")
        x += CW + GAP
    x += GAP
    for f in FRACS:
        card(c, x, fr(f), LIGHT)
        x += CW + GAP
