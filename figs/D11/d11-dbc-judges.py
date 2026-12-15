"""D11, Chapter 6, fig:dbc-judges. Five judges rate eight contestants, as in IMO 1998, Problem 2.

A row for each judge and a column for each contestant; a shaded cell is a pass. Below each column stands the number
of pairs of judges that agree on that contestant. With x passes among b = 5 judges, the pairs that agree number
C(x, 2) + C(5 - x, 2), which is at least 4. The method: the program counts the agreeing pairs by columns and by
pairs of judges, checks that both counts give 32, that each column gives at least m^2 = 4 with b = 2m + 1, and that
the largest agreement k of two judges satisfies k / a >= (b - 1) / (2b).
"""

import itertools
from math import comb

from mhb.figlib import FULL, figure, tint

COLS = [(0, 1, 1, 0, 0), (0, 0, 0, 1, 1), (1, 0, 0, 1, 1), (0, 1, 0, 0, 1),
        (0, 0, 1, 0, 1), (0, 1, 0, 1, 0), (1, 0, 1, 0, 1), (1, 1, 0, 0, 0)]
B, A = 5, len(COLS)
M = (B - 1) // 2
PAIRS = list(itertools.combinations(range(B), 2))
PER_COL = [sum(c[i] == c[j] for i, j in PAIRS) for c in COLS]
PER_PAIR = {(i, j): sum(c[i] == c[j] for c in COLS) for i, j in PAIRS}
assert all(n == comb(sum(c), 2) + comb(B - sum(c), 2) >= M * M for n, c in zip(PER_COL, COLS))
assert sum(PER_COL) == sum(PER_PAIR.values()) == 32
K = max(PER_PAIR.values())
assert K == 4 and K / A >= (B - 1) / (2 * B)
assert sorted(PER_PAIR.values()) == [1, 2, 3, 3, 3, 4, 4, 4, 4, 4]

ALT = ("A table of 5 rows, the judges, and 8 columns, the contestants. Each column has two or three shaded cells "
       "for a pass. Under each column is the number of pairs of judges that agree on it, 4 in every column, 32 in "
       "all. Ten pairs of judges share these 32 agreements, so some pair agrees on at least 4 contestants.")


@figure("d11-dbc-judges", size=(FULL, 2.1), alt=ALT)
def judges(c):
    S = 0.36
    for k, col in enumerate(COLS):
        for j in range(B):
            x, y = k * S, (B - 1 - j) * S
            c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color=tint("ink", 0.5), width=0.3,
                      fill=tint("accent", 0.65) if col[j] else "white")
            c.label((x + S / 2, y + S / 2), "P" if col[j] else "F", pos="center", size="scriptsize", math=False)
        c.label((k * S + S / 2, B * S + 0.02), str(k + 1), pos="above", size="scriptsize")
        c.label((k * S + S / 2, -0.1), str(PER_COL[k]), pos="below", size="scriptsize")
    for j in range(B):
        c.label((-0.05, (B - 1 - j) * S + S / 2), f"J_{j + 1}", pos="left", size="scriptsize")
    c.text((A * S + 0.3, 4.2 * S), "each column: two of one rating, three of the other,", pos="right",
           size="footnotesize")
    c.text((A * S + 0.3, 3.4 * S), "so 1 + 3 = 4 pairs of judges agree on it", pos="right", size="footnotesize")
    c.text((A * S + 0.3, 2.4 * S), "all columns: 32 agreements", pos="right", size="footnotesize")
    c.text((A * S + 0.3, 1.4 * S), "10 pairs of judges share them,", pos="right", size="footnotesize")
    c.text((A * S + 0.3, 0.6 * S), "so some pair agrees at least 4 times", pos="right", size="footnotesize")
    c.text((A * S + 0.3, -0.3), "agreeing pairs", pos="right", size="footnotesize")
