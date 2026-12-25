"""C3, Chapter 10, fig:arn-orthogonality. Plain Lanczos in floating point for A = diag(1, ..., 100) from the
vector of ones, for k = 10, ..., 80: the residual beta_k |s_{k1}| of the largest Ritz pair (theta_1, y_1), the
component |y_1^T v_{k+1}| of the next Lanczos vector along y_1, and the loss of orthogonality
max_{i <= k} |v_i^T v_{k+1}|. With full reorthogonalization the loss stays below 1e-15.

The program checks Paige's relation: the product of the residual and the component stays between 1e-16 and
6e-16 for every k, so the component grows as the Ritz pair converges. The loss of orthogonality passes 1e-8 at
k = 62 and 1e-2 at k = 78."""

import math

import numpy as np

from _arn import diag_op, lanczos, tridiag, ylog_axes
from mhb.figlib import WIDE, figure

D = np.arange(1, 101.0)
KMAX = 80
ALPHA, BETA, V = lanczos(diag_op(D), np.ones(100), KMAX)
_, _, VF = lanczos(diag_op(D), np.ones(100), KMAX, full=True)
KS = range(10, KMAX + 1)
RES, COMP, LOSS, FULL = {}, {}, {}, {}
for k in KS:
    th, S = np.linalg.eigh(tridiag(ALPHA, BETA, k))
    RES[k] = BETA[k - 1] * abs(S[-1, -1])
    COMP[k] = abs((V[:, :k] @ S[:, -1]) @ V[:, k])
    LOSS[k] = float(np.max(np.abs(V[:, :k].T @ V[:, k])))
    FULL[k] = float(np.max(np.abs(VF[:, :k].T @ VF[:, k])))
assert all(1e-16 <= RES[k] * COMP[k] <= 6e-16 for k in KS)
assert all(FULL[k] < 1e-15 for k in KS)
assert min(k for k in KS if LOSS[k] > 1e-8) == 62 and min(k for k in KS if LOSS[k] > 1e-2) == 78

ALT = ("A plot on a log scale against k from 10 to 80. The residual of the largest Ritz pair falls from about 2 to "
       "below 10^{-14}. The component of the new Lanczos vector along the Ritz vector rises from 10^{-16} to about "
       "0.15, as a mirror image of the residual, and the loss of orthogonality follows it closely. A flat dashed "
       "line near 10^{-16} shows the loss with full reorthogonalization.")


@figure("c3-arn-orthogonality", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def orthogonality(c):
    ylog_axes(c, 10, 81, -16.5, 1, "k", "", [10, 30, 50, 70, 80], [-16, -12, -8, -4, 0], over=0.4)
    L = math.log10
    c.polyline([(k, L(RES[k])) for k in KS], color="ink", width=0.9)
    c.polyline([(k, L(COMP[k])) for k in KS], color="accent", width=1.1)
    c.polyline([(k, L(LOSS[k])) for k in KS], color="accent", width=0.6, dash="dashed")
    c.polyline([(k, L(FULL[k])) for k in KS], color="muted", width=0.6, dash="dashed")
    c.label((30, L(RES[30])), r"\beta_k |s_{k1}|", pos="above right", size="footnotesize", gap=3)
    c.label((40, L(COMP[40])), r"|y_1^T v_{k+1}|", pos="above left", size="footnotesize", color="accent", gap=4)
    c.label((70, L(FULL[70])), r"\text{full reorthogonalization}", pos="above", size="footnotesize",
            color="muted", gap=3)
