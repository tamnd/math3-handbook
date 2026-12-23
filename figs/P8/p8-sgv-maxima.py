"""P8, Chapter 1, fig:sgv-maxima. The largest of N independent standard Gaussian variables, N from 1 to 10^6.

The law of the maximum is F(x)^N with the Gaussian distribution function F. The dots are its mean, by the trapezoidal
rule, the bars go from the 5 percent point to the 95 percent point, and the curve is sqrt(2 log N). The program checks
the means of the table in the text, the bound, and that the bars become shorter.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

X = np.linspace(-9, 12, 210001)
UP = np.array([0.5 * math.erfc(x / math.sqrt(2)) for x in X])       # P(g > x)
H = X[1] - X[0]


def law(n):
    with np.errstate(divide="ignore"):
        return np.exp(n * np.log1p(-np.minimum(UP, 1 - 1e-300)))


def mean(n):
    f = law(n)
    g = np.where(X > 0, 1 - f, -f)
    return float(((g[1:] + g[:-1]) / 2).sum() * H)


def point(n, q):
    return float(np.interp(q, law(n), X))


SIZES = [1, 3, 10, 30, 100, 300, 1000, 3000, 10 ** 4, 30000, 10 ** 5, 300000, 10 ** 6]
MEAN = {n: mean(n) for n in SIZES}
BAR = {n: (point(n, 0.05), point(n, 0.95)) for n in SIZES}
assert np.allclose([MEAN[n] for n in (1, 10, 100, 1000, 10 ** 4, 10 ** 6)],
                   [0, 1.5388, 2.5076, 3.2414, 3.8516, 4.8629], atol=2e-4)
assert all(MEAN[n] <= math.sqrt(2 * math.log(n)) + 1e-4 for n in SIZES)
LENGTH = [BAR[n][1] - BAR[n][0] for n in SIZES]
assert all(x > y for x, y in zip(LENGTH, LENGTH[1:]))

ALT = ("Dots for the mean of the largest of N Gaussian variables rise slowly from 0 to 4.86 for N from 1 to one "
       "million. The solid curve of the bound is above them. The vertical bars around the dots become shorter.")


@figure("p8-sgv-maxima", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def maxima(c):
    c.axes(-0.4, 6.5, -2, 6.4, xlabel="N", ylabel="", xticks=[0, 1, 2, 3, 4, 5, 6],
           xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5", "10^6"], yticks=[-2, 0, 2, 4, 6], origin=(-0.4, -2),
           over=0.0, zero="")
    c.curve([(6.2 * (i / 120) ** 2, math.sqrt(2 * 6.2 * (i / 120) ** 2 * math.log(10))) for i in range(121)],
            color="series2")
    for n in SIZES:
        x = math.log10(n)
        c.segment((x, BAR[n][0]), (x, BAR[n][1]), color="series1", width=0.8)
        c.point((x, MEAN[n]), color="series1", r=1.7)
    c.label((2, math.sqrt(4 * math.log(10))), r"\sqrt{2\log N}", pos="above left", size="footnotesize",
            color="series2", gap=4)
