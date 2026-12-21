"""D4, Chapter 10, fig:dsc-hadamard. The Sylvester matrix of order 16 and the sets of its +1 entries.

The Sylvester matrices are H_1 = (1) and H_2k = (H_k H_k; H_k -H_k). The program builds H_16 and checks that H^T H =
16 I and that its first column is all ones. Row i gives the set S_i = {j : H_ij = 1}; the first set has 16 points and
the other 15 have 8. A cell is shaded when H_ij = 1. The program finds the discrepancy of the 16 sets by a search of
all 2^16 colorings, in the order of c = 0, ..., 65535 with bit j = 1 for x_j = +1, as ExactDisc in
examples/D4/discrepancy does, and draws the first coloring that attains it above the columns, with the set sums at
the right. It checks that the discrepancy is 2 and that every set sum of that coloring is -2 or 2. The 2 equals
sqrt(16)/2, the lower bound of thm:dsc-hadamard-lower.
"""

import numpy as np

from mhb.figlib import FULL, figure

H = np.array([[1]])
for _ in range(4):
    H = np.block([[H, H], [H, -H]])
N = 16
assert (H.T @ H == N * np.eye(N, dtype=int)).all() and (H[:, 0] == 1).all()
A = (H == 1).astype(int)
assert A[0].sum() == 16 and all(A[i].sum() == 8 for i in range(1, N))
C = np.arange(1 << N)
X = ((C[:, None] >> np.arange(N)) & 1) * 2 - 1
D = np.abs(X @ A.T).max(axis=1)
DISC = int(D.min())
BEST = X[int(np.argmin(D))]
SUMS = A @ BEST
assert DISC == 2 and DISC == np.sqrt(N) / 2 and (np.abs(SUMS) == 2).all()

ALT = ("A 16 by 16 grid of cells, some shaded. The first row and the first column are fully shaded, and every other "
       "row has 8 shaded cells in a regular pattern of blocks. A row of plus and minus signs above the grid gives "
       "a coloring, and the set sums at the right of the rows are each -2 or 2.")


@figure("d4-dsc-hadamard", size=(FULL, 3.2), alt=ALT)
def hadamard(c):
    for i in range(N):
        for j in range(N):
            pts = [(j, -i), (j + 1, -i), (j + 1, -i - 1), (j, -i - 1)]
            if A[i, j]:
                c.region(pts, color="accent", k=0.55, edge="muted", width=0.4)
            else:
                c.polygon(pts, color="light", width=0.4)
    for j, v in enumerate(BEST):
        c.label((j + 0.5, 0.5), "+" if v > 0 else "-", pos="center", size="scriptsize")
    for i, s in enumerate(SUMS):
        c.label((N + 1.0, -i - 0.5), str(int(s)), pos="center", size="scriptsize")
    c.label((N + 1.0, 0.5), r"\chi(S_i)", pos="center", size="scriptsize")
