"""G3, Chapter 12, fig:ccs-beyond.

The circle of radius r = 0.7 (dashed), and the curves rho(t) = r + a sin(N t) in polar coordinates for N = 12 and
N = 40, with the amplitude a chosen by bisection so that the length is 2 pi. The two panels show the two curves.

The method: the program finds a by bisection on the length, which grows with a, computed by the trapezoid rule on a
fine grid. It checks that both lengths are 2 pi, that the amplitude for N = 40 is smaller, and that N a is close to
the limit b with mean(sqrt(r^2 + b^2 cos^2 x)) = 1 over a period, the value for large N.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = 0.7
T = np.linspace(0, 2 * math.pi, 200001)


def length(a, n):
    rho, drho = R + a * np.sin(n * T), a * n * np.cos(n * T)
    f = np.sqrt(rho ** 2 + drho ** 2)
    return float(((f[1:] + f[:-1]) / 2 * np.diff(T)).sum())


def bisect(g, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


AMP = {n: bisect(lambda a: length(a, n) - 2 * math.pi, 0, 0.3) for n in (12, 40)}
for n, a in AMP.items():
    assert abs(length(a, n) - 2 * math.pi) < 1e-9
assert AMP[40] < AMP[12]
X = np.linspace(0, 2 * math.pi, 20001)
BLIM = bisect(lambda b: float(np.sqrt(R ** 2 + b ** 2 * np.cos(X) ** 2).mean()) - 1, 0, 3)
assert abs(40 * AMP[40] - BLIM) < 0.01 and abs(12 * AMP[12] - BLIM) < 0.05
ALT = ("Two panels. In each, a dashed circle and a closed wavy curve that runs around it, crossing it again and "
       "again. Left: twelve waves with a visible amplitude. Right: forty smaller waves, closer to the circle. Both wavy "
       "curves have the length 2 pi.")


def curve(n):
    t = np.linspace(0, 2 * math.pi, 40 * n + 1)
    rho = R + AMP[n] * np.sin(n * t)
    return np.stack([rho * np.cos(t), rho * np.sin(t)], axis=1)


@figure("g3-ccs-beyond", size=(FULL * 0.9, 2.0), panels=2, alt=ALT)
def beyond(a, b):
    for ax, n in ((a, 12), (b, 40)):
        ax.circle((0, 0), R, color="muted", width=0.6, dash="dashed")
        ax.path(curve(n), color="accent", width=0.9, closed=True)
        ax.label((0, 0), f"N = {n}", pos="center", size="footnotesize")
