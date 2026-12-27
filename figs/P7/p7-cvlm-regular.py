"""P7, Chapter 12, fig:cvlm-regular. The exact distribution functions of the scaled error of the mean and of Hodges's
estimator for n = 100 normal data with the mean h/sqrt(n), h = 0, 1, 2. The program checks the mass at the point -h.
"""

import math

from mhb.figlib import FULL, figure

CUT = 100**0.25


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def zero(h):
    """The chance that Hodges's estimator is 0."""
    return cdf(CUT - h) - cdf(-CUT - h)


def error_cdf(x, h, left=False):
    """The chance that the scaled error is at most x. With U normal the error is U if |U + h| >= CUT, and -h if not."""
    lo, hi = -CUT - h, CUT - h
    out = min(cdf(x), cdf(lo)) + max(cdf(x) - cdf(hi), 0.0)
    return out + (zero(h) if x > -h or (x == -h and not left) else 0.0)


assert abs(zero(0) - 0.9984) < 5e-5 and abs(zero(1) - 0.9847) < 5e-5 and abs(zero(2) - 0.8774) < 5e-5
assert all(abs(error_cdf(9, h) - 1) < 1e-12 for h in (0, 1, 2))
XS = [-3.5 + 0.05 * k for k in range(141)]


def steps(h):
    return ([(x, error_cdf(x, h)) for x in XS if x < -h - 1e-9] + [(-h, error_cdf(-h, h, True)), (-h, error_cdf(-h, h))]
            + [(x, error_cdf(x, h)) for x in XS if x > -h + 1e-9])


ALT = ("Two graphs of distribution functions from -3.5 to 3.5. (a) One smooth curve that rises from 0 to 1 and has the value one half at 0. "
       "(b) Three curves that are nearly 0, jump almost to 1 at one point and then stay near 1. The solid curve jumps at 0, the "
       "dashed one at -1 and the dotted one at -2, where the height after the jump is about 0.88.")


@figure("p7-cvlm-regular", size=(FULL, 2.0), panels=2, aspect="auto", alt=ALT)
def regular(a, b):
    for c in (a, b):
        c.axes(-3.5, 3.5, 0, 1.12, xlabel="x", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.5, 1], origin=(-3.5, 0), over=0.0,
               zero="")
    a.curve([(x, cdf(x)) for x in XS])
    b.curve(steps(1), color="ink", width=0.9, dash="dashed")
    b.curve(steps(2), color="ink", width=0.9, dash="dotted")
    b.curve(steps(0))
    a.caption = "the mean"
    b.caption = "Hodges's estimator"
