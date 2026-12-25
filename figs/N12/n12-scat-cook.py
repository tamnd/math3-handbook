"""N12, Chapter 12, fig:scat-cook. The integrand of Cook's method for a Gaussian in R^3.

For phi(x) = exp(-|x|^2/2) in R^3 the free motion is explicit: |exp(-itH_0) phi|^2 = s^{-3/2} exp(-|x|^2/s) with
s = 1 + 4t^2. So ||V exp(-itH_0) phi||^2 = 4 pi s^{-3/2} times the integral of V(r)^2 exp(-r^2/s) r^2 dr, computed
by the trapezoid rule on [0, 2] with 2000 equal steps and on [2, 12 sqrt(s) + 12] with 4000 steps of equal ratio.
For the Gaussian the integral is also sqrt(pi)/4 (2 + 1/s)^{-3/2}, so the norm is pi^{3/4} (1 + 2s)^{-3/4}. The
curves show log10 of ||V exp(-itH_0) phi|| / ||V phi|| against log10 t for t from 10^-2 to 10^3, for V = exp(-|x|^2)
(solid) and V = 1/(1 + |x|) (dashed). The program checks the closed form for the Gaussian at every t, and that the slopes between t = 10^2 and 10^3 are -3/2 and -1,
within 0.01 and 0.05.
"""

import numpy as np

from mhb.figlib import FULL, figure

LT = np.linspace(-2, 3, 201)


def norm(v, t):
    s = 1 + 4 * t ** 2
    r = np.concatenate([np.linspace(0, 2, 2001), np.geomspace(2, 12 * np.sqrt(s) + 12, 4001)[1:]])
    f = v(r) ** 2 * np.exp(-r ** 2 / s) * r ** 2
    return float(np.sqrt(4 * np.pi * s ** -1.5 * np.trapezoid(f, r)))


def gauss(r):
    return np.exp(-r ** 2)


def coul(r):
    return 1 / (1 + r)


for x in LT:
    t = 10 ** x
    exact = np.pi ** 0.75 * (1 + 2 * (1 + 4 * t ** 2)) ** -0.75
    assert abs(norm(gauss, t) / exact - 1) < 1e-6, (t, norm(gauss, t), exact)
CURVES = {}
for name, v in (("gauss", gauss), ("coul", coul)):
    n0 = norm(v, 0.0)
    CURVES[name] = [(float(x), float(np.log10(norm(v, 10 ** x) / n0))) for x in LT]
SLOPE = {k: c[-1][1] - c[-41][1] for k, c in CURVES.items()}
assert abs(SLOPE["gauss"] + 1.5) < 0.01, SLOPE
assert abs(SLOPE["coul"] + 1) < 0.05, SLOPE
LOW = min(p[1] for c in CURVES.values() for p in c)

ALT = ("Against log10 t from -2 to 3, two curves of log10 of the norm of V exp(-itH_0) phi divided by its "
       "value at t = 0, both flat at 0 for small t. The solid curve for the Gaussian potential bends down to a "
       "straight line of slope -3/2, labelled -3/2, and ends near %.1f. The dashed curve for 1/(1 + |x|) bends "
       "down later to a line of slope -1, labelled -1, and ends near %.1f."
       % (CURVES["gauss"][-1][1], CURVES["coul"][-1][1]))


@figure("n12-scat-cook", size=(FULL, 2.4), aspect="auto", alt=ALT)
def cook(a):
    y0 = float(np.floor(LOW)) - 0.3
    a.axes(-2, 3, y0, 0.5, xlabel="\\log_{10} t", ylabel="", xticks=[-1, 0, 1, 2, 3],
           yticks=list(range(int(y0) + 1, 1)), origin=(-2, y0), zero="", over=0.15)
    a.curve(CURVES["gauss"], color="series1")
    a.curve(CURVES["coul"], color="series2", dash="dashed")
    g, c = CURVES["gauss"][-21], CURVES["coul"][-21]
    a.label(g, "-\\tfrac32", pos="below left", size="scriptsize", color="series1")
    a.label(c, "-1", pos="above right", size="scriptsize", color="series2")
