"""C1, Chapter 10, fig:osm-pendulum. The pendulum y'' = -sin y as the system y1' = y2, y2' = -sin y1, from
(y1, y2) = (1, 0), on 0 <= t <= 20 with the step h = 0.1. Euler's method spirals outward; the classical Runge-Kutta
method stays on the closed level curve of the energy E = y2^2/2 - cos y1. The program checks that the energy of
Euler's method grows by more than 0.5 and that of RK4 changes by less than 1e-4."""

import math

import numpy as np

from _osm import euler, rk4, solve
from mhb.figlib import WIDE, figure

f = lambda t, y: np.array([y[1], -math.sin(y[0])])
E = lambda y: y[1] ** 2 / 2 - math.cos(y[0])
H, N = 0.1, 200
YE = solve(euler, f, 0, [1.0, 0.0], H, N)
YR = solve(rk4, f, 0, [1.0, 0.0], H, N)
DE = E(YE[-1]) - E(YE[0])
DR = max(abs(E(y) - E(YR[0])) for y in YR)
assert DE > 0.5 and DR < 1e-4, (DE, DR)


def level(e):
    """The closed curve E = e for -cos(1) <= e < 1, as points."""
    ymax = math.acos(-e)
    pts = []
    for s in np.linspace(-ymax, ymax, 120):
        v = math.sqrt(max(0.0, 2 * (e + math.cos(s))))
        pts.append((s, v))
    return pts + [(x, -v) for x, v in reversed(pts)]


ALT = ("The phase plane of the pendulum, angle y1 across from -3 to 3 and velocity y2 up from -2.2 to 2.2. Grey "
       "closed curves are level curves of the energy. The accent curve of the Runge-Kutta method lies on the level "
       "curve through (1, 0) for all 20 time units. The black curve of Euler's method starts at the same point and "
       "spirals outward over the level curves, reaching an angle of about 2.2 and an energy higher by 1.2.")


@figure("c1-osm-pendulum", size=(WIDE, 2.6), aspect="equal", alt=ALT)
def plot(c):
    c.axes(-3.2, 3.2, -2.3, 2.3, xlabel="y_1", ylabel="y_2", xticks=[-3, -2, 2, 3], yticks=[-2, 2],
           over=0.2)
    for e in (-0.8, -0.3, 0.3, 0.8):
        c.polyline(level(e), color="light", width=0.5)
    c.polyline([tuple(y) for y in YE], color="ink", width=0.7)
    c.polyline([tuple(y) for y in YR], color="accent", width=1.2)
    c.point((1, 0), r=1.6)
    c.label(tuple(YE[-1]), "\\text{Euler}", pos="above left", size="footnotesize", gap=3)
    c.label((1.0, 0.75), "\\text{RK4}", pos="above right", size="footnotesize", color="accent", gap=2,
            halo=True)  # an Euler turn runs through the label
