"""S4, Chapter 2, fig:s4-grp-game. The game "Biggest number". (a) Six digit cards that a player draws: 7, 0, 3, 9, 1
and 5. (b) The board of six places in two groups, filled with the greatest number the cards make: 975 310.

Method: the greatest number puts the digits in order from the largest to the smallest; the code checks it against
all orders of the six cards (720 of them).
"""

import os
import sys
from itertools import permutations

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import FILL, LIGHT, card, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

CARDS = [7, 0, 3, 9, 1, 5]
BEST = int("".join(str(d) for d in sorted(CARDS, reverse=True)))
assert BEST == 975310
assert BEST == max(int("".join(map(str, p))) for p in permutations(CARDS) if p[0] != 0)
W, H = 0.85, 1.1


@figure("s4-grp-game", size=(FULL, 1.6), panels=2, ratios=(1, 1.1), share=False, alt="Six digit cards, 7, 0, 3, 9, 1 and 5, and a board of six places in two groups that holds the greatest number they make, 975 310.")
def game(a, b):
    kid(a)
    kid(b)
    for i, d in enumerate(CARDS):
        card(a, i * (W + 0.2), 0, str(d), w=W, h=H, fill="white" if i % 2 else LIGHT)
    a.caption = "the cards"
    s = str(BEST)
    x = 0.0
    for i, d in enumerate(s):
        if i == 3:
            x += 0.35
        rect(b, x - 0.06, -0.06, x + W + 0.06, H + 0.06, fill=None, width=0.5)
        card(b, x, 0, d, w=W, h=H, fill=FILL if i < 3 else LIGHT)
        x += W + 0.12
    b.caption = "the greatest number"
