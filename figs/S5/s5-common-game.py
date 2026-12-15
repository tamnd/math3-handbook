"""S5, Chapter 6, fig:common-game. The board and the cards of the game Twelve to one: (top) a board of 12 twelfths with
the cards 1/4 (3 twelfths, shaded) and 1/6 (2 twelfths, hatched) already placed; (bottom) the five kinds of cards,
1/2, 1/3, 1/4, 1/6 and 1/12.

Method: the program checks that each card is a whole number of twelfths (12 is a multiple of 2, 3, 4, 6 and 12) and
counts the twelfths on the board.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, rect, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CARDS = [2, 3, 4, 6, 12]
assert all(12 % d == 0 for d in CARDS)
assert F(1, 4) + F(1, 6) == F(5, 12)
L, H = 7.2, 0.7
CW, CH = 1.0, 1.2


@figure("s5-common-game", size=(FULL, 2.4), alt="A board of 12 equal parts. The first 3 parts are shaded for a card of one quarter, and the next 2 are hatched for a card of one sixth. Under the board are five cards: one half, one third, one quarter, one sixth and one twelfth.")
def game(c):
    kid(c)
    strip(c, 12, 3, at=(0, 0), length=L, h=H, hatched={3, 4})
    for i, d in enumerate(CARDS):
        x = 0.4 + i * (CW + 0.45)
        rect(c, x, -2.0, x + CW, -2.0 + CH, fill="white", width=0.9)
        c.label((x + CW / 2, -2.0 + CH / 2), fr(1, d), pos="center", size="LARGE")
