"""N7, Chapter 12, fig:lcvx-mollifier. A step function and its mollified versions.

g is 1 on [-1, 0), 2 on [0, 1) and 0 elsewhere. The mollifier is rho_eps(x) = rho(x/eps)/eps with rho = psi / int psi
and psi the bump of the chapter. The program computes g * rho_eps for eps = 0.5, 0.2 and 0.05 by a Riemann sum on a
fine grid, and checks that each one equals g at the points farther than eps from the jumps -1, 0 and 1, and that
it lies between 0 and 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

EPS = (0.5, 0.2, 0.05)
COL = ("series1", "series2", "series3")
DASH = ("solid", "dashed", "dotted")
JUMPS = (-1.0, 0.0, 1.0)


def g(x):
    x = np.asarray(x, float)
    return np.where((x >= -1) & (x < 0), 1.0, 0.0) + np.where((x >= 0) & (x < 1), 2.0, 0.0)


def psi(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = np.exp(-1 / (1 - x[m] ** 2))
    return out


_t = np.linspace(-1, 1, 20001)
_w = psi(_t)
_w = _w / _w.sum()


def mollify(x, e):
    """(g * rho_e)(x) = sum over t of g(x - e t) rho(t) dt."""
    return float(np.dot(g(x - e * _t), _w))


XS = np.linspace(-2, 2, 801)
CURVES = {e: [(float(x), mollify(x, e)) for x in XS] for e in EPS}
for e, pts in CURVES.items():
    for x, y in pts:
        assert -1e-12 <= y <= 2 + 1e-12
        if min(abs(x - j) for j in JUMPS) > e + 1e-9:
            assert abs(y - float(g(x))) < 1e-12, (e, x, y)
assert abs(sum(_w) - 1) < 1e-12 and abs(math.exp(-1) - float(psi(0.0))) < 1e-15

ALT = ("One panel on the interval from -2 to 2. A step function, shown in grey, is 0, then 1 on [-1, 0), then 2 "
       "on [0, 1), then 0 again. Three smooth curves follow it. The curve for epsilon = 0.5 is a broad smooth hill "
       "that rounds all the steps; the curve for 0.2 follows the steps more closely; the curve for 0.05 is almost "
       "the step itself, with steep smooth sides at -1, 0 and 1.")


@figure("n7-lcvx-mollifier", size=(FULL, 2.0), aspect="auto", alt=ALT)
def mollifier(c):
    c.axes(-2, 2, 0, 2.3, xlabel="x", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[1, 2], origin=(-2, 0),
           over=0.12, zero="")
    for a, b, y in ((-2, -1, 0), (-1, 0, 1), (0, 1, 2), (1, 2, 0)):
        c.path([(a, y), (b, y)], color="muted", width=1.6)
    for e, col, d in zip(EPS, COL, DASH):
        c.curve(CURVES[e], color=col, dash=d)
    for i, (e, col, d) in enumerate(zip(EPS, COL, DASH)):
        y = 2.15 - 0.3 * i
        c.path([(-1.95, y), (-1.65, y)], color=col, dash=d, width=1.2)
        c.label((-1.65, y), rf"\varepsilon = {e:g}", pos="right", size="scriptsize", color=col, gap=2)
