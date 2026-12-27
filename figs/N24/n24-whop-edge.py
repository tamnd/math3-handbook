"""N24, Chapter 9, fig:whop-edge. The solution 4 - 2 exp(-x/2) of u(x) = 1 + (3/8) int_0^oo exp(-|x - y|) u(y) dy.

The program puts the solution into the equation: the integral is split at y = x, and each part is done with the trapezoidal rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def u(x):
    return 4 - 2 * np.exp(-np.asarray(x, float) / 2)


def right_side(x):
    """1 + (3/8) times the integral of exp(-|x - y|) u(y) over 0 < y < x + 40."""
    total = 0.0
    for a, b in ((0, x), (x, x + 40)):
        y = np.linspace(a, b, 40001)
        total += np.trapezoid(np.exp(-np.abs(x - y)) * u(y), y)
    return 1 + 3 / 8 * total


assert all(np.isclose(right_side(x), u(x), atol=1e-5) for x in (0.0, 0.5, 2.0, 7.0))
assert np.isclose((4 - u(3)) / (4 - u(5)), math.e)

ALT = ("A curve over x from 0 to 10. It starts at the height 2 for x = 0, rises quickly at first and then slowly, and comes "
       "close to a dashed horizontal line at the height 4. At x = 2 the height is 3.26.")


@figure("n24-whop-edge", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def edge(c):
    c.axes(0, 10, 0, 4.4, xlabel="x", ylabel="u(x)", xticks=[2, 4, 6, 8, 10], yticks=[1, 2, 3, 4], over=0.4)
    c.segment((0, 4), (10, 4), color="muted", width=0.8, dash="dashed")
    c.curve([(x, float(u(x))) for x in np.linspace(0, 10, 121)], color="series1")
    c.point((0, 2), color="series1", r=2.0)
    c.label((4.2, 2.9), r"4 - 2e^{-x/2}", pos="right", color="series1", size="footnotesize")
