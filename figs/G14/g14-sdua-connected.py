"""G14, Chapter 5, fig:sdua-connected. A plane section of a surface, and two fibres of P^1 x P^1."""

import numpy as np

from mhb.figlib import FULL, figure

R, Z, TILT = 1.35, 0.3, 0.32          # the radius of the ball, the height of the plane, the sine of the angle of view
r = np.sqrt(R * R - Z * Z)
t = np.linspace(0, 2 * np.pi, 145)
UP = Z * np.sqrt(1 - TILT**2)          # the height of the centre of the section in the picture
RING = np.stack([r * np.cos(t), UP + TILT * r * np.sin(t)], axis=1)
# The section stays inside the outline of the ball.
assert np.max(np.hypot(RING[:, 0], RING[:, 1])) <= R + 1e-9

ALT = ("Left: a round surface that is cut by a plane. The section D is one closed curve. Right: a square with the "
       "label P^1 x P^1. Two vertical lines in it form D and have no common point. An arrow goes down to a line P^1 "
       "with two marked points below the vertical lines.")


@figure("g14-sdua-connected", size=(FULL, 2.4), alt=ALT)
def connected(c):
    w, d = 2.3, 1.0
    c.region([(-w - 0.55, UP - d), (w - 0.55, UP - d), (w + 0.55, UP + d), (-w + 0.55, UP + d)], color="muted", k=0.86,
             edge="muted", width=0.7)
    c.circle((0, 0), R, color="ink", width=1.0)
    c.polyline(RING[72:], color="accent", width=1.8)
    c.polyline(RING[:73], color="accent", width=1.3, dash="dashed")
    c.label((0, UP - TILT * r - 0.05), "D", pos="below", size="small", color="accent")
    x0, a, y0 = 5.6, 2.7, -1.0
    c.region([(x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)], color="muted", k=0.93, edge="ink", width=0.8)
    c.label((x0 + a + 0.1, y0 + a - 0.25), r"\mathbb{P}^1 \times \mathbb{P}^1", pos="right", size="small")
    for x in (x0 + 0.8, x0 + 1.95):
        c.segment((x, y0), (x, y0 + a), color="accent", width=1.8)
        c.point((x, y0 - 1.15), color="accent", r=2.3)
    c.label((x0 + 1.375, y0 + a / 2), "D", pos="center", size="small", color="accent")
    c.segment((x0, y0 - 1.15), (x0 + a, y0 - 1.15), color="ink", width=1.0)
    c.arrow((x0 + a / 2, y0 - 0.2), (x0 + a / 2, y0 - 0.92), width=0.9)
    c.label((x0 + a + 0.1, y0 - 1.15), r"\mathbb{P}^1", pos="right", size="small")
