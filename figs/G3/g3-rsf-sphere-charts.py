"""G3, Chapter 3, fig:rsf-sphere-charts.

Three panels, one sphere each. In each the open hemisphere z > 0, x > 0 or y > 0 is in the accent colour and the
rest of the sphere is muted; the great circle that bounds the hemisphere is drawn in ink.

The method: the sphere is drawn as shaded quads of the chart by longitude u and latitude v. A face belongs to the
hemisphere when its centre does. The program checks that each hemisphere is the graph of sqrt(1 - s^2 - t^2) over
the open unit disc of its coordinate plane, and that the six open hemispheres cover the sphere.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure


def sphere(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


rng = np.random.default_rng(3)
for _ in range(400):
    p = rng.normal(size=3)
    p /= np.linalg.norm(p)
    assert max(abs(p)) > 0                      # some coordinate is not 0, so p lies in one of six hemispheres
    for k in range(3):
        s, t = np.delete(p, k)
        if s * s + t * t < 1:
            assert abs(abs(p[k]) - math.sqrt(1 - s * s - t * t)) < 1e-12
AXIS = (2, 0, 1)                                # z > 0, x > 0, y > 0
NAMES = ("z > 0", "x > 0", "y > 0")
NU, NV = 36, 18
P = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, NU, NV)
CENTRE = (P[:-1, :-1] + P[1:, :-1] + P[1:, 1:] + P[:-1, 1:]) / 4
ALT = ("Three spheres side by side. In the first the upper half is shaded in the accent colour, in the second the half "
       "facing the front right, and in the third the half facing the back right. A great circle bounds each half.")


def circle(k):
    ts = np.linspace(0, 2 * math.pi, 73)
    out = []
    for t in ts:
        q = [math.cos(t), math.sin(t)]
        q.insert(k, 0.0)
        out.append(np.array(q))
    return out


@figure("g3-rsf-sphere-charts", size=(FULL, 1.9), panels=3, share=False, view=(-55, 22), alt=ALT)
def charts(*axs):
    for ax, k, name in zip(axs, AXIS, NAMES):
        s = Scene(ax)
        s.surface(P, color="muted", edge="muted", width=0.06, k=(0.6, 0.95), skip=lambda i, j: CENTRE[i, j, k] > 0)
        s.surface(P, color="accent", edge="accent", width=0.06, k=(0.3, 0.75), skip=lambda i, j: CENTRE[i, j, k] <= 0)
        s.curve(circle(k), color="ink", width=0.6)
        s.draw()
        ax.label((0, 0, -1.0), name, pos="below", gap=4)
