"""G12, Chapter 2, fig:gexp-abelian.

The circle, the plane, the cylinder and the torus: the connected abelian Lie groups of dimension 1 and 2 except R. On
the last three the images of the lines x = const and y = const of the Lie algebra under exp are drawn.

The program checks that the parametrisations have the period 2 pi in each angle.
"""

import math

import numpy as np

from g12gexpkit import Scene
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R, S = 1.0, 0.42


def cylinder(u, v):
    return np.array([0.75 * math.cos(u), 0.75 * math.sin(u), v])


def torus(u, v):
    return np.array([(R + S * math.cos(v)) * math.cos(u), (R + S * math.cos(v)) * math.sin(u), S * math.sin(v)])


T = 2 * math.pi
for u, v in ((0.3, 0.4), (2.0, -1.0)):
    assert np.allclose(cylinder(u + T, v), cylinder(u, v)) and np.allclose(torus(u + T, v), torus(u, v + T))
ALT = ("Four pictures in a row: a circle, a square piece of a plane with a grid, a cylinder with circles and vertical lines, "
       "and a torus with two families of circles.")
FINE = np.linspace(0, T, 49)


@figure("g12-gexp-abelian", size=(FULL, 1.7), panels=4, ratios=(0.8, 0.9, 0.8, 1.4), share=False, view=(-60, 28), alt=ALT)
def picture(a, b, c, d):
    a.camera = b.camera = None
    a.circle((0, 0), 1.0, color="accent", width=1.4)
    a.point((1, 0), "1", pos="right", r=1.8)
    b.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], closed=True, color=None, fill=tint("ink", 0.96), layer=0)
    for k in np.linspace(-1, 1, 6)[0:]:
        b.path([(k, -1.1), (k, 1.1)], color="accent", width=0.7)
        b.path([(-1.1, k), (1.1, k)], color="ink", width=0.5)
    s = Scene(c)
    s.surface(cylinder, np.linspace(0, T, 37), np.linspace(-1.05, 1.05, 8), "light")
    for u in np.linspace(0, T, 13)[:-1]:
        s.curve([1.0 * cylinder(u, v) for v in np.linspace(-1.05, 1.05, 15)], color="accent", width=0.7)
    for v in np.linspace(-1.05, 1.05, 6):
        s.curve([cylinder(u, v) for u in FINE], color="ink", width=0.5)
    s.draw()
    s = Scene(d)
    s.surface(torus, np.linspace(0, T, 41), np.linspace(0, T, 21), "light")
    for u in np.linspace(0, T, 17)[:-1]:
        s.curve([torus(u, v) for v in np.linspace(0, T, 33)], color="accent", width=0.7, bias=0.04)
    for v in np.linspace(0, T, 9)[:-1]:
        s.curve([torus(u, v) for u in FINE], color="ink", width=0.5, bias=0.04)
    s.draw()
    a.caption, b.caption, c.caption, d.caption = "$S^1$", r"$\mathbb{R}^2$", r"$S^1 \times \mathbb{R}$", "$T^2$"
