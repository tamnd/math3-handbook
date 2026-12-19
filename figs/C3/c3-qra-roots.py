"""C3, Chapter 7, fig:qra-roots. The roots of Wilkinson's polynomial p(x), the product of x - k for k = 1 to 20, from
the coefficients rounded to double precision, as the eigenvalues of the balanced companion matrix (hqr.Roots: Balance,
then Francis). The plot shows the error |r_k - k| of the computed root next to k, and the estimate kappa_k u k,
where kappa_k = sum_j |c_j| k^j / (k |p'(k)|) is the relative condition number of the root k under relative changes
of the coefficients, computed exactly. The program checks that all computed roots are real, that the largest
error is 0.21 at the root 16 (0.20 at 15), that the roots 1 to 4 are correct to 1e-7 and the root 1 to below
1e-12, that kappa_15 is about 5e13, and that every error is at most 16 times the estimate."""

import math
from fractions import Fraction

import numpy as np

from _c3 import U, logaxes
from _qra import balance, companion, francis, schur_eigs
from mhb.figlib import WIDE, figure

P = [Fraction(1)]
for k in range(1, 21):
    q = [Fraction(0)] * (len(P) + 1)
    for i, a in enumerate(P):
        q[i] += a
        q[i + 1] -= k * a
    P = q
C = [float(x) for x in P[::-1]]
T, STEPS = francis(balance(companion(C[:-1])))
R = schur_eigs(T)
assert np.all(R.imag == 0)
R = np.sort(R.real)
ERR = np.abs(R - np.arange(1, 21))
assert int(np.argmax(ERR)) == 15 and 0.205 < ERR.max() < 0.21 and 0.195 < ERR[14] < 0.205 and ERR[:4].max() < 1e-7
assert 1e-14 < ERR[0] < 1e-12 and 1e-3 < ERR[19] < 3e-3
CO = P[::-1]
KAP = []
for k in range(1, 21):
    dp = sum(j * CO[j] * Fraction(k) ** (j - 1) for j in range(1, 21))
    KAP.append(float(sum(abs(CO[j]) * Fraction(k) ** j for j in range(21)) / abs(dp) / k))
EST = np.array([kap * U * k for k, kap in zip(range(1, 21), KAP)])
assert 4.5e13 < KAP[14] < 5.5e13
assert 15 < (ERR / EST).max() < 16
FLOOR = -16

ALT = ("A log plot against k from 1 to 20. Accent dots give the error of the computed root next to k. They rise "
       "from below 10 to the -12 at k = 1 to about 0.2 at k = 15 and 16, and fall to about 10 to the -3 at k = "
       "20. A dashed black line, the condition number times the unit roundoff, rises and falls in the same way, "
       "close to the dots and mostly a little below them.")


@figure("c3-qra-roots", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def roots(c):
    logaxes(c, 0, 21, FLOOR, 0.5, xlabel="k", ylabel=r"\lvert r_k - k \rvert", xticks=[1, 5, 10, 15, 20],
            yticks=[-16, -12, -8, -4, 0], xlog=False, xticklabels=["1", "5", "10", "15", "20"])
    c.polyline([(k, math.log10(e)) for k, e in zip(range(1, 21), EST)], color="ink", width=0.7, dash="dashed")
    for k, e in zip(range(1, 21), ERR):
        c.point((k, max(math.log10(e), FLOOR) if e > 0 else FLOOR), r=1.5, color="accent")
    c.label((20.5, math.log10(EST[-1])), r"\kappa_k u k", pos="below left", size="footnotesize", gap=2)
