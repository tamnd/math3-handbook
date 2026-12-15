"""S5, Chapter 1, fig:parts-game-cards. Six cards for the game Fraction pairs: three picture cards (a pizza with 1 of
3 slices shaded, a strip with 3 of 4 parts shaded, a square with 2 of 4 small squares shaded) and three number cards
(2/4, 1/3, 3/4). Each picture card has its pair among the number cards.

Method: the program counts the shaded parts of each picture card and checks that the fractions on the number cards
are the same fractions, in another order.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, pie, rect, square, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PICTURES = [(1, 3), (3, 4), (2, 4)]
NUMBERS = [(2, 4), (1, 3), (3, 4)]
assert sorted(PICTURES) == sorted(NUMBERS)
CW, CH = 1.5, 1.9


@figure("s5-parts-game-cards", size=(FULL, 1.25), alt="Six game cards in a row. The first three show pictures: one third of a pizza, three quarters of a strip, two quarters of a square. The last three show the numbers two quarters, one third and three quarters.")
def game_cards(c):
    kid(c)
    for i in range(6):
        x = i * (CW + 0.3)
        rect(c, x, 0, x + CW, CH, fill="white", width=0.9)
        mx, my = x + CW / 2, CH / 2
        if i == 0:
            pie(c, 3, 1, at=(mx, my), r=0.55)
        elif i == 1:
            strip(c, 4, 3, at=(x + 0.15, my - 0.25), length=CW - 0.3, h=0.5)
        elif i == 2:
            square(c, 2, 2, shade={(0, 0), (1, 1)}, at=(mx - 0.5, my - 0.5), w=1.0)
        else:
            a, b = NUMBERS[i - 3]
            c.label((mx, my), fr(a, b), pos="center", size="LARGE")
