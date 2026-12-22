"""N7, Chapter 12, fig:lcvx-bump. The bump psi(x) = exp(-1/(1 - x^2)) on R and its first two derivatives.

psi' = -2x psi / (1 - x^2)^2 and psi'' = (6x^4 - 2) psi / (1 - x^2)^4 for |x| < 1, and all three are 0 for
|x| >= 1. The program checks the formulas against finite differences, checks psi(0) = 1/e and psi''(0) = -2/e, and
checks that the three functions are below 1e-8 for |x| > 0.99. The
first derivative has its extrema 0.798 at x = -0.760 and x = 0.760 (with signs), and the second derivative has
the minimum -1.530 at x = +-0.611 and the maximum 7.750 at x = +-0.895.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def psi(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = np.exp(-1 / (1 - x[m] ** 2))
    return out


def dpsi(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = -2 * x[m] / (1 - x[m] ** 2) ** 2 * np.exp(-1 / (1 - x[m] ** 2))
    return out


def ddpsi(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = (6 * x[m] ** 4 - 2) / (1 - x[m] ** 2) ** 4 * np.exp(-1 / (1 - x[m] ** 2))
    return out


_x = np.linspace(-1.2, 1.2, 2401)
_h = 1e-5
assert np.max(np.abs((psi(_x + _h) - psi(_x - _h)) / (2 * _h) - dpsi(_x))) < 1e-5
assert np.max(np.abs((dpsi(_x + _h) - dpsi(_x - _h)) / (2 * _h) - ddpsi(_x))) < 1e-4
assert abs(psi(0.0) - 1 / math.e) < 1e-15 and abs(ddpsi(0.0) + 2 / math.e) < 1e-15
assert np.max(np.abs(np.concatenate([psi(_x), dpsi(_x), ddpsi(_x)])[np.tile(np.abs(_x) > 0.99, 3)])) < 1e-8
D1MAX = float(np.max(dpsi(_x)))
D2MAX, D2MIN = float(np.max(ddpsi(_x))), float(np.min(ddpsi(_x)))
assert abs(D1MAX - 0.798) < 1e-3 and abs(D2MAX - 7.750) < 1e-3 and abs(D2MIN + 1.530) < 1e-3

ALT = ("Three panels on the interval from -1.2 to 1.2. Left: the bump, a smooth hill of height 1/e at 0 that "
       "falls to 0 at -1 and 1 and stays 0 outside, meeting the axis with no corner. Middle: its first "
       "derivative, positive on the left half and negative on the right half, an odd function. Right: its second "
       "derivative, negative in a W-shaped dip around 0 and positive in two tall narrow peaks "
       "near -0.9 and 0.9. All three curves flatten into the axis before reaching -1 and 1.")


def side(c, y0, y1, ticks, lab):
    c.axes(-1.2, 1.2, y0, y1, xlabel="x", ylabel="", xticks=[-1, 1], yticks=ticks, origin=(0, 0), over=0.15, zero="")
    c.caption = lab


@figure("n7-lcvx-bump", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def bump(a, b, c):
    side(a, 0, 0.45, [0.2, 0.4], r"$\psi$")
    a.function(lambda x: float(psi(x)), -1.2, 1.2, n=400, color="series1")
    side(b, -0.9, 0.9, [-0.5, 0.5], r"$\psi'$")
    b.function(lambda x: float(dpsi(x)), -1.2, 1.2, n=400, color="series1")
    side(c, -1.8, 8.2, [2, 4, 6, 8], r"$\psi''$")
    c.function(lambda x: float(ddpsi(x)), -1.2, 1.2, n=600, color="series1")
