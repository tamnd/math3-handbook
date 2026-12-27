"""G16, Chapter 9, fig:jhol-structures. The map from metrics to compatible structures, for metrics a dq^2 + b dp^2.

The metrics with diagonal matrix (a, b) form the quadrant a, b > 0, and the metrics g_J of compatible structures are
the curve a b = 1. The program computes Phi from the polar decomposition and asserts that it lands on this curve, that
it fixes the points of the curve, and that the straight path has no other point on the curve.
"""

import math

import numpy as np

from mhb.figlib import figure

OMEGA = np.array([[0.0, 1.0], [-1.0, 0.0]])


def phi(p):
    """The metric g_J of the structure J = Phi(g), for g = diag(p). The matrix A has omega(v, w) = g(Av, w)."""
    g = np.diag(p)
    A = -np.linalg.solve(g, OMEGA)
    square = -A @ A
    assert np.allclose(square, square[0, 0] * np.eye(2))
    J = A / math.sqrt(square[0, 0])
    gJ = OMEGA @ J
    assert np.allclose(J @ J, -np.eye(2)) and np.allclose(J.T @ OMEGA @ J, OMEGA)
    assert np.allclose(gJ, gJ.T) and gJ[0, 0] > 0 and math.isclose(np.linalg.det(gJ), 1)
    return np.diag(gJ)


START, END = np.array([0.36, 1 / 0.36]), np.array([3.0, 1.55])
path = lambda t: (1 - t) * START + t * END
assert np.allclose(phi(START), START)
assert all(np.prod(path(t)) > 1.05 for t in np.linspace(0.02, 1, 50))
MOMENTS = (1 / 3, 2 / 3, 1.0)
for t in MOMENTS:
    assert math.isclose(np.prod(phi(path(t))), 1) and np.allclose(phi(path(t)), path(t) / math.sqrt(np.prod(path(t))))

ALT = ("A light blue square region and in it an orange curve that falls from the upper left to the lower right and "
       "bends toward the lower left corner. A straight line starts at the point g J on the curve and ends at the point "
       "g 1 to the right of the curve. Three dashed arrows go from the line back to the curve.")


@figure("g16-jhol-structures", size=(4.2, 2.6), aspect="auto", alt=ALT)
def draw(c):
    top, right = 3.3, 4.0
    c.region([(0, 0), (right, 0), (right, top), (0, top)], color="series1", k=0.86)
    x = np.geomspace(1 / top, right, 90)
    c.path(np.stack([x, 1 / x], axis=-1), color="series2", width=1.6)
    c.path([START, END], color="ink", width=0.9)
    for t in MOMENTS:
        p, q = path(t), phi(path(t))
        c.arrow(p, q, color="muted", width=0.8, dash="dashed")
        c.point(q, color="series2", r=1.7)
    for t in MOMENTS[:2]:
        c.point(path(t), color="ink", r=1.4)
    c.point(START, "g_J", pos="above right", color="series2", lcolor="ink", r=2.2)
    c.point(END, "g_1", pos="right", color="ink", r=2.2)
    c.label((path(1.0) + phi(path(1.0))) / 2, r"\Phi", pos="below right", color="muted")
    c.text((3.0, 2.85), "all metrics", color="series1")
    c.text((3.15, 0.14), "compatible", color="series2")
    c.view(-0.05, right + 0.05, -0.05, top + 0.05)
