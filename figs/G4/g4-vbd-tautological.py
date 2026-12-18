"""G4, Chapter 6, fig:vbd-tautological.

Two panels. (a) The lines through the origin of R^2 at the angles t/2 for t = 0, pi/6, ..., 11 pi/6, segments of
length 2 centred at 0: twelve points of RP^1 = S^1 and the fibre of gamma^1_1 over each, with the unit circle faint.
(b) The same lines moved to the points (2 cos t, 2 sin t, 0) of a circle: the line at the angle t/2 becomes the
segment of length 2 in the plane of the radius e_r(t) = (cos t, sin t, 0) and the vertical e_z, with the direction
cos(t/2) e_r(t) + sin(t/2) e_z. More such segments, at 72 values of t, fill a Möbius band, drawn faint behind.

The program checks that the direction at t + 2 pi is minus the direction at t (the same line), and that the angle
from e_r(t) to the direction is t/2.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure


def er(t):
    return np.array([math.cos(t), math.sin(t), 0.0])


def direction(t):
    return math.cos(t / 2) * er(t) + math.sin(t / 2) * np.array([0.0, 0.0, 1.0])


def mob(t, s):
    return 2 * er(t) + s * direction(t)


TS = [k * math.pi / 6 for k in range(12)]
for t in TS:
    assert np.allclose(direction(t + 2 * math.pi), -direction(t))
    d = direction(t)
    assert abs(math.atan2(d[2], d @ er(t)) - t / 2) < 1e-12
M = grid(mob, 0, 2 * math.pi, -1, 1, 72, 6)
COL = ["series1", "series2"]
ALT = ("Two panels. On the left, twelve line segments through one centre, evenly spaced in angle like the spokes "
       "of a wheel, inside a faint circle. On the right, twelve segments standing on a circle in space, each tilted "
       "a little more than the one before, on a faint twisted band.")


@figure("g4-vbd-tautological", size=(FULL, 2.3), panels=2, view=(-60, 28), ratios=(1, 1.5), share=False, alt=ALT)
def tautological(a, b):
    a.view(-1.25, 1.25, -1.25, 1.25)
    a.circle((0, 0), 1.0, color="muted", width=0.4)
    for k, t in enumerate(TS):
        u = np.array([math.cos(t / 2), math.sin(t / 2)])
        a.path([-u, u], color=COL[k % 2], width=0.8)
    a.point((0, 0), r=1.4)
    s = Scene(b)
    s.surface(M, color="muted", edge="muted", width=0.03, k=(0.75, 0.93), opacity=0.45)
    s.curve([2 * er(t) for t in np.linspace(0, 2 * math.pi, 241)], color="ink", width=0.7)
    for k, t in enumerate(TS):
        s.curve([mob(t, -1), mob(t, 1)], color=COL[k % 2], width=1.0, bias=0.06)
    s.draw()
