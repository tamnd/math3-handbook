"""N3, Chapter 1, fig:ms-uniform-distance.

The uniform distance of two functions on [0, 2]: f(x) = 3/2 - (x - 1)^2 and g(x) = x/2. The largest vertical gap
between the graphs is at x = 3/4, where f - g = 17/16, so d_infinity(f, g) = 17/16.

The method: the difference h = f - g = 1/2 + 3x/2 - x^2 has its maximum 17/16 at x = 3/4, and |h| is at most 1/2 at
the two ends; the program checks this on a fine grid and in exact fractions at x = 3/4.
"""

from fractions import Fraction as F

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return 1.5 - (x - 1) ** 2


def g(x):
    return x / 2


X0 = F(3, 4)
assert F(3, 2) - (X0 - 1) ** 2 - X0 / 2 == F(17, 16)
xs = np.linspace(0, 2, 20001)
gap = np.abs(f(xs) - g(xs))
assert abs(gap.max() - 17 / 16) < 1e-9 and abs(xs[gap.argmax()] - 0.75) < 1e-3
ALT = ("Axes with x from 0 to 2. A parabola f opens downward with its top at (1, 1.5), and the line g = x/2 rises "
       "from 0 to 1. A double arrow at x = 3/4 joins the line to the parabola; it is the largest vertical gap "
       "between the graphs, labelled as the uniform distance of f and g.")


@figure("n3-ms-uniform-distance", size=(FULL, 2.1), alt=ALT)
def uniform(c):
    c.axes(0, 2.1, -0.6, 1.6, xticks=[0, 0.75, 1, 2], xticklabels=["", "3/4", "1", "2"], yticks=[0.5, 1, 1.5])
    c.function(f, 0, 2, color="accent", width=1.2)
    c.function(g, 0, 2, color="ink", width=0.8)
    a, b = (0.75, g(0.75)), (0.75, f(0.75))
    c.arrow(a, b, color="ink", width=0.7, both=True)
    c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), r"d_\infty(f, g)", pos="right",
            size="footnotesize")
    c.label((1.7, f(1.7)), "f", pos="above right", color="accent")
    c.label((2, g(2)), "g", pos="right")
