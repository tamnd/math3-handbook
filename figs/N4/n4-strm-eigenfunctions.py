"""N4, Chapter 8, fig:strm-eigenfunctions. The first four eigenfunctions of -((1+t) y')' = lambda (1+t) y on [0, 1]
with y(0) = y(1) = 0, the radial modes of a ring-shaped drum with the radii 1 and 2 (thm:strm-oscillation).

The program finds the eigenvalues by bisection on the Pruefer angle, solves for the eigenfunctions with the classical
Runge-Kutta method, scales them to the weighted norm 1, and checks the end value 0, the k - 1 zeros inside the interval,
the orthogonality with the weight 1 + t, and that lambda_k - (k pi)^2 lies between -0.13 and -0.11.
"""

import math

import numpy as np
from n4kit import rk4

from mhb.figlib import WIDE, figure, style


def theta1(lam, n=4000):
    f = lambda t, x: np.array([math.cos(x[0]) ** 2 / (1 + t) + lam * (1 + t) * math.sin(x[0]) ** 2])  # noqa: E731
    return float(rk4(f, [0.0], 0.0, 1.0, n)[1][-1][0])


def eigen(k):
    lo, hi = 0.0, 400.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if theta1(mid) < k * math.pi:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


EIG = [eigen(k) for k in range(1, 5)]
for k, lam in enumerate(EIG, 1):
    assert -0.13 < lam - (k * math.pi) ** 2 < -0.11


def mode(lam):
    f = lambda t, x: np.array([x[1] / (1 + t), -lam * (1 + t) * x[0]])  # noqa: E731
    ts, xs = rk4(f, [0.0, 1.0], 0.0, 1.0, 2000)
    y = xs[:, 0]
    return ts, y / math.sqrt(float(np.trapezoid(y * y * (1 + ts), ts)))


MODES = [mode(lam) for lam in EIG]
for k, (ts, y) in enumerate(MODES, 1):
    assert abs(y[-1]) < 1e-6
    assert int(np.sum(y[2:-1] * y[1:-2] < 0)) == k - 1
for j in range(4):
    for k in range(j):
        ts = MODES[j][0]
        assert abs(float(np.trapezoid(MODES[j][1] * MODES[k][1] * (1 + ts), ts))) < 1e-5

ALT = ("Four curves on the interval from 0 to 1, all zero at both ends, with one, two, three and four humps. The "
       "humps are higher on the left than on the right, since the weight 1 + t is smaller on the left, and the zeros "
       "lie close to the points where the sine functions have their zeros.")
H_IN = 2.0
COL = ["series1", "series2", "series3", "series4"]
DASH = ["solid", "dashed", "dotted", "dash dot"]


@figure("n4-strm-eigenfunctions", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def eigenfunctions(c):
    c.view(-0.08, 1.12, -1.75, 1.85)
    c.axes(0, 1.06, -1.6, 1.7, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[-1, 1], over=0.06, halo=True)
    for k, (ts, y) in enumerate(MODES):
        c.path(list(zip(ts.tolist(), y.tolist())), color=COL[k], width=style.CURVE if k == 0 else style.VECTOR,
               dash=DASH[k])
