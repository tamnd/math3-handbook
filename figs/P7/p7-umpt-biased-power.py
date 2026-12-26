"""P7, Chapter 4, fig:umpt-biased-power. The power of two tests of a normal variance with 9 degrees of freedom: equal
tails, and the unbiased test. The program finds the four cuts and the lowest power of the first test.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def pdf(r, x):
    return math.exp((r / 2 - 1) * math.log(x) - x / 2 - (r / 2) * math.log(2) - math.lgamma(r / 2))


def cdf(r, x):
    f = math.erf(math.sqrt(x / 2))
    for k in range(1, r, 2):
        f -= 2 * pdf(k + 2, x)
    return f


def bisect(f, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return lo


def quantile(v):
    return bisect(lambda x: cdf(9, x) - v, 1e-6, 80)


def upper(a):
    return quantile(cdf(9, a) + 0.95)


EQUAL = (quantile(0.025), quantile(0.975))
LEFT = bisect(lambda a: (a ** 4.5 * math.exp(-a / 2)) - upper(a) ** 4.5 * math.exp(-upper(a) / 2), 1.0, quantile(0.0499))
FAIR = (LEFT, upper(LEFT))
for cuts, want in ((EQUAL, (2.700, 19.023)), (FAIR, (2.953, 20.305))):
    assert all(abs(u - v) < 6e-4 for u, v in zip(cuts, want))


def power(cuts, ratio):
    return 1 - cdf(9, cuts[1] / ratio) + cdf(9, cuts[0] / ratio)


XS = np.linspace(0.7, 1.35, 651)
LOW = min(XS, key=lambda x: power(EQUAL, float(x)))
assert abs(LOW - 0.929) < 1.1e-3 and abs(power(EQUAL, 0.929) - 0.0473) < 5e-5
assert abs(min(XS, key=lambda x: power(FAIR, float(x))) - 1) < 1.1e-3 and abs(power(FAIR, 1.0) - 0.05) < 1e-9

ALT = ("Two curves of the power against the ratio of the variances from 0.7 to 1.35. The solid curve has its lowest point 0.05 "
       "at 1. The dashed curve has its lowest point 0.0473 at 0.929, below the level 0.05, and it is above the solid curve "
       "on the right of 1.")


@figure("p7-umpt-biased-power", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def biased(c):
    c.axes(0.7, 1.35, 0.04, 0.12, xlabel="\\sigma^2/\\sigma_0^2", ylabel="", xticks=[0.8, 0.929, 1, 1.2],
           yticks=[0.05, 0.1], origin=(0.7, 0.04), over=0.003, zero="")
    c.construction((0.7, 0.05), (1.35, 0.05))
    c.curve([(float(x), power(EQUAL, float(x))) for x in XS[::6] if power(EQUAL, float(x)) < 0.12], color="ink", dash="dashed")
    c.curve([(float(x), power(FAIR, float(x))) for x in XS[::6] if power(FAIR, float(x)) < 0.12])
    c.helper((0.929, 0.04), (0.929, 0.0473))
    c.point((0.929, power(EQUAL, 0.929)))
    c.point((1, 0.05), color="accent")
    c.text((1.2, 0.092), "equal tails", pos="above left", size="footnotesize")
    c.text((1.27, 0.082), "unbiased", pos="below right", color="accent", size="footnotesize")
