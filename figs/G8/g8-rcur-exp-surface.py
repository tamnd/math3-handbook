"""G8, Chapter 4, fig:rcur-exp-surface.

The Heisenberg group with the metric dx^2 + dy^2 + (dz - (x dy - y dx)/2)^2. The geodesic from 0 with the velocity
(a cos p, a sin p, c), a^2 + c^2 = 1, has the horizontal part a e^{i(p + ct)}, so x + iy = a e^{ip} (e^{ict} - 1)/(ic) and
z = ct + a^2 (ct - sin ct)/(2c^2). (a) The surface of the geodesics with velocities (cos s, 0, sin s), for t <= 2.4, with
geodesics and circles. (b) The length of the circle of radius r divided by 2 pi r, for this surface and for the disc z = 0,
where it is sqrt(1 + r^2/4), with the parabolas 1 - K r^2/6 for K = 1/4 and K = -3/4.

The program checks by differences that the curves have unit speed, that c = <velocity, E3> is constant and that the horizontal
part turns at the rate c. It checks both limits (1 - quotient)/r^2 -> K/6.
"""

import math

import numpy as np

from g8lcckit import Scene
from g8rcurkit import Plot
from mhb.figlib import FULL, figure


def geo(s, t, p=0.0):
    """The point at the time t on the geodesic with the first velocity (cos s cos p, cos s sin p, sin s)."""
    a, c = math.cos(s), math.sin(s)
    if abs(c) < 1e-3:
        w, z = a * complex(t, c * t * t / 2), c * t + a * a * c * t ** 3 / 12
    else:
        w = a * (np.exp(1j * c * t) - 1) / (1j * c)
        z = c * t + a * a * (c * t - math.sin(c * t)) / (2 * c * c)
    w = w * np.exp(1j * p)
    return np.array([w.real, w.imag, z])


def frame(q, v):
    """The components of the vector v at the point q in the frame E1, E2, E3."""
    return np.array([v[0], v[1], v[2] - (q[0] * v[1] - q[1] * v[0]) / 2])


def length(r, curve, n=400):
    """The length of the closed curve s -> curve(s, r) for 0 <= s <= 2 pi."""
    h, total = 2 * math.pi / n, 0.0
    for i in range(n):
        s = (i + 0.5) * h
        v = (curve(s + 1e-5, r) - curve(s - 1e-5, r)) / 2e-5
        total += np.linalg.norm(frame(curve(s, r), v)) * h
    return total


for s in (-1.3, -0.4, 0.2, 0.9, 1.5):
    for t in (0.3, 1.1, 2.2):
        v = frame(geo(s, t), (geo(s, t + 1e-5) - geo(s, t - 1e-5)) / 2e-5)
        assert abs(v @ v - 1) < 1e-8 and abs(v[2] - math.sin(s)) < 1e-8
        assert abs(v[1] - math.cos(s) * math.sin(math.sin(s) * t)) < 1e-8


def flat(s, r):
    return np.array([r * math.cos(s), r * math.sin(s), 0.0])


RS = [0.1 * i for i in range(1, 21)]
TWIST = [length(r, geo) / (2 * math.pi * r) for r in RS]
DISC = [length(r, flat) / (2 * math.pi * r) for r in RS]
assert all(abs(d - math.sqrt(1 + r * r / 4)) < 1e-8 for d, r in zip(DISC, RS))
assert abs((1 - TWIST[0]) / 0.01 - 1 / 24) < 5e-4 and abs((1 - DISC[0]) / 0.01 + 1 / 8) < 5e-4
ALT = ("Two panels. On the left a disc of curves from one point. The disc is twisted, so that its two sides lean away from "
       "a vertical plane in opposite directions. On the right two curves that start at 1 for r = 0. The one for the plane of "
       "x and y goes up, the other one goes down slowly. Dashed parabolas touch both at r = 0.")


@figure("g8-rcur-exp-surface", size=(FULL, 2.7), panels=2, ratios=(1.0, 1.0), share=False, view=(-60, 22), alt=ALT)
def exp_surface(a, b):
    b.camera = None
    s = Scene(a)
    R = 2.4
    P = np.array([[geo(u, t) for t in np.linspace(0, R, 13)] for u in np.linspace(0, 2 * math.pi, 49)])
    s.surface(P, color="light", edge=None, width=0.0, k=(0.2, 0.85))
    for u in np.linspace(0, 2 * math.pi, 25)[:-1]:
        s.curve([geo(u, t) for t in np.linspace(0, R, 13)], color="accent", width=0.6)
    for r in (0.8, 1.6, 2.4):
        s.curve([geo(u, r) for u in np.linspace(0, 2 * math.pi, 73)], color="ink", width=0.7)
    s.dot((0, 0, 0), r=0.05, bias=0.3)
    s.draw()
    p = Plot(b, (0, 2.1), (0.75, 1.5), xlabel="r", xticks=[(1, "1"), (2, "2")], yticks=[(1, "1"), (1.25, "1.25")])
    for K, ys, c in ((-0.75, DISC, "ink"), (0.25, TWIST, "accent")):
        p.f(lambda r: 1 - K * r * r / 6, 0, 2.0 if K > 0 else 1.95, color="muted", width=0.9, dash="dashed")
        p.path([(0, 1)] + list(zip(RS, ys)), color=c, width=1.2)
    p.label((1.35, DISC[12]), r"\partial_x, \partial_y", pos="below right")
    p.label((1.35, TWIST[12]), r"\partial_x, \partial_z", pos="above right")
