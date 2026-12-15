"""S7, Chapter 2, fig:prot-game. Four cards for the game "Closest guess". Each card shows an angle and a letter but
no number: P is 25 degrees, Q is 70, R is 110 and S is 160. The players guess each angle, then measure it.

Method: the cards are 2.8 by 2.0 with the vertex near the lower left corner; asserts check that the four angles are
all different and less than 180, and that each arm stays inside its card.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CARDS = [("P", 25), ("Q", 70), ("R", 110), ("S", 160)]
W, H, L, STEP = 2.8, 2.0, 1.3, 3.2
assert len({d for _, d in CARDS}) == 4 and all(0 < d < 180 for _, d in CARDS)


def vertex(x0, d):
    """The vertex inside a card at x0: to the left for small angles, in the middle for large ones."""
    return (x0 + (0.5 if d < 90 else 1.35), 0.45)


for i, (_, d) in enumerate(CARDS):
    v = vertex(STEP * i, d)
    for t in (0, d):
        e = polar(v, L, t)
        assert STEP * i < e[0] < STEP * i + W and 0 < e[1] < H


@figure("s7-prot-game", size=(FULL, 1.2), alt="Four cards, each with an angle and a letter: P, Q, R and S.")
def prot_game(c):
    kid(c)
    for i, (name, d) in enumerate(CARDS):
        x0 = STEP * i
        c.rounded_rect(x0, 0, x0 + W, H, 0.15, color="ink", width=0.6)
        v = vertex(x0, d)
        arm(c, v, 0, L)
        arm(c, v, d, L)
        c.angle(v, polar(v, 1, 0), polar(v, 1, d), r=8, color="accent")
        c.text((x0 + W - 0.25, H - 0.3), name, size="normalsize")
