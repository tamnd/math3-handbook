"""S5, Chapter 4, fig:cmp-war-cards. Two rounds of the game Fraction war: in each round two cards side by side,
(a) 2/3 and 3/5, (b) 3/8 and 3/4.

Method: the program checks the winner of each round: 2/3 > 3/5 (10/15 > 9/15) and 3/4 > 3/8.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ROUNDS = [((2, 3), (3, 5)), ((3, 8), (3, 4))]
assert F(2, 3) > F(3, 5) and F(3, 4) > F(3, 8)
CW, CH = 1.3, 1.7


def cards(c, pair):
    kid(c)
    for i, (a, b) in enumerate(pair):
        x = i * (CW + 0.4)
        rect(c, x, 0, x + CW, CH, fill="white", width=0.9)
        c.label((x + CW / 2, CH / 2), fr(a, b), pos="center", size="LARGE")


@figure("s5-cmp-war-cards", size=(FULL, 1.6), panels=2, share=True, alt="Two rounds of a card game. In the first round the cards show two thirds and three fifths. In the second round the cards show three eighths and three quarters.")
def war_cards(a, b):
    cards(a, ROUNDS[0])
    a.caption = "round 1"
    cards(b, ROUNDS[1])
    b.caption = "round 2"
