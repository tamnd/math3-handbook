"""G3, Chapter 5, fig:gmap-opening.

Left: the hill z = h(x, y) = 1.5 exp(-(x^2 + y^2)) with its unit normals N = (-h_x, -h_y, 1) / |(-h_x, -h_y, 1)| at
eight points of the circle r = 0.45 and eight points of the circle r = 1.2, and the circle r = 1/sqrt(2) where the
slope is greatest. Right: the unit sphere with the image of the Gauss map. The image is the cap of the points whose
angle from the north pole is at most the angle of the steepest slope; the two circles of the hill go to two circles
in the cap, and the circle of steepest slope goes to the rim of the cap, where the map folds back.

The method: with h(r) = 1.5 exp(-r^2) the slope is |h'(r)| = 3 r exp(-r^2), largest at r = 1/sqrt(2). The program
checks that each normal has length 1 and is orthogonal to the partial derivatives of the graph, and that the polar
angle of the image is atan |h'(r)|, largest on the circle r = 1/sqrt(2).
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

R0 = 1.8                                    # the radius of the drawn piece of the hill
RS = [(0.45, "series1"), (1.2, "series2")]
RF = 1 / math.sqrt(2)
VIEW = (-60, 25)


def hill(r, t):
    return np.array([r * math.cos(t), r * math.sin(t), 1.5 * math.exp(-r * r)])


def slope(r):
    return 3 * r * math.exp(-r * r)


def normal(r, t):
    m = slope(r)
    n = np.array([m * math.cos(t), m * math.sin(t), 1.0])
    return n / np.linalg.norm(n)


for r in [0.3, 0.45, RF, 1.2]:
    for t in np.linspace(0, 2 * math.pi, 7):
        n = normal(r, t)
        g = lambda x, y: np.array([x, y, 1.5 * math.exp(-x * x - y * y)])
        xu, xv = partials(g, r * math.cos(t), r * math.sin(t))
        assert abs(np.linalg.norm(n) - 1) < 1e-12 and abs(n @ xu) < 1e-8 and abs(n @ xv) < 1e-8
        assert abs(math.acos(n[2]) - math.atan(slope(r))) < 1e-12
assert all(slope(RF) > slope(r) for r in np.linspace(0, 3, 301) if abs(r - RF) > 1e-3)
ALT = ("Two panels. Left: a smooth round hill with short arrows standing out of it at points on two circles, one near "
       "the top and one near the foot, every arrow at right angles to the hill, and a dashed circle where the hill is "
       "steepest. Right: a sphere with a small shaded cap around its north pole; the tips of the arrows, moved to the "
       "centre of the sphere, land on two circles inside the cap, and the dashed circle goes to the rim of the cap.")


@figure("g3-gmap-opening", size=(FULL, 2.4), panels=2, ratios=(1.3, 0.7), share=False, view=VIEW, alt=ALT)
def opening(a, b):
    s = Scene(a)
    s.surface(grid(hill, 0.0, R0, 0, 2 * math.pi, 12, 40), color="muted", edge="muted", width=0.03, k=(0.45, 0.92))
    s.curve([hill(RF, t) for t in np.linspace(0, 2 * math.pi, 97)], color="ink", width=0.7, dash="dashed", bias=0.15)
    for r, col in RS:
        s.curve([hill(r, t) for t in np.linspace(0, 2 * math.pi, 97)], color=col, width=0.8, bias=0.15)
        for t in np.linspace(0, 2 * math.pi, 9)[:-1]:
            p = hill(r, t)
            s.arrow(p, p + 0.5 * normal(r, t), bias=0.1, color=col, width=0.7)
    s.draw()
    s = Scene(b)
    ball = lambda u, v: np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])
    cap = math.pi / 2 - math.atan(slope(RF))
    s.surface(grid(ball, 0, 2 * math.pi, cap, math.pi / 2, 40, 6), color="muted", edge="muted", width=0.03,
              k=(0.35, 0.7))
    for d in range(0, 360, 30):
        s.curve([ball(math.radians(d), v) for v in np.linspace(-math.pi / 2, cap, 41)], color="light", width=0.3,
                bias=0)
    for d in range(-60, 1, 30):
        s.curve([ball(u, math.radians(d)) for u in np.linspace(0, 2 * math.pi, 97)], color="light", width=0.3, bias=0)
    s.curve([ball(u, cap) for u in np.linspace(0, 2 * math.pi, 97)], color="ink", width=0.7, dash="dashed", bias=0.05)
    for r, col in RS:
        v = math.pi / 2 - math.atan(slope(r))
        s.curve([ball(u, v) for u in np.linspace(0, 2 * math.pi, 97)], color=col, width=0.8, bias=0.05)
        for t in np.linspace(0, 2 * math.pi, 9)[:-1]:
            s.dot(normal(r, t), r=0.03, color=col, bias=0.1)
    s.draw()
