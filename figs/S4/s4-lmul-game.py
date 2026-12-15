"""S4, Chapter 5, fig:s4-lmul-game. The game Greatest product with the cards 7, 3, 5 and 2. (a) The cards make 73 x 52
= 3796. (b) The same cards make 72 x 53 = 3816, the greatest product of the four cards.

Method: the program tries all 24 orders of the four cards, and checks that 3816 is the greatest product and that
73 x 52 is smaller.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import LIGHT, card, check  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

from itertools import permutations  # noqa: E402

CARDS = (7, 3, 5, 2)
BEST = max((10 * a + b) * (10 * c + d) for a, b, c, d in permutations(CARDS))
check("best", BEST, 3816)
check("first try", 73 * 52, 3796)
TRIES = [((7, 3), (5, 2)), ((7, 2), (5, 3))]


@figure("s4-lmul-game", size=(FULL, 1.5), panels=2, alt="The cards 7, 3, 5 and 2 in two games. Left: 73 times 52 is 3796. Right: 72 times 53 is 3816, the greatest product that the four cards can make.")
def game(*panels):
    for p, ((a, b), (c, d)) in zip(panels, TRIES):
        kid(p)
        card(p, 0.0, 0.0, str(a))
        card(p, 0.9, 0.0, str(b))
        p.label((2.05, 0.55), r"\times", pos="center", size="Large")
        card(p, 2.5, 0.0, str(c))
        card(p, 3.4, 0.0, str(d))
        v = (10 * a + b) * (10 * c + d)
        p.label((4.6, 0.55), "=", pos="center", size="Large")
        p.label((5.6, 0.55), str(v), pos="center", size="Large", color="accent" if v == BEST else "ink")
