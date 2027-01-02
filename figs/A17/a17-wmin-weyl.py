"""A17, Chapter 2, fig:wmin-weyl. The index triangles of Weyl's inequalities for n = 4.

The grid holds the pairs (i, j) with 1 <= i, j <= 4. A filled dot marks a pair with i + j - 1 <= 4: it gives the
upper bound lambda_{i+j-1}(C) <= lambda_i(A) + lambda_j(B), and its number i + j - 1 stands on its left. A
ring marks a pair with i + j >= 5: it gives the lower bound lambda_{i+j-4}(C) >= lambda_i(A) + lambda_j(B), and its
number i + j - 4 stands on its right. The method: the program checks both families of inequalities with
these indices on 200 random real symmetric 4 by 4 pairs, and counts 10 dots and 10 rings.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 4
rng = np.random.default_rng(7)
UP = [(i, j) for i in range(1, N + 1) for j in range(1, N + 1) if i + j - 1 <= N]
LOW = [(i, j) for i in range(1, N + 1) for j in range(1, N + 1) if i + j >= N + 1]
assert len(UP) == 10 and len(LOW) == 10
for _ in range(200):
    X, Y = rng.standard_normal((2, N, N))
    A, B = X + X.T, Y + Y.T
    la, lb, lc = (np.sort(np.linalg.eigvalsh(M))[::-1] for M in (A, B, A + B))
    for i, j in UP:
        assert lc[i + j - 2] <= la[i - 1] + lb[j - 1] + 1e-9
    for i, j in LOW:
        assert lc[i + j - N - 1] >= la[i - 1] + lb[j - 1] - 1e-9

ALT = ("A 4 by 4 grid of points with i across and j up. The ten points below and on the diagonal i + j = 5 are "
       "filled dots with the number i + j - 1. The ten points on and above that diagonal are rings with the number "
       "i + j - 4. The four points on the diagonal carry both a dot and a ring, with the numbers 4 and 1.")


@figure("a17-wmin-weyl", size=(FULL, 2.6), alt=ALT)
def weyl(cv):
    cv.axes(0, 4.4, 0, 4.4, xlabel="i", ylabel="j", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], zero="")
    for i, j in LOW:
        cv.point((i, j), color="ink", hollow=True, r=4.2)
        cv.label((i, j), str(i + j - N), pos="right", size="scriptsize", gap=6)
    for i, j in UP:
        cv.point((i, j), color="accent", r=2.2)
        cv.label((i, j), str(i + j - 1), pos="left", size="scriptsize", color="accent", gap=6)
