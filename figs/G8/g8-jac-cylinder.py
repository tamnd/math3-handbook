"""G8, Chapter 5, fig:jac-cylinder.

The cylinder of radius 1 for -0.7 <= z <= 2.3. The points are p = (0, -1, 0) and q = (0, 1, 1.6). The two helices from p to q go half around, one in
front and one behind (dashed). The thin curves start at p with angles to the circles that differ by 0.12 from the angle of
the front helix, and have the same length.

The program checks the length sqrt(pi^2 + 1.6^2) = 3.526 of both helices, and that the ends of the thin curves are at a distance of
more than 0.3 from q.
"""

import math

import numpy as np

from g8lcckit import Scene
from mhb.figlib import figure

RISE = 1.6
LENGTH, ANGLE = math.hypot(math.pi, RISE), math.atan2(RISE, math.pi)
assert abs(LENGTH - 3.526) < 5e-4


def helix(t, angle=ANGLE, side=1, r=1.0):
    """The point at the length t on the geodesic from p that makes the given angle with the circles."""
    u = -math.pi / 2 + side * t * math.cos(angle)
    return np.array([r * math.cos(u), r * math.sin(u), t * math.sin(angle)])


TS = np.linspace(0, LENGTH, 61)
Q = np.array([0.0, 1.0, RISE])
for side in (1, -1):
    c = [helix(t, side=side) for t in np.linspace(0, LENGTH, 4001)]
    assert abs(sum(np.linalg.norm(y - x) for x, y in zip(c[:-1], c[1:])) - LENGTH) < 1e-6
    assert np.linalg.norm(c[-1] - Q) < 1e-12
for d in (-0.12, 0.12):
    assert np.linalg.norm(helix(LENGTH, ANGLE + d) - Q) > 0.3
ALT = ("A standing cylinder with a point p on its left side and a point q higher on its right side. One curve goes from p to q over the "
       "front and a dashed one goes behind. Two thin curves next to the front curve end above and below q.")


@figure("g8-jac-cylinder", size=(3.6, 2.5), view=(0, 14), alt=ALT)
def picture(ax):
    s = Scene(ax)
    P = np.array([[(math.cos(u), math.sin(u), z) for z in np.linspace(-0.7, 2.3, 16)] for u in np.linspace(0, 2 * math.pi, 49)])
    s.surface(P, color="light", width=0.05, k=(0.35, 0.95))
    for d in (-0.12, 0.12):
        s.curve([helix(t, ANGLE + d, r=1.01) for t in TS], color="accent", width=0.6, bias=0.3)
    s.curve([helix(t, r=1.01) for t in TS], color="accent", width=1.6, bias=0.3)
    s.draw()
    ax.path([helix(t, side=-1) for t in TS], color="accent", width=1.2, dash="dashed")
    ax.point((0, -1, 0), "p", pos="left", r=1.7)
    ax.point(Q, "q", pos="right", r=1.7)
