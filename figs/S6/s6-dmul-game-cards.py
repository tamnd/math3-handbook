"""S6, Chapter 5, fig:dmul-game-cards. Eight cards for the game "More or less?": 0.5, 1.2, 0.9, 2.5, 0.1, 1.05, 0.75
and 3, in two rows of four. Cards with a number less than 1 are white; the others are tinted.

Method: the cards are rectangles with rounded corners, each with dec() of its number; the program checks that no
card is 1, so each card makes a product that is more or less than the number that it multiplies.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, dec, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

CARDS = [F(x) for x in ("0.5", "1.2", "0.9", "2.5", "0.1", "1.05", "0.75", "3")]
assert F(1) not in CARDS and len(set(CARDS)) == len(CARDS)


@figure("s6-dmul-game-cards", size=(WIDE * 0.85, 1.9), alt="Eight cards in two rows. The cards show 0.5, 1.2, 0.9, 2.5, 0.1, 1.05, 0.75 and 3.")
def game_cards(c):
    kid(c)
    for i, v in enumerate(CARDS):
        x, y = (i % 4) * 1.35, -(i // 4) * 1.15
        c.rounded_rect(x, y, x + 1.05, y + 0.9, 0.1, color="ink", width=0.8, fill=LIGHT if v > 1 else "white")
        c.label((x + 0.525, y + 0.45), dec(v), pos="center")
