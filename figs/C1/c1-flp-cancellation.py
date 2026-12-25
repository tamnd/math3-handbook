"""C1, Chapter 1, fig:flp-cancellation. Two formulas for (1 - cos x)/x^2 in double precision.

For 400 values of x spaced evenly in log x from 10^-8.3 to 10^-0.5 the program computes q1 = (1 - cos x)/x^2 and the
equal q2 = 2 sin^2(x/2)/x^2. The true value is 1/2 - x^2/24 + ..., near 1/2. The program checks that q2 has a
relative error below 8u everywhere, that q1 is off by more than 10 percent somewhere below x = 10^-7, and that q1 is
exactly 0 for some x below 10^-8, where cos x rounds to 1.
"""

import math

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

XS = [10 ** (-8.3 + 7.8 * k / 399) for k in range(400)]


def true(x):
    return math.fsum((-1) ** (k + 1) * x ** (2 * k - 2) / math.factorial(2 * k) for k in range(1, 12))


Q1 = [(1 - math.cos(x)) / x ** 2 for x in XS]
Q2 = [2 * math.sin(x / 2) ** 2 / x ** 2 for x in XS]
assert all(abs(q - true(x)) <= 8 * 2 ** -53 * true(x) for x, q in zip(XS, Q2))
assert max(abs(q - 0.5) for x, q in zip(XS, Q1) if x < 1e-7) > 0.05
assert any(q == 0 for x, q in zip(XS, Q1) if x < 1e-8)

ALT = ("A plot over x from about 10^-8 to 10^-1 on a scale of powers of ten, with heights from 0 to 1. The stable "
       "formula gives a flat accent line at 1/2. The direct formula gives dots on the same line for x above about "
       "10^-6; to the left the dots scatter more and more, up to about 0.95 just above 10^-8, and below 10^-8 they "
       "are at 0.")


@figure("c1-flp-cancellation", size=(FULL, 2.1), aspect="auto", alt=ALT)
def cancellation(c):
    logaxes(c, -8.4, -0.4, 0, 1.05, xlabel="x", ylabel="", xticks=range(-8, 0), yticks=[0, 0.25, 0.5, 0.75, 1],
            ylog=False, yticklabels=["0", "0.25", "0.5", "0.75", "1"], over=0.25)
    for x, q in zip(XS, Q1):
        c.point((math.log10(x), min(q, 1.04)), r=0.7, color="ink")
    c.polyline([(math.log10(x), q) for x, q in zip(XS, Q2)], color="accent", width=style.CURVE)
