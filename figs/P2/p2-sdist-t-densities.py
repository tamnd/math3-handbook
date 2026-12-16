"""P2, Chapter 2, fig:sdist-t-densities (06-sdist-t.md). t densities and their tails.

The method: the density Gamma((k+1)/2) / (sqrt(k pi) Gamma(k/2)) (1 + x^2/k)^{-(k+1)/2} for k = 1, 3, 10 and the
normal density. The right panel draws log10 P(T > x) for 0 <= x <= 6. The tails are closed forms for k = 1
(1/2 - arctan(x)/pi), k = 3 and the normal law (erfc), and a numerical integral of the density on a geometric grid
for k = 10; the program checks the integral against the closed forms for k = 1 and 3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

KS = [1, 3, 10]
COLORS = ["series1", "series2", "series3"]


def pdf(k):
    c = math.lgamma((k + 1) / 2) - math.lgamma(k / 2) - 0.5 * math.log(k * math.pi)
    return lambda x: math.exp(c - (k + 1) / 2 * math.log1p(x * x / k))


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def sf_num(k, x):
    t = x + np.geomspace(1e-6, 1e7, 40001) - 1e-6
    f = np.exp(math.lgamma((k + 1) / 2) - math.lgamma(k / 2) - 0.5 * math.log(k * math.pi)
               - (k + 1) / 2 * np.log1p(t * t / k))
    return float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(t)))


def sf(k, x):
    if k == 1:
        return 0.5 - math.atan(x) / math.pi
    if k == 3:
        u = x / math.sqrt(3)
        return 0.5 - (u / (1 + u * u) + math.atan(u)) / math.pi
    return sf_num(k, x)


for x in (0.5, 2.0, 6.0):
    assert abs(sf_num(1, x) / sf(1, x) - 1) < 1e-3 and abs(sf_num(3, x) / sf(3, x) - 1) < 1e-3
XS = np.linspace(0, 6, 61)
TAILS = {k: [(x, math.log10(sf(k, x))) for x in XS] for k in KS}
NORMAL = [(x, math.log10(0.5 * math.erfc(x / math.sqrt(2)))) for x in XS]
assert NORMAL[-1][1] > -9.1

ALT = ("Two panels. Left: four bell-shaped densities on x from -5 to 5; the normal one is the tallest at 0 and the "
       "t(1) one the lowest, with the heaviest tails. Right: the upper tail probabilities on a log scale from 1 to "
       "10 to the -9; the normal tail falls fastest and the t(1) tail slowest, still near 0.05 at x = 6.")


@figure("p2-sdist-t-densities", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def densities(a, b):
    a.axes(-5, 5, 0, 0.45, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.1, 0.2, 0.3, 0.4],
           origin=(-5, 0), zero="")
    a.function(phi, -5, 5, n=300, color="ink", width=0.8, dash="dashed")
    for k, col in zip(KS, COLORS):
        a.function(pdf(k), -5, 5, n=300, color=col)
    a.label((3.2, pdf(1)(3.2)), "t(1)", pos="above right", color="series1", size="footnotesize")
    a.label((1.6, phi(1.6)), r"\mathcal{N}(0, 1)", pos="above right", size="footnotesize")
    a.caption = "densities"
    b.axes(0, 6, -9, 0, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[-8, -6, -4, -2, 0],
           yticklabels=[r"10^{-8}", r"10^{-6}", r"10^{-4}", r"10^{-2}", "1"], origin=(0, -9), zero="")
    b.curve(NORMAL, color="ink", width=0.8, dash="dashed")
    for k, col in zip(KS, COLORS):
        b.curve(TAILS[k], color=col)
        b.label(TAILS[k][-1], rf"t({k})", pos="right", color=col, size="footnotesize")
    b.label(NORMAL[-1], r"\mathcal{N}(0, 1)", pos="above left", size="footnotesize")
    b.caption = r"$\mathbb{P}(T > x)$, log scale"
