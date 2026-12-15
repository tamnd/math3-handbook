"""S6, Chapter 3, fig:rnd-game-cards. The game "Biggest wins" after one round. Three digit cards were turned over: 6,
2 and 9. Lan's board reads 6.92 and Ben's board reads 2.69. Each board has a box for the ones, a point, and boxes
for the tenths and the hundredths. Lan's number is larger.

Method: each board is the three cards in the order the player chose; the number on a board is computed as
ones + tenths/10 + hundredths/100 with Fractions, and the program checks that both boards use the cards 6, 2, 9 and
that Lan's number is larger.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, SHADE, dec, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

CARDS = [6, 2, 9]
BOARDS = [("Lan", [6, 9, 2]), ("Ben", [2, 6, 9])]
VALUES = [F(d[0]) + F(d[1], 10) + F(d[2], 100) for _, d in BOARDS]
assert all(sorted(d) == sorted(CARDS) for _, d in BOARDS)
assert [dec(v) for v in VALUES] == ["6.92", "2.69"] and VALUES[0] > VALUES[1]
CW, CH = 0.9, 1.2
B = 0.8


@figure("s6-rnd-game-cards", size=(WIDE, 2.4), alt="Three digit cards, 6, 2 and 9. Under them, two boards. Lan's board shows 6.92 and Ben's board shows 2.69.")
def game_cards(c):
    kid(c)
    for i, d in enumerate(CARDS):
        x = 3.0 + i * (CW + 0.4)
        rect(c, x, 1.6, x + CW, 1.6 + CH, fill=SHADE, width=0.9)
        c.label((x + CW / 2, 1.6 + CH / 2), str(d), pos="center")
    for k, (name, d) in enumerate(BOARDS):
        x0 = k * 5.2 + 0.4
        rect(c, x0 - 0.2, -0.25, x0 + 3 * B + 0.75, B + 0.25, fill=LIGHT, width=0.8)
        for j, g in enumerate(d):
            x = x0 + j * B + (0.35 if j > 0 else 0.0)
            rect(c, x, 0, x + B, B, fill="white", width=0.8)
            c.label((x + B / 2, B / 2), str(g), pos="center")
        c.circle((x0 + B + 0.175, 0.12), 0.07, color="ink", width=0.5, fill="ink")
        c.text((x0 + 1.5 * B + 0.15, -0.3), name, pos="below", size="large")
