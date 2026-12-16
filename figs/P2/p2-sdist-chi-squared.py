"""P2, Chapter 2, fig:sdist-chi-squared (04-sdist-chi-squared.md). Chi-squared densities.

The method: the density x^{k/2-1} e^{-x/2} / (2^{k/2} Gamma(k/2)) for k = 1, 2, 3, 5, 10 on (0, 20], cut at 0.5.
The program checks that the density of chi^2(2) is e^{-x/2}/2 and that for k >= 3 the largest value on a fine grid
is at k - 2, within the grid step.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

KS = [1, 2, 3, 5, 10]
COLORS = ["series1", "series2", "series3", "series4", "series5"]


def pdf(k):
    c = -(k / 2) * math.log(2) - math.lgamma(k / 2)
    return lambda x: math.exp(c + (k / 2 - 1) * math.log(x) - x / 2) if x > 0 else 0.0


GRID = np.linspace(0.001, 20, 20000)
for x in (0.5, 3.0):
    assert abs(pdf(2)(x) - math.exp(-x / 2) / 2) < 1e-14
for k in KS[2:]:
    f = pdf(k)
    assert abs(GRID[np.argmax([f(x) for x in GRID])] - (k - 2)) < 2e-3

ALT = ("Five density curves on x from 0 to 20. The k = 1 curve rises steeply toward the vertical axis, the k = 2 "
       "curve falls from 0.5 at 0. The curves for k = 3, 5 and 10 are humps with dots at their peaks at 1, 3 and "
       "8, lower and wider as k grows.")


@figure("p2-sdist-chi-squared", size=(FULL, 2.2), aspect="auto", alt=ALT)
def chi(c):
    c.axes(0, 20, 0, 0.55, xlabel="x", ylabel="", xticks=[2, 4, 6, 8, 10, 12, 14, 16, 18], yticks=[0.1, 0.2, 0.3, 0.4, 0.5],
           origin=(0, 0), zero="")
    for k, col in zip(KS, COLORS):
        c.function(pdf(k), 0.002 if k == 1 else 1e-6, 20, n=500, ymax=0.55, color=col)
    for k, col, x in zip(KS[2:], COLORS[2:], (1, 3, 8)):
        c.point((x, pdf(k)(x)), color=col)
    for k, col, x, pos in ((1, "series1", 0.5, "right"), (2, "series2", 1.6, "above right"),
                           (3, "series3", 2.6, "above right"), (5, "series4", 4.6, "above right"),
                           (10, "series5", 10.5, "above right")):
        c.label((x, pdf(k)(x)), rf"k = {k}", pos=pos, color=col, size="footnotesize")
