"""G3, Chapter 10, fig:ggb-torus-field.

Two fields without zeros on the torus of revolution x(u, v) = ((a + r cos v) cos u, (a + r cos v) sin u, r sin v)
with a = 1 and r = 0.4 (ex:ggb-torus-field). Left: x_u, tangent to the parallels v = const. Right: x_v, tangent to
the meridians u = const. Each panel draws the flow lines and arrows of the field, scaled to one length, at the points
of a grid that face the eye.

The method: the program checks that |x_u| = a + r cos v >= a - r > 0 and |x_v| = r at the points of the grid, so
neither field has a zero.
"""

import math

import numpy as np

from g3kit import Scene
from mhb.figlib import FULL, figure

A, R = 1.0, 0.4


def x(u, v):
    return np.array([(A + R * math.cos(v)) * math.cos(u), (A + R * math.cos(v)) * math.sin(u), R * math.sin(v)])


def x_u(u, v):
    return (A + R * math.cos(v)) * np.array([-math.sin(u), math.cos(u), 0.0])


def x_v(u, v):
    return R * np.array([-math.sin(v) * math.cos(u), -math.sin(v) * math.sin(u), math.cos(v)])


def normal(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


GRID = [(2 * math.pi * i / 16, 2 * math.pi * j / 8) for i in range(16) for j in range(8)]
for u, v in GRID:
    assert abs(np.linalg.norm(x_u(u, v)) - (A + R * math.cos(v))) < 1e-12 and A + R * math.cos(v) >= A - R > 0
    assert abs(np.linalg.norm(x_v(u, v)) - R) < 1e-12
ALT = ("Two copies of a shaded torus. Left: circles around the axis of the torus, the parallels, with arrows along "
       "them, all going the same way around. Right: small circles around the tube, the meridians, with arrows along "
       "them. Neither field has a point where the arrow is zero.")


@figure("g3-ggb-torus-field", size=(FULL * 0.9, 1.9), panels=2, view=(-60, 35), alt=ALT)
def torus_field(*axes):
    us = np.linspace(0, 2 * math.pi, 65)
    vs = np.linspace(0, 2 * math.pi, 25)
    P = np.array([[x(u, v) for v in vs] for u in us])
    for ax, field in zip(axes, (x_u, x_v)):
        s = Scene(ax)
        s.surface(P, color="accent", edge="light", width=0.03, k=(0.8, 0.97), cull=1)
        t = np.linspace(0, 2 * math.pi, 73)
        if field is x_u:
            for j in range(8):
                v = 2 * math.pi * j / 8
                s.curve_front([x(a, v) for a in t], [normal(a, v) for a in t], color="accent", width=0.7, bias=0.06)
        else:
            for i in range(16):
                u = 2 * math.pi * i / 16
                s.curve_front([x(u, b) for b in t], [normal(u, b) for b in t], color="accent", width=0.7, bias=0.06)
        for u, v in GRID:
            if normal(u, v) @ ax.camera.eye < 0.2:
                continue
            p, d = x(u, v), field(u, v)
            s.arrow(p, p + 0.2 * d / np.linalg.norm(d), color="ink", width=0.6, bias=0.08)
        s.draw()
