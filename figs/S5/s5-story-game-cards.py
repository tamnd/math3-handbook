"""S5, Chapter 11, fig:fst-game-cards. Cards for the game "Story maker": two fraction cards, two number cards and two
question cards ("Find the whole", "Find the rest").

Method: each fraction with each number gives a whole number answer; the program checks this for the cards drawn.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

FRACS = [F(2, 3), F(3, 5)]
NUMS = [30, 60]
assert all((n * f).denominator == 1 and (n / f).denominator == 1 for f in FRACS for n in NUMS)
CW, CH, GAP = 1.5, 1.9, 0.3


def card(c, x, text, fill, w=CW, size="Large"):
    c.polygon([(x, 0), (x + w, 0), (x + w, CH), (x, CH)], color="ink", width=0.8, fill=fill)
    c.label((x + w / 2, CH / 2), text, pos="center", size=size)
    return x + w + GAP


@figure("s5-story-game-cards", size=(FULL, 1.3), alt="Six game cards in a row: two shaded cards with two thirds and three fifths, two white cards with 30 and 60, and two wide cards that say Find the whole and Find the rest.")
def game_cards(c):
    kid(c)
    x = 0.0
    for f in FRACS:
        x = card(c, x, fr(f), LIGHT)
    for n in NUMS:
        x = card(c, x, str(n), "white")
    x += GAP
    for t in ("Find the whole", "Find the rest"):
        x = card(c, x, r"\text{" + t + "}", "white", w=2.9, size="normalsize")
