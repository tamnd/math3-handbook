"""N23, Chapter 3, fig:smby-matrix. The rows 0 to 9 of three triangular matrices as shades of grey.

(a) 1/(n + 1), (b) 2^(-n) C(n, k), (c) the matrix of (n + 1) s_n - n s_(n - 1). The shade of a square is |a_nk| divided by
the largest absolute value in the row. The program checks that all rows have the sum 1, that the rows of (a) and (b)
have no negative entries, and that the sum of the absolute values in row n of (c) is 2n + 1.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, tint

M = 10


def cesaro(n, k):
    return Fraction(1, n + 1) if k <= n else Fraction(0)


def binomial(n, k):
    return Fraction(math.comb(n, k), 2**n)


def growing(n, k):
    return Fraction(n + 1 if k == n else -n if k == n - 1 else 0)


for _a in (cesaro, binomial, growing):
    assert all(sum(_a(n, k) for k in range(M)) == 1 for n in range(M))
assert all(_a(n, k) >= 0 for _a in (cesaro, binomial) for n in range(M) for k in range(M))
assert all(sum(abs(growing(n, k)) for k in range(M)) == 2 * n + 1 for n in range(M))

ALT = ("Three square grids with ten rows and ten columns. In the first grid all squares on and below the diagonal have the "
       "same dark shade. In the second grid the dark squares follow a line from the top left corner to the middle of the "
       "bottom row, and the shade fades on both sides. In the third grid only the diagonal and the squares directly to the "
       "left of it are dark.")


@figure("n23-smby-matrix", size=(FULL, 2.05), alt=ALT, panels=3)
def matrix(a, b, d):
    for c, entry, name in ((a, cesaro, "(a)"), (b, binomial, "(b)"), (d, growing, "(c)")):
        for n in range(M):
            top = max(abs(entry(n, k)) for k in range(M))
            for k in range(n + 1):
                v = float(abs(entry(n, k)) / top)
                if v < 0.004:
                    continue
                c.path([(k, -n), (k + 1, -n), (k + 1, -n - 1), (k, -n - 1)], closed=True, color=None,
                       fill=tint("accent", 1 - 0.85 * v))
        for i in range(M + 1):
            c.segment((i, 0), (i, -M), color="light", width=0.4)
            c.segment((0, -i), (M, -i), color="light", width=0.4)
        for i in (0, 9):
            c.label((i + 0.5, 0), str(i), pos="above", size="scriptsize")
            c.label((0, -i - 0.5), str(i), pos="left", size="scriptsize")
        c.label((5, 0), "k", pos="above", size="footnotesize")
        c.label((0, -5), "n", pos="left", size="footnotesize")
        c.text((5, -M), name, pos="below", size="footnotesize", gap=4)
