"""G4, Chapter 12, fig:lgp-left-invariant.

Left-invariant fields. (a) The field d/dtheta on the unit circle at twelve points, each arrow the tangent
(-sin theta, cos theta) times 0.4. (b) The field E_1 + E_2 = a(d/da + d/db) on the affine group, the half-plane
a > 0 drawn with a to the right and b up, at the points of a grid, each arrow a(1, 1) times 0.22. The curve through
(1, 0) is the integral curve t -> (e^t, e^t - 1) for t from -2 to 0.8.

The program checks that the arrows on the circle are tangent and of one length, that the field on the affine group
is left-invariant (the Jacobian c I of L_(c, d) carries the arrow at (a, b) to the arrow at (ca, cb + d)), and that
the curve has the velocity of the field.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def field(p):
    """E_1 + E_2 at the point (a, b) of the affine group."""
    return np.array([p[0], p[0]])


def translate(g, p):
    """The left translation L_g(p) = g p with the law (a, b)(c, d) = (ac, ad + b)."""
    return np.array([g[0] * p[0], g[0] * p[1] + g[1]])


ANGLES = [2 * math.pi * k / 12 for k in range(12)]
for t in ANGLES:
    v = np.array([-math.sin(t), math.cos(t)])
    assert abs(v @ (math.cos(t), math.sin(t))) < 1e-15 and abs(np.linalg.norm(v) - 1) < 1e-15
GRID = [np.array([a, b]) for a in (0.25, 0.5, 1.0, 1.5, 2.0) for b in (-1.0, 0.0, 1.0, 2.0)]
for p in GRID:
    for g in ((2.0, 0.5), (0.5, -1.0), (1.3, 0.2)):
        assert np.allclose(g[0] * field(p), field(translate(g, p)))
CURVE = np.array([(math.exp(t), math.exp(t) - 1) for t in np.linspace(-2.0, 0.8, 120)])
for t in (-1.0, 0.0, 0.5):
    h = 1e-6
    vel = (np.array([math.exp(t + h), math.exp(t + h) - 1]) - np.array([math.exp(t - h), math.exp(t - h) - 1])) / (2 * h)
    assert np.allclose(vel, field((math.exp(t), math.exp(t) - 1)), atol=1e-8)
SA, SC = 0.22, 0.4
ALT = ("Two panels. On the left, a circle with twelve arrows of equal length, each tangent to the circle and "
       "pointing counterclockwise. On the right, a grid of arrows in the right half-plane, all pointing up and to "
       "the right at 45 degrees, short near the vertical axis and longer farther right, with a curve through one "
       "point that follows the arrows.")


@figure("g4-lgp-left-invariant", size=(FULL, 2.3), panels=2, ratios=(1, 1.3), share=False, alt=ALT)
def left_invariant(a, b):
    a.circle((0, 0), 1.0, color="muted", width=0.6)
    for t in ANGLES:
        p = np.array([math.cos(t), math.sin(t)])
        a.arrow(p, p + SC * np.array([-math.sin(t), math.cos(t)]), color="series1", width=0.8)
        a.point(p, r=1.1)
    a.label((math.cos(ANGLES[1]), math.sin(ANGLES[1])) + SC * np.array([-0.5, 0.87]), r"\partial_\theta",
            pos="above right", color="series1", size="footnotesize")
    b.view(-0.35, 2.75, -1.45, 2.75)
    b.path([(0, -1.45), (0, 2.6)], color="muted", width=0.5, dash="dashed")
    b.arrow((0, 0), (2.65, 0), color="muted", width=0.5)
    b.arrow((0, -1.4), (0, 2.65), color="muted", width=0.5)
    b.label((2.65, 0), "a", pos="below", color="muted", size="footnotesize")
    b.label((0, 2.65), "b", pos="left", color="muted", size="footnotesize")
    b.path(CURVE, color="series2", width=0.9)
    for p in GRID:
        b.arrow(p, p + SA * field(p), color="series1", width=0.7)
        b.point(p, r=1.0)
    b.point((1.0, 0.0), r=1.6, color="series2")
    b.label((1.0, 0.0), "(1, 0)", pos="below right", color="series2", size="footnotesize")
    b.label(CURVE[40], r"(e^t, e^t - 1)", pos="right", color="series2", size="footnotesize")
