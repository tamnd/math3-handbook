"""G12, Chapter 10, fig:ccls-loop.

The loop of a coroot. Left: the path from 0 to the coroot in i t. Middle: the great circle of the matrices d(s) in the
sphere of the matrices of SU(2) with a real second entry. Right: circles through I in this sphere that shrink to I.

The program checks that d(s) = exp(i s H) is closed at s = 2 pi, that all points of the circles are on the sphere, that
each circle contains I, and that the diameters go down to 0.
"""

import math

import numpy as np

from _mtor import T, draw
from _sutw import Eye
from mhb.figlib import FULL, figure

EYE = Eye(62.0, 26.0)


def matrix(p):
    """The matrix of SU(2) with a = z + i x and b = y."""
    x, y, z = p
    return np.array([[z + 1j * x, y], [-y, z - 1j * x]])


def circle(phi):
    """The circle through I = (0, 0, 1) with the tangent (1, 0, 0), in a plane that is turned by phi."""
    v = np.array([0.0, math.sin(phi), -math.cos(phi)])
    c = math.cos(phi)
    return np.array([0.0, 0, 1]) + c * np.outer(1 - np.cos(T), v) + c * np.outer(np.sin(T), [1.0, 0, 0])


PHI = [0.0, 0.45, 0.85, 1.2, 1.42]
assert all(np.allclose(np.linalg.norm(circle(f), axis=1), 1) and np.allclose(circle(f)[0], [0, 0, 1]) for f in PHI)
for s, p in zip(T, circle(0.0)):
    assert np.allclose(matrix(p), np.diag([np.exp(1j * s), np.exp(-1j * s)]))
assert all(np.isclose(np.linalg.det(matrix(p)), 1) for f in PHI for p in circle(f)[::9])
SIZE = [2 * math.cos(f) for f in PHI]
assert np.allclose([np.ptp(circle(f)[:, 0]) for f in PHI], SIZE, atol=1e-3) and SIZE == sorted(SIZE, reverse=True)
ALT = ("Left an arrow along a line of points, from the point 0 to the next filled point. In the middle a sphere with a "
       "great circle through the top point I. On the right five circles through I that become smaller.")


@figure("g12-ccls-loop", size=(FULL, 2.0), panels=3, alt=ALT)
def picture(a, b, c):
    a.path([(-1.0, -0.55), (1.0, 0.55)], color="light", width=0.6)
    d = np.array([0.8, 0.44])
    for k in (-1, 0, 1):
        a.point(k * d, r=2.0)
    a.path([0.08 * d, 0.92 * d], color="accent", width=1.2, arrow="->")
    a.label((0, 0), "0", pos="above left", gap=4)
    a.label(d, r"\alpha^\vee", pos="above left", gap=4, color="accent")
    a.path([(-0.95, -0.95), (0.95, -0.95), (0.95, 0.95), (-0.95, 0.95)], closed=True, color=None)
    top = EYE.page(np.array([0.0, 0, 1]))
    for s in (b, c):
        s.circle((0, 0), 1.0, color="muted", width=0.5)
    draw(b, EYE, circle(0.0), color="accent", width=1.2, back=0.8)
    b.label(EYE.page(np.array([0.0, 0, -1])), "-I", pos="above right", gap=5)
    b.point(EYE.page(np.array([0.0, 0, -1])), hollow=True, r=1.8)
    for f in PHI:
        draw(c, EYE, circle(f), color="accent", width=1.2 if f == 0 else 0.7, back=0.5)
    for s in (b, c):
        s.point(top, r=2.2)
        s.label(top, "I", pos="above", gap=9)
    a.caption, b.caption, c.caption = r"the path in $i\mathfrak{t}$", "the circle in $SU(2)$", "circles that shrink"
