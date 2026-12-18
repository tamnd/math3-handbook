"""C3, Chapter 10, fig:arn-gauss. Lanczos as Gauss quadrature. The spectral measure of A = diag(1, ..., 20) and the
unit vector v with equal entries puts the weight 1/20 at each point 1, ..., 20. Five Lanczos steps give the nodes
theta_i (the eigenvalues of T_5) and the weights s_{1i}^2 (the squares of the first entries of its unit
eigenvectors).

The program checks that the nodes are 1.5091, 5.1774, 10.5, 15.8226 and 19.4909, that the weights are 0.1227,
0.2368, 0.2811, 0.2368 and 0.1227 with sum 1, that the rule gives v^T A^j v to rounding for j = 0, ..., 9, and that
at j = 10 its relative error is 1.05e-5."""

import numpy as np

from _arn import diag_op, lanczos, tridiag
from mhb.figlib import WIDE, figure

D = np.arange(1, 21.0)
ALPHA, BETA, _ = lanczos(diag_op(D), np.ones(20), 5)
TH, S = np.linalg.eigh(tridiag(ALPHA, BETA))
W = S[0] ** 2
assert [round(t, 4) for t in TH] == [1.5091, 5.1774, 10.5, 15.8226, 19.4909]
assert [round(w, 4) for w in W] == [0.1227, 0.2368, 0.2811, 0.2368, 0.1227] and abs(W.sum() - 1) < 1e-14
REL = [abs((W * TH**j).sum() - (D**j).mean()) / (D**j).mean() for j in range(11)]
assert all(r < 1e-14 for r in REL[:10]) and f"{REL[10]:.2e}" == "1.05e-05"

ALT = ("Twenty short thin stems of height 0.05 at t = 1 to 20, and five tall thick stems at 1.51, 5.18, 10.5, "
       "15.82 and 19.49 with heights 0.12, 0.24, 0.28, 0.24 and 0.12, symmetric about 10.5.")


@figure("c3-arn-gauss", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def gauss(c):
    # the weights times 100 as the units of y
    c.axes(0, 21, 0, 30, xlabel="t", ylabel="", xticks=[1, 5, 10, 15, 20], yticks=[5, 10, 20],
           yticklabels=["0.05", "0.1", "0.2"], origin=(0, 0), zero="", grid=False, over=0.6)
    for x in D:
        c.segment((x, 0), (x, 5), color="muted", width=0.8)
        c.point((x, 5), r=1.0, color="muted")
    for t, w in zip(TH, W):
        c.segment((t, 0), (t, 100 * w), color="accent", width=1.6)
        c.point((t, 100 * w), r=1.8, color="accent")
    c.label((TH[2], 100 * W[2]), r"\theta_i,\ s_{1i}^2", pos="right", size="footnotesize", color="accent", gap=4)
    c.label((7.6, 5), r"\lambda_i,\ (u_i^T v)^2", pos="above", size="footnotesize", color="muted", gap=6)
