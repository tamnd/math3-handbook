"""G3, Chapter 3, fig:rsf-change.

Left: the domain U = R^2 of the stereographic chart x from the north pole (eq:rsf-stereo-inverse), with the circles of
radius 1/2, 1 and 2 and eight rays. Middle: the sphere with the images of these curves, three parallels and eight
meridians. Right: the domain V of the chart y from the south pole, y(u, v) = (2u, 2v, 1 - u^2 - v^2)/(u^2 + v^2 + 1),
with the same curves of the sphere. The circle of radius rho in U and the circle of radius 1/rho in V have the same
image, in the same colour.

The method: the program checks that x(h(q)) = y(q) for the change of parameters h(q) = q / |q|^2 on a grid of V
minus the origin, and that the Jacobian determinant of h is -1/|q|^4 there.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure


def x(u, v):
    d = u * u + v * v + 1
    return np.array([2 * u, 2 * v, u * u + v * v - 1]) / d


def y(u, v):
    d = u * u + v * v + 1
    return np.array([2 * u, 2 * v, 1 - u * u - v * v]) / d


def h(u, v):
    r2 = u * u + v * v
    return u / r2, v / r2


for u in np.linspace(-2, 2, 9):
    for v in np.linspace(-1.7, 2.3, 9):
        assert np.allclose(x(*h(u, v)), y(u, v))
        e = 1e-6
        J = np.array([[(h(u + e, v)[i] - h(u - e, v)[i]) / (2 * e), (h(u, v + e)[i] - h(u, v - e)[i]) / (2 * e)]
                      for i in range(2)])
        assert abs(np.linalg.det(J) + 1 / (u * u + v * v) ** 2) < 1e-5 * (1 + 1 / (u * u + v * v) ** 2)
RADII = [(0.5, "series1"), (1.0, "ink"), (2.0, "series2")]
RAYS = [k * math.pi / 4 for k in range(8)]
R = 2.4
ALT = ("Three panels. Left and right: a plane with three concentric circles in three colours and eight rays from the "
       "centre; the small and the large circle have swapped colours between the two planes. Middle: a sphere with "
       "three parallels in the same three colours and eight meridians.")


def plane(ax, inv):
    for r, col in RADII:
        ax.circle((0, 0), 1 / r if inv else r, color=col, width=1.0)
    for t in RAYS:
        ax.segment((0, 0), (R * math.cos(t), R * math.sin(t)), color="muted", width=0.5)
    ax.point((0, 0), r=1.3)
    ax.view(-R, R, -R, R)


@figure("g3-rsf-change", size=(FULL, 1.8), panels=3, share=False, view=(-60, 25), alt=ALT)
def change(a, b, c):
    plane(a, False)
    a.label((0, -R), r"U \ni (u, v)", pos="below")
    plane(c, True)
    c.label((0, -R), r"V \ni (\bar u, \bar v)", pos="below")
    s = Scene(b)
    S = grid(lambda u, v: np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)]),
             0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
    s.surface(S, color="muted", edge="muted", width=0.04, k=(0.7, 0.95))
    for r, col in RADII:
        s.curve([x(r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 73)], color=col, width=1.0,
                bias=0.08)
    for t in RAYS:
        s.curve([x(r * math.cos(t), r * math.sin(t)) for r in np.linspace(0, 12, 60)] + [np.array([0, 0, 1.0])],
                color="muted", width=0.5)
    s.draw()
    b.label((0, 0, -1), r"S^2", pos="below")
