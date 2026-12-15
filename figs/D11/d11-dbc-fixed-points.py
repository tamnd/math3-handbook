"""D11, Chapter 6, fig:dbc-fixed-points. The six permutations of 1, 2, 3 and their fixed points.

A row for each permutation, written as the list sigma(1), sigma(2), sigma(3), and a column for each i. A cell is
shaded when sigma(i) = i. The row sums are the numbers of fixed points, and the column sums are (3 - 1)! = 2. The
method: the program lists the permutations, counts the shaded cells by rows and by columns, and checks that both
give 3! = 6, that p_3(0), p_3(1), p_3(2), p_3(3) are 2, 3, 0, 1, and that the sum of k p_3(k) is 6.
"""

import itertools
from math import factorial

from mhb.figlib import FULL, figure, tint

N = 3
PERMS = sorted(itertools.permutations(range(1, N + 1)), key=lambda s: (-sum(s[i] == i + 1 for i in range(N)), s))
FIX = [[s[i] == i + 1 for i in range(N)] for s in PERMS]
ROW = [sum(f) for f in FIX]
COL = [sum(f[i] for f in FIX) for i in range(N)]
P = [ROW.count(k) for k in range(N + 1)]
assert P == [2, 3, 0, 1]
assert COL == [factorial(N - 1)] * N
assert sum(ROW) == sum(COL) == sum(k * P[k] for k in range(N + 1)) == factorial(N)

ALT = ("A table of six rows, one for each permutation of 1, 2, 3, written as 123, 132, 213, 321, 231 and 312, and "
       "three columns for the places 1, 2, 3. A cell is shaded when the permutation fixes that place. The row sums "
       "3, 1, 1, 1, 0, 0 are the numbers of fixed points; the column sums are 2, 2, 2. Both add up to 6.")


@figure("d11-dbc-fixed-points", size=(FULL, 2.3), alt=ALT)
def fixed(c):
    S = 0.36
    for r, s in enumerate(PERMS):
        y = (len(PERMS) - 1 - r) * S
        for i in range(N):
            x = i * S
            c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color=tint("ink", 0.5), width=0.3,
                      fill=tint("accent", 0.65) if FIX[r][i] else "white")
            c.label((x + S / 2, y + S / 2), str(s[i]), pos="center", size="scriptsize")
        c.label((N * S + 0.12, y + S / 2), str(ROW[r]), pos="right", size="scriptsize")
    for i in range(N):
        c.label((i * S + S / 2, len(PERMS) * S + 0.02), f"i = {i + 1}", pos="above", size="scriptsize")
        c.label((i * S + S / 2, -0.1), str(COL[i]), pos="below", size="scriptsize")
    c.label((N * S + 0.12, -0.1), "6", pos="right", size="scriptsize")
    c.label((N * S + 0.9, 4.5 * S), r"\text{by rows: } 3 + 1 + 1 + 1 + 0 + 0 = 6", pos="right", size="footnotesize")
    c.label((N * S + 0.9, 3.5 * S), r"\text{by columns: each } i \text{ is fixed by } 2! = 2 \text{ permutations}",
            pos="right", size="footnotesize")
    c.label((N * S + 0.9, 2.5 * S), r"\textstyle\sum_k k\,p_3(k) = 3 \cdot 2! = 3! = 6", pos="right",
            size="footnotesize")
