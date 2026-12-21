"""G4, Chapter 4, fig:pou-bump.

Three panels. (a) The flat function g(t) = exp(-1/t) for t > 0, 0 for t <= 0, of eq:pou-flat, with
g'(t) = p_1(1/t) g(t) and g''(t) = p_2(1/t) g(t), p_1(s) = s^2 and p_2(s) = s^4 - 2 s^3, over [-1, 3]. (b) The step
h(t) = g(t)/(g(t) + g(1 - t)) of eq:pou-step and its derivative h' over [-0.5, 1.5]. (c) The graph of the bump
b_{1,2}(x) = h((4 - |x|^2)/3) of eq:pou-bump-rn over the disc of radius 2.4 in R^2, drawn in space.

The program checks the formulas for g' and g'' against central differences, the identity h(t) + h(1 - t) = 1, the
value h'(1/2) = 2, and that b_{1,2} is 1 for |x| <= 1 and 0 for |x| >= 2.
"""

import math

import numpy as np

from g4kit import Scene
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera


def g(t):
    return math.exp(-1 / t) if t > 0 else 0.0


def g1(t):
    return g(t) / t ** 2 if t > 0 else 0.0


def g2(t):
    return (t ** -4 - 2 * t ** -3) * g(t) if t > 0 else 0.0


def h(t):
    return g(t) / (g(t) + g(1 - t))


def dh(t, e=1e-6):
    return (h(t + e) - h(t - e)) / (2 * e)


def bump(x, y):
    return h((4 - x * x - y * y) / 3)


for t in np.linspace(0.05, 3, 60):
    e = 1e-5
    assert abs((g(t + e) - g(t - e)) / (2 * e) - g1(t)) < 1e-5
    assert abs((g1(t + e) - g1(t - e)) / (2 * e) - g2(t)) < 1e-4
for t in np.linspace(-1, 2, 61):
    assert abs(h(t) + h(1 - t) - 1) < 1e-15
assert abs(dh(0.5) - 2) < 1e-6
assert all(bump(r * math.cos(a), r * math.sin(a)) == 1 for r in np.linspace(0, 1, 11) for a in (0, 1, 2))
assert all(bump(r * math.cos(a), r * math.sin(a)) == 0 for r in np.linspace(2, 2.4, 5) for a in (0, 1, 2))

RS = np.linspace(0, 2.4, 25)
AS = np.linspace(0, 2 * math.pi, 49)
SURF = np.array([[(r * math.cos(a), r * math.sin(a), 1.2 * bump(r * math.cos(a), r * math.sin(a))) for a in AS]
                 for r in RS])

ALT = ("Three panels. On the left, three curves over t from -1 to 3, all zero for t at most 0: the flat function g, "
       "which rises slowly towards 1, its derivative g prime with a hump, and its second derivative g double prime "
       "with a tall narrow peak near 0.2 that turns negative after 0.5. In the middle, the smooth step h rising from "
       "0 at t = 0 to 1 at t = 1, and its derivative, a bell of height 2 over [0, 1]. On the right, the graph of a "
       "bump over the plane: a flat top of height 1 over the unit disc, falling smoothly to the plane at radius 2.")


@figure("g4-pou-bump", size=(FULL, 2.3), panels=3, share=False, ratios=(1.15, 0.95, 1.1), alt=ALT)
def bump_fig(a, b, c):
    a.axes(-1, 3, -0.5, 2.6, xlabel="t", ylabel="", xticks=(1, 2), yticks=(1, 2), halo=True)
    a.function(g, -1, 3, n=400, color="series1")
    a.function(g1, -1, 3, n=400, color="series2")
    a.function(g2, -1, 3, n=800, color="series3")
    a.label((2.6, g(2.6)), "g", pos="above", color="series1")
    a.label((0.7, g1(0.7)), "g'", pos="above right", color="series2", gap=3)
    a.label((0.24, g2(0.24)), "g''", pos="right", color="series3")
    b.axes(-0.5, 1.5, -0.2, 2.2, xlabel="t", ylabel="", xticks=(1,), yticks=(1, 2))
    b.function(h, -0.5, 1.5, n=400, color="series1")
    b.function(dh, -0.5, 1.5, n=400, color="series2")
    b.label((1.3, 1), "h", pos="above", color="series1")
    b.label((0.62, dh(0.62)), "h'", pos="right", color="series2")
    c.camera = Camera(-60, 28)
    s = Scene(c)
    s.surface(SURF, color="series1", edge="series1", width=0.05, k=(0.3, 0.85))
    s.draw()
    c.label((0, 0, 1.75), "b_{1,2}", pos="above", color="series1")
