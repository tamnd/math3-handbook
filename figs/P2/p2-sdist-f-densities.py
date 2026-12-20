"""P2, Chapter 2, fig:sdist-f-densities (07-sdist-f.md). F densities.

The method: the density of F(m, n), x^{m/2-1} (1 + m x/n)^{-(m+n)/2} (m/n)^{m/2} / B(m/2, n/2), for the pairs
(1, 10), (3, 20), (10, 10), (30, 60) on (0, 5.2], cut at 1.6. The marked upper 5 percent points are those of the text
(computed with examples/P2/dist); the program checks by a numerical integral of the density that the area beyond
each is 0.05 to three decimals.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PAIRS = [(1, 10), (3, 20), (10, 10), (30, 60)]
UPPER = [4.965, 3.098, 2.978, 1.649]
COLORS = ["series1", "series2", "series3", "series4"]


def logpdf(m, n, x):
    lb = math.lgamma(m / 2) + math.lgamma(n / 2) - math.lgamma((m + n) / 2)
    return (m / 2) * math.log(m / n) + (m / 2 - 1) * math.log(x) - (m + n) / 2 * math.log1p(m * x / n) - lb


def pdf(m, n):
    return lambda x: math.exp(logpdf(m, n, x)) if x > 0 else (0.0 if m > 2 else 99.0)


for (m, n), u in zip(PAIRS, UPPER):
    t = u + np.geomspace(1e-6, 1e6, 40001) - 1e-6
    f = np.array([math.exp(logpdf(m, n, x)) for x in t])
    assert abs(float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(t))) - 0.05) < 5e-4

ALT = ("Four density curves on x from 0 to 5. F(1, 10) rises steeply toward the vertical axis. F(3, 20) and "
       "F(10, 10) are humps below 1 with long right tails. F(30, 60) is a tall narrow hump near 1. Dots on the "
       "horizontal axis mark the upper 5 percent points 4.965, 3.098, 2.978 and 1.649.")


GAPS = {p: 2.2 for p in PAIRS} | {(3, 20): 8}   # F(3, 20) sits higher, clear of the F(1, 10) and F(10, 10) curves


@figure("p2-sdist-f-densities", size=(FULL, 2.2), aspect="auto", alt=ALT)
def fdens(c):
    c.axes(0, 5.3, 0, 1.6, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 1.0, 1.5], origin=(0, 0),
           zero="")
    for (m, n), u, col in zip(PAIRS, UPPER, COLORS):
        c.function(pdf(m, n), 0.003, 5.2, n=600, ymax=1.6, color=col)
        c.point((u, 0), color=col, r=2.0)
    for (m, n), col, x, pos in zip(PAIRS, COLORS, (0.1, 0.4, 1.9, 1.25),
                                    ("right", "above", "above right", "right")):
        c.label((x, pdf(m, n)(x)), rf"F({m}, {n})", pos=pos, color=col, size="footnotesize", gap=GAPS[(m, n)])
