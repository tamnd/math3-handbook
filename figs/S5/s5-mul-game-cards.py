"""S5, Chapter 9, fig:mul-game-cards. Cards for the game "Bigger or smaller": three number cards (12, 20, 30) and four
fraction cards (1/2, 3/4, 5/4, 3/2), the fraction cards shaded.

Method: cards are rounded rectangles of the same size in one row; the program checks that the fraction cards include
fractions less than 1 and more than 1.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, fr, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

NUMS = [12, 20, 30]
FRACS = [F(1, 2), F(3, 4), F(5, 4), F(3, 2)]
assert any(f < 1 for f in FRACS) and any(f > 1 for f in FRACS)
CW, CH, GAP = 1.4, 1.9, 0.35


def card(c, x, text, fill):
    c.polygon([(x, 0), (x + CW, 0), (x + CW, CH), (x, CH)], color="ink", width=0.8, fill=fill)
    c.label((x + CW / 2, CH / 2), text, pos="center")


@figure("s5-mul-game-cards", size=(FULL, 1.3), alt="Seven game cards in a row: three white cards with the numbers 12, 20 and 30, and four shaded cards with the fractions one half, three quarters, five quarters and three halves.")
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
