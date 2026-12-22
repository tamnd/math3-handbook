"""G8, Chapter 1, fig:rmet-cone.

Three surfaces of revolution with the metric dr^2 + f(r)^2 dtheta^2, for 0 <= r <= 2. Left: f(r) = r/2, a cone whose
profile makes the angle 30 degrees with the axis, since sin 30 = 1/2. Middle: f(r) = r, the flat disc. Right: the
smooth cap f'(r) = 1/2 + e^{-(r/0.4)^2}/2, f(0) = 0, which has f'(0) = 1, is odd, and equals r/2 + c for large r.

The program checks the angle of the cone, that f is odd to third order at 0, and that f'(2) = 1/2 to 1e-10. The
constant is c = 0.1 sqrt(pi) = 0.1772.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from rmetkit import Scene, grid

T, L, W = 2 * math.pi, 2.0, 0.4


def f(r):
    return r / 2 + W * math.sqrt(math.pi) / 4 * math.erf(r / W)


def df(r):
    return 0.5 + 0.5 * math.exp(-(r / W) ** 2)


assert abs(math.degrees(math.asin(0.5)) - 30) < 1e-12
assert abs(df(L) - 0.5) < 1e-10 and df(0) == 1
assert abs(f(L) - L / 2 - 0.1772) < 5e-5
assert abs((f(1e-3) + f(-1e-3))) < 1e-15
RS = [L * (i / 32) ** 1.4 for i in range(33)]


def rise(r, n=400):
    h = r / n
    return sum(math.sqrt(1 - df((i + 0.5) * h) ** 2) * h for i in range(n))


CAP = [(f(r), -rise(r)) for r in RS]
CONE = [(r / 2, -r * math.sqrt(3) / 2) for r in RS]
DISC = [(r, 0.0) for r in RS]
ALT = ("Three surfaces seen from a little above: a pointed cone, a flat disc, and a cone whose tip is replaced by a "
       "round cap.")


@figure("g8-rmet-cone", size=(FULL, 1.75), panels=3, share=True, view=(-60, 20), alt=ALT)
def cone(a, b, c):
    for ax, prof, col, mid in ((a, CONE, "series2", 0), (b, DISC, "series1", 0), (c, CAP, "series3", 0)):
        s = Scene(ax)
        z0 = (prof[0][1] + prof[-1][1]) / 2
        P = np.array([[np.array([p * math.cos(t), p * math.sin(t), z - z0]) for p, z in prof]
                      for t in np.linspace(0, T, 37)])
        s.surface(P, color=col, edge=col, width=0.05, k=(0.35, 0.88))
        if col != "series3":
            s.dot((0, 0, prof[0][1] - z0), r=0.05, bias=0.5)
        s.draw()
