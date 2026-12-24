"""N20, Chapter 11, fig:mnsr-density. A set with a ball at a boundary point, a competitor, and two bounds.

The program checks that the center lies on the boundary, that the boundary meets the circle in two points, and that
the volume pi r^2 / 2 of the half-plane is above the lower bound r^2 / 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R, W = 0.62, 1.15


def f(x):
    return 0.22 * math.sin(2.4 * x) + 0.12 * x * x


def root(a, b):
    g = lambda x: math.hypot(x, f(x)) - R
    assert g(a) * g(b) < 0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if g(a) * g(m) > 0 else (a, m)
    return a


assert f(0) == 0
X0, X1 = root(-R, 0), root(0, R)
xs = np.linspace(-W, W, 2001)
assert sum(np.diff(np.sign([math.hypot(x, f(x)) - R for x in xs])) != 0) == 2
A0, A1 = math.atan2(f(X0), X0) % (2 * math.pi), math.atan2(f(X1), X1) + 2 * math.pi
ARC = [(R * math.cos(t), R * math.sin(t)) for t in np.linspace(A0, A1, 60)]
assert all(y < f(x) + 1e-9 for x, y in ARC)
r = np.linspace(0, 1, 41)
assert np.all(np.pi * r[1:] ** 2 / 2 > r[1:] ** 2 / 2)
ALT = ("(a) The region E below a wavy curve is shaded. A circle has its center x on the curve, and the curve meets it "
       "in two points. (b) The same region without the part in the circle. The lower arc of the circle, below the "
       "curve, is now drawn thick as a part of the boundary, and the old curve in the circle is dashed. (c) Two curves"
       " that rise from 0 over r from 0 to 1. The upper one ends near 1.57 and the lower one at 0.5.")


@figure("n20-mnsr-density", size=(FULL * 0.95, 1.95), panels=3, share=False, ratios=(1, 1, 0.9), alt=ALT)
def draw(a, b, c):
    left, mid, right = ([(x, f(x)) for x in np.linspace(p, q, 60)] for p, q in ((-W, X0), (X0, X1), (X1, W)))
    base = [(W, -0.95), (-W, -0.95)]
    for p in (a, b):
        p.view(-W, W, -0.95, 0.85)
    a.region(left + mid + right + base, color="accent", k=0.82)
    b.region(left + ARC + right + base, color="accent", k=0.82)
    for p in (a, b):
        p.circle((0, 0), R, color="muted", width=0.7)
    a.path(left + mid + right, color="accent", width=1.5)
    b.path(left + ARC + right, color="accent", width=1.5)
    b.path(mid, color="muted", width=0.6, dash="dashed")
    a.point((0, 0), "x", pos="above", gap=4)
    a.label((-0.85, -0.7), "E", pos="center")
    a.label((R * math.cos(2.2), R * math.sin(2.2)), "B_r", pos="above left", gap=2)
    b.label((-0.7, -0.75), r"E \setminus B_r", pos="center")
    c.aspect = "auto"
    c.axes(0, 1, 0, 1.6, xlabel="r", ylabel="", xticks=[1], yticks=[0.5, 1.5], over=0.1)
    c.path(np.stack([r, np.pi * r ** 2 / 2], axis=1), color="accent", width=1.4)
    c.path(np.stack([r, r ** 2 / 2], axis=1), color="ink", width=1.0, dash="dashed")
    c.label((0.72, np.pi * 0.72 ** 2 / 2), r"\frac{\pi}{2} r^2", pos="above left", gap=3, color="accent")
    c.label((0.7, 0.245), r"\frac12 r^2", pos="below right", gap=1)
