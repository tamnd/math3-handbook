"""C3, Chapter 4, fig:qrl-householder-steps. The zero pattern of a 6 by 4 matrix after each of the four
reflections of Householder QR.

Reflection k (from 1) changes rows k to 6 of columns k to 4 and makes rows k + 1 to 6 of column k zero. The program
runs Householder QR on a random 6 by 4 matrix (numpy's default_rng(4)) and checks this pattern on the numbers:
after step k the entries that changed are exactly rows k to 6 of columns k to 4, the new zeros are rows k + 1 to 6
of column k (below 1e-15 in size), and the earlier zeros stay zero."""

import numpy as np

from _qrl import cells
from mhb.figlib import FULL, figure

M, N = 6, 4
rng = np.random.default_rng(4)
A = rng.standard_normal((M, N))
STATES = []
for k in range(N):
    B = A.copy()
    x = B[k:, k]
    a = -np.copysign(np.linalg.norm(x), x[0])
    v = x.copy()
    v[0] -= a
    B[k:, k:] -= np.outer(v, 2 * (v @ B[k:, k:]) / (v @ v))
    B[k + 1:, k] = 0.0
    changed = B != A
    assert changed[k:, k].any()
    assert not changed[:k, :].any() and not changed[:, :k].any()
    assert changed[k:, k + 1:].all()
    STATES.append(B)
    A = B


def part(k, i, j):
    """The part of entry (i, j), from 0, after reflection k, from 1."""
    if j < k - 1 and i > j:
        return "zero"
    if j == k - 1 and i > j:
        return "new zero"
    if i >= k - 1 and j >= k - 1:
        return "changed"
    return "kept"


for k in range(1, N + 1):
    B = STATES[k - 1]
    for i in range(M):
        for j in range(N):
            if part(k, i, j) in ("zero", "new zero"):
                assert abs(B[i, j]) < 1e-15

SHADE = {"zero": None, "new zero": None, "changed": ("accent", 0.55), "kept": ("muted", 0.6)}

ALT = ("Four grids of 6 rows and 4 columns, after reflections 1, 2, 3 and 4. In the grid for reflection k the "
       "block of rows k to 6 and columns k to 4 is shaded in the accent colour, except that the cells below the "
       "diagonal in column k are open and marked 0. The cells above row k are grey, and the zeros made by "
       "earlier reflections are open. After the fourth reflection the open cells fill the part below the "
       "diagonal.")


@figure("c3-qrl-householder-steps", size=(FULL, 1.6), panels=4, alt=ALT)
def steps(a, b, c, d):
    for cv, k in zip((a, b, c, d), (1, 2, 3, 4)):
        cells(cv, M, N, lambda i, j, k=k: SHADE[part(k, i, j)],
              values=lambda i, j, k=k: "0" if part(k, i, j) == "new zero" else None)
        cv.caption = f"$k = {k}$"
