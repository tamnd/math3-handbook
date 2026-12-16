"""G3, Chapter 12, fig:ccs-tractrix.

The tractrix beta(v) = (sin v, cos v + log tan(v/2)) of eq:ccs-tractrix for 0.08 <= v <= pi - 0.08, in the xz-plane
drawn with the z-axis horizontal, its cusp beta(pi/2) = (1, 0), and the tangent segments from beta(v) to the z-axis for some v. The
segment from beta(v) ends at beta(v) - (sin v, cos v).

The method: the program checks that each segment ends on the axis, that it has length 1, and that it is tangent to the
curve (the cross product with a difference quotient of beta vanishes).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def beta(v):
    return np.array([math.sin(v), math.cos(v) + math.log(math.tan(v / 2))])


def foot(v):
    return beta(v) - np.array([math.sin(v), math.cos(v)])


VS = [0.35, 0.6, 1.0, 2.15, 2.55, 2.8]
for v in VS:
    f, d = foot(v), (beta(v + 1e-6) - beta(v - 1e-6)) / 2e-6
    w = beta(v) - f
    assert abs(f[0]) < 1e-12 and abs(np.linalg.norm(w) - 1) < 1e-12
    assert abs(w[0] * d[1] - w[1] * d[0]) < 1e-6
assert np.allclose(beta(math.pi / 2), (1, 0))
CURVE = [beta(v) for v in np.linspace(0.08, math.pi - 0.08, 400)]
ALT = ("A curve in the plane above a horizontal axis, the z-axis. The curve has a sharp cusp at height 1 above the "
       "origin; from the cusp one branch runs to the left and one to the right, each coming closer to the axis without "
       "reaching it. Six segments of length 1 join points of the curve to the axis, each tangent to the curve.")


def flip(p):
    return (p[1], p[0])


@figure("g3-ccs-tractrix", size=(FULL * 0.8, 1.5), alt=ALT)
def tractrix(a):
    a.path([(-2.3, 0), (2.5, 0)], color="ink", width=0.5, arrow="->")
    a.path([(0, -0.15), (0, 1.35)], color="ink", width=0.5, arrow="->")
    a.label((2.5, 0), "z", pos="below", size="footnotesize")
    a.label((0, 1.35), "x", pos="left", size="footnotesize")
    for v in VS:
        a.path([flip(beta(v)), flip(foot(v))], color="muted", width=0.6)
        a.point(flip(foot(v)), r=1.0, color="muted")
    a.path([flip(p) for p in CURVE], color="accent", width=1.2)
    a.point((0, 1), r=1.5)
    a.label((0, 1), r"\boldsymbol{\beta}(\pi/2)", pos="above right", size="footnotesize")
