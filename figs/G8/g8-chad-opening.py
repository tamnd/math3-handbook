"""G8, Chapter 8, fig:chad-opening.

(a) The graph of (x^2 - y^2)/2 with 16 geodesics of length 2 from the origin and the closed curve of their ends.
(b) The same directions in the plane, with the circle of radius 2.

The geodesics solve p'' = -(Hess h(p', p')/(1 + |grad h|^2)) grad h with 400 steps of the classical method of Runge and
Kutta. The program checks the speed, that K = -1/(1 + x^2 + y^2)^2 at the origin is -1, and that the distance of two
neighbouring ends along the curve is larger than in the plane. It prints the length of the curve of the ends.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from rmetkit import Scene, grid

T, STEPS, N = 2.0, 400, 16


def lift(p):
    return np.array([p[0], p[1], (p[0] ** 2 - p[1] ** 2) / 2])


def acc(p, v):
    g = np.array([p[0], -p[1]])
    return -(v[0] ** 2 - v[1] ** 2) / (1 + g @ g) * g


def flow(a):
    p, v, h, out = np.zeros(2), np.array([math.cos(a), math.sin(a)]), T / STEPS, [np.zeros(2)]
    for _ in range(STEPS):
        a1 = acc(p, v)
        a2 = acc(p + h / 2 * v, v + h / 2 * a1)
        a3 = acc(p + h / 2 * v + h * h / 4 * a1, v + h / 2 * a2)
        a4 = acc(p + h * v + h * h / 2 * a2, v + h * a3)
        p = p + h * v + h * h / 6 * (a1 + a2 + a3)
        v = v + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        out.append(p)
    assert abs(v @ v + (p[0] * v[0] - p[1] * v[1]) ** 2 - 1) < 1e-9
    return np.array(out)


RAYS = [flow(2 * math.pi * k / N) for k in range(N)]
CIRCLE = [lift(flow(2 * math.pi * k / 240)[-1]) for k in range(241)]
LEN = sum(np.linalg.norm(q - p) for p, q in zip(CIRCLE, CIRCLE[1:]))
assert abs(math.dist(CIRCLE[0], CIRCLE[-1])) < 1e-12 and LEN > 2 * math.pi * T
print("length of the curve of the ends", round(LEN, 4), "in the plane", round(2 * math.pi * T, 4))
ALT = ("On the left a saddle surface with sixteen curves that start at its middle and spread out to a closed curve that "
       "goes up and down. On the right sixteen straight segments from the centre of a circle to the circle.")


@figure("g8-chad-opening", size=(FULL, 2.5), panels=2, ratios=(1.35, 1.0), share=False, view=(-62, 32), alt=ALT)
def picture(a, b):
    s = Scene(a)
    s.surface(grid(lambda t, r: lift((r * math.cos(t), r * math.sin(t))), 0, 2 * math.pi, 0, 1.75, 48, 10), color="muted",
              edge="muted", width=0.05, k=(0.6, 0.94), opacity=0.7)
    s.draw()
    for r in RAYS:
        a.path([lift(p) for p in r[::20]], color="series1", width=1.0)
    a.path(CIRCLE, color="series2", width=1.1)
    a.point((0, 0, 0), r=1.5)
    b.camera = None
    b.circle((0, 0), T, color="series2", width=1.1)
    for k in range(N):
        t = 2 * math.pi * k / N
        b.path([(0, 0), (T * math.cos(t), T * math.sin(t))], color="series1", width=1.0)
    b.point((0, 0), r=1.5)
