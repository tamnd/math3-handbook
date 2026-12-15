"""S4, Chapter 3, fig:s4-rnd4-game. The game "Round to the target". (a) The four digit cards of one turn, 4, 9, 5
and 1, and the target, 5000 to the nearest thousand. (b) The number line from 4000 to 6000: the band from 4500 to
5499 holds the numbers that round to 5000. The best number from the cards, 4951, is in the band, 49 from the target.

Method: the code tries all orders of the four cards, keeps the numbers that round to 5000 with rnd(), and checks that
4951 is the nearest one to 5000.
"""

import os
import sys
from itertools import permutations

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import LIGHT, card, line_with_ticks, rect, rnd, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

CARDS = [4, 9, 5, 1]
NUMS = sorted({int("".join(map(str, p))) for p in permutations(CARDS)})
GOOD = [n for n in NUMS if rnd(n, 1000) == 5000]
BEST = min(GOOD, key=lambda n: abs(n - 5000))
assert BEST == 4951 and 5000 - BEST == 49 and min(GOOD) >= 4500 and max(GOOD) <= 5499
SC = 7.0 / 2000


@figure("s4-rnd4-game", size=(FULL, 1.6), panels=2, ratios=(0.75, 1.25), share=False, alt="Four digit cards, 4, 9, 5 and 1, and a target card: 5000 to the nearest thousand. A number line from 4000 to 6000 with a band from 4500 to 5499 and the point 4951 in it.")
def game(a, b):
    kid(a)
    for i, d in enumerate(CARDS):
        card(a, 1.0 * i, 0.0, str(d), w=0.8, h=1.0)
    a.rounded_rect(0.0, -1.6, 3.8, -0.4, 0.1, color="accent", width=1.0, fill=LIGHT)
    a.text((1.9, -0.75), "target: 5000", size="normalsize")
    a.text((1.9, -1.25), "to the nearest thousand", size="small")
    a.caption = "The cards"
    kid(b)
    X = line_with_ticks(b, 4000, 6000, SC, 100, every=5, size="small", arrows="")
    rect(b, X(4500), 0.75, X(5499), 1.15, fill=LIGHT, width=0.5)
    b.text(((X(4500) + X(5499)) / 2, 0.95), "rounds to 5000", size="small")
    b.circle((X(BEST), 0), 0.09, color=None, fill="accent")
    b.label((X(BEST), 0.15), tex(BEST), pos="above", size="normalsize", color="accent", gap=1.0)
    b.caption = "The best number"
