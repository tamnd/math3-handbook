"""G3, Chapter 8, fig:geo-paraboloid.

Two geodesics of the paraboloid z = x^2 + y^2, chart (r cos u, r sin u, r^2), that come in from the circle r = 1.6
with the Clairaut constants c = 0.25 and c = 0.6, turn on the circle r = c and go out again. Left: in space. Right:
seen from above, with the circles r = c dashed.

The method: the program solves the geodesic equations by the Runge-Kutta method (alg:geo-integrate). It checks that
the least value of r is c, to 1e-6, and that the angle u turned on the way in equals the integral of
c sqrt(1 + 4 r^2) / (r sqrt(r^2 - c^2)) from c to 1.6, to 1e-6. With r = c cosh t that integral has no singular end.
"""

import math

import numpy as np

from g3kit import Scene, grid
from geokit import geodesic, revolution_symbols
from mhb.figlib import FULL, figure

R0 = 1.6
GAM = revolution_symbols(lambda r: r, lambda r: 1.0, lambda r: 1 + 4 * r * r, lambda r: 8 * r)


def X(u, r):
    return np.array([r * math.cos(u), r * math.sin(u), r * r])


def turn(c, n=20000):
    """The integral of c sqrt(1 + 4 r^2) / (r sqrt(r^2 - c^2)) dr from c to R0, by Simpson's rule in r = c cosh t."""
    tmax = math.acosh(R0 / c)
    t = np.linspace(0, tmax, n + 1)
    r = c * np.cosh(t)
    f = c * np.sqrt(1 + 4 * r * r) / r
    return float((f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum()) * tmax / (3 * n))


CURVES = []
for c in (0.25, 0.6):
    cos0 = c / R0
    sin0 = math.sqrt(1 - cos0 ** 2)
    ys = geodesic(GAM, [0.0, R0, cos0 / R0, -sin0 / math.sqrt(1 + 4 * R0 * R0)], 12.0, 24000)
    back = np.argmax((ys[:, 1] > R0) & (np.arange(len(ys)) > 10))
    ys = ys[: back + 1]
    i = int(np.argmin(ys[:, 1]))
    j = i if ys[i, 3] > 0 else i + 1          # the step where r' turns from negative to positive
    a0, a1 = ys[j - 1], ys[j]
    w = a0[3] / (a0[3] - a1[3])
    u_turn = (1 - w) * a0[0] + w * a1[0]
    rmin = ys[:, 1].min()
    assert abs(rmin - c) < 1e-6 and abs(u_turn - turn(c)) < 1e-6, (rmin - c, u_turn - turn(c))
    CURVES.append((c, ys))
assert abs(ys[-1, 1] - R0) < 1e-2
ALT = ("Two panels. Left: a bowl-shaped surface with two curves that come down its side, swing round the bottom "
       "without reaching the lowest point, and climb out again. Right: the same curves seen from above, each "
       "touching a dashed circle centred on the axis and turning back there.")
COLORS = ["series1", "series2"]
VIEW = {"view": (-60, 58), "alt": ALT}


@figure("g3-geo-paraboloid", size=(FULL, 2.4), panels=2, ratios=(1.2, 1.0), share=False, **VIEW)
def paraboloid(a, b):
    s = Scene(a)
    s.surface(grid(X, 0, 2 * math.pi, 0.0, R0, 36, 10), color="light", edge="muted", width=0.03, k=(0.15, 0.7))
    for k, (c, ys) in enumerate(CURVES):
        s.curve([X(u, r) for u, r in ys[::12, :2]], color=COLORS[k], width=1.0, bias=0.2)
    s.draw()
    b.camera = None
    th = np.linspace(0, 2 * math.pi, 181)
    b.path(np.c_[R0 * np.cos(th), R0 * np.sin(th)], color="muted", width=0.5)
    for k, (c, ys) in enumerate(CURVES):
        b.path(np.c_[c * np.cos(th), c * np.sin(th)], color=COLORS[k], width=0.5, dash="dashed")
        b.curve(np.c_[ys[::20, 1] * np.cos(ys[::20, 0]), ys[::20, 1] * np.sin(ys[::20, 0])], color=COLORS[k],
                width=1.0)
    b.point((0, 0), r=1.2)
