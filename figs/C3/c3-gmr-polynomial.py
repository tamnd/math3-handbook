"""C3, Chapter 11, fig:gmr-polynomial. The GMRES residual polynomials p_2, p_4 and p_8 for the diagonal matrix A
with the 40 eigenvalues linspace(1, 4, 40) and b with all entries 1/sqrt(40). For a diagonal A the residual is
p_k(A) b, so p_k solves a weighted least squares problem on the eigenvalues; the program writes p_k(x) = 1 - x q(x)
with q in the Chebyshev basis of [1, 4], checks that ||p_k(A) b|| equals the GMRES residual to 1e-12, that the
roots of p_k lie in [1, 4], and that max |p_k| on the eigenvalues is 0.32, 0.048 and 5.01e-4."""

import math

import numpy as np

from _arn import cheb, ylog_axes
from _gmr import gmres
from mhb.figlib import WIDE, figure

LAM = np.linspace(1, 4, 40)
B = np.ones(40) / math.sqrt(40)
RES, _ = gmres(lambda x: LAM * x, B, 40, 40, 1e-14)
KS = (2, 4, 8)


def poly(k):
    def t(x):
        return (2 * x - 5) / 3
    M = np.array([[x * cheb(j, t(x)) for j in range(k)] for x in LAM]) * B[:, None]
    a = np.linalg.lstsq(M, B, rcond=None)[0]
    return lambda x: 1 - x * sum(a[j] * cheb(j, t(x)) for j in range(k))


P = {k: poly(k) for k in KS}
for k in KS:
    assert abs(np.linalg.norm([P[k](x) * w for x, w in zip(LAM, B)]) - RES[k]) < 1e-12
TOP = [max(abs(P[k](x)) for x in LAM) for k in KS]
assert abs(TOP[0] - 0.316) < 1e-3 and abs(TOP[1] - 0.048) < 1e-3 and abs(TOP[2] - 5.0e-4) < 1e-5
XS = np.linspace(0, 4.6, 2301)


def roots(p):
    out = []
    for x0, x1 in zip(XS[:-1], XS[1:]):
        if p(x0) * p(x1) < 0:
            for _ in range(60):
                xm = (x0 + x1) / 2
                x0, x1 = (xm, x1) if p(x0) * p(xm) > 0 else (x0, xm)
            out.append((x0 + x1) / 2)
    return out


ROOTS = {k: roots(P[k]) for k in KS}
assert all(len(ROOTS[k]) == k and 1 < min(ROOTS[k]) and max(ROOTS[k]) < 4 for k in KS)

ALT = ("A plot of |p_k(x)| on a log scale from 10^{-6} to 1 against x from 0 to 4.6, for k = 2, 4 and 8, with the 40 "
       "eigenvalues as dots on the x axis between 1 and 4. Each curve starts at 1 at x = 0, drops into the interval "
       "[1, 4], where it oscillates below 0.32, 0.048 and 5.1 times 10^{-4} with k dips to zero at its roots, and "
       "rises again to the right of 4.")


@figure("c3-gmr-polynomial", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def polynomial(c):
    ylog_axes(c, 0, 4.7, -6, 0.4, "x", "", [0, 1, 2, 3, 4], [-6, -4, -2, 0], over=0.2)
    for k, col, dash in ((2, "muted", "solid"), (4, "ink", "dashed"), (8, "accent", "solid")):
        pts = sorted([(x, max(math.log10(max(abs(P[k](x)), 1e-30)), -6)) for x in XS] +
                     [(r, -6) for r in ROOTS[k]])
        c.polyline([(x, min(y, 0.4)) for x, y in pts], color=col, width=0.8, dash=dash)
        x = 2.6
        c.label((x, math.log10(abs(P[k](x)))), f"k = {k}", pos="above", size="footnotesize", color=col, gap=3)
    for x in LAM:
        c.point((x, -6), r=0.8, color="ink")
