"""N3, Chapter 1, fig:ms-l1-distance.

The L^1 distance of the same two functions as in fig:ms-uniform-distance, f(x) = 3/2 - (x - 1)^2 and g(x) = x/2 on
[0, 2]: the area between the two graphs. The graphs cross once, at x = c = (3 + sqrt 17)/4, so the area has two
pieces.

The method: h = f - g = 1/2 + 3x/2 - x^2 vanishes at c; the area is the integral of h on [0, c] minus the integral
on [c, 2], computed from the antiderivative and checked against a Riemann sum.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return 1.5 - (x - 1) ** 2


def g(x):
    return x / 2


C = (3 + math.sqrt(17)) / 4
assert abs(0.5 + 1.5 * C - C * C) < 1e-12 and 1 < C < 2


def H(x):
    return x / 2 + 0.75 * x * x - x ** 3 / 3


AREA = (H(C) - H(0)) - (H(2) - H(C))
xs = np.linspace(0, 2, 200001)
riemann = float(np.mean(np.abs(f(xs) - g(xs))) * 2)
assert abs(AREA - riemann) < 1e-4 and abs(AREA - 1.4394) < 1e-4
ALT = ("The same axes and graphs as the previous figure: a parabola f with its top at (1, 1.5) and the line g = x/2. "
       "The region between the two graphs over the interval from 0 to 2 is shaded. The graphs cross near x = 1.78, so "
       "the shaded region has a large piece where f is above g and a small piece near x = 2 where g is above f.")


@figure("n3-ms-l1-distance", size=(FULL, 2.1), alt=ALT)
def l1(c):
    c.axes(0, 2.1, -0.6, 1.6, xticks=[0, 1, 2], xticklabels=["", "1", "2"], yticks=[0.5, 1, 1.5])
    xs = np.linspace(0, 2, 121)
    c.region([(x, f(x)) for x in xs] + [(x, g(x)) for x in xs[::-1]])
    c.function(f, 0, 2, color="accent", width=1.2)
    c.function(g, 0, 2, color="ink", width=0.8)
    c.label((1.7, f(1.7)), "f", pos="above right", color="accent")
    c.label((2, g(2)), "g", pos="right")
    c.label((0.85, 0.85), r"d_1(f, g)", pos="center", size="footnotesize")
