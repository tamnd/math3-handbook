"""S6, Chapter 4, fig:dadd-game-cards. Eight cards for the game "Close to 10", each with a decimal: 2.5, 1.75, 3.2,
0.8, 4.05, 1.6, 2.25 and 0.45, in two rows of four.

Method: the cards are rectangles with rounded corners, each with dec() of its number; the program checks that the
numbers are all different and that their sum, 16.6, is more than 10, so the cards cannot all be taken.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, dec, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

CARDS = [F(x) for x in ("2.5", "1.75", "3.2", "0.8", "4.05", "1.6", "2.25", "0.45")]
assert len(set(CARDS)) == len(CARDS) and dec(sum(CARDS)) == "16.6"


@figure("s6-dadd-game-cards", size=(WIDE * 0.85, 1.9), alt="Eight cards in two rows. The cards show 2.5, 1.75, 3.2, 0.8, 4.05, 1.6, 2.25 and 0.45.")
def game_cards(c):
    kid(c)
    for i, v in enumerate(CARDS):
        x, y = (i % 4) * 1.35, -(i // 4) * 1.15
        c.rounded_rect(x, y, x + 1.05, y + 0.9, 0.1, color="ink", width=0.8, fill=LIGHT if i % 2 else "white")
        c.label((x + 0.525, y + 0.45), dec(v), pos="center")
