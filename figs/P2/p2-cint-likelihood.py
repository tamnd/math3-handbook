"""P2, Chapter 5, fig:cint-likelihood (06-cint-likelihood.md). The likelihood and Wald intervals for a Poisson mean.

Kenji counts 12 cars in 10 one-minute periods, so l(lambda) - l(1.2) = 12 log(lambda/1.2) - 10(lambda - 1.2). The
parabola at the top is -J (lambda - 1.2)^2 / 2 with J = 12/1.2^2. The program solves l = -1.92 (half of 3.841) by
bisection on both sides and asserts the cuts 0.643 and 2.013, and the cuts 0.521 and 1.879 of the parabola.
"""

import math

from mhb.figlib import FULL, figure, style

T, N = 12, 10
LH = T / N
J = T / LH ** 2
CUT = 3.841458820694124 / 2


def ell(lam):
    return T * math.log(lam / LH) - N * (lam - LH)


def para(lam):
    return -J * (lam - LH) ** 2 / 2


def root(lo, hi, cut=CUT):
    """The root of ell + cut in [lo, hi], where it changes sign once."""
    flo = ell(lo) + cut
    for _ in range(60):
        mid = (lo + hi) / 2
        if (ell(mid) + cut > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


L1, L2 = root(0.1, LH), root(LH, 4)
W1, W2 = LH - math.sqrt(2 * CUT / J), LH + math.sqrt(2 * CUT / J)
assert round(L1, 3) == 0.643 and round(L2, 3) == 2.013
assert round(W1, 3) == 0.521 and round(W2, 3) == 1.879
E1, E2 = root(0.1, LH, 3.5), root(LH, 4, 3.5)    # the curve is drawn where it is above -3.5

ALT = ("A skewed hump, the log-likelihood of a Poisson mean minus its maximum, with the top 0 at lambda equal to 1.2, "
       "and a dashed symmetric parabola with the same top. A horizontal line at minus 1.92 cuts the hump at 0.643 and "
       "2.013 and the parabola at 0.521 and 1.879. The hump falls faster on the left and slower on the right.")


@figure("p2-cint-likelihood", size=(FULL, 2.3), aspect="auto", alt=ALT)
def likelihood(a):
    a.axes(0.2, 2.6, -3.5, 0, xlabel=r"\lambda", ylabel="", xticks=[0.5, 1, 1.2, 1.5, 2, 2.5],
           xticklabels=["0.5", "1", "", "1.5", "2", "2.5"], yticks=[-3, -CUT, -1], yticklabels=["-3", "-1.92", "-1"],
           origin=(0.2, -3.5), zero="", over=0.1)
    a.segment((0.2, -CUT), (2.6, -CUT), color="muted", width=style.CONSTR)
    a.function(para, 0.3, 2.1, n=200, color="ink", width=style.VECTOR, dash="dashed")
    a.function(ell, E1, min(E2, 2.6), n=300, color="accent", width=style.CURVE)
    for x in (L1, L2):
        a.point((x, -CUT), color="accent")
    for x in (W1, W2):
        a.point((x, -CUT), color="ink", hollow=True)
    a.segment((LH, -3.5), (LH, 0), color="light", width=style.GRID)
    a.label((LH, 0), r"\hat\lambda = 1.2", pos="above", size="footnotesize")
