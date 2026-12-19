"""N2, Chapter 4, fig:tot-gradient-field.

The level curves x^2 + 2 y^2 = c of f(x, y) = x^2 + 2 y^2 for c = 0.25, 0.5, 1, 1.5, 2, and the gradient
grad f = (2x, 4y) drawn at the points of the grid with step 0.4 where 0 < f < 2.6, scaled by 0.12.

The method: at each point of the grid on a level curve the program checks that the gradient is orthogonal to the
tangent of the curve, and that f grows in the direction of the arrow.
"""

import math

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return x * x + 2 * y * y


def grad(x, y):
    return np.array([2 * x, 4 * y])


LEVELS = (0.25, 0.5, 1.0, 1.5, 2.0)
SCALE = 0.12
for c in LEVELS:
    for s in np.linspace(0, 2 * math.pi, 13):
        p = np.array([math.sqrt(c) * math.cos(s), math.sqrt(c / 2) * math.sin(s)])
        tangent = np.array([-math.sqrt(c) * math.sin(s), math.sqrt(c / 2) * math.cos(s)])
        assert abs(grad(*p) @ tangent) < 1e-12
        assert f(*(p + 1e-3 * grad(*p))) > c
XS = np.arange(-1.6, 1.61, 0.4)
YS = np.arange(-1.2, 1.21, 0.4)
POINTS = [(x, y) for x in XS for y in YS if 1e-9 < f(x, y) < 2.6]
ALT = ("Five nested ellipses centred at the origin, wider than they are tall, the level curves of x squared plus 2 y "
       "squared. Arrows at the points of a square grid inside the largest ellipse and a little beyond it point away from the origin and cross the ellipses at right angles. The "
       "arrows are short near the origin and grow longer farther out, and they are longer in the y direction than in "
       "the x direction.")


@figure("n2-gradient-field", size=(3.4, 2.7), alt=ALT)
def field(c):
    c.axes(-1.75, 1.75, -1.35, 1.35, xticks=(-1, 1), yticks=(-1, 1), over=0.2, xticklabels=("", ""),
           yticklabels=("", ""))
    for p, t, pos in (((-1, 0), "-1", "below"), ((1, 0), "1", "below"), ((0, -1), "-1", "left"),
                      ((0, 1), "1", "left")):
        c.label(p, t, pos=pos, size="footnotesize", gap=2.6, halo=True)
    t = np.linspace(0, 2 * math.pi, 181)
    for lev in LEVELS:
        c.path([(math.sqrt(lev) * math.cos(s), math.sqrt(lev / 2) * math.sin(s)) for s in t], color="muted",
               width=0.6, closed=True)
    for x, y in POINTS:
        g = SCALE * grad(x, y)
        c.arrow((x, y), (x + g[0], y + g[1]), color="accent", width=0.7)
