"""S6, Chapter 2, fig:dpl-game-cards. Cards for the game "Which card?": six shaded operation cards (x 10, x 100,
x 1000, / 10, / 100, / 1000) and two white number cards, 4.8 and 0.048, joined by an arrow with a card turned face
down on it.

Method: the hidden card is the one of the six that takes 4.8 to 0.048; the program finds it and checks that only
one card does.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import GREY, SHADE, dec, hatch, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

OPS = [("\\times 10", F(10)), ("\\times 100", F(100)), ("\\times 1000", F(1000)), ("\\div 10", F(1, 10)),
       ("\\div 100", F(1, 100)), ("\\div 1000", F(1, 1000))]
START, END = F(48, 10), F(48, 1000)
HIDDEN = [name for name, f in OPS if START * f == END]
assert HIDDEN == ["\\div 100"]
CW, CH = 1.3, 1.7


def card(c, x, y, text, fill):
    rect(c, x, y, x + CW, y + CH, fill=fill, width=0.9)
    if text:
        c.label((x + CW / 2, y + CH / 2), text, pos="center")


@figure("s6-dpl-game-cards", size=(WIDE, 2.6), alt="Six shaded cards: times 10, times 100, times 1000, divided by 10, divided by 100 and divided by 1000. Below them, a number card 4.8, a card face down, and a number card 0.048.")
def game_cards(c):
    kid(c)
    for i, (name, _) in enumerate(OPS):
        card(c, i * (CW + 0.35), 2.2, name, SHADE)
    y = 0.0
    card(c, 0.8, y, dec(START), "white")
    x = 0.8 + CW + 1.0
    rect(c, x, y, x + CW, y + CH, fill=GREY, width=0.9)
    hatch(c, x, y, x + CW, y + CH, step=0.18)
    c.path([(0.8 + CW + 0.1, y + CH / 2), (x - 0.1, y + CH / 2)], color="accent", width=1.0, arrow="->")
    x2 = x + CW + 1.0
    c.path([(x + CW + 0.1, y + CH / 2), (x2 - 0.1, y + CH / 2)], color="accent", width=1.0, arrow="->")
    card(c, x2, y, dec(END), "white")
