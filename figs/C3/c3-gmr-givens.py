"""C3, Chapter 11, fig:gmr-givens. The least squares problem min ||beta e_1 - H~_4 y|| of step 4 of GMRES and the
rotations of prop:gmr-givens-residual. The matrix B of order 10 has the entries of lcg(100), row by row, and the
start vector is lcg(10, 2), as in fig:arn-arnoldi-shape.

(a) H~_4 and beta e_1. (b) After G_1, G_2, G_3, the first three columns are upper triangular; the last column still
has h_{5,4} in row 5, and the right side is (g_1, g_2, g_3, gamma_4, 0). (c) After G_4, the matrix is R_4 over a
zero row and the right side is (g_1, ..., g_4, gamma_5). The program checks these patterns and that |gamma_5| is the
smallest residual of the least squares problem."""

import math

import numpy as np

from _arn import arnoldi, lcg
from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

K = 4
B = lcg(100).reshape(10, 10)
V, H = arnoldi(lambda x: B @ x, lcg(10, 2), K)
BETA = np.linalg.norm(lcg(10, 2))
STAGES = []
M, g = H[:K + 1, :K].copy(), np.zeros(K + 1)
g[0] = BETA
STAGES.append((M.copy(), g.copy()))
for j in range(K):
    rr = math.hypot(M[j, j], M[j + 1, j])
    c, s = M[j, j] / rr, M[j + 1, j] / rr
    G = np.array([[c, s], [-s, c]])
    M[j:j + 2, :] = G @ M[j:j + 2, :]
    g[j:j + 2] = G @ g[j:j + 2]
    if j == K - 2:
        STAGES.append((M.copy(), g.copy()))
STAGES.append((M.copy(), g.copy()))
NZ = [[[abs(S[0][i, j]) > 1e-12 for j in range(K)] + [abs(S[1][i]) > 1e-12] for i in range(K + 1)] for S in STAGES]
assert all(NZ[0][i][j] == (i <= j + 1) for i in range(K + 1) for j in range(K))
assert all(NZ[1][i][j] == (i <= j or j == K - 1) for i in range(K + 1) for j in range(K))
assert all(NZ[2][i][j] == (i <= j) for i in range(K + 1) for j in range(K))
assert [NZ[1][i][K] for i in range(K + 1)] == [True] * K + [False] and all(NZ[2][i][K] for i in range(K + 1))
_, LS, _, _ = np.linalg.lstsq(H[:K + 1, :K], BETA * np.eye(K + 1)[0], rcond=None)
assert abs(math.sqrt(LS[0]) - abs(STAGES[2][1][K])) < 1e-12

ALT = ("Three stages of a 5 by 4 matrix beside a column of 5 entries, with arrows between them labelled G_1, G_2, "
       "G_3 and G_4. Shaded cells are nonzero. (a) The Hessenberg matrix H~_4, shaded on and above the first "
       "subdiagonal, and beta e_1 with one shaded entry on top. (b) The first three columns are upper triangular, "
       "the last column is shaded in all five rows, and rows 4 and 5 are outlined; the right side is shaded in its "
       "first four entries. (c) An upper triangular R_4 above a white last row, and a right side shaded in all five "
       "entries, the last one gamma_5.")


def stage(c, x0, nz, outline=False):
    for i in range(K + 1):
        for j in range(K + 1):
            x = x0 + j + (0.6 if j == K else 0)
            y = K + 1 - i
            c.polygon([(x, y - 1), (x + 1, y - 1), (x + 1, y), (x, y)],
                      fill=tint("accent", 0.45) if nz[i][j] else None, color="muted", width=0.3)
    c.polygon([(x0, 0), (x0 + K, 0), (x0 + K, K + 1), (x0, K + 1)], color="ink", width=0.5)
    c.polygon([(x0 + K + 0.6, 0), (x0 + K + 1.6, 0), (x0 + K + 1.6, K + 1), (x0 + K + 0.6, K + 1)], color="ink",
              width=0.5)
    if outline:
        c.polygon([(x0 - 0.15, -0.15), (x0 + K + 1.75, -0.15), (x0 + K + 1.75, 2.15), (x0 - 0.15, 2.15)],
                  color="ink", width=0.9, dash="dashed")


@figure("c3-gmr-givens", size=(WIDE, 1.5), alt=ALT)
def givens(c):
    xs = (0, 10, 20)
    for x0, nz, out in zip(xs, NZ, (False, True, False)):
        stage(c, x0, nz, out)
    c.label((2, 0), r"\tilde H_4", pos="below", size="small", gap=4)
    c.label((5.1, 0), r"\beta e_1", pos="below", size="small", gap=4)
    c.label((xs[2] + 2, 0), "R_4", pos="below", size="small", gap=4)
    c.label((xs[2] + 5.1, 0.5), r"\gamma_5", pos="right", size="footnotesize", gap=7)
    c.arrow((6.1, 2.5), (9.5, 2.5), label="G_1, G_2, G_3", pos="above", at=0.5)
    c.arrow((16.1, 2.5), (19.5, 2.5), label="G_4", pos="above", at=0.5)
