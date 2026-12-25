"""G3, Chapter 12, fig:ccs-opening.

Left: the pseudosphere Phi(u, v) = (cos u / v, sin u / v, psi(log v)) for 1 <= v <= 6 (ex:ccs-pseudosphere-map), with
psi(s) = arcosh(e^s) - sqrt(1 - e^(-2s)), and the images of some geodesics of the half-plane. Right: the strip
0 <= u <= 2 pi, 1 <= v <= 6 of the half-plane with the same geodesics: three half-circles with centres on the u-axis and
two vertical lines.

The method: the program checks that psi' = sqrt(1 - e^(-2s)), so that the profile has unit speed, that Phi has
E = G = 1/v^2 and F = 0 (eq:ccs-hyperbolic-metric), and that the half-circles solve the geodesic equations
eq:ccs-hyperbolic-geodesics in the parameter of unit hyperbolic speed.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

VMAX = 6.0
CIRCLES = [(2.0, 2.0), (4.4, 1.6), (math.pi, 3.0)]     # (centre, radius)
LINES = [2.5, 4.0]


def psi(s):
    return math.acosh(max(1.0, math.exp(s))) - math.sqrt(max(0.0, 1 - math.exp(-2 * s)))


def phi(u, v):
    return np.array([math.cos(u) / v, math.sin(u) / v, psi(math.log(v))])


for s in np.linspace(0.05, 2, 9):
    d = (psi(s + 1e-6) - psi(s - 1e-6)) / 2e-6
    assert abs(d - math.sqrt(1 - math.exp(-2 * s))) < 1e-7
for u in np.linspace(0.3, 6, 5):
    for v in np.linspace(1.2, 5.5, 5):
        xu, xv = partials(phi, u, v, 1e-6)
        assert abs(xu @ xu - 1 / v ** 2) < 1e-7 and abs(xv @ xv - 1 / v ** 2) < 1e-7 and abs(xu @ xv) < 1e-7


def half_circle(c, r, t):
    """The point of the half-circle (c, r) at the hyperbolic arc length t from its top: (c + r tanh t, r sech t)."""
    return np.array([c + r * math.tanh(t), r / math.cosh(t)])


for c, r in CIRCLES:
    for t in np.linspace(-1.5, 1.5, 7):
        h = 1e-4
        p0, p1, m1 = half_circle(c, r, t), half_circle(c, r, t + h), half_circle(c, r, t - h)
        d1, d2 = (p1 - m1) / (2 * h), (p1 - 2 * p0 + m1) / h ** 2
        u, v = p0
        assert abs(d1 @ d1 - v * v) < 1e-7
        assert abs(d2[0] - 2 * d1[0] * d1[1] / v) < 1e-5 and abs(d2[1] + (d1[0] ** 2 - d1[1] ** 2) / v) < 1e-5


def arc(c, r):
    """The part of the half-circle (c, r) with v >= 1."""
    t1 = math.acosh(r)
    return [half_circle(c, r, t) for t in np.linspace(-t1, t1, 161)]


ALT = ("Two panels. Left: a pseudosphere, a horn that is widest at its flat bottom rim and narrows upward to an open "
       "neck, where the picture is cut off, with three curves that rise from the rim, turn and fall back to it, and "
       "two meridians that run straight up. Right: a horizontal strip of the half-plane above the line v = 1 with "
       "three half-circle arcs that start and end on that line and two vertical lines; these are the same curves.")
STYLE = [("series1", 1.0), ("series2", 1.0), ("series3", 1.0)]


@figure("g3-ccs-opening", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.35), view=(180, 14), alt=ALT)
def opening(a, b):
    s = Scene(a)
    s.surface(grid(phi, 0, 2 * math.pi, 1, VMAX, 48, 30), color="muted", edge="muted", width=0.03, k=(0.55, 0.95))
    for (c, r), (col, wd) in zip(CIRCLES, STYLE):
        s.curve([phi(p[0], p[1]) for p in arc(c, r)], color=col, width=wd, bias=0.1)
    for u in LINES:
        s.curve([phi(u, v) for v in np.linspace(1, VMAX, 60)], color="ink", width=0.7, bias=0.1)
    s.draw()
    b.path([(0, 1), (2 * math.pi, 1)], color="ink", width=0.6)
    b.path([(0, VMAX), (2 * math.pi, VMAX)], color="muted", width=0.4, dash="dashed")
    for u in (0, 2 * math.pi):
        b.path([(u, 1), (u, VMAX)], color="muted", width=0.4, dash="dashed")
    b.path([(0, 0), (2 * math.pi, 0)], color="muted", width=0.4)
    for (c, r), (col, wd) in zip(CIRCLES, STYLE):
        b.path(arc(c, r), color=col, width=wd)
    for u in LINES:
        b.path([(u, 1), (u, VMAX)], color="ink", width=0.7)
    b.label((2 * math.pi, 1), "v = 1", pos="right", size="footnotesize")
    b.label((2 * math.pi, 0), "u", pos="right", size="footnotesize")
    b.label((0, 0), "0", pos="below", size="footnotesize")
    b.label((2 * math.pi, 0), r"2\pi", pos="below", size="footnotesize")
