"""P2, Chapter 5, fig:cint-region (08-cint-simultaneous.md). A joint region for (mu, sigma) and a Bonferroni rectangle.

For the sleep differences (n = 10, xbar = 1.58, s^2 = 1.513), the exact region of ex:cint-region uses c = sqrt(0.95)
and a = 1 - c: sigma between the chi-squared(9) limits of level c, and |xbar - mu| <= z_{a/2} sigma / sqrt(10). The
rectangle is the product of the 97.5 percent t interval for mu and the 97.5 percent interval for sigma. The program
finds the chi-squared, normal and t points by numerical integration and bisection, and asserts the numbers of the
text: sigma in [0.805, 2.472], z = 2.236, mu in [0.54, 2.62], sigma in [0.805, 2.477].
"""

import math

from mhb.figlib import FULL, figure, style

DIFF = [1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4]
N = 10
XB = sum(DIFF) / N
S2 = sum((d - XB) ** 2 for d in DIFF) / (N - 1)


def chi_cdf(x, k=9, steps=6000):
    lc = -(k / 2) * math.log(2) - math.lgamma(k / 2)
    h = x / steps
    return sum(math.exp(lc + (k / 2 - 1) * math.log((i + 0.5) * h) - (i + 0.5) * h / 2) for i in range(steps)) * h


def t_cdf(t, k=9, steps=4000):
    c = math.exp(math.lgamma((k + 1) / 2) - math.lgamma(k / 2)) / math.sqrt(k * math.pi)
    h = t / steps
    return 0.5 + sum(c * (1 + ((i + 0.5) * h) ** 2 / k) ** (-(k + 1) / 2) for i in range(steps)) * h


def norm_cdf(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def quantile(cdf, prob, lo, hi):
    for _ in range(60):
        mid = (lo + hi) / 2
        if cdf(mid) < prob:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


C = math.sqrt(0.95)
A = 1 - C
SLO = math.sqrt(9 * S2 / quantile(chi_cdf, 1 - A / 2, 0.01, 60))
SHI = math.sqrt(9 * S2 / quantile(chi_cdf, A / 2, 0.01, 60))
ZA = quantile(norm_cdf, 1 - A / 2, 0, 5)
K = ZA / math.sqrt(N)
assert round(SLO, 3) == 0.805 and round(SHI, 3) == 2.472 and round(ZA, 3) == 2.236 and round(K, 3) == 0.707
T = quantile(t_cdf, 1 - 0.0125, 0, 10)
MLO, MHI = XB - T * math.sqrt(S2 / N), XB + T * math.sqrt(S2 / N)
BLO = math.sqrt(9 * S2 / quantile(chi_cdf, 1 - 0.0125, 0.01, 60))
BHI = math.sqrt(9 * S2 / quantile(chi_cdf, 0.0125, 0.01, 60))
assert (round(MLO, 2), round(MHI, 2)) == (0.54, 2.62)
assert round(BLO, 3) == 0.805 and round(BHI, 3) == 2.477
TRAP = [(XB - K * SLO, SLO), (XB + K * SLO, SLO), (XB + K * SHI, SHI), (XB - K * SHI, SHI)]
assert round(TRAP[0][0], 2) == 1.01 and round(TRAP[1][0], 2) == 2.15
assert round(TRAP[3][0], 2) == -0.17 and round(TRAP[2][0], 2) == 3.33

ALT = ("In the plane of mu across and sigma up, a shaded trapezoid that is narrow at sigma equal to 0.805, from mu "
       "1.01 to 2.15, and wide at sigma equal to 2.472, from mu minus 0.17 to 3.33. A dashed rectangle from mu 0.54 "
       "to 2.62 and sigma 0.805 to 2.477 overlaps it. A point marks the estimate at mu 1.58 and sigma 1.23.")


@figure("p2-cint-region", size=(FULL, 2.4), aspect="auto", alt=ALT)
def region(a):
    a.axes(-0.5, 3.6, 0, 2.8, xlabel=r"\mu", ylabel=r"\sigma", xticks=[0, 1, 2, 3], yticks=[0.5, 1, 1.5, 2, 2.5],
           origin=(-0.5, 0), zero="", over=0.15)
    a.region(TRAP, color="accent", k=style.REGION, edge="accent", width=style.VECTOR)
    a.path([(MLO, BLO), (MHI, BLO), (MHI, BHI), (MLO, BHI)], color="ink", width=style.VECTOR, dash="dashed",
              closed=True)
    a.point((XB, math.sqrt(S2)), color="ink")
    a.label((XB, math.sqrt(S2)), r"(\bar x, s)", pos="right", size="footnotesize")
