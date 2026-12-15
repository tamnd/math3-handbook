"""S6, Chapter 9, fig:pcent-game. Cards of the game "Three of a kind" laid face up: each number appears as a fraction,
a decimal and a percent (3/4, 0.75, 75 %; 1/5, 0.2, 20 %; 1/10, 0.1, 10 %), shuffled in a grid of 3 by 3.

Method: the triples come from Fractions; the decimal is dec(q) and the percent is q * 100; the cards are placed in a
fixed shuffled order.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, dec, fr, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

QS = [F(3, 4), F(1, 5), F(1, 10)]
CARDS = []
for q in QS:
    CARDS += ["\\dfrac{%d}{%d}" % (q.numerator, q.denominator), dec(q), str(int(q * 100)) + "\\,\\%"]
ORDER = [4, 0, 8, 2, 6, 1, 7, 5, 3]
assert sorted(ORDER) == list(range(9))
CW, CH = 1.3, 0.9


@figure("s6-pcent-game", size=(WIDE, 2.2), alt="Nine cards in a grid. They show three quarters, 0.75, 75 percent, one fifth, 0.2, 20 percent, one tenth, 0.1 and 10 percent in a mixed order.")
def game(c):
    kid(c)
    for pos, idx in enumerate(ORDER):
        r, k = divmod(pos, 3)
        x, y = k * (CW + 0.3), -r * (CH + 0.25)
        rect(c, x, y, x + CW, y + CH, fill=LIGHT if idx % 3 == 2 else "white", width=0.9)
        c.label((x + CW / 2, y + CH / 2), CARDS[idx], pos="center")
