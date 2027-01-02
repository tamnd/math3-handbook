"""D15, Chapter 12, fig:jsv-matrix. A 0-1 matrix and its bipartite graph, with one perfect matching.

The matrix is the 4 by 4 matrix A with a_ij = 1 for |i - j| <= 1. The program lists the 24 permutations and
checks that exactly 5 of them have all four entries equal to 1, so per A = 5, and that the drawn permutation
1 -> 2, 2 -> 1, 3 -> 3, 4 -> 4 is one of them. It checks that the graph has 10 edges, one for each entry 1.
"""

import itertools

from mhb.figlib import FULL, figure, style

N = 4
A = [[1 if abs(i - j) <= 1 else 0 for j in range(N)] for i in range(N)]
GOOD = [p for p in itertools.permutations(range(N)) if all(A[i][p[i]] for i in range(N))]
assert len(GOOD) == 5
SIGMA = (1, 0, 2, 3)
assert SIGMA in GOOD
EDGES = [(i, j) for i in range(N) for j in range(N) if A[i][j]]
assert len(EDGES) == 10

DX = 0.55


def entry(i, j):
    return (DX * j, -DX * i)


def row(i):
    return (4.0 + 0.9 * i, 0.0)


def col(j):
    return (4.0 + 0.9 * j, -1.65)


ALT = ("Left: a 4 by 4 array of zeros and ones in brackets. The ones fill the main diagonal and the two diagonals "
       "next to it, and the zeros fill the two corners. Four ones are circled, one in each row and each column: "
       "row 1 column 2, row 2 column 1, row 3 column 3 and row 4 column 4. Right: eight dots, the rows u_1 to u_4 "
       "in a top line and the columns v_1 to v_4 in a bottom line, joined by ten thin grey edges, one for each "
       "entry 1. The four edges of the circled entries are thick and coloured; they form a perfect matching.")


@figure("d15-jsv-matrix", size=(0.9 * FULL, 1.6), alt=ALT)
def draw(c):
    for i in range(N):
        for j in range(N):
            c.label(entry(i, j), str(A[i][j]), pos="center", size="footnotesize")
    for i in range(N):
        c.circle(entry(i, SIGMA[i]), 0.2, color="accent", width=style.VECTOR)
    x0, x1, y0, y1 = -0.3, DX * (N - 1) + 0.3, 0.3, -DX * (N - 1) - 0.3
    for x, s in ((x0, 1), (x1, -1)):
        c.path([(x + 0.1 * s, y0), (x, y0), (x, y1), (x + 0.1 * s, y1)], color="ink", width=style.VECTOR)
    c.label((x0 - 0.1, (y0 + y1) / 2), "A =", pos="left", size="footnotesize", gap=3.0)
    for i, j in EDGES:
        inm = SIGMA[i] == j
        c.segment(row(i), col(j), color="accent" if inm else "muted",
                  width=style.CURVE * 1.6 if inm else style.CTRL)
    for i in range(N):
        c.point(row(i), r=2.0)
        c.label(row(i), f"u_{i + 1}", pos="above", size="scriptsize", gap=3.5)
        c.point(col(i), r=2.0)
        c.label(col(i), f"v_{i + 1}", pos="below", size="scriptsize", gap=3.5)
