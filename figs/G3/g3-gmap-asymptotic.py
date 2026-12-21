"""G3, Chapter 5, fig:gmap-asymptotic.

Left: the saddle z = xy over the disc x^2 + y^2 <= 1. Here e = g = 0 in the chart (x, y), so the asymptotic
directions at every point are the coordinate directions, and the asymptotic curves are the lines of the surface with
x constant (series1) and y constant (series2). Right: the torus with A = 2 and R = 0.8 and the chart of the chapter,
where e = -cos v (A + R cos v), f = 0, g = -R. The inner half, cos v < 0, is hyperbolic, and the asymptotic curves
solve du/dv = +-sqrt(R / (-cos v (A + R cos v))). They run from the top circle v = pi/2 to the bottom circle
v = 3 pi/2 (the parabolic circles, drawn in ink) and meet them tangentially. The outer half has no asymptotic
directions and is left light.

The method: u(v) is the integral of the right side, with v = pi - (pi/2) cos s for 0 <= s <= pi, which takes the
square root singularity at the ends away; the program then checks that II(alpha') = e u'^2 + g v'^2 is zero along
the curves, and that the line x = c on the saddle has zero normal curvature.
"""

import math

import numpy as np

from g3kit import Scene, derivs, grid
from mhb.figlib import FULL, figure

AT, RT = 2.0, 0.8
VIEW = (-35, 35)
NS = 400


def sadd(x, y):
    return np.array([x, y, x * y])


def torus(u, v):
    return np.array([(AT + RT * math.cos(v)) * math.cos(u), (AT + RT * math.cos(v)) * math.sin(u), RT * math.sin(v)])


def rate(v):
    return math.sqrt(RT / (-math.cos(v) * (AT + RT * math.cos(v))))


SS = np.linspace(0, math.pi, NS + 1)
VS = math.pi - math.pi / 2 * np.cos(SS)
IG = [rate(v) * math.pi / 2 * math.sin(s) if 0 < s < math.pi else 0.0 for s, v in zip(SS, VS)]
IG[0] = math.sqrt(2 * RT / AT * math.pi / 2)        # the limits at the ends, from -cos v ~ (pi/2)(s^2/2)
IG[-1] = IG[0]
US = np.concatenate([[0], np.cumsum((np.array(IG[1:]) + np.array(IG[:-1])) / 2 * np.diff(SS))])


def asym(u0, sign):
    return [torus(u0 + sign * (u - US[NS // 2]), v) for u, v in zip(US[::8], VS[::8])]


for sign in (1, -1):
    for i in range(20, NS - 20, 37):
        u, v = sign * (US[i] - US[NS // 2]), VS[i]
        du = sign * (US[i + 1] - US[i - 1])
        dv = VS[i + 1] - VS[i - 1]
        e, g = -math.cos(v) * (AT + RT * math.cos(v)), -RT
        assert abs(e * du * du + g * dv * dv) < 2e-3 * (du * du + dv * dv)
for c in (-0.5, 0.3):
    d1, d2, _ = derivs(lambda t: sadd(c, t), 0.2)
    n = np.array([-0.2, -c, 1.0])
    assert abs(d2 @ n) < 1e-9
ALT = ("Two panels. Left: a saddle surface covered by two families of straight lines, one family in each "
       "direction. Right: a doughnut seen from above, with its inner half shaded and covered by two families of curves "
       "that wind across it from the top circle to the bottom circle, meeting those circles tangentially; the outer "
       "half is pale and bare.")


@figure("g3-gmap-asymptotic", size=(FULL, 2.5), panels=2, ratios=(0.85, 1.15), share=False, view=VIEW, alt=ALT)
def asymptotic(a, b):
    s = Scene(a)
    disc = lambda r, t: sadd(r * math.cos(t), r * math.sin(t))
    s.surface(grid(disc, 0, 1, 0, 2 * math.pi, 8, 36), color="muted", edge="muted", width=0.02, k=(0.5, 0.93))
    for c in np.linspace(-0.875, 0.875, 8):
        h = math.sqrt(1 - c * c)
        s.curve([sadd(c, t) for t in np.linspace(-h, h, 13)], color="series1", width=0.8, bias=0.05)
        s.curve([sadd(t, c) for t in np.linspace(-h, h, 13)], color="series2", width=0.8, bias=0.05)
    s.draw()
    s = Scene(b)
    s.surface(grid(torus, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 40, 10), color="light", edge="light",
              width=0.02, k=(0.75, 0.97))
    s.surface(grid(torus, 0, 2 * math.pi, math.pi / 2, 3 * math.pi / 2, 40, 10), color="muted", edge="muted",
              width=0.02, k=(0.45, 0.85))
    for u0 in np.linspace(0, 2 * math.pi, 13)[:-1]:
        s.curve(asym(u0, 1), color="series1", width=0.7, bias=0.05)
        s.curve(asym(u0, -1), color="series2", width=0.7, bias=0.05)
    for v in (math.pi / 2, -math.pi / 2):
        s.curve([torus(u, v) for u in np.linspace(0, 2 * math.pi, 97)], color="ink", width=0.8, bias=0.06)
    s.draw()
