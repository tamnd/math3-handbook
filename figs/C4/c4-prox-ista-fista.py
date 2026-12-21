"""C4, Chapter 10, fig:prox-ista-fista. ISTA, FISTA and FISTA with restart on a lasso with 200 variables and 50
equations.

The problem is RandomLasso(50, 200, 10, 0.1, 1) of examples/C4/proximal: A has the entries Uniform()/sqrt(50) of the
generator SplitMix64 from the seed 1, x° has 10 entries +1 and -1, b = A x° + 0.01 e, and lambda is 0.1 ||A^T b||_inf.
Then L = ||A||^2 = 2.84047 by the power method, lambda = 0.0600695, and F* = 0.5290037 from 5000 steps of FISTA with
restart. The solution has 25 nonzero entries and ||x*|| = 2.24875. From x_0 = 0 with the step 1/L, the gap F(x_k) - F*
first falls below 10^-6 at k = 602 for ISTA, 139 for FISTA and 80 for FISTA with restart, as in TestLassoCounts. The
program checks these counts and the bounds L ||x*||^2/(2k) of thm:prox-gradient-rate and 2L ||x*||^2/(k + 1)^2 of
thm:prox-fista-rate, and draws them dashed."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

from _c4prox import first_below, fista, ista, random_lasso, squared_norm

A, B, LAM, _ = random_lasso(50, 200, 10, 0.1, 1)
L = squared_norm(A)
X0 = np.zeros(200)
XS, FR, _ = fista(A, B, LAM, X0, L, 5000, True)
FSTAR = FR[-1]
R2 = float(XS @ XS)
K = 700
_, FI = ista(A, B, LAM, X0, L, K)
_, FF, _ = fista(A, B, LAM, X0, L, K)
_, FRS, RESTARTS = fista(A, B, LAM, X0, L, K, True)

assert abs(L - 2.84047) < 1e-5 and abs(LAM - 0.0600695) < 1e-7 and abs(FSTAR - 0.5290037) < 1e-7
assert int(np.sum(np.abs(XS) > 1e-9)) == 25 and abs(math.sqrt(R2) - 2.24875) < 1e-5
assert [first_below(F, FSTAR, 1e-6) for F in (FI, FF, FRS)] == [602, 139, 80]
for k in range(1, K + 1):
    assert FI[k] - FSTAR <= L * R2 / (2 * k) and FF[k] - FSTAR <= 2 * L * R2 / (k + 1) ** 2
assert RESTARTS[0] == 51 and any(FF[k + 1] > FF[k] for k in range(K))

Y0, Y1 = -12.0, 1.0
S = 100.0  # k on the axis is k / S


def gaps(F, stop=True):
    """The points (k / S, log10(F_k - F*)): up to the first gap below 10^Y0, or with the gaps cut at 10^Y0."""
    out = []
    for k, v in enumerate(F):
        if v - FSTAR < 10**Y0 and stop:
            break
        out.append((k / S, math.log10(max(v - FSTAR, 10**Y0))))
    return out


ALT = ("A plot of the gap F(x_k) - F* on a logarithmic scale from 10^-12 to 10 against k from 0 to 700. Two dashed "
       "lines are the bounds of order 1/k and 1/k^2. The ISTA curve falls slowly and crosses the level 10^-6 at k = "
       "602. The FISTA curve falls faster in waves of growing depth and crosses 10^-6 at k = 139. The curve of FISTA "
       "with "
       "restart falls fastest, crosses 10^-6 at k = 80 and reaches 10^-12 near k = 150.")


@figure("c4-prox-ista-fista", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def rates(c):
    c.view(-0.4, 7.6, Y0 - 1.2, Y1 + 0.6)
    c.axes(0, 7, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=0.3,
           xticks=[0, 2, 4, 6], xticklabels=["0", "200", "400", "600"],
           yticks=[-12, -9, -6, -3, 0], yticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"])
    c.segment((0, -6), (7, -6), color="muted", width=0.4, dash="dotted")
    ks = range(1, K + 1)
    c.curve([(k / S, math.log10(L * R2 / (2 * k))) for k in ks], color="series1", width=0.7, dash="dashed")
    c.curve([(k / S, math.log10(2 * L * R2 / (k + 1) ** 2)) for k in ks], color="series2", width=0.7, dash="dashed")
    c.curve(gaps(FI), color="series1", width=1.1)
    c.curve(gaps(FF, False), color="series2", width=1.1)
    c.curve(gaps(FRS), color="series3", width=1.1)
    for k, col in ((602, "series1"), (139, "series2"), (80, "series3")):
        c.point((k / S, -6), color=col, r=1.5)
    c.label((5.0, math.log10(FI[500] - FSTAR)), r"\text{ISTA}", pos="above right", color="series1")
    c.label((3.2, -4.6), r"\text{FISTA}", pos="right", color="series2")
    c.label((1.3, -10.5), r"\text{restart}", pos="right", color="series3")
