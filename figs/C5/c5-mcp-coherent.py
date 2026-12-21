"""C5, Chapter 12, fig:mcp-coherent. Two 10 by 10 matrices of rank one and the entries observed by the mask of seed
12 at the fraction 1/2. (a) e_1 e_1^T: its only nonzero entry is not observed, so the samples are those of the zero
matrix. (b) x y^T with entries +1 and -1, x and y of independent signs from SplitMix64 with seed 7 (x first). Each
of its rows and columns is observed, and the observed entries determine x y^T among the matrices of rank one with no zero entry: the program
checks that the 47 observed entries determine the matrix, by solving for the signs along a spanning tree."""

import numpy as np

from _jll import Rng
from _mcp import cells, mask
from mhb.figlib import FULL, figure, tint

N = 10
OM = mask(12, (N, N), 0.5)
assert OM.sum() == 47 and not OM[0, 0]
E = np.zeros((N, N))
E[0, 0] = 1
u = Rng(7).floats(2 * N)
x, y = np.where(u[:N] < 0.5, -1.0, 1.0), np.where(u[N:] < 0.5, -1.0, 1.0)
B = np.outer(x, y)

# Rows and columns are nodes, observed entries are edges. Fix x_1 = 1 and propagate the signs.
xs, ys = {0: 1.0}, {}
for _ in range(2 * N):
    for i in range(N):
        for j in range(N):
            if OM[i, j]:
                if i in xs and j not in ys:
                    ys[j] = B[i, j] / xs[i]
                if j in ys and i not in xs:
                    xs[i] = B[i, j] / ys[j]
assert len(xs) == N and len(ys) == N
R = np.outer([xs[i] for i in range(N)], [ys[j] for j in range(N)])
assert np.array_equal(R, B)

ALT = ("Two grids of 10 by 10 cells with dots in the observed cells, about half of them. On the left only the top "
       "left cell is dark, and it has no dot, so every observed cell is blank. On the right every cell is blue or "
       "orange in a pattern of rows and columns, and the dots are spread over all rows and columns.")


def dots(c, side):
    h = side / N
    for i in range(N):
        for j in range(N):
            if OM[i, j]:
                c.point(((j + 0.5) * h, side - (i + 0.5) * h), color="ink", r=0.9)


@figure("c5-mcp-coherent", size=(FULL, 2.4), panels=2, alt=ALT)
def coherent(a, b):
    cells(a, E.astype(int), lambda q: tint("ink", 0.2) if q else None, 0, 0, 1)
    dots(a, 1)
    a.caption = "$e_1 e_1^{\\mathsf T}$"
    cells(b, B.astype(int), lambda q: tint("series1" if q > 0 else "series2", 0.55), 0, 0, 1)
    dots(b, 1)
    b.caption = "$x y^{\\mathsf T}$"
