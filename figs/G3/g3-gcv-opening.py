"""G3, Chapter 6, fig:gcv-opening.

The bump z = h(r) = 1.8 exp(-r^2) over the disc r <= 2.1, shaded by the sign of its Gauss curvature. For a graph
z = h(r) of the distance r from the axis, K = h'(r) h''(r) / (r (1 + h'(r)^2)^2), from
prop:gcv-graph. Here h' = -3.6 r exp(-r^2) and h'' = 3.6 (2 r^2 - 1) exp(-r^2), so K > 0 for r < 1/sqrt(2)
(the cap, elliptic), K < 0 for r > 1/sqrt(2) (the skirt, hyperbolic) and K = 0 on the circle r = 1/sqrt(2) (thick,
parabolic). The three dots are an elliptic point at the top, a parabolic point on the circle and a hyperbolic point
at r = 1.4.

The method: the program computes K by central differences from the chart (x, y, h) with the formula of
prop:gcv-graph and checks its sign against the sign of 1 - 2 r^2 at sample points.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

C = 1.8
RF = 1 / math.sqrt(2)


def h(x, y):
    return C * math.exp(-x * x - y * y)


def bump(r, t):
    return np.array([r * math.cos(t), r * math.sin(t), C * math.exp(-r * r)])


def gauss_k(x, y, d=1e-4):
    hx = (h(x + d, y) - h(x - d, y)) / (2 * d)
    hy = (h(x, y + d) - h(x, y - d)) / (2 * d)
    hxx = (h(x + d, y) - 2 * h(x, y) + h(x - d, y)) / d ** 2
    hyy = (h(x, y + d) - 2 * h(x, y) + h(x, y - d)) / d ** 2
    hxy = (h(x + d, y + d) - h(x + d, y - d) - h(x - d, y + d) + h(x - d, y - d)) / (4 * d * d)
    return (hxx * hyy - hxy * hxy) / (1 + hx * hx + hy * hy) ** 2


for r in [0.1, 0.4, 0.6, 0.8, 1.2, 1.9]:
    for t in [0.3, 2.0]:
        k = gauss_k(r * math.cos(t), r * math.sin(t))
        assert np.sign(k) == np.sign(1 - 2 * r * r)
        hp, hpp = -2 * C * r * math.exp(-r * r), C * (4 * r * r - 2) * math.exp(-r * r)
        assert abs(k - hp * hpp / (r * (1 + hp * hp) ** 2)) < 1e-5
ALT = ("A smooth round bump on a flat base. The cap around the top has one colour and the skirt around it "
       "another; a thick circle runs where they meet. Three dots mark a point on the top, a point on the circle "
       "and a point on the skirt.")


@figure("g3-gcv-opening", size=(FULL * 0.75, 2.2), view=(-60, 24), alt=ALT)
def opening(ax):
    s = Scene(ax)
    s.surface(grid(bump, 0, RF, 0, 2 * math.pi, 6, 48), color="series1", edge="series1", width=0.03, k=(0.35, 0.85))
    s.surface(grid(bump, RF, 2.1, 0, 2 * math.pi, 14, 48), color="series2", edge="series2", width=0.03,
              k=(0.2, 0.6))
    s.curve([bump(RF, t) for t in np.linspace(0, 2 * math.pi, 97)], color="ink", width=1.2, bias=0.1)
    pts = [(bump(0, 0), r"\text{elliptic}", "above"), (bump(RF, -0.5), r"\text{parabolic}", "below right"),
           (bump(1.4, -1.6), r"\text{hyperbolic}", "below")]
    for p, _, _ in pts:
        s.dot(p, r=0.045, color="ink", bias=0.3)
    s.draw()
    for p, text, pos in pts:
        ax.label(p, text, pos=pos, size="footnotesize")
