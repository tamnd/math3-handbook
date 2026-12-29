"""F11, Chapter 7, fig:trnc-join. The connectivity m + n of the join S^m * S^n for 0 <= m, n <= 3.

A table of four rows and four columns. Row m and column n hold the number m + n, the connectivity of S^m * S^n by
thm:trnc-join-connectivity, which is also the connectivity n + m + 1 - 1 of the sphere S^{n+m+1}. The cell is darker
for a higher value. The program computes each entry as (m - 1) + (n - 1) + 2, the bound of the theorem for an
(m-1)-connected and an (n-1)-connected type, checks it against the connectivity of S^{m+n+1}, and checks that the
shade grows with the value.
"""

import numpy as np

from mhb.figlib import figure, tint

W, H = 2.5, 2.3
S = 0.42
X0, Y0 = 0.55, 0.12
N = 4


def sphere_conn(k):
    return k - 1


VAL = [[(m - 1) + (n - 1) + 2 for n in range(N)] for m in range(N)]
assert all(VAL[m][n] == sphere_conn(m + n + 1) == m + n for m in range(N) for n in range(N))


def shade(v):
    return 0.9 - 0.08 * v


assert all(shade(v) > shade(v + 1) for v in range(6)) and shade(6) > 0.4
ALT = ("A table with rows m from 0 to 3 and columns n from 0 to 3. The cell in row m and column n holds m plus n: the "
       "first row reads 0, 1, 2, 3 and the last row reads 3, 4, 5, 6. Cells with higher values have a darker shade.")


@figure("f11-trnc-join", size=(W, H), alt=ALT)
def join(c):
    c.view(0, W, 0, H)
    top = Y0 + N * S
    for m in range(N):
        for n in range(N):
            x, y = X0 + n * S, top - (m + 1) * S
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="white", width=0.8, closed=True,
                   fill=tint("series1", shade(VAL[m][n])))
            c.label((x + S / 2, y + S / 2), str(VAL[m][n]), pos="center", size="footnotesize")
    for n in range(N):
        c.label((X0 + (n + 0.5) * S, top + 0.13), str(n), pos="center", size="scriptsize")
    for m in range(N):
        c.label((X0 - 0.13, top - (m + 0.5) * S), str(m), pos="center", size="scriptsize")
    c.label((X0 + N * S / 2, top + 0.32), r"n", pos="center", size="footnotesize")
    c.label((X0 - 0.36, top - N * S / 2), r"m", pos="center", size="footnotesize")
