"""S6, Chapter 6, fig:ddiv-game-cards. Six cards for the game "More or less?": each card has a division with a
decimal, such as 8 / 0.5. Shaded cards have a quotient more than the number that we divide.

Method: the shade of each card comes from the quotient, computed with Fractions, not from a list.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, dec, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CARDS = [(F(8), F(1, 2)), (F(8), F(4)), (F(9, 10), F(3)), (F(9, 10), F(3, 10)), (F(24, 10), F(12, 10)),
         (F(24, 10), F(8, 10))]
MORE = [a / b > a for a, b in CARDS]
assert MORE == [True, False, False, True, False, True]
W, H, GAP = 1.55, 0.9, 0.2


@figure("s6-ddiv-game-cards", size=(FULL, 1.0), alt="Six cards with divisions: 8 divided by 0.5, 8 divided by 4, 0.9 divided by 3, 0.9 divided by 0.3, 2.4 divided by 1.2 and 2.4 divided by 0.8. The cards with a quotient more than the first number are shaded.")
def game_cards(c):
    kid(c)
    for i, ((a, b), more) in enumerate(zip(CARDS, MORE)):
        x = i * (W + GAP)
        rect(c, x, 0, x + W, H, fill=LIGHT if more else "white")
        c.label((x + W / 2, H / 2), f"{dec(a)} \\div {dec(b)}", pos="center", size="normalsize")
