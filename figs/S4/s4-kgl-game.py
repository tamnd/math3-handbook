"""S4, Chapter 10, fig:kgl-game. Twelve cards of the game "Make a kilogram", face up in a grid of 3 by 4. The cards
make six pairs, and each pair makes 1000 g: 250 and 750, 400 and 600, 100 and 900, 350 and 650, 500 and 500,
50 and 950.

Method: the pairs are a list; each pair is checked to sum to 1000, and the cards are laid in a fixed mixed order.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import LIGHT, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

PAIRS = [(250, 750), (400, 600), (100, 900), (350, 650), (500, 500), (50, 950)]
assert all(a + b == 1000 for a, b in PAIRS)
CARDS = [g for p in PAIRS for g in p]
ORDER = [0, 5, 2, 9, 7, 4, 11, 1, 6, 3, 8, 10]
assert sorted(ORDER) == list(range(12))
CW, CH = 1.25, 0.8


@figure("s4-kgl-game", size=(WIDE, 2.0), alt="Twelve cards in 3 rows of 4. The first row shows 250 g, 900 g, 400 g and 500 g. The second row shows 650 g, 100 g, 950 g and 750 g. The third row shows 350 g, 600 g, 500 g and 50 g.")
def game(c):
    kid(c)
    for pos, idx in enumerate(ORDER):
        r, k = divmod(pos, 4)
        x, y = k * (CW + 0.3), -r * (CH + 0.25)
        rect(c, x, y, x + CW, y + CH, fill=LIGHT if idx % 2 == 0 else "white", width=0.9)
        c.label((x + CW / 2, y + CH / 2), f"{CARDS[idx]}\\ \\text{{g}}", pos="center")
