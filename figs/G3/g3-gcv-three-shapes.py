"""G3, Chapter 6, fig:gcv-three-shapes.

Three graphs over the square [-1, 1]^2, each with its tangent plane z = 0 at the origin: the paraboloid
z = (x^2 + y^2)/2 with K = 1 at the origin, the saddle z = (x^2 - y^2)/2 with K = -1, and the cylinder z = x^2/2
with K = 0. By prop:gcv-graph the Gauss curvature at a critical point is the determinant of the Hessian matrix.
The paraboloid lies on one side of the plane, the saddle on both sides, and the cylinder touches the plane along
the whole line x = 0 (drawn) (thm:gcv-local-shape).

The method: the program checks the sign of K = det Hess h / (1 + |grad h|^2)^2 at the origin, and the sign of h on a
circle about the origin: positive for the paraboloid, of both signs for the saddle, and never negative for the
cylinder.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

SHAPES = [lambda x, y: (x * x + y * y) / 2, lambda x, y: (x * x - y * y) / 2, lambda x, y: x * x / 2]
HESS = [((1, 0), (0, 1)), ((1, 0), (0, -1)), ((1, 0), (0, 0))]
for h, H, k in zip(SHAPES, HESS, [1, -1, 0]):
    assert H[0][0] * H[1][1] - H[0][1] * H[1][0] == k
    ring = [h(0.5 * math.cos(t), 0.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 37)]
    assert (min(ring) > 1e-9) == (k > 0) and (min(ring) < -1e-9) == (k < 0)
ALT = ("Three panels, each a curved sheet resting on a flat square plane that touches it at its middle point. Left: "
       "a bowl that lies above the plane. Middle: a saddle that rises above the plane in one direction and falls "
       "below it in the other. Right: a trough, bent in one direction only, that touches the plane along a line.")


def draw(ax, h):
    """The plane faces under the sheet are hidden by it and are left out; the faces over it are drawn last."""
    s = Scene(ax)
    s.surface(grid(lambda x, y: np.array([x, y, h(x, y)]), -1, 1, -1, 1, 14, 14), color="accent", edge="accent",
              width=0.03, k=(0.3, 0.85))
    n, c = 16, lambda i: 1.2 * (-1 + (2 * i + 1) / 16)

    def under(i, j):
        return abs(c(i)) < 1 and abs(c(j)) < 1 and h(c(i), c(j)) > 1e-9

    def over(p):
        return abs(p[0]) < 1 and abs(p[1]) < 1 and h(p[0], p[1]) < -1e-9

    n0 = len(s.items)
    s.surface(grid(lambda x, y: np.array([1.2 * x, 1.2 * y, 0.0]), -1, 1, -1, 1, n, n), color="muted",
              edge="muted", width=0.02, k=(0.75, 0.75), opacity=0.55, skip=under)
    s.items[n0:] = [(d + 5 if over(dat[0].mean(axis=0)) else d, kd, dat) for d, kd, dat in s.items[n0:]]
    if h(0, 0.7) == 0:
        s.curve([np.array([0, y, 0]) for y in np.linspace(-1, 1, 21)], color="ink", width=0.8, bias=6)
    s.dot(np.zeros(3), r=0.05, color="ink", bias=6)
    s.draw()


@figure("g3-gcv-three-shapes", size=(FULL, 1.8), panels=3, view=(-55, 38), alt=ALT)
def three(a, b, c):
    for ax, h in zip((a, b, c), SHAPES):
        draw(ax, h)
