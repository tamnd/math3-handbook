"""S4, Chapter 7, fig:s4-ord-game. The board of the game "Three dice": the numbers 1 to 30 in 5 rows of 6, some of
them taken by two players (a shaded circle or a thick ring), and three dice that show 2, 3 and 5. The shaded squares
are the numbers of the examples in the text, which the dice 2, 3 and 5 can make.

Method: the board is drawn from range(1, 31). The code finds every number that the dice 2, 3 and 5 can make with
two of the signs +, - and x and any brackets, each number used once, and checks that the examples of the text are
among them: (2 + 3) x 5 = 25, 2 + 3 x 5 = 17, 2 x 3 + 5 = 11, 2 x (3 + 5) = 16, 3 x 5 - 2 = 13 and 2 x 5 - 3 = 7.
"""

import os
import sys
from itertools import permutations, product

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ord import FILL, LIGHT, rect, value  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import die, kid  # noqa: E402

DICE = (2, 3, 5)


def makes(dice):
    out = {}
    for a, b, c in permutations(dice):
        for p, q in product("+-x", repeat=2):
            for toks in ([str(a), p, str(b), q, str(c)], ["(", str(a), p, str(b), ")", q, str(c)],
                         [str(a), p, "(", str(b), q, str(c), ")"]):
                v = value(toks)
                if v.denominator == 1 and 1 <= v <= 30:
                    out.setdefault(int(v), toks)
    return out


CAN = makes(DICE)
EXAMPLES = {25: "(2+3)x5", 17: "2+3x5", 11: "2x3+5", 16: "2x(3+5)", 13: "3x5-2", 7: "2x5-3"}
for v, s in EXAMPLES.items():
    assert v in CAN and value(list(s.replace("(", " ( ").replace(")", " ) ").replace("+", " + ").replace(
        "-", " - ").replace("x", " x ").split())) == v
A_HAS = [6, 12, 20]       # covered by the first player in earlier rounds
B_HAS = [9, 15, 24, 28]   # covered by the second player
CELL = 0.7


@figure("s4-ord-game", size=(FULL, 2.4), panels=2, ratios=(1, 2.1), share=False, alt="Three dice that show 2, 3 and 5, and a board with the numbers 1 to 30 in 5 rows of 6. Some numbers have a shaded circle on them and some have a thick ring. The squares of 7, 11, 13, 16, 17 and 25 are shaded.")
def game(d, g):
    kid(d)
    kid(g)
    for i, n in enumerate(DICE):
        die(d, n, at=(0, -i * 1.15), size=0.95)
    d.caption = "the dice"
    for n in range(1, 31):
        r, k = divmod(n - 1, 6)
        x, y = k * CELL, -r * CELL
        rect(g, x, y, x + CELL, y + CELL, fill=LIGHT if n in EXAMPLES else "white", width=0.5)
        g.label((x + CELL / 2, y + CELL / 2), str(n), pos="center", size="normalsize")
        if n in A_HAS:
            g.circle((x + CELL / 2, y + CELL / 2), 0.27, color="ink", width=0.8, fill=FILL)
        if n in B_HAS:
            g.circle((x + CELL / 2, y + CELL / 2), 0.27, color="ink", width=1.8)
    assert not set(A_HAS) & set(B_HAS) and not (set(A_HAS) | set(B_HAS)) & set(EXAMPLES)
    g.caption = "the board"
