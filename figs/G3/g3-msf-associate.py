"""G3, Chapter 11, fig:msf-associate.

The associate family x_t = cos(t) c + sin(t) h of the catenoid c(u, v) = (cosh v cos u, cosh v sin u, v) and the
helicoid h(u, v) = (sinh v sin u, -sinh v cos u, u), for t = 0, pi/6, pi/3 and pi/2, on 0 <= u <= 2 pi and
|v| <= 1, with the curve v = 0.6 on each surface.

The method: the program checks that the curve v = 0.6 has the same length 2 pi cosh(0.6) on every x_t, by a sum
of chords, and that the unit normal of x_t at a few points of the curve does not depend on t. It also checks H = 0 on
each x_t at a few points.
"""

import math

import numpy as np

from g3kit import Scene, grid, unit_normal
from msfkit import mean_curvature
from mhb.figlib import FULL, figure

TS = [k * math.pi / 6 for k in range(4)]
V0 = 0.6
US = np.linspace(0, 2 * math.pi, 721)


def cat(u, v):
    return np.array([math.cosh(v) * math.cos(u), math.cosh(v) * math.sin(u), v])


def hel(u, v):
    return np.array([math.sinh(v) * math.sin(u), -math.sinh(v) * math.cos(u), u])


def member(t):
    return lambda u, v: math.cos(t) * cat(u, v) + math.sin(t) * hel(u, v)


for t in TS:
    x = member(t)
    pts = np.array([x(u, V0) for u in US])
    assert abs(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum() - 2 * math.pi * math.cosh(V0)) < 1e-4
    for u in (0.4, 2.5, 5.0):
        assert np.linalg.norm(unit_normal(x, u, V0) - unit_normal(cat, u, V0)) < 1e-8
        assert abs(mean_curvature(x, u, V0)) < 1e-5
ALT = ("Four surfaces in a row with a black curve on each. The first is a catenoid, a waisted tube around a vertical "
       "axis, with a circle on it. In the next two the tube opens along a vertical cut and twists, and the last is one "
       "turn of a helicoid, a spiral ramp, on which the curve is a helix.")


@figure("g3-msf-associate", size=(FULL, 2.3), panels=4, share=False, view=(-60, 15), alt=ALT)
def associate(*axs):
    for ax, t in zip(axs, TS):
        x = member(t)
        s = Scene(ax)
        s.surface(grid(x, 0, 2 * math.pi, -1, 1, 40, 10), color="accent", edge="accent", width=0.05, k=(0.2, 0.85))
        s.curve([x(u, V0) for u in US[::6]], color="ink", width=1.0, bias=0.03)
        s.draw()
