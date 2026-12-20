"""F5, Chapter 7, fig:rice-mortality. The products B, BA, BAB, BABB, BABBA, BABBAB of the mortal pair of the text.

The program multiplies the matrices one factor at a time, checks the ranks 2, 2, 1, 1, 1, 0 with numpy, checks that
no product of fewer than 6 factors from {A, B} is 0 and that BABBAB is the only one of 6, and the facts of the text:
det A = -1 and B^4 = -B. Each product is drawn as a 3 x 3 grid with its nonzero entries.
"""

from itertools import product

import numpy as np

from mhb.figlib import FULL, figure, tint

A = np.array([[1, 0, 0], [0, 1, 1], [1, 1, 0]])
B = np.array([[0, 1, 0], [-1, 1, 0], [1, 0, 0]])
M = {"A": A, "B": B}
WORD = "BABBAB"
PROD, P = [], np.eye(3, dtype=int)
for ch in WORD:
    P = P @ M[ch]
    PROD.append(P)
RANKS = [int(np.linalg.matrix_rank(P)) for P in PROD]
assert RANKS == [2, 2, 1, 1, 1, 0]
assert round(np.linalg.det(A)) == -1 and (np.linalg.matrix_power(B, 4) == -B).all()


def zero(w):
    P = np.eye(3, dtype=int)
    for ch in w:
        P = P @ M[ch]
    return not P.any()


assert not any(zero(w) for n in range(1, 6) for w in product("AB", repeat=n))
assert [ "".join(w) for w in product("AB", repeat=6) if zero(w)] == [WORD]

ALT = ("Six 3 by 3 grids in a row, labelled B, BA, BAB, BABB, BABBA and BABBAB, with the ranks 2, 2, 1, 1, 1 and 0 "
       "below. B has rows (0, 1, 0), (-1, 1, 0), (1, 0, 0); BA has rows (0, 1, 1), (-1, 1, 1), (1, 0, 0); BAB has "
       "rows (0, 1, 0), (0, 0, 0), (0, 1, 0); BABB has rows (-1, 1, 0), (0, 0, 0), (-1, 1, 0); BABBA has rows "
       "(-1, 1, 1), (0, 0, 0), (-1, 1, 1); BABBAB is the zero matrix, an empty grid.")

S = 0.3


@figure("f5-rice-mortality", size=(FULL, 1.3), alt=ALT)
def mortality(c):
    c.view(-0.1, 6 * 1.35 - 0.3, -1.4, 0.35)
    for k, P in enumerate(PROD):
        x0 = k * 1.35
        for i in range(3):
            for j in range(3):
                x, y = x0 + S * j, -S * i
                v = int(P[i, j])
                c.path([(x, y), (x + S, y), (x + S, y - S), (x, y - S)], closed=True, color="light", width=0.4,
                       fill=tint("accent", 0.8) if v else "white")
                if v:
                    c.label((x + S / 2, y - S / 2), str(v), pos="center", size="scriptsize")
        c.path([(x0, 0), (x0 + 3 * S, 0), (x0 + 3 * S, -3 * S), (x0, -3 * S)], closed=True, color="ink", width=0.5)
        c.label((x0 + 1.5 * S, 0), WORD[:k + 1], pos="above", size="scriptsize")
        c.text((x0 + 1.5 * S, -3 * S), f"rank {RANKS[k]}", pos="below", size="scriptsize", color="muted")
