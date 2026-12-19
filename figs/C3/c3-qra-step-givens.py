"""C3, Chapter 7, fig:qra-step-givens. One QR step H' = R Q with Q = G_1 G_2 G_3 G_4 G_5 on the 6 by 6 upper
Hessenberg matrix of lcg_matrix(6, 2), as in @thm:nla-qr-step. The rotations G_k^T from the left zero h_{k+1,k}
and give R; the same rotations from the right make R Q upper Hessenberg again. The program checks the zero pattern
of each frame and that H' = Q^T H Q."""

import numpy as np

from _qra import hessenberg, lcg_matrix
from _qrl import cells
from mhb.figlib import FULL, figure

N = 6
H, _ = hessenberg(lcg_matrix(N, 2))
G = []
W = H.copy()
FR = [("$H$", W.copy(), set())]
for k in range(N - 1):
    a, b = W[k, k], W[k + 1, k]
    r = np.hypot(a, b)
    c, s = a / r, b / r
    J = np.array([[c, s], [-s, c]])
    W[[k, k + 1], :] = J @ W[[k, k + 1], :]
    W[k + 1, k] = 0
    G.append(J)
    if k == 0:
        FR.append((r"$G_1^{\mathsf T} H$", W.copy(), {("r", 0), ("r", 1)}))
FR.append(("$R$", W.copy(), set()))
assert np.allclose(np.tril(W, -1), 0)
for k in range(N - 1):
    W[:, [k, k + 1]] = W[:, [k, k + 1]] @ G[k].T
    if k in (0, 1):
        FR.append(("$R G_1$" if k == 0 else "$R G_1 G_2$", W.copy(), {("c", k), ("c", k + 1)}))
FR.append(("$H'$", W.copy(), set()))
Qm = np.eye(N)
for k in range(N - 1):
    P = np.eye(N)
    P[np.ix_([k, k + 1], [k, k + 1])] = G[k].T
    Qm = Qm @ P
assert np.allclose(W, Qm.T @ H @ Qm)
PAT = [lambda i, j: i <= j + 1, lambda i, j: i <= j + 1 and (i, j) != (1, 0), lambda i, j: i <= j,
       lambda i, j: i <= j or (i, j) == (1, 0), lambda i, j: i <= j or (i, j) in ((1, 0), (2, 1)),
       lambda i, j: i <= j + 1]
for (name, F, _), pat in zip(FR, PAT):
    for i in range(N):
        for j in range(N):
            assert (abs(F[i, j]) > 1e-15) == pat(i, j), (name, i, j)


def shade(F, touched):
    def f(i, j):
        if abs(F[i, j]) <= 1e-15:
            return None
        if ("r", i) in touched or ("c", j) in touched:
            return ("accent", 0.55)
        return ("muted", 0.6)
    return f


ALT = ("Six grids of 6 by 6 cells in a row. H is upper Hessenberg. After the first rotation from the left the "
       "accent rows 1 and 2 have lost the entry (2, 1). R is upper triangular. The rotations from the right turn "
       "accent columns 1 and 2 and then 2 and 3, bringing back the entries (2, 1) and (3, 2). The last grid H' "
       "is upper Hessenberg again.")


@figure("c3-qra-step-givens", size=(FULL, 1.25), panels=6, alt=ALT)
def step(*cvs):
    for cv, (name, F, touched) in zip(cvs, FR):
        cells(cv, N, N, shade(F, touched))
        cv.caption = name
