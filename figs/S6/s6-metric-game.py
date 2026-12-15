"""S6, Chapter 8, fig:metric-game. Eight cards for the game "Metric pairs": four pairs that name the same amount in two
units (0.5 m and 50 cm, 1.2 km and 1200 m, 350 g and 0.35 kg, 2.5 L and 2500 mL), laid out in two rows in a mixed
order.

Method: each pair is (number, unit, number, unit) with the factor between the units; an assert checks that both
cards of a pair name the same amount. The order of the cards is a fixed mix.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

PAIRS = [("0.5", "m", "50", "cm", 100), ("1.2", "km", "1200", "m", 1000), ("350", "g", "0.35", "kg", F(1, 1000)),
         ("2.5", "L", "2500", "mL", 1000)]
for a, _, b, _, f in PAIRS:
    assert F(a) * f == F(b)
CARDS = [(p[0], p[1], i) for i, p in enumerate(PAIRS)] + [(p[2], p[3], i) for i, p in enumerate(PAIRS)]
ORDER = [0, 6, 3, 5, 2, 4, 7, 1]
assert sorted(ORDER) == list(range(8))
CW, CH, GAP = 1.9, 1.1, 0.35


@figure("s6-metric-game", size=(WIDE, 1.9), alt="Eight cards in two rows: 0.5 m, 0.35 kg, 2.5 L, 1200 m, 350 g, 50 cm, 2500 mL and 1.2 km.")
def game(c):
    kid(c)
    for k, idx in enumerate(ORDER):
        num, unit, pair = CARDS[idx]
        x, y = (k % 4) * (CW + GAP), -(k // 4) * (CH + GAP)
        rect(c, x, y, x + CW, y + CH, fill="white")
        c.label((x + CW / 2, y + CH / 2), num + r"\ \text{" + unit + "}", pos="center")
