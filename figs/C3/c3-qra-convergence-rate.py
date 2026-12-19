"""C3, Chapter 7, fig:qra-convergence-rate. The QR iteration with the Rayleigh shift mu = h_66 on two upper
Hessenberg matrices of order 6. The first is the Hessenberg form of V diag(1, 2, 3, 4, 5, 6) V^-1 with
V = I + 0.3 lcg_matrix(6, 3), which is not symmetric and has real eigenvalues. The second is the tridiagonal form
of S + S^T with S = lcg_matrix(6, 4). The program checks that log|h_65| roughly doubles at each step for the first
matrix (quadratic convergence, thm:qra-rayleigh-quadratic) and roughly triples for the second (cubic), with the
values 7.1e-3, 8.9e-6, 1.6e-11, 4.3e-23 and 9.7e-2, 8.7e-4, 2.2e-9, 6.3e-26 quoted in the text and the
rounded exponents quoted in the ALT."""

import math

import numpy as np

from _c3 import logaxes
from _qra import hessenberg, lcg_matrix, qr_iterate, rayleigh
from mhb.figlib import WIDE, figure

V = np.eye(6) + 0.3 * lcg_matrix(6, 3)
H1, _ = hessenberg(V @ np.diag([1, 2, 3, 4, 5, 6.0]) @ np.linalg.inv(V))
S = lcg_matrix(6, 4)
H2, _ = hessenberg(S + S.T)
assert np.allclose(np.triu(H2, 2), 0, atol=1e-14)
NS, _ = qr_iterate(H1, rayleigh, 5)
SY, _ = qr_iterate(H2, rayleigh, 5)
LN, LS = [math.log10(v) for v in NS], [math.log10(v) for v in SY]
assert [f"{v:.1e}" for v in NS[:4]] == ["7.1e-03", "8.9e-06", "1.6e-11", "4.3e-23"]
assert [f"{v:.1e}" for v in SY[:4]] == ["9.7e-02", "8.7e-04", "2.2e-09", "6.3e-26"]
assert [round(v) for v in LN] == [-2, -5, -11, -22, -45]
assert [round(v) for v in LS] == [-1, -3, -9, -25, -66]
assert all(1.9 < b / a < 2.4 for a, b in zip(LN, LN[1:]))
assert all(2.5 < b / a < 3.1 for a, b in zip(LS, LS[1:]))

ALT = ("A log plot of the size of the last subdiagonal entry against the step from 1 to 5, from 1 down to 10 to "
       "the -70. The black line for the nonsymmetric matrix passes 10 to the -2, -5, -11, -22 and -45: the "
       "exponent about doubles at each step. The accent line for the symmetric matrix passes 10 to the -1, -3, -9, "
       "-25 and -66: the exponent about triples.")


@figure("c3-qra-convergence-rate", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def rate(c):
    logaxes(c, 0.5, 5.5, -70, 1, xlabel=r"\text{step}", ylabel=r"\lvert h_{65} \rvert",
            xticks=[1, 2, 3, 4, 5], yticks=[-70, -60, -50, -40, -30, -20, -10, 0], xlog=False,
            xticklabels=["1", "2", "3", "4", "5"])
    for ys, col, name, pos in ((LN, "ink", r"\text{nonsymmetric}", "above right"),
                               (LS, "accent", r"\text{symmetric}", "below left")):
        pts = list(zip(range(1, 6), ys))
        c.polyline(pts, color=col, width=1.0)
        for p in pts:
            c.point(p, r=1.4, color=col)
        c.label(pts[3], name, pos=pos, size="footnotesize", gap=3)
