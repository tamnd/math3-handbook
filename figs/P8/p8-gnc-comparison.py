"""P8, Chapter 12, fig:gnc-comparison. The mean supremum for signs and for Gaussian variables on two sets.

On the unit sphere the suprema are the lengths of the vectors: sqrt(n) for signs, and the mean of |g| for a Gaussian
vector. On the coordinate vectors they are the maxima: 1 - 2^(1 - n) for signs, and the mean maximum of n Gaussian
variables, which is an integral. The program checks the bounds of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X = np.linspace(0, 10, 4001)
PHI = np.array([0.5 * math.erfc(-x / math.sqrt(2)) for x in X])


def mean_max(n):
    y = 1 - PHI**n - (1 - PHI) ** n
    return float(np.sum(y) - y[0] / 2) * float(X[1] - X[0])


def mean_length(n):
    return math.sqrt(2) * math.exp(math.lgamma((n + 1) / 2) - math.lgamma(n / 2))


assert math.isclose(mean_max(2), 1 / math.sqrt(math.pi), rel_tol=1e-4)
assert math.isclose(mean_max(1000), 3.24, abs_tol=5e-3)
SIZES = range(1, 21)
assert all(math.sqrt(n - 1) <= mean_length(n) <= math.sqrt(n) for n in SIZES)
MANY = sorted({round(10 ** (k / 12)) for k in range(4, 49)})
assert MANY[0] == 2 and MANY[-1] == 10_000
assert all(mean_max(n) < math.sqrt(2 * math.log(n)) for n in MANY)

ALT = ("(a) A dashed curve that rises from 1 to 4.5, and a solid curve a little below it. (b) A solid curve rises from "
       "0.6 to 3.9. A dashed curve rises from 0.5 to 1 and stays there.")


@figure("p8-gnc-comparison", size=(FULL, 1.85), panels=2, share=False, aspect="auto", alt=ALT)
def comparison(a, b):
    a.axes(0, 20, 0, 4.8, xlabel="n", ylabel="", xticks=[5, 10, 15, 20], yticks=[1, 2, 3, 4], over=0.6)
    a.curve([(n, mean_length(n)) for n in SIZES], color="accent", width=1.2)
    a.curve([(n, math.sqrt(n)) for n in SIZES], color="ink", width=1.0, dash="dashed")
    a.caption = "the unit sphere"
    b.axes(0, 4, 0, 4.3, xlabel="n", ylabel="", xticks=[1, 2, 3, 4], xticklabels=["10", "10^2", "10^3", "10^4"],
           yticks=[1, 2, 3, 4], zero="", over=0.12)
    b.curve([(math.log10(n), mean_max(n)) for n in MANY], color="accent", width=1.2)
    b.curve([(math.log10(n), 1 - 2.0 ** (1 - n)) for n in MANY], color="ink", width=1.0, dash="dashed")
    b.caption = "the coordinate vectors"
