"""P8, Chapter 2, fig:rvd-shell. The density of the length of a standard Gaussian vector for n = 1, 3, 10, 30, 100.

The density is r^(n-1) exp(-r^2/2) / (2^(n/2-1) Gamma(n/2)) of eq:rvd-length-density. A dot on the axis marks the
point sqrt(n). The program checks that each density has the integral 1 and the second moment n, and that its maximum
is at sqrt(n - 1).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DIMS = (1, 3, 10, 30, 100)


def density(r, n):
    r = np.asarray(r, dtype=float)
    with np.errstate(divide="ignore"):
        logs = np.where(r > 0, (n - 1) * np.log(np.maximum(r, 1e-300)), 0.0 if n == 1 else -np.inf)
    return np.exp(logs - r * r / 2 - (n / 2 - 1) * math.log(2) - math.lgamma(n / 2))


grid = np.linspace(0, 20, 200001)
for n in DIMS:
    f = density(grid, n)
    assert math.isclose(np.trapezoid(f, grid), 1, abs_tol=1e-6)
    assert math.isclose(np.trapezoid(f * grid**2, grid), n, rel_tol=1e-6)
    assert math.isclose(grid[np.argmax(f)], math.sqrt(n - 1), abs_tol=1e-3)

ALT = ("Five density curves over the length from 0 to 13. The curve for n = 1 falls from 0.8 at the origin. The "
       "curves for n = 3, 10, 30 and 100 are bells of almost the same height and width, near the points 1.7, 3.2, "
       "5.5 and 10, which are marked with dots on the axis.")


@figure("p8-rvd-shell", size=(FULL, 1.9), aspect="auto", alt=ALT)
def shell(c):
    c.axes(0, 13.4, 0, 0.85, xlabel="r", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[0.4, 0.8], over=0.03)
    for n in DIMS:
        s = math.sqrt(n)
        xs = np.linspace(max(0.0, s - 2.9), s + 2.9, 121)
        c.curve([(float(x), float(y)) for x, y in zip(xs, density(xs, n))], color="accent", width=1.0)
        c.point((s, 0), color="ink", r=1.5)
        if n > 1:
            top = math.sqrt(n - 1)
            c.label((top, float(density(top, n))), rf"n = {n}", pos="above", size="footnotesize")
    c.label((0.35, float(density(0.35, 1))), r"n = 1", pos="right", size="footnotesize")
