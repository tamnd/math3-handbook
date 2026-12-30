"""C13, Chapter 3, fig:vred-latin. A Latin hypercube sample with n = 8 in the unit square: X_ij = (pi_j(i) + V_ij)/8
with two random permutations and uniform V_ij, from numpy's generator with the seed 3700. The 8 columns and the 8
rows of width 1/8 are drawn. Checked: each column and each row holds exactly one point, and at least one of the 8
x 8 squares on the diagonal of the grid holds no point. The column and the row of the first point are shaded."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import numpy as np  # noqa: E402

N = 8
RNG = np.random.default_rng(3700)
PERM = np.c_[RNG.permutation(N), RNG.permutation(N)]
PTS = (PERM + RNG.random((N, 2))) / N
IDX = np.floor(PTS * N).astype(int)
assert sorted(IDX[:, 0]) == list(range(N)) and sorted(IDX[:, 1]) == list(range(N))
DIAG = int((IDX[:, 0] == IDX[:, 1]).sum())
assert DIAG < N

ALT = ("A unit square cut by 7 vertical and 7 horizontal lines into 8 columns and 8 rows. Eight dots sit in the "
       "square, one in each column and one in each row, like eight rooks that do not attack each other. "
       "The column and the row of one dot are shaded.")


@figure("c13-vred-latin", size=(2.6, 2.6), aspect="equal", alt=ALT)
def draw(c):
    c.axes(0, 1, 0, 1, xlabel="x_1", ylabel="x_2", xticks=[0, 1], yticks=[0, 1], over=0.12)
    for t in range(1, N):
        c.segment((t / N, 0), (t / N, 1), color="muted", width=style.GRID)
        c.segment((0, t / N), (1, t / N), color="muted", width=style.GRID)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.CTRL)
    a, b = IDX[0]
    c.region([(a / N, 0), ((a + 1) / N, 0), ((a + 1) / N, 1), (a / N, 1)], color="series1", k=0.85)
    c.region([(0, b / N), (1, b / N), (1, (b + 1) / N), (0, (b + 1) / N)], color="series1", k=0.85)
    c.scatter(PTS, color="series2", r=1.6)
