"""G4, Chapter 4, fig:pou-sard.

Two panels. (a) The torus x(u, v) = ((a + b cos v) cos u, (a + b cos v) sin u, b sin v), a = 2, b = 0.75, drawn
with its coordinate x^1 upwards (the display coordinates are (x^2, x^3, x^1)), so that it stands on its side like a
wheel. The level sets of the height f = x^1 at c = -2.2, -0.6, 0.6 and 2.2 are drawn, and the four critical points
u, v in {0, pi} are marked. A level set is found from cos u = c/(a + b cos v): for |c| < a - b both signs of u give
a closed curve over all v, two circles; for a - b < |c| < a + b the v with a + b cos v >= |c| form an interval, and the
two signs of u join into one circle. (b) The axis of heights with the critical values +-(a + b) = +-2.75 and
+-(a - b) = +-1.25, and the number of circles of the level set in each interval between them.

The program checks that the gradient of f in the (u, v) chart vanishes at the four critical points and nowhere else
on a grid, that the critical values are the four numbers above, and that each level curve lies on the level.
"""

import math

import numpy as np

from g4kit import Scene, grid, torus
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

A, B = 2.0, 0.75


def f(u, v):
    return (A + B * math.cos(v)) * math.cos(u)


def grad(u, v):
    return (-(A + B * math.cos(v)) * math.sin(u), -B * math.sin(v) * math.cos(u))


CRIT = [(u, v) for u in (0, math.pi) for v in (0, math.pi)]
for u, v in CRIT:
    assert max(abs(x) for x in grad(u, v)) < 1e-12
for u in np.linspace(0, 2 * math.pi, 73)[:-1]:
    for v in np.linspace(0, 2 * math.pi, 73)[:-1]:
        if min(math.hypot(u - p, v - q) for p, q in CRIT + [(2 * math.pi, 0), (0, 2 * math.pi)]) > 0.05:
            assert math.hypot(*grad(u, v)) > 1e-3
VALUES = sorted(f(u, v) for u, v in CRIT)
assert np.allclose(VALUES, [-2.75, -1.25, 1.25, 2.75])


def show(p):
    """The display point of a point of the torus: the coordinate x^1 goes up."""
    return np.array([p[1], p[2], p[0]])


def level(c):
    """The level set f = c as a list of closed curves of display points, from cos u = c/(a + b cos v)."""
    if abs(c) < A - B:
        vs = np.linspace(0, 2 * math.pi, 241)
    else:
        w = math.acos((abs(c) - A) / B)
        vs = np.linspace(-w, w, 241)
    us = [math.acos(max(-1.0, min(1.0, c / (A + B * math.cos(v))))) for v in vs]
    plus = [show(torus(u, v, A, B)) for u, v in zip(us, vs)]
    minus = [show(torus(-u, v, A, B)) for u, v in zip(us, vs)]
    if abs(c) < A - B:
        return [plus, minus]
    return [plus + minus[::-1]]


LEVELS = (-2.2, -0.6, 0.6, 2.2)
CURVES = {c: level(c) for c in LEVELS}
for c, cs in CURVES.items():
    assert len(cs) == (2 if abs(c) < A - B else 1)
    for curve in cs:
        assert max(abs(p[2] - c) for p in curve) < 1e-9

S = grid(lambda u, v: show(torus(u, v, A, B)), 0, 2 * math.pi, 0, 2 * math.pi, 64, 32)
ALT = ("Two panels. On the left, a torus standing upright like a wheel, with four horizontal level curves of the "
       "height: near the top and near the bottom one closed curve each, and at two middle heights two closed curves "
       "each, one on the front and one on the back of the hole. Four dots mark the top, the bottom, and the top and "
       "bottom of the hole. On the right, a vertical axis with the heights 2.75, 1.25, -1.25 and -2.75 marked, and "
       "between them the number of circles: none, one, two, one, none.")

COUNTS = [(3.1, "empty"), (2.0, "1 circle"), (0.0, "2 circles"), (-2.0, "1 circle"), (-3.1, "empty")]
assert [len(level(c)) for c in (2.0, 0.0, -2.0)] == [1, 2, 1]


@figure("g4-pou-sard", size=(FULL, 2.9), panels=2, share=False, ratios=(1.7, 0.8), alt=ALT)
def sard(a, b):
    a.camera = Camera(-28, 14)
    s = Scene(a)
    s.surface(S, color="series1", edge="series1", width=0.05, k=(0.35, 0.85))
    for c in LEVELS:
        for curve in CURVES[c]:
            s.curve(curve, bias=0.12, color="series2", width=1.0)
    for u, v in CRIT:
        s.dot(show(torus(u, v, A, B)), r=0.07, bias=10)
    s.draw()
    b.path([(0, -3.4), (0, 3.6)], color="ink", width=0.6, arrow="->")
    for y in VALUES:
        b.segment((-0.12, y), (0.12, y), color="ink", width=0.6)
        b.label((-0.12, y), f"{y:.2f}", pos="left", size="footnotesize")
    for y, words in COUNTS:
        b.text((0.3, y), words, pos="right")
    b.label((0, 3.6), "f", pos="right")
