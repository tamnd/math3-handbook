"""C3, Chapter 7, fig:qra-roots. The roots of Wilkinson's polynomial p(x), the product of x - k for k = 1 to 20, from
the coefficients rounded to double precision, as the eigenvalues of the balanced companion matrix (hqr.Roots: Balance,
then Francis). The plot shows the error |r_k - k|, where r_k is the k-th computed root in the order of the real
parts, and the estimate kappa_k u k, where kappa_k = sum_j |c_j| k^j / (k |p'(k)|) is the relative condition number of
the root k under relative changes of the coefficients, computed exactly. The rounding of
the linear algebra library decides whether some neighbouring roots between 11 and 18 come out as complex pairs, so
the program checks only wide bounds: the root 1 is correct to below 1e-11 and the roots 1 to 4 to 1e-6, the largest
error is between 0.2 and 1.5 at a root from 13 to 17, the error at the root 20 is below 0.02, kappa_15 is about 5e13,
and every error is at most 50 times the estimate."""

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
R = R[np.argsort(R.real, kind="stable")]
ERR = np.abs(R - np.arange(1, 21))
assert 12 <= int(np.argmax(ERR)) <= 16 and 0.2 < ERR.max() < 1.5 and ERR[19] < 0.02
assert ERR[0] < 1e-11 and ERR[:4].max() < 1e-6
CO = P[::-1]
KAP = []
for k in range(1, 21):
    dp = sum(j * CO[j] * Fraction(k) ** (j - 1) for j in range(1, 21))
    KAP.append(float(sum(abs(CO[j]) * Fraction(k) ** j for j in range(21)) / abs(dp) / k))
EST = np.array([kap * U * k for k, kap in zip(range(1, 21), KAP)])
assert 4.5e13 < KAP[14] < 5.5e13
assert (ERR / EST).max() < 50
FLOOR = -16

ALT = ("A log plot against k from 1 to 20. Accent dots give the error of the k-th computed root. They rise "
       "from below 10 to the -11 at k = 1 to their largest value, between 0.2 and about 1, near k = 15, and fall "
       "below 0.02 at k = 20. A dashed black line, the condition number times the unit roundoff, rises and falls in "
       "the same way, below most of the dots.")


@figure("c3-qra-roots", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def roots(c):
    logaxes(c, 0, 21, FLOOR, 0.5, xlabel="k", ylabel=r"\lvert r_k - k \rvert", xticks=[1, 5, 10, 15, 20],
            yticks=[-16, -12, -8, -4, 0], xlog=False, xticklabels=["1", "5", "10", "15", "20"])
    c.polyline([(k, math.log10(e)) for k, e in zip(range(1, 21), EST)], color="ink", width=0.7, dash="dashed")
    for k, e in zip(range(1, 21), ERR):
        c.point((k, max(math.log10(e), FLOOR) if e > 0 else FLOOR), r=1.5, color="accent")
    c.label((20.5, math.log10(EST[-1])), r"\kappa_k u k", pos="below left", size="footnotesize", gap=2)
