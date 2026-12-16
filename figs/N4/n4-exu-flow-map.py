"""N4, Chapter 3, fig:exu-flow-map. The pendulum flow carries a disc.

The disc of radius 0.3 about (0, 1.5) and its images under the time-t map of x1' = x2, x2' = -sin x1 for t = 1, 2, 3.
The program moves 360 points of the edge by the classical Runge-Kutta method, checks that the energy
H = x2^2/2 - cos x1 of each point is kept to 1e-8, and that each image has the area 0.09 pi to 0.1 percent. The thin
curves are the closed orbits of the centre and of the edge points (0, 1.2) and (0, 1.8).
"""

import math

import numpy as np
from n4kit import frame, rk4

from mhb.figlib import FULL, figure, style

N, R, C = 360, 0.3, (0.0, 1.5)
TIMES = (1.0, 2.0, 3.0)
ANG = np.linspace(0, 2 * math.pi, N, endpoint=False)
P0 = np.concatenate([C[0] + R * np.cos(ANG), C[1] + R * np.sin(ANG)])


def field(t, x):
    return np.concatenate([x[N:], -np.sin(x[:N])])


def energy(x1, x2):
    return 0.5 * x2 ** 2 - np.cos(x1)


def area(xs, ys):
    return 0.5 * abs(float(np.dot(xs, np.roll(ys, -1)) - np.dot(ys, np.roll(xs, -1))))


TS, XS = rk4(field, P0, 0.0, TIMES[-1], 1500)
IMAGES = [XS[int(round(t / TIMES[-1] * 1500))] for t in TIMES]
for img in IMAGES:
    assert np.max(np.abs(energy(img[:N], img[N:]) - energy(P0[:N], P0[N:]))) < 1e-8
    assert abs(area(img[:N], img[N:]) - math.pi * R * R) < 1e-3 * math.pi * R * R
assert abs(area(P0[:N], P0[N:]) - math.pi * R * R) < 1e-3 * math.pi * R * R


def orbit(y0):
    """The closed orbit through (0, y0), as the level set of H, traced by x1 = A cos(phi)."""
    c = 0.5 * y0 * y0 - 1
    amp = math.acos(-c)
    xs = amp * np.cos(np.linspace(0, math.pi, 400))
    ys = np.sqrt(np.maximum(2 * (c + np.cos(xs)), 0))
    return list(zip(xs, ys)) + list(zip(xs[::-1], -ys[::-1]))


ALT = ("Four regions on closed orbits around the origin. A grey disc sits at the top, above the origin. Its images "
       "after the times 1, 2 and 3 move clockwise along the orbits: a blue region to the upper right, an orange region "
       "at the right on the axis, and a green region at the lower right that is drawn out into a long curved "
       "strip. Three thin closed curves show the orbits.")
H_IN = 2.9


@figure("n4-exu-flow-map", size=(FULL, H_IN), aspect="equal", alt=ALT)
def flow_map(c):
    frame(c, -2.3, 2.3, -2.05, 2.2)
    for y0 in (1.2, 1.5, 1.8):
        c.path(orbit(y0), closed=True, color="muted", width=style.GRID)
    c.region(list(zip(P0[:N], P0[N:])), color="muted", edge="muted")
    for k, img in enumerate(IMAGES):
        col = f"series{k + 1}"
        c.region(list(zip(img[:N], img[N:])), color=col, edge=col)
        cen = (float(np.mean(img[:N])), float(np.mean(img[N:])))
        c.label(cen, f"t = {int(TIMES[k])}", pos=("above right", "right", "below right")[k], color=col,
                size="footnotesize", gap=14, halo=True)
    c.label((0.0, 1.8), "t = 0", pos="above", color="muted", size="footnotesize", gap=3)
    c.point((0, 0), r=1.5)
