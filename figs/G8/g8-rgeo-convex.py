"""G8, Chapter 3, fig:rgeo-convex.

Two balls on the unit sphere with the centre p. (a) The radius is 60 degrees. The two points are at 45 degrees from
p, with the angle 130 degrees at p. (b) The radius is 120 degrees, seen from the side opposite to p. The two points
are at 105 degrees from p, with the angle 150 degrees at p. The dashed curve has the distance 105 degrees from p.

The program checks: in (a) the distance from p is less than 60 degrees on the shortest geodesic. In (b) it is 135.99
degrees at its middle point. The geodesic has the length 2.405 and the dashed curve 2.529.
"""

import math

import numpy as np

from g8lcckit import Scene
from mhb.figlib import FULL, figure

R = math.radians


def at(p, e1, e2, d, t):
    """The point at the angle d from p in the direction t."""
    return math.cos(d) * p + math.sin(d) * (math.cos(t) * e1 + math.sin(t) * e2)


def shortest(a, b, n=60):
    d = math.acos(a @ b)
    return [(math.sin((1 - t) * d) * a + math.sin(t * d) * b) / math.sin(d) for t in np.linspace(0, 1, n + 1)]


I = np.eye(3)
A = [at(I[2], I[0], I[1], R(45), t) for t in (0, R(130))]
B = [at(I[2], I[0], I[1], R(105), t) for t in (0, R(150))]
assert min(q[2] for q in shortest(*A)) > math.cos(R(60))
assert round(math.degrees(math.acos(shortest(*B)[30][2])), 1) == 136.0
assert round(math.acos(B[0] @ B[1]), 3) == 2.405 and round(math.sin(R(105)) * R(150), 3) == 2.529
ALT = ("Two spheres. On the left a cap around p is coloured, and the arc between two of its points stays in the cap. "
       "On the right the coloured region is a ring around a white cap. The arc between two points of the ring passes "
       "through the white cap, and a dashed curve joins them in the ring.")


def scene(ax, sign, rho, d, t0, t1):
    s = Scene(ax)
    c = s.cam
    p = sign * (c.eye + 0.3 * c.up)
    p = p / np.linalg.norm(p)
    e2 = c.up - (c.up @ p) * p
    e2 = e2 / np.linalg.norm(e2)
    e1 = np.cross(e2, p)
    G = np.array([[at(p, e1, e2, R(6 * i), R(7.5 * j)) for j in range(49)] for i in range(31)])
    s.surface(G, width=0.05, k=(0.6, 0.93), colors=lambda i, j: "accent" if 6 * i < rho else "light")
    s.curve([at(p, e1, e2, R(rho), t) for t in np.linspace(0, 2 * math.pi, 97)], bias=0.2, color="muted", width=0.8)
    a, b = at(p, e1, e2, R(d), R(t0)), at(p, e1, e2, R(d), R(t1))
    s.curve(shortest(a, b), bias=0.25, color="ink", width=1.4)
    s.draw()
    if sign < 0:
        ax.path([at(p, e1, e2, R(d), t) for t in np.linspace(R(t0), R(t1), 61)], color="ink", width=1.0, dash="dashed")
    else:
        ax.point(p, "p", pos="above", r=1.6, halo=True)
    ax.point(a, r=1.8)
    ax.point(b, r=1.8)


@figure("g8-rgeo-convex", size=(FULL, 2.4), panels=2, view=(30, 20), alt=ALT)
def picture(a, b):
    scene(a, 1, 60, 45, -155, -25)
    a.caption = r"$\rho = 60^\circ$"
    scene(b, -1, 120, 105, -165, -15)
    b.caption = r"$\rho = 120^\circ$"
