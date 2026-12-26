"""P6, Chapter 4, fig:bdg-ratios. The moments of the maximum of |B| on [0, 1] against the two sides of the inequality.

The exact mean E (B*_1)^p = 2^(1 - p/2)/Gamma(p/2) int_0^infty u^(p-1)/cosh u du of eq:bdg-sup-moments for p in (0, 4]
(solid), the right side E <B>_1^(p/2) = 1 (horizontal line), and the lower bound E |B_1|^p = 2^(p/2) Gamma((p+1)/2)/
sqrt(pi) (dashed). The dots are sample means at p = 0.5, 1, ..., 4 from 20000 paths with 200 steps, from numpy's default
generator with the seed 62, with the maximum of each step drawn as the larger of two bridge maxima, as in the function
Sup of examples/P6/maxima. The program checks the values 1.2533, 1.8319 and 5.9337 of ex:bdg-ratio and that each dot is
within four standard errors of the curve.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _bdg import curve, paths


def sech_integral(p):
    """int_0^infty u^(p-1)/cosh u du: the part over (0, 1) after the substitution v = u^p, the rest directly, both by
    Simpson's rule."""
    v = np.linspace(0, 1, 20001)
    f = 1 / np.cosh(v ** (1 / p)) / p
    u = np.linspace(1, 60, 200001)
    g = u ** (p - 1) / np.cosh(u)
    return simpson(f, v) + simpson(g, u)


def simpson(f, x):
    h = x[1] - x[0]
    return float(h / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum()))


def moment(p):
    return 2 ** (1 - p / 2) / math.gamma(p / 2) * sech_integral(p)


def lower(p):
    return 2 ** (p / 2) * math.gamma((p + 1) / 2) / math.sqrt(math.pi)


STEPS, H = 200, 1 / 200
RNG = np.random.default_rng(62)
P = paths(RNG, 20000, STEPS, 1.0)
X, Y = P[:, :-1], P[:, 1:]
UP = (X + Y + np.sqrt((Y - X) ** 2 - 2 * H * np.log(RNG.uniform(size=X.shape)))) / 2
DOWN = (-X - Y + np.sqrt((Y - X) ** 2 - 2 * H * np.log(RNG.uniform(size=X.shape)))) / 2
SUP = np.maximum(UP, DOWN).max(axis=1)
PS = [0.5 * k for k in range(1, 9)]
DOTS = [(p, float((SUP ** p).mean()), float((SUP ** p).std() / math.sqrt(len(SUP)))) for p in PS]

assert round(moment(1), 4) == 1.2533 and round(moment(2), 4) == 1.8319 and round(moment(4), 4) == 5.9337
assert all(abs(m - moment(p)) < 4 * se for p, m, se in DOTS)
assert moment(4) < 6.5 and all(moment(p) > lower(p) for p in PS)

ALT = ("A plot against p from 0 to 4. A solid curve starts at 1 and rises to about 5.9 at p = 4. A dashed curve "
       "below it also starts at 1, dips to about 0.8 near p = 1, comes back to 1 at p = 2, and rises to 3 at p = 4. "
       "A horizontal line stays at the height 1. Dots at p = 0.5, 1, "
       "and so on up to 4 lie on the solid curve.")


@figure("p6-bdg-ratios", size=(FULL * 0.75, 2.2), aspect="auto", alt=ALT)
def ratios(c):
    c.axes(0, 4, 0, 6.5, xlabel="p", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4, 5, 6], over=0.15)
    c.path([(0, 1), (4, 1)], color="muted", width=0.6)
    c.path(curve(lower, 0.02, 4), color="series2", width=0.7, dash="dashed")
    c.path(curve(moment, 0.05, 4, 100), color="series1", width=0.8)
    c.scatter([(p, m) for p, m, _ in DOTS], color="ink", r=1.6)
