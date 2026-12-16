"""C1, Chapter 7, fig:dls-elimination-steps. The pattern of a 5 x 5 matrix after each step of elimination with
partial pivoting. The program runs the elimination on a random matrix and records which entries are zero and which
entries each step changed; it checks that step k makes zeros exactly in column k below the pivot and changes
exactly the (5 - k) x (5 - k) block to the lower right."""

import numpy as np

from _dls import grid
from mhb.figlib import FULL, figure

N = 5
rng = np.random.default_rng(3)
a = rng.standard_normal((N, N))
PATTERNS = []
for k in range(N - 1):
    r = k + int(np.argmax(np.abs(a[k:, k])))
    a[[k, r]] = a[[r, k]]
    old = a.copy()
    l = a[k + 1:, k] / a[k, k]
    a[k + 1:, k + 1:] -= np.outer(l, a[k, k + 1:])
    a[k + 1:, k] = 0.0
    changed = (a != old)
    assert changed[k + 1:, k + 1:].all() and not changed[: k + 1, :].any() and not changed[:, :k].any()
    zeros = np.tril(np.ones((N, N), bool), -1) & (np.arange(N)[None, :] <= k)
    assert ((a == 0) == zeros).all()
    pat = [[0 if a[i, j] == 0 else (2 if changed[i, j] and j > k else 1) for j in range(N)] for i in range(N)]
    PATTERNS.append(pat)

ALT = ("Four 5 by 5 grids of squares, one for each step of elimination. After step 1 the first column below the "
       "diagonal is empty and the 4 by 4 block to the lower right is in the accent colour. Each later step empties "
       "one more column below the diagonal and colours a smaller block, until after step 4 the grid is upper "
       "triangular.")


@figure("c1-dls-elimination-steps", size=(FULL, 1.5), panels=4, alt=ALT)
def steps(*cs):
    for k, c in enumerate(cs):
        grid(c, PATTERNS[k])
        c.caption = f"after step {k + 1}"
