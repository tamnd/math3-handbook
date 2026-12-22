"""G8, Chapter 2, fig:lcc-opening.

The unit sphere with the circle at phi = 60 degrees from the north pole, and three fields along it at ten points: the
unit field X = (-sin theta, cos theta, 0), its derivative X' in R^3 in the direction of X, and the tangent part of X'.

With the unit speed (d theta/dt = 1/sin phi) the derivative is -(cos theta, sin theta, 0)/sin phi, of length
1/sin phi. The figure and the text use the derivative by theta, -(cos theta, sin theta, 0), of length 1. The program
checks by a central difference that it is this vector, and that its tangent part is cos(60) = 0.5 times the unit
vector that points north. The arrows of all panels have half of the true length.
"""

import math

import numpy as np

from g8lcckit import Scene, east, grid, north, sphere
from mhb.figlib import FULL, figure

PHI, H = math.pi / 3, 1e-5
THETAS = [2 * math.pi * k / 10 + 0.12 for k in range(10)]
D = {}
for t in THETAS:
    p = sphere(PHI, t)
    d = (east(t + H) - east(t - H)) / (2 * H)
    assert np.linalg.norm(d + [math.cos(t), math.sin(t), 0]) < 1e-9
    tangent = d - (d @ p) * p
    assert np.linalg.norm(tangent - 0.5 * north(PHI, t)) < 1e-9
    D[t] = (p, east(t), d, tangent)
ALT = ("Three spheres with the same circle of latitude at 60 degrees from the north pole and ten arrows on it. In the "
       "first the arrows run along the circle to the east. In the second they point into the sphere at the axis. In "
       "the third they are half as long, touch the sphere and point north.")


def scene(ax, which):
    s = Scene(ax)
    s.surface(grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.45, 0.9), opacity=0.6)
    s.curve([sphere(PHI, t) for t in np.linspace(0, 2 * math.pi, 121)], color="ink", width=0.7)
    s.draw()
    for t in sorted(THETAS, key=lambda t: s.depth(D[t][0])):
        p, v = D[t][0], D[t][which]
        ax.arrow(p, p + 0.5 * v, color="accent", width=1.0)


@figure("g8-lcc-opening", size=(FULL, 2.0), panels=3, view=(0, 32), alt=ALT)
def opening(a, b, c):
    scene(a, 1)
    a.caption = "$X$"
    scene(b, 2)
    b.caption = "$X'$"
    scene(c, 3)
    c.caption = r"$(X')^{\top}$"
