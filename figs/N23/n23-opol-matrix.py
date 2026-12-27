"""N23, Chapter 8, fig:opol-matrix. The Jacobi matrix J_5 with the blocks J_2, J_3 and J_4.

The entry in the row i and the column j (from 0) is b_i for i = j and a_max(i, j) for |i - j| = 1. The program checks for the Legendre
weight that the leading blocks of this matrix have the characteristic polynomials P_n/k_n.
"""

import math

from mhb.figlib import FULL, figure

N = 5


def entry(i, j):
    return f"b_{i}" if i == j else f"a_{max(i, j)}" if abs(i - j) == 1 else "0"


def det(m):
    if not m:
        return 1.0
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def a(n):
    return n / math.sqrt(4 * n * n - 1)


def monic(n, x):
    p, q = 1.0, x
    for k in range(1, n):
        p, q = q, x * q - a(k) ** 2 * p
    return q if n else p


for _n in range(1, N + 1):
    for _x in (0.3, -0.8, 1.7):
        _m = [[_x if i == j else -a(int(entry(i, j)[2:])) if entry(i, j) != "0" else 0.0 for j in range(_n)] for i in range(_n)]
        assert abs(det(_m) - monic(_n, _x)) < 1e-12

ALT = ("A square table with five rows and five columns. The diagonal has the entries b0 to b4, the two diagonals next to it have the "
       "entries a1 to a4, and the other places have a gray 0. Nested frames in the upper left corner mark the blocks with "
       "two, three and four rows, and the outer frame is the whole matrix.")


@figure("n23-opol-matrix", size=(FULL * 0.55, 2.6), alt=ALT)
def matrix(c):
    c.view(-0.3, N + 0.55, -N - 0.45, 0.3)
    for i in range(N):
        for j in range(N):
            s = entry(i, j)
            col = "muted" if s == "0" else "series1" if s[0] == "b" else "series2"
            c.label((j + 0.5, -i - 0.5), s, pos="center", size="footnotesize", color=col)
    for n in (2, 3, 4, 5):
        c.path([(0, 0), (n, 0), (n, -n), (0, -n)], color="ink" if n == N else "muted", width=1.0 if n == N else 0.7, closed=True,
               dash="solid" if n == N else "dashed")
        c.label((n, -n), f"J_{n}", pos="below" if n == N else "above left", size="scriptsize", gap=2)
