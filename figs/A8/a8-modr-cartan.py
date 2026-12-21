"""A8, Chapter 11, fig:modr-cartan. C = D^T D for S_4 at p = 2.

The program multiplies the transpose of the decomposition matrix D of S_4 at p = 2 by D and checks the result
[[4, 2], [2, 3]], its determinant 8, and the dimensions 8 and 8 of the principal indecomposable modules, with
1 * 8 + 2 * 8 = 24 = |S_4|.
"""

from mhb.figlib import FULL, figure, tint

D = [[1, 0], [1, 0], [0, 1], [1, 1], [1, 1]]
DT = [list(r) for r in zip(*D)]
C = [[sum(DT[i][k] * D[k][j] for k in range(5)) for j in range(2)] for i in range(2)]
assert C == [[4, 2], [2, 3]]
assert C[0][0] * C[1][1] - C[0][1] * C[1][0] == 8
DIMS = [1, 2]
PIM = [sum(C[i][j] * DIMS[i] for i in range(2)) for j in range(2)]
assert PIM == [8, 8] and sum(d * p for d, p in zip(DIMS, PIM)) == 24

ALT = ("Three grids with the signs times and equals: the 2 by 5 matrix D transpose, the 5 by 2 matrix D, and the "
       "2 by 2 matrix C with the entries 4, 2, 2, 3. The cells equal to 1 in D and D transpose are shaded, and the "
       "cells of C are tinted.")


def grid(c, x0, y0, M, col):
    s = 0.5
    for i, row in enumerate(M):
        for j, d in enumerate(row):
            x, y = x0 + j * s, y0 - (i + 1) * s
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="muted", width=0.4,
                      fill=tint(col, 0.6) if d else None)
            c.label((x + s / 2, y + s / 2), str(d), pos="center", size="scriptsize")
    return x0 + len(M[0]) * s, y0 - len(M) * s


@figure("a8-modr-cartan", size=(FULL, 1.6), alt=ALT)
def cartan(c):
    c.view(0.0, 13.4, -0.4, 3.0)
    x1, _ = grid(c, 3.45, 1.95, DT, "series1")
    c.label((x1 + 0.5, 1.45), r"\times", pos="center")
    x2, _ = grid(c, x1 + 1.0, 2.7, D, "series1")
    c.label((x2 + 0.5, 1.45), "=", pos="center")
    x3, _ = grid(c, x2 + 1.0, 1.95, C, "series2")
    c.label((3.45 + 1.25, 2.3), r"D^{\mathsf T}", pos="center", size="footnotesize")
    c.label((x1 + 1.5, -0.1), "D", pos="center", size="footnotesize")
    c.label((x3 - 0.5, 2.3), "C", pos="center", size="footnotesize")
