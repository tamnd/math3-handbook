"""P8, Chapter 8, fig:gcp-slepian. The law of the maximum of ten Gaussian variables with a common correlation.

For the correlation r the probability that all ten variables are at most x is the mean of Phi((x - sqrt(r) z) /
sqrt(1 - r))^10 over z ~ N(0, 1). The program computes it by the trapezoidal rule and checks the order of the three
functions and the means 1.539, 1.088 and 0.487.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 10
Z = np.linspace(-9, 9, 3601)
W = np.exp(-Z**2 / 2) / math.sqrt(2 * math.pi) * (Z[1] - Z[0])
PHI = np.vectorize(lambda x: 0.5 * math.erfc(-x / math.sqrt(2)))
GRID = np.linspace(-6, 6, 601)


def law(r):
    return np.array([W @ PHI((x - math.sqrt(r) * Z) / math.sqrt(1 - r)) ** N for x in GRID])


LAWS = [law(r) for r in (0, 0.5, 0.9)]
for f, mean in zip(LAWS, (1.539, 1.088, 0.487)):
    h = GRID[1] - GRID[0]
    pos, neg = 1 - f[GRID >= -1e-9], f[GRID <= 1e-9]
    value = h * (pos.sum() - pos[0] / 2) - h * (neg.sum() - neg[-1] / 2)
    assert math.isclose(value, mean, abs_tol=2e-3)
assert np.all(LAWS[0] <= LAWS[1] + 1e-9) and np.all(LAWS[1] <= LAWS[2] + 1e-9)

ALT = ("Three increasing curves from 0 to 1 over the interval from -3 to 4. The dotted curve for the correlation 0.9 is "
       "the highest, the dashed curve for 0.5 is in the middle, and the solid curve for 0 is the lowest and steepest.")


@figure("p8-gcp-slepian", size=(0.85 * FULL, 1.8), aspect="auto", alt=ALT)
def slepian(c):
    c.axes(-3, 4, 0, 1.05, xlabel=r"\tau", ylabel="", xticks=[-2, -1, 1, 2, 3], yticks=[0.5, 1], over=0.04)
    for f, col, dash in zip(LAWS, ("series1", "ink", "series2"), ("solid", "dashed", "dotted")):
        c.curve([(float(x), float(y)) for x, y in zip(GRID, f) if -3 <= x <= 4], color=col, width=1.1, dash=dash)
