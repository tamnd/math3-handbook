"""G12, Chapter 1, fig:gliea-components.

The first columns (a, c) of the matrices of O(2) and of O(1, 1). Each first column belongs to two matrices, one with the
determinant 1 (solid) and one with the determinant -1 (dashed). So the two curves over one curve are drawn apart: in (a)
with the radii 1 and 1.3, in (b) with the branches moved away from the axis by 0.3.

The program checks that the matrices preserve their form and have the right determinant.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def matrix(a, c, det, sign):
    """The matrix with the first column (a, c) in O(2) (sign 1) or O(1, 1) (sign -1) with the determinant det."""
    return np.array([[a, -sign * det * c], [c, det * a]])


def check(a, c, sign):
    s = np.diag([1.0, sign])
    for det in (1, -1):
        m = matrix(a, c, det, sign)
        assert np.allclose(m.T @ s @ m, s) and abs(np.linalg.det(m) - det) < 1e-9


us = np.linspace(-1.35, 1.35, 41)
for u in us:
    check(math.cos(u), math.sin(u), 1)
    check(math.cosh(u), math.sinh(u), -1)
    check(-math.cosh(u), math.sinh(u), -1)
GAP = 0.3
ALT = ("On the left two circles around 0, the inner one solid and the outer one dashed. On the right two hyperbola "
       "branches, one to the left and one to the right, and each of them is doubled, one solid and one dashed.")


def cross(ax, r):
    ax.path([(-r, 0), (r + 0.25, 0)], color="ink", width=0.5, arrow="->", layer=0)
    ax.path([(0, -1.75), (0, 1.95)], color="ink", width=0.5, arrow="->", layer=0)
    ax.label((r + 0.25, 0), "a", pos="below", gap=3)
    ax.label((0, 1.95), "c", pos="right", gap=3)


@figure("g12-gliea-components", size=(FULL, 2.35), panels=2, ratios=(1.0, 1.35), alt=ALT)
def components(l, r):
    cross(l, 1.7)
    l.circle((0, 0), 1.0, color="accent", width=1.2)
    l.circle((0, 0), 1.3, color="ink", width=1.0, dash="dashed")
    l.point((1, 0))
    l.point((1.3, 0))
    l.label((0.06, 0.25), r"\det = 1", pos="right", gap=0, color="accent", size="footnotesize")
    l.label((0.95, 1.05), r"\det = -1", pos="above right", gap=2)
    cross(r, 2.6)
    for s in (1, -1):
        r.curve([(s * math.cosh(u), math.sinh(u)) for u in us], width=1.2)
        r.path([(s * (math.cosh(u) + GAP), math.sinh(u)) for u in us], color="ink", width=1.0, dash="dashed")
        r.point((s, 0))
        r.point((s * (1 + GAP), 0))
    l.caption, r.caption = "$O(2)$", "$O(1, 1)$"
