"""S4, Chapter 8, fig:s4-fmul-game. The board of the factor game after three turns. Player A took 29, and B got its
free factor 1. Then B took 25, and A got 5. Then A took 27, and B got 3 and 9. A has a shaded circle on each of its
numbers and B a thick ring.

Method: the turns are played by the code with the rules of the text: the player who chooses takes the number, and the
other player takes every factor of it (other than itself) that is still free; a number with no free factor cannot be
chosen. The code checks the numbers and the scores, 29 + 5 + 27 = 61 for A and 1 + 25 + 3 + 9 = 38 for B.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import FILL, board, factors  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

TURNS = [("A", 29), ("B", 25), ("A", 27)]
OWN = {}
for who, n in TURNS:
    other = "B" if who == "A" else "A"
    free = [d for d in factors(n)[:-1] if d not in OWN]
    assert n not in OWN and free
    OWN[n] = who
    for d in free:
        OWN[d] = other
A = sorted(n for n, w in OWN.items() if w == "A")
B = sorted(n for n, w in OWN.items() if w == "B")
assert A == [5, 27, 29] and B == [1, 3, 9, 25] and sum(A) == 61 and sum(B) == 38
CELL = 0.62


@figure("s4-fmul-game", size=(FULL, 2.6), alt="A board with the numbers 1 to 30 in 5 rows of 6. The numbers 5, 27 and 29 have shaded circles. The numbers 1, 3, 9 and 25 have thick rings.")
def game(c):
    kid(c)
    at = board(c, range(1, 31), 6, cell=CELL)
    for n, who in OWN.items():
        p = at(n)
        if who == "A":
            c.circle(p, 0.25, color="ink", width=0.8, fill=FILL)
        else:
            c.circle(p, 0.25, color="ink", width=1.8)
        c.label(p, str(n), pos="center", size="normalsize")
    x = 6 * CELL + 0.5
    c.circle((x + 0.25, -0.6), 0.22, color="ink", width=0.8, fill=FILL)
    c.label((x + 0.6, -0.6), "\\text{A: } 29 + 5 + 27 = 61", pos="right", size="normalsize", gap=0)
    c.circle((x + 0.25, -1.3), 0.22, color="ink", width=1.8)
    c.label((x + 0.6, -1.3), "\\text{B: } 1 + 25 + 3 + 9 = 38", pos="right", size="normalsize", gap=0)
