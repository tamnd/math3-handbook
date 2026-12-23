"""P8, Chapter 2, fig:rvd-sphere-density. The density of one coordinate of sqrt(n) theta for n = 3, 5, 20.

The density is c_n (1 - x^2/n)^((n - 3)/2) of eq:rvd-one-coordinate, and the dashed curve is the density of N(0, 1). The
program checks that each density has the integral 1 and the second moment 1, and that the one for n = 3 is constant.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def const(n):
    return math.exp(math.lgamma(n / 2) - math.lgamma((n - 1) / 2)) / math.sqrt(math.pi * n)


def density(x, n):
    return const(n) * np.maximum(1 - np.asarray(x) ** 2 / n, 0) ** ((n - 3) / 2)


for n in (3, 5, 20):
    s = np.linspace(-math.sqrt(n), math.sqrt(n), 400001)
    f = density(s, n)
    assert math.isclose(np.trapezoid(f, s), 1, abs_tol=1e-6)
    assert math.isclose(np.trapezoid(f * s * s, s), 1, abs_tol=1e-6)
assert math.isclose(const(3), 1 / (2 * math.sqrt(3)))

ALT = ("Four curves over the interval from -4 to 4. For n = 3 the density is a rectangle of height 0.29 between "
       "-1.73 and 1.73. For n = 5 it is an arch between -2.24 and 2.24 with the height 0.34. The curve for n = 20 "
       "nearly agrees with the dashed bell curve of the normal law.")


@figure("p8-rvd-sphere-density", size=(FULL, 2.0), aspect="auto", alt=ALT)
def sphere_density(c):
    c.axes(-4, 4, 0, 0.46, xlabel="x", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.2, 0.4], origin=(-4, 0),
           over=0.03)
    c.function(lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi), -4, 4, n=161, color="ink", width=0.8,
               dash="dashed")
    r = math.sqrt(3)
    c.path([(-r, 0), (-r, const(3)), (r, const(3)), (r, 0)], color="series1", width=1.0)
    for n, col in ((5, "series2"), (20, "series3")):
        xs = np.linspace(-min(math.sqrt(n), 4), min(math.sqrt(n), 4), 161)
        c.curve([(float(x), float(y)) for x, y in zip(xs, density(xs, n))], color=col, width=1.0)
    c.label((-1.73, 0.24), "n = 3", pos="left", color="series1", size="footnotesize")
    c.label((2.0, float(density(2.0, 5)) + 0.01), "n = 5", pos="right", color="series2", size="footnotesize")
    c.label((0.5, float(density(0.5, 20))), "n = 20", pos="above right", color="series3", size="footnotesize")
    c.label((3.05, 0.02), "N(0, 1)", pos="above right", size="footnotesize")
