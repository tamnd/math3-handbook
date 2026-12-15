"""S6, Chapter 1, fig:tenth-game. The game "Fill the square" after a few turns: a hundred square with 0.57 shaded (5
columns and 7 cells), and a die that shows 5. The player can shade 5 tenths or 5 hundredths.

Method: hundred_square(57); the die is a square with the 5 pips of a die face at the corners and the centre.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import hundred_square, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

DONE = 57
ROLL = 5
assert DONE + ROLL * 10 > 100 and DONE + ROLL <= 100


@figure("s6-tenth-game", size=(WIDE, 2.0), alt="A hundred square with 5 columns and 7 cells shaded, 0.57, and a die that shows 5.")
def game(c):
    kid(c)
    hundred_square(c, DONE, w=2.6)
    x0, y0, d = 3.6, 0.8, 1.0
    rect(c, x0, y0, x0 + d, y0 + d, fill="white", width=1.0)
    for px, py in ((0.25, 0.25), (0.75, 0.25), (0.5, 0.5), (0.25, 0.75), (0.75, 0.75)):
        c.circle((x0 + px * d, y0 + py * d), 0.08, color="ink", fill="ink", width=0.5)
    c.text((x0 + d / 2, y0 - 0.1), "a roll of 5", pos="below", size="normalsize")
