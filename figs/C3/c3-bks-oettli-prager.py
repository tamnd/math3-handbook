"""C3, Chapter 2, fig:bks-oettli-prager. Normwise and componentwise backward errors of Gaussian elimination.

For e = 10^-k, k = 0 to 14, the matrix is A = [1 1 1/2; 1 e e; 1/2 e 2e] and the solution is x = (e, 1, 1), with
b = Ax computed in double. The program solves Ax = b by Gaussian elimination with partial pivoting (the Python copy
of mat.Factor and Solve), does one step of iterative refinement in working precision, and computes the backward
errors eta (Rigal and Gaches, inf-norm) and omega (Oettli and Prager) with the copies of the programs of
examples/C3/fpa. It checks that eta stays below u, that omega of elimination is above 0.05 u/e for k = 3 to 9,
and that omega after refinement is at most 2u for k up to 8. A backward error 0 is drawn on the bottom line."""

import math

from _c3 import U, backward_errors, logaxes, lu_factor, lu_solve, matvec
from mhb.figlib import WIDE, figure

KS = list(range(15))
ETA, OM, OM1 = [], [], []
for k in KS:
    e = 10.0 ** -k
    A = [[1.0, 1.0, 0.5], [1.0, e, e], [0.5, e, 2 * e]]
    b = matvec(A, [e, 1.0, 1.0])
    F, p = lu_factor(A)
    y = lu_solve(F, p, b)
    r = [bi - v for bi, v in zip(b, matvec(A, y))]
    y1 = [a + d for a, d in zip(y, lu_solve(F, p, r))]
    eta, om = backward_errors(A, y, b)
    ETA.append(eta)
    OM.append(om)
    OM1.append(backward_errors(A, y1, b)[1])
for k, eta, om, om1 in zip(KS, ETA, OM, OM1):
    assert eta <= U, (k, eta / U)
    assert not 3 <= k <= 9 or om > 0.05 * U * 10 ** k, (k, om / U)
    assert k > 8 or om1 <= 2 * U, (k, om1 / U)
FLOOR = -18

ALT = ("A plot on scales of powers of ten of three backward errors against the parameter e, from 1 on the left to "
       "10^-14 on the right. The componentwise backward error of Gaussian elimination (accent dots) rises below the "
       "dashed line u/e from about 10^-16 to about 4 times 10^-4. The normwise backward error (grey circles) stays "
       "at or below u. The componentwise backward error after one step of refinement (black squares) stays near u "
       "down to e = 10^-8 and then rises.")


def L(v):
    return max(math.log10(v), FLOOR) if v > 0 else FLOOR


@figure("c3-bks-oettli-prager", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def oettli_prager(c):
    logaxes(c, 0, 14.3, FLOOR, -2, xlabel="e", ylabel=r"\eta, \omega", xticks=[0, 2, 4, 6, 8, 10, 12, 14],
            xticklabels=["1"] + [rf"10^{{-{k}}}" for k in range(2, 15, 2)], yticks=[-18, -14, -10, -6, -2])
    c.curve([(k, math.log10(U * 10 ** k)) for k in KS], color="accent", width=0.6, dash="dashed")
    c.curve([(0, math.log10(U)), (14, math.log10(U))], color="muted", width=0.5, dash="dotted")
    for k, eta, om, om1 in zip(KS, ETA, OM, OM1):
        c.point((k, L(om)), r=1.7, color="accent")
        c.point((k, L(eta)), r=2.0, color="muted", hollow=True)
        c.polygon([(k - 0.1, L(om1) - 0.25), (k + 0.1, L(om1) - 0.25), (k + 0.1, L(om1) + 0.25),
                   (k - 0.1, L(om1) + 0.25)], fill="ink", color="ink", width=0.3)
    c.label((11, math.log10(U * 1e11)), r"u/e", pos="above left", size="footnotesize", color="accent", gap=4)
    c.label((0.2, math.log10(U)), r"u", pos="above", size="footnotesize", gap=3)
    c.text((4.5, L(OM[5])), r"$\omega$, elimination", pos="above left", size="footnotesize", color="accent", gap=5)
    c.text((10.6, -15.2), r"$\eta$, elimination", pos="right", size="footnotesize", color="muted")
    c.text((10.2, L(OM1[10])), r"$\omega$, one refinement", pos="right", size="footnotesize", gap=4)
