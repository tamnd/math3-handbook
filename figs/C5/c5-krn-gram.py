"""C5, Chapter 11, fig:krn-gram. The Gaussian Gram matrix of 40 of the simulated rings, the first 20 points of the
inner ring and the first 20 of the outer ring, each sorted by angle, for the widths sigma = 0.3, 1 and 3. A cell is a
tint of the series colour, darker for a larger entry, in eight steps from 0 to 1. The program checks that for
sigma = 0.3 every entry between the rings is below 0.0001, for sigma = 1 the largest between the rings is 0.285, and
for sigma = 3 the least between the rings is 0.377. The least entry of the whole matrix for sigma = 3 is 0.116, inside
the outer ring."""

import numpy as np

from _krn import gauss, ring_data
from mhb.figlib import FULL, figure, tint

X, Y = ring_data()
ANG = np.arctan2(X[:, 1], X[:, 0])
ORDER = sorted(range(20), key=lambda i: ANG[i]) + sorted(range(150, 170), key=lambda i: ANG[i])
P = X[ORDER]
WIDTHS = [0.3, 1.0, 3.0]
K = {s: gauss(P, P, s) for s in WIDTHS}
assert K[0.3][:20, 20:].max() < 1e-4
assert round(K[1.0][:20, 20:].max(), 3) == 0.285
assert round(K[3.0][:20, 20:].min(), 3) == 0.377
assert round(K[3.0].min(), 3) == 0.116 and round(K[3.0][20:, 20:].min(), 3) == 0.116
N = len(P)

ALT = ("Three square grids of 40 by 40 cells, shaded from white for 0 to dark for 1, each with a dark diagonal. "
       "Left, width 0.3: only a thin band along the diagonal is dark. Middle, width 1: the top left block of the "
       "inner ring is darker than the two blocks between the rings, the bottom right block shows bands along its diagonal, and the two other blocks are "
       "pale. Right, width 3: the cells between the rings are mid "
       "dark, and the palest cells lie in the bottom right block of the outer ring.")


@figure("c5-krn-gram", size=(FULL, 2.3), panels=3, aspect="equal", alt=ALT)
def gram(*panels):
    for c, s in zip(panels, WIDTHS):
        level = np.minimum((K[s] * 8).astype(int), 7)
        for i in range(N):
            j = 0
            while j < N:
                k = j
                while k + 1 < N and level[i, k + 1] == level[i, j]:
                    k += 1
                # Every run reaches half a cell right and down; the next run and the next row cover the overlap,
                # so no seam shows between cells.
                r, b = min(k + 1.5, N), min(i + 1.5, N)
                fill = "white" if level[i, j] == 0 else tint("series1", 1 - 0.9 * (level[i, j] + 0.5) / 8)
                c.path([(j, -i), (r, -i), (r, -b), (j, -b)], color=None, closed=True, fill=fill, layer=1)
                j = k + 1
        c.path([(0, 0), (N, 0), (N, -N), (0, -N)], color="muted", width=0.4, closed=True)
        c.path([(20, 0), (20, -N)], color="muted", width=0.4)
        c.path([(0, -20), (N, -20)], color="muted", width=0.4)
        c.view(-1, N + 1, -N - 1, 1)
        c.caption = rf"$\sigma = {s:g}$"
