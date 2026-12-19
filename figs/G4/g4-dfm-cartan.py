"""G4, Chapter 8, fig:dfm-cartan.

Two panels on the unit sphere S^2, with its area form omega. (a) The rotation field X = -y d/dx + x d/dy, whose flow
turns about the z-axis, carries the cell of longitude in [-0.3, 0.2] and latitude in [0.1, 0.6] to the cell turned by
the angle 1.2. The two cells have the same area: L_X omega = 0. (b) The gradient field of the height z, whose flow
moves each point up its meridian with d(latitude)/dt = cos(latitude), carries the cell of longitude in [0.4, 0.9]
and latitude in [-0.25, 0.25] on the equator to a cell near the north pole at the time t = 1.2. Its area shrinks:
at a point of the equator the factor is sech^2 t, which is 0.305 at t = 1.2, so L_Y omega is not 0.

The program checks the flow of (b) against the closed form sin(latitude) = tanh(t + artanh(sin v0)), the areas of
the cells by Simpson's rule in the area form cos v dv du, that the rotation keeps the area, and that the area of a
thin cell on the equator shrinks by the factor sech^2 t.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere
from mhb.figlib import FULL, figure

T = 1.2


def simpson(g, a, b, n=200):
    xs = np.linspace(a, b, n + 1)
    w = np.array([1] + [4 if k % 2 else 2 for k in range(1, n)] + [1])
    return float((b - a) / n / 3 * w @ np.array([g(x) for x in xs]))


def lat_flow(v0, t):
    return math.asin(math.tanh(t + math.atanh(math.sin(v0))))


# The flow solves dv/dt = cos v: compare with Runge-Kutta.
v, n = -0.25, 2000
for _ in range(n):
    h = T / n
    k1 = math.cos(v); k2 = math.cos(v + h * k1 / 2); k3 = math.cos(v + h * k2 / 2); k4 = math.cos(v + h * k3)
    v += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
assert abs(v - lat_flow(-0.25, T)) < 1e-12


def area(u0, u1, v0, v1):
    return (u1 - u0) * simpson(math.cos, v0, v1)


A_ROT = area(-0.3, 0.2, 0.1, 0.6)
assert abs(A_ROT - area(-0.3 + T, 0.2 + T, 0.1, 0.6)) < 1e-14
A0 = area(0.4, 0.9, -0.25, 0.25)
A1 = area(0.4, 0.9, lat_flow(-0.25, T), lat_flow(0.25, T))
assert A1 < A0 / 2
SECH2 = 1 / math.cosh(T) ** 2
assert abs(SECH2 - 0.305) < 5e-4
e = 1e-4
assert abs(area(0, 1, lat_flow(-e, T), lat_flow(e, T)) / area(0, 1, -e, e) - SECH2) < 1e-6
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)


def cell(u0, u1, v0, v1, m=6):
    return np.array([[sphere(u, v) * 1.004 for v in np.linspace(v0, v1, m + 1)] for u in np.linspace(u0, u1, m + 1)])


ALT = ("Two panels, each a sphere. On the left, a shaded cell and a second cell of the same shape further along "
       "the same band of latitude, with arrows along the parallels. On the right, a shaded cell on the equator and a "
       "much smaller cell near the north pole, with arrows going up the meridians.")


def front(s, pts, **style):
    eye = s.cam.eye / np.linalg.norm(s.cam.eye)
    run = []
    for p in list(pts) + [None]:
        if p is not None and p @ eye > 0.02:
            run.append(p)
            continue
        if len(run) > 1:
            s.items.append((s.depth(run[len(run) // 2]) + 0.2, "path", (run, style)))
        run = []


@figure("g4-dfm-cartan", size=(FULL, 2.3), panels=2, view=(50, 22), share=False, alt=ALT)
def cartan(a, b):
    s = Scene(a)
    s.surface(S, color="muted", edge="muted", width=0.05, k=(0.75, 0.92))
    s.draw()
    s.surface(cell(-0.3, 0.2, 0.1, 0.6), color="series1", edge=None, width=0, k=(0.45, 0.6))
    s.surface(cell(-0.3 + T, 0.2 + T, 0.1, 0.6), color="series1", edge=None, width=0, k=(0.45, 0.6))
    for v in (0.1, 0.35, 0.6):
        front(s, [sphere(u, v) * 1.006 for u in np.linspace(0.2, -0.3 + T, 40)], color="series2", width=0.7,
              arrow="->")
    for v in (-0.6, -0.3, 0.9):
        front(s, [sphere(u, v) * 1.006 for u in np.linspace(-0.6, 1.0, 40)], color="series2", width=0.5,
              arrow="->")
    s.draw()
    r = Scene(b)
    r.surface(S, color="muted", edge="muted", width=0.05, k=(0.75, 0.92))
    r.draw()
    r.surface(cell(0.4, 0.9, -0.25, 0.25), color="series1", edge=None, width=0, k=(0.45, 0.6))
    r.surface(cell(0.4, 0.9, lat_flow(-0.25, T), lat_flow(0.25, T)), color="series1", edge=None, width=0,
              k=(0.45, 0.6))
    for u in (0.4, 0.65, 0.9):
        front(r, [sphere(u, v) * 1.006 for v in np.linspace(0.27, lat_flow(-0.25, T) - 0.03, 30)], color="series2",
              width=0.7, arrow="->")
    for u in (-0.4, 1.7):
        front(r, [sphere(u, v) * 1.006 for v in np.linspace(-0.9, 1.1, 40)], color="series2", width=0.5,
              arrow="->")
    r.draw()
