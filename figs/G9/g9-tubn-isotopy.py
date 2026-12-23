"""G9, Chapter 5, fig:tubn-isotopy. A closed curve that moves in the plane, and a field that carries it.

F_t(u) = c(t) + r(t, u) (cos u, sin u) with c(t) = (1.9 t, 0.45 sin(pi t)) and r(t, u) = 0.62 (1 - 0.25 t + 0.22 t cos(3 u)).
(a) t = 0, 1/4, 1/2, 3/4, 1. (b) The velocity at t = 1/2. (c) The field cut(l) (c' + l r_t (cos u, sin u)) at the point
c + l r (cos u, sin u), where cut is 1 for l <= 1.15 and 0 for l >= 1.7. The program checks the velocity with differences,
that the field agrees with it on the curve, and that it is zero on the dashed curve.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

TAU, END = 2 * math.pi, 1.7
U = np.linspace(0, TAU, 145)


def centre(t):
    return np.array([1.9 * t, 0.45 * math.sin(math.pi * t)])


def radius(t, u):
    return 0.62 * (1 - 0.25 * t + 0.22 * t * np.cos(3 * u))


def ray(u):
    return np.stack([np.cos(u), np.sin(u)], axis=-1)


def curve(t, u, l=1.0):
    return centre(t) + l * radius(t, u)[..., None] * ray(u)


def cut(l):
    s = min(1.0, max(0.0, (l - 1.15) / (END - 1.15)))
    return 1 - s * s * (3 - 2 * s)


def field(t, u, l):
    dc = np.array([1.9, 0.45 * math.pi * math.cos(math.pi * t)])
    dr = 0.62 * (-0.25 + 0.22 * np.cos(3 * u))
    return cut(l) * (dc + l * dr * ray(u))


for u in U[::12]:
    e = 1e-5
    assert np.allclose((curve(0.5 + e, u) - curve(0.5 - e, u)) / (2 * e), field(0.5, u, 1.0), atol=1e-6)
    assert np.allclose(field(0.5, u, END), 0)

ALT = ("Three panels. On the left, five positions of a closed curve that moves from left to right and becomes a rounded "
       "triangle. In the middle, one position with arrows along it that show its velocity. On the right, the same position in a "
       "larger dashed curve: arrows fill the region, get short towards the dashed curve and vanish there.")


@figure("g9-tubn-isotopy", size=(FULL, 1.6), panels=3, share=False, ratios=(1.45, 1.0, 1.0), alt=ALT)
def isotopy(a, b, c):
    a.view(-0.75, 2.6, -1.05, 1.35)
    for k, t in enumerate((0, 0.25, 0.5, 0.75, 1)):
        ends = t in (0, 1)
        a.path(curve(t, U), color="series1" if ends else tint("series1", 0.45), width=1.5 if ends else 0.9, closed=True)
    a.label((0, -0.86), "F_0(S)", pos="center", color="series1")
    a.label((1.9, -0.86), "F_1(S)", pos="center", color="series1")
    mid = centre(0.5)
    for ax in (b, c):
        ax.view(mid[0] - 1.15, mid[0] + 1.25, mid[1] - 1.05, mid[1] + 1.05)
        ax.path(curve(0.5, U), color="series1", width=1.5, closed=True)
    for u in np.linspace(0, TAU, 19)[:-1]:
        p = curve(0.5, u)
        b.arrow(p, p + 0.19 * field(0.5, u, 1.0), color="series2", width=0.7)
    c.path(curve(0.5, U, END), color="muted", width=0.8, dash="dashed", closed=True)
    step = 0.17
    for x in np.arange(-1.1, 1.2, step):
        for y in np.arange(-1.02, 1.1, step):
            u = math.atan2(y, x)
            l = math.hypot(x, y) / float(radius(0.5, u))
            v = 0.075 * field(0.5, u, l)
            if l < END and np.linalg.norm(v) > 0.02:
                p = mid + (x, y)
                c.arrow(p - v / 2, p + v / 2, color="series2", width=0.5)
