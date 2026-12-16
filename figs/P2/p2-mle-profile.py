"""P2, Chapter 4, fig:mle-profile (08-mle-standard-errors.md). The profile log-likelihood of sigma in the normal model.

The data are the ten values of fig:mle-normal-surface, with W = 15.54 and n = 10. The profile is
l_p(sigma) = -n log sigma - W/(2 sigma^2), largest at sigma hat = sqrt(W/n) = 1.2466. The set where l_p is within 1.92 of
its maximum is the interval [0.850, 2.081]. The program asserts the maximum, the end points by bisection, and that the
profile is the maximum of l(mu, sigma) over mu on a grid.
"""

import math

from mhb.figlib import FULL, figure, style

N, W, XBAR = 10, 15.54, 11.1
SH = math.sqrt(W / N)


def lp(s):
    return -N * math.log(s) - W / (2 * s * s)


def full(m, s):
    return -N * math.log(s) - (W + N * (XBAR - m) ** 2) / (2 * s * s)


def rel(s):
    return lp(s) - lp(SH)


def solve(a, b):
    for _ in range(100):
        m = (a + b) / 2
        if (rel(a) + 1.92 > 0) == (rel(m) + 1.92 > 0):
            a = m
        else:
            b = m
    return (a + b) / 2


LO, HI = solve(0.3, SH), solve(SH, 10)
assert abs(SH - 1.2466) < 1e-4 and abs(LO - 0.8504) < 1e-3 and abs(HI - 2.0815) < 1e-3
for s in (0.9, 1.5, 2.4):
    assert abs(max(full(XBAR + k / 1000, s) for k in range(-2000, 2001)) - lp(s)) < 1e-9

ALT = ("The profile log-likelihood of sigma, shifted so that its top is 0, for sigma from 0.6 to 3. It rises steeply "
       "to 0 at sigma hat equal to 1.25 and falls slowly to the right. A dashed horizontal line at minus 1.92 cuts "
       "it at 0.85 and 2.08, and a thick segment on the axis marks this interval.")


@figure("p2-mle-profile", size=(FULL, 1.9), aspect="auto", alt=ALT)
def profile(a):
    a.axes(0.6, 3, -4.8, 0.3, xlabel=r"\sigma", ylabel=r"\ell_p(\sigma) - \ell_p(\hat\sigma)",
           xticks=[1, 1.5, 2, 2.5, 3], yticks=[-4, -3, -2, -1, 0], origin=(0.6, -4.8), over=0.08, zero="")
    lo, hi = 0.6, 3.0
    while rel(lo) < -4.0:
        lo += 0.001
    while rel(hi) < -4.0:
        hi -= 0.001
    a.function(rel, lo, hi, color="accent", width=style.CURVE)
    a.segment((0.6, -1.92), (3, -1.92), color="ink", width=style.CTRL, dash="dashed")
    a.label((3, -1.92), r"-1.92", pos="below left", size="scriptsize")
    a.segment((LO, -4.4), (HI, -4.4), color="accent", width=2.0)
    a.segment((LO, -1.92), (LO, -4.4), color="muted", width=style.CONSTR, dash="dashed")
    a.segment((HI, -1.92), (HI, -4.4), color="muted", width=style.CONSTR, dash="dashed")
    a.label((LO, -4.4), "0.85", pos="left", size="scriptsize")
    a.label((HI, -4.4), "2.08", pos="right", size="scriptsize")
    a.point((SH, 0), color="accent")
    a.label((SH, 0), r"\hat\sigma = 1.25", pos="above", size="scriptsize")
