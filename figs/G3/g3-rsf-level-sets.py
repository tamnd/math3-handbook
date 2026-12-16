"""G3, Chapter 3, fig:rsf-level-sets.

Three level sets of regular values: the ellipsoid x^2/4 + y^2 + z^2/0.64 = 1, the hyperboloid of one sheet
x^2 + y^2 - z^2 = 1 and the hyperboloid of two sheets -x^2 - y^2 + z^2 = 1, each cut off at a height.

The method: each surface is drawn as shaded quads of a parametrization: (2 cos v cos u, cos v sin u, 0.8 sin v),
(cosh s cos u, cosh s sin u, sinh s) and (sinh s cos u, sinh s sin u, +-cosh s). The program checks on a grid that the
points satisfy the equation and that the gradient of F is not 0 there.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure


def ellipsoid(u, v):
    return np.array([2 * math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), 0.8 * math.sin(v)])


def one_sheet(u, s):
    return np.array([math.cosh(s) * math.cos(u), math.cosh(s) * math.sin(u), math.sinh(s)])


def two_sheets(sign):
    return lambda u, s: np.array([math.sinh(s) * math.cos(u), math.sinh(s) * math.sin(u), sign * math.cosh(s)])


SURF = [
    (ellipsoid, (-math.pi / 2, math.pi / 2), lambda p: p[0] ** 2 / 4 + p[1] ** 2 + p[2] ** 2 / 0.64,
     lambda p: np.array([p[0] / 2, 2 * p[1], 2 * p[2] / 0.64])),
    (one_sheet, (-1.2, 1.2), lambda p: p[0] ** 2 + p[1] ** 2 - p[2] ** 2, lambda p: 2 * np.array([p[0], p[1], -p[2]])),
    (two_sheets(1), (0, 1.3), lambda p: -p[0] ** 2 - p[1] ** 2 + p[2] ** 2, lambda p: 2 * np.array([-p[0], -p[1], p[2]])),
    (two_sheets(-1), (0, 1.3), lambda p: -p[0] ** 2 - p[1] ** 2 + p[2] ** 2, lambda p: 2 * np.array([-p[0], -p[1], p[2]])),
]
for x, (a, b), F, gradF in SURF:
    for u in np.linspace(0, 2 * math.pi, 9):
        for v in np.linspace(a, b, 9):
            p = x(u, v)
            assert abs(F(p) - 1) < 1e-12 and np.linalg.norm(gradF(p)) > 0.5
ALT = ("Three shaded surfaces side by side: an ellipsoid stretched along one horizontal axis, a waisted tube that "
       "widens upward and downward (the hyperboloid of one sheet), and two bowls opening away from each other, one "
       "above the other (the hyperboloid of two sheets).")


@figure("g3-rsf-level-sets", size=(FULL, 2.0), panels=3, ratios=(1.3, 1, 1), share=False, view=(-55, 20), alt=ALT)
def levels(a, b, c):
    for ax, items in ((a, SURF[:1]), (b, SURF[1:2]), (c, SURF[2:])):
        s = Scene(ax)
        for x, (lo, hi), _, _ in items:
            s.surface(grid(x, 0, 2 * math.pi, lo, hi, 36, 14), color="accent", edge="accent", width=0.06,
                      k=(0.3, 0.85))
            if ax is not a:
                s.curve([x(t, hi) for t in np.linspace(0, 2 * math.pi, 73)], color="accent", width=0.6, bias=0.0)
        s.draw()
