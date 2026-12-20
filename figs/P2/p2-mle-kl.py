"""P2, Chapter 4, fig:mle-kl (05-mle-consistency.md). The expected log-likelihood and two average log-likelihoods.

For the exponential law with rate lambda and the true rate 1, E log f(X; lambda) = log lambda - lambda, largest at 1.
The average log-likelihood of a sample is log lambda - lambda xbar, largest at 1/xbar. Samples of size 10 and 100 are
drawn with Python's random.Random(32); the means are 0.8355 and 1.0377. The program asserts the means, the peaks, and
that the gap at lambda = 1 between the expected curve and its value at any lambda is the KL divergence
lambda - 1 - log lambda.
"""

import math
import random

from mhb.figlib import FULL, figure, style

rng = random.Random(32)
XB10 = sum(rng.expovariate(1) for _ in range(10)) / 10
XB100 = sum(rng.expovariate(1) for _ in range(100)) / 100
assert abs(XB10 - 0.8355) < 1e-4 and abs(XB100 - 1.0377) < 1e-4


def expected(lam):
    return math.log(lam) - lam


def average(xb):
    return lambda lam: math.log(lam) - lam * xb


grid = [0.2 + i / 10000 for i in range(28001)]
assert abs(max(grid, key=expected) - 1) < 1e-9
assert abs(max(grid, key=average(XB10)) - 1 / XB10) < 1e-4
for lam in (0.3, 0.7, 1.5, 2.5):
    assert abs(expected(1) - expected(lam) - (lam - 1 - math.log(lam))) < 1e-12

ALT = ("Three curves against lambda from 0.2 to 3. The thick curve is the expected log-likelihood, with its peak at "
       "the true rate 1. A dotted curve for a sample of size 10 peaks at 1.20, and a dashed curve for size 100 peaks "
       "at 0.96, close to 1 and close to the thick curve.")


@figure("p2-mle-kl", size=(FULL, 2.0), aspect="auto", alt=ALT)
def kl(a):
    a.axes(0.2, 3, -2.2, -0.7, xlabel=r"\lambda", ylabel="", xticks=[0.5, 1, 1.5, 2, 2.5, 3],
           yticks=[-2, -1.5, -1], origin=(0.2, -2.2), over=0.08, zero="")
    a.function(expected, 0.2, 3, color="accent", width=style.CURVE)
    a.function(average(XB10), 0.2, 3, color="ink", width=style.VECTOR, dash="dotted")
    a.function(average(XB100), 0.2, 3, color="ink", width=style.VECTOR, dash="dashed")
    a.point((1, -1), color="accent")
    a.point((1 / XB10, average(XB10)(1 / XB10)), color="ink", r=1.4)
    a.point((1 / XB100, average(XB100)(1 / XB100)), color="ink", r=1.4)
    a.label((1.75, -1.06), r"E_1 \ln f(X;\lambda)", pos="right", color="accent", size="scriptsize")
    a.label((2.75, average(XB10)(2.75)), r"n = 10", pos="above", size="scriptsize")
    a.label((2.75, average(XB100)(2.75)), r"n = 100", pos="below", size="scriptsize", gap=5)
