"""G12, Chapter 8, fig:mtor-normalizer.

The normalizer of the torus T of the turns about the z-axis, in the ball of rotation vectors of SO(3).

The program checks for a grid of rotations that g keeps the z-axis exactly if g is a turn about it or a turn by 180
degrees about a horizontal axis, and that the two circles do not meet.
"""

import math

import numpy as np

from _mtor import draw, loop
from _sutw import Eye
from mhb.figlib import FULL, figure

Z = np.array([0.0, 0.0, 1.0])


def turn(u, t):
    k = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return np.eye(3) + math.sin(t) * k + (1 - math.cos(t)) * k @ k


for t in np.linspace(0, math.pi, 13):
    for a in np.linspace(0, math.pi / 2, 7):
        for b in np.linspace(0, 2 * math.pi, 12, endpoint=False):
            u = np.array([math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)])
            keeps = np.isclose(abs((turn(u, t) @ Z)[2]), 1)
            vertical = t < 1e-9 or abs(u[2] - 1) < 1e-9
            horizontal = abs(u[2]) < 1e-9 and abs(t - math.pi) < 1e-9
            assert keeps == (vertical or horizontal) and not (vertical and horizontal)
ALT = ("A ball with a thick vertical diameter and a thick equator. Dots mark the center, both ends of the diameter, and "
       "four points on the equator.")


@figure("g12-mtor-normalizer", size=(0.7 * FULL, 2.9), alt=ALT)
def picture(c):
    eye = Eye()
    c.circle((0, 0), math.pi, color="muted", width=0.7)
    ring = math.pi * loop((0, 0, 0), [1, 0, 0], [0, 1, 0])
    top = eye.page(math.pi * Z)
    draw(c, eye, ring, color="accent", back=0.9, only=False)
    c.path([-top, top], color="white", width=4.0)
    c.path([-top, top], color="ink", width=1.4)
    draw(c, eye, ring, color="white", width=4.0, only=True)
    draw(c, eye, ring, color="accent", width=1.4, only=True)
    for e in np.eye(3):
        for s in (1, -1):
            c.point(eye.page(s * math.pi * e), r=2.0)
    c.point((0, 0), r=2.0)
    c.label((0, 0), "e", pos="right", gap=4)
    c.label(top / 2, "T", pos="right", gap=4)
    c.label(top, r"\pi\mathbf{e}_3", pos="below right", gap=5)
    c.label(eye.page(math.pi * np.eye(3)[0]), r"\pi\mathbf{e}_1", pos="below left", gap=5)
    c.label(eye.page(math.pi * np.eye(3)[1]), r"\pi\mathbf{e}_2", pos="above left", gap=5)
