"""S6, Chapter 10, fig:pcof-game. One round of the game "Sale day". Ben has the price card 80 and the percent card
25 %, so his discount is 20. Lan has the price card 200 and the percent card 10 %, so her discount is also 20.

Method: the cards are rect(); the price cards are white and the percent cards are light; the asserts check that the
two discounts are whole and equal.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ROUND = [("Ben", 80, 25), ("Lan", 200, 10)]
OFFS = [F(p, 100) * price for _, price, p in ROUND]
assert OFFS[0] == OFFS[1] == 20
CW, CH = 1.2, 0.85


@figure("s6-pcof-game", size=(WIDE, 1.8), alt="Two players. Ben has the cards 80 and 25 percent. Lan has the cards 200 and 10 percent.")
def game(c):
    kid(c)
    for i, (name, price, p) in enumerate(ROUND):
        y = -i * (CH + 0.4)
        c.text((0.0, y + CH / 2), name, pos="left")
        rect(c, 0.3, y, 0.3 + CW, y + CH, fill="white", width=0.9)
        c.label((0.3 + CW / 2, y + CH / 2), str(price), pos="center", size="Large")
        rect(c, 0.3 + CW + 0.3, y, 0.3 + 2 * CW + 0.3, y + CH, fill=LIGHT, width=0.9)
        c.label((0.3 + 1.5 * CW + 0.3, y + CH / 2), "%d\\,\\%%" % p, pos="center", size="Large")
