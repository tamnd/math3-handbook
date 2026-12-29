"""G26, Chapter 8, fig:isym-prism. The best prism over an equilateral triangle, with its inscribed ball.

The triangle has the side a with a^3 = 4, so the prism of height h = a / sqrt 3 has the volume 1. The program checks
the volume, that the height is twice the inradius a / (2 sqrt 3) of the triangle, and that the ball about the
centre of the prism with this radius touches all five facets at the points that the figure marks.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

A = 4 ** (1 / 3)
H = A / math.sqrt(3)
RHO = A / (2 * math.sqrt(3))
TRI = [np.array([A / math.sqrt(3) * math.cos(math.pi / 2 + 2 * math.pi * k / 3),
                 A / math.sqrt(3) * math.sin(math.pi / 2 + 2 * math.pi * k / 3)]) for k in range(3)]
assert np.allclose([np.linalg.norm(TRI[k] - TRI[(k + 1) % 3]) for k in range(3)], A)
assert np.isclose(math.sqrt(3) / 4 * A * A * H, 1.0) and np.isclose(H, 2 * RHO)
BOT = [np.array([p[0], p[1], -H / 2]) for p in TRI]
TOP = [np.array([p[0], p[1], H / 2]) for p in TRI]
SIDES = [[BOT[k], BOT[(k + 1) % 3], TOP[(k + 1) % 3], TOP[k]] for k in range(3)]
FACETS = [BOT, TOP] + SIDES
TOUCH = [np.array([0.0, 0.0, -H / 2]), np.array([0.0, 0.0, H / 2])]
for k in range(3):
    m = (TRI[k] + TRI[(k + 1) % 3]) / 2
    TOUCH.append(np.array([m[0], m[1], 0.0]))
for F, t in zip(FACETS, TOUCH):
    n = np.cross(F[1] - F[0], F[2] - F[0])
    n /= np.linalg.norm(n)
    assert np.isclose(abs(n @ F[0]), RHO) and np.isclose(np.linalg.norm(t), RHO) and np.isclose(n @ (t - F[0]), 0.0)

ALT = ("A prism in space over an equilateral triangle, drawn with light transparent faces. Inside it a ball touches "
       "the top face, the bottom face and the three side faces; the five points of contact are marked. The height of "
       "the prism equals the diameter of the ball.")

VIEW = (-35.0, 16.0)


@figure("g26-isym-prism", size=(WIDE * 0.7, 2.3), view=VIEW, alt=ALT)
def prism(a):
    a.view(-1.25, 1.25, -1.0, 1.0)
    for F in FACETS:
        a.polygon3(F, fill="light", k=0.5, opacity=0.35, edge="ink", width=0.6)
    cam = a.camera
    c0 = cam.project((0.0, 0.0, 0.0))
    disc = [(c0[0] + RHO * math.cos(2 * math.pi * k / 180), c0[1] + RHO * math.sin(2 * math.pi * k / 180))
            for k in range(180)]
    a.region(disc, color="accent", k=0.4, edge="accent")
    eq = [tuple(cam.project((RHO * math.cos(2 * math.pi * k / 180), RHO * math.sin(2 * math.pi * k / 180), 0.0)))
          for k in range(180)]
    a.path(eq, color="accent", width=0.4, closed=True)
    for t in TOUCH:
        a.point(tuple(cam.project(t)), r=1.3)
