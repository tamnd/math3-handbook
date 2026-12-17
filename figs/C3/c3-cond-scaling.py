"""C3, Chapter 1, fig:cond-scaling. Scaling the rows of a matrix changes kappa_inf but not Skeel's cond.

B is the fixed matrix [4 1 0 1; 1 4 1 0; 0 1 4 1; 1 0 2 5], and A_k = D_k B with D_k = diag(10^k, 1, 1, 1),
so that the first row is 10^k times larger. For k = 0 to 10 the program computes kappa_inf(A_k), cond(A_k) and
kappa_inf of the equilibrated matrix with the Python copies of KappaInf, Skeel and Equilibrate. It checks that
cond(A_k) and the equilibrated kappa_inf do not change with k (to 10^-9), that they agree with each other
(thm:cond-bauer-scaling) and equal 101/29, and that kappa_inf(A_k) grows like 10^k, from kappa_inf(A_0) = 4 to
kappa_inf(A_10) = 2.77 10^10."""

import math

from _c3 import equilibrate, kappa_inf, logaxes, skeel
from mhb.figlib import WIDE, figure

B = [[4.0, 1.0, 0.0, 1.0], [1.0, 4.0, 1.0, 0.0], [0.0, 1.0, 4.0, 1.0], [1.0, 0.0, 2.0, 5.0]]
KS = list(range(11))
KAP, COND, EQ = [], [], []
for k in KS:
    A = [[v * 10.0 ** k for v in B[0]]] + [list(r) for r in B[1:]]
    KAP.append(kappa_inf(A))
    COND.append(skeel(A))
    EQ.append(kappa_inf(equilibrate(A)))
for c, e in zip(COND, EQ):
    assert abs(c / COND[0] - 1) < 1e-9 and abs(e / COND[0] - 1) < 1e-9, (c, e)
assert KAP[-1] / KAP[0] > 1e9 and all(k >= COND[0] * (1 - 1e-12) for k in KAP)
assert all(b > a for a, b in zip(KAP[1:], KAP[2:]))
assert KAP[0] == 4 and abs(COND[0] - 101 / 29) < 1e-12 and 2.7e10 < KAP[-1] < 2.8e10, (KAP[0], COND[0], KAP[-1])

ALT = ("A plot on a scale of powers of ten against k from 0 to 10. The condition number kappa infinity of the "
       "scaled matrix (accent dots) rises from 4 at k = 0 on a line of slope 1 to about 2.8 times 10^10. Skeel's "
       "condition number (black line) and kappa infinity of the equilibrated matrix (grey circles) stay on one "
       "flat line at 101/29, about 3.5.")


@figure("c3-cond-scaling", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def scaling(c):
    logaxes(c, 0, 10.5, 0, 11, xlabel="k", xticks=[0, 2, 4, 6, 8, 10], xlog=False, yticks=[0, 2, 4, 6, 8, 10])
    c.curve([(k, math.log10(v)) for k, v in zip(KS, COND)], color="ink", width=0.8)
    for k, v, e in zip(KS, KAP, EQ):
        c.point((k, math.log10(v)), r=1.6, color="accent")
        c.point((k, math.log10(e)), r=2.2, color="muted", hollow=True)
    c.label((7, math.log10(KAP[7])), r"\kappa_\infty(D_k B)", pos="above left", size="footnotesize",
            color="accent", gap=4)
    c.label((7, math.log10(COND[7])), r"\operatorname{cond}(D_k B) = \kappa_\infty(\text{equilibrated})",
            pos="above", size="footnotesize", gap=5)
