"""S4, Chapter 6, fig:s4-ldiv-game. The game Big remainder with the cards 3, 5, 9 and 8. The 8 is the divisor and the
other three cards make the dividend. (a) 593 / 8 = 74 r 1 scores 1. (b) 935 / 8 = 116 r 7 scores 7, the most that 8
allows.

Method: the program tries all six dividends that the cards 3, 5 and 9 make, finds the remainders by divmod, and checks
that 935 gives the greatest remainder, 7, and 593 the smallest, 1.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, card, check, long_division  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

from itertools import permutations  # noqa: E402

CARDS, K = (3, 5, 9), 8
RESTS = {int("".join(map(str, p))): int("".join(map(str, p))) % K for p in permutations(CARDS)}
check("best", max(RESTS.values()), 7)
check("worst", min(RESTS.values()), 1)
assert RESTS[935] == 7 and RESTS[593] == 1


@figure("s4-ldiv-game", size=(FULL, 2.3), alt="Four cards, 3, 5, 9 and 8. Then two long divisions: 593 divided by 8 is 74 remainder 1, and 935 divided by 8 is 116 remainder 7.")
def game(c):
    kid(c)
    for i, d in enumerate((3, 5, 9, 8)):
        card(c, i * 0.7 + (0.2 if i == 3 else 0), 0.0, str(d), w=0.55, h=0.75, size="Large", fill="white" if i < 3 else LIGHT)
    c.text((0.975, -0.35), "dividend", size="small")
    c.text((2.375, -0.35), "divisor", size="small")
    out = long_division(c, 593, 8, at=(3.6, 0.6), cw=0.36, rh=0.42)
    check("593", (out["q"], out["r"]), ("74", 1))
    out = long_division(c, 935, 8, at=(6.0, 0.6), cw=0.36, rh=0.42, mark=())
    check("935", (out["q"], out["r"]), ("116", 7))
