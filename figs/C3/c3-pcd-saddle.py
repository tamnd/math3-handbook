"""C3, Chapter 13, fig:pcd-saddle. The eigenvalues of the saddle point matrix K = [[A, B^T], [B, 0]] with A =
tridiag(-1, 4, -1) of order 20 and b_ij = sin(i j) of size 8 by 20, and of P^-1 K for P = diag(A, B A^-1 B^T), as in
the Go test TestSaddle. The program checks that K has 8 negative and 20 positive eigenvalues in [-2.436, 7.461] with
kappa = 6.137, and that P^-1 K has the eigenvalues (1 - sqrt 5)/2, 1 and (1 + sqrt 5)/2 to 1e-12, with
multiplicities 8, 12 and 8."""

import math

import numpy as np

from _pcd import saddle
from mhb.figlib import WIDE, figure

K, P = saddle(20, 8)
EK = np.linalg.eigvalsh(K)
C = np.linalg.cholesky(P)
Ci = np.linalg.inv(C)
EH = np.linalg.eigvalsh(Ci @ K @ Ci.T)
PHI = (1 + math.sqrt(5)) / 2
assert int(np.sum(EK < 0)) == 8 and [round(EK[0], 3), round(EK[-1], 3)] == [-2.436, 7.461]
assert round(np.abs(EK).max() / np.abs(EK).min(), 3) == 6.137
assert np.allclose(EH, [1 - PHI] * 8 + [1.0] * 12 + [PHI] * 8, rtol=0, atol=1e-12)

ALT = ("Two rows of stems on one line from -3 to 8. The top row has the 28 eigenvalues of K, 8 negative and 20 "
       "positive, spread from -2.4 to 7.5. The bottom row has three stems, at -0.618, 1 and 1.618, of 8, 12 and 8 "
       "eigenvalues.")


@figure("c3-pcd-saddle", size=(WIDE, 1.6), aspect="auto", alt=ALT)
def saddle_fig(c):
    for y, name in ((1.6, "K"), (0.0, r"P^{-1} K")):
        c.path([(-3, y), (8, y)], color="muted", width=0.4)
        c.label((-3, y + 0.35), name, pos="left", size="footnotesize")
    for v in EK:
        c.segment((v, 1.6), (v, 2.3), color="accent", width=0.6)
    for v, mult in ((1 - PHI, 8), (1.0, 12), (PHI, 8)):
        c.segment((v, 0), (v, 0.06 * mult), color="accent", width=1.6)
        c.label((v, 0.06 * mult), str(mult), pos="above", size="footnotesize", color="accent")
    for x in (-2, 0, 2, 4, 6, 8):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=2.6)
