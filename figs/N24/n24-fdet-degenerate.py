"""N24, Chapter 2, fig:fdet-degenerate. The kernel xy + x^2 y^2 at n = 8 nodes as a product of two thin matrices.

With the midpoints x_i = (2i - 1)/16 the matrix (k(x_i, x_j)) is PQ, where P has the columns x_i and x_i^2 and Q has
the rows x_j and x_j^2. The program checks this product, and that QP/n is close to the matrix A of the integrals,
with the entries 1/3, 1/4, 1/4, 1/5. A darker cell is a larger entry; QP is drawn as QP/n on the same scale.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.style import tint

N = 8
X = [(2 * i + 1) / (2 * N) for i in range(N)]
COLS = [[x, x * x] for x in X]
ROWS = [X, [x * x for x in X]]


def times(p, q):
    return [[sum(p[i][s] * q[s][j] for s in range(len(q))) for j in range(len(q[0]))] for i in range(len(p))]


BIG = times(COLS, ROWS)
SMALL = [[v / N for v in r] for r in times(ROWS, COLS)]
for _i in range(N):
    for _j in range(N):
        assert abs(BIG[_i][_j] - (X[_i] * X[_j] + (X[_i] * X[_j]) ** 2)) < 1e-12
assert all(abs(SMALL[i][j] - 1 / (i + j + 3)) < 5e-3 for i in range(2) for j in range(2))

ALT = ("Left: a tall matrix with 8 rows and 2 columns times a wide matrix with 2 rows and 8 columns gives a square "
       "matrix with 8 rows and 8 columns, which is darkest in the lower right corner. Right: the wide matrix times the "
       "tall matrix gives a square matrix with 2 rows and 2 columns.")


def cells(c, m, x, top, scale=1.0, col="accent"):
    """The matrix m with cells of side 1, its upper left corner at (x, top); returns its right end."""
    for i, r in enumerate(m):
        for j, v in enumerate(r):
            p, q = x + j, top - i
            c.polygon([(p, q - 1), (p + 1, q - 1), (p + 1, q), (p, q)], fill=tint(col, 1 - 0.85 * min(1, v / scale)),
                      color="muted", width=0.3)
    w, h = len(m[0]), len(m)
    c.polygon([(x, top - h), (x + w, top - h), (x + w, top), (x, top)], color="ink", width=0.7)
    return x + w


@figure("n24-fdet-degenerate", size=(FULL * 0.82, 1.75), alt=ALT)
def degenerate(c):
    e = cells(c, COLS, 0, 8, col="series1")
    c.label((1, 8), "a_j(x_i)", pos="above", size="scriptsize", gap=3)
    s = e + 1.2
    e = cells(c, ROWS, s, 5, col="series2")
    c.label((s + 4, 5), "b_i(x_j)", pos="above", size="scriptsize", gap=3)
    c.label((e + 1, 4), "=", pos="center", size="footnotesize")
    e = cells(c, BIG, e + 2, 8, scale=2.0)
    c.label((e - 4, 8), "k(x_i, x_j)", pos="above", size="scriptsize", gap=3)
    c.label((e - 4, 0), r"n \times n", pos="below", size="scriptsize", gap=3)
    s = e + 3.2
    e = cells(c, ROWS, s, 5, col="series2")
    c.label((s + 4, 5), "b_i(x_j)", pos="above", size="scriptsize", gap=3)
    e = cells(c, COLS, e + 1.2, 8, col="series1")
    c.label((e - 1, 8), "a_j(x_i)", pos="above", size="scriptsize", gap=3)
    c.label((e + 1, 4), "=", pos="center", size="footnotesize")
    e = cells(c, SMALL, e + 2, 5, scale=0.4)
    c.label((e - 1, 3), r"N \times N", pos="below", size="scriptsize", gap=3)
