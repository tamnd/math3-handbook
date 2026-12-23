"""G12, Chapter 8, fig:mtor-tori.

The ball of radius pi of the rotation vectors of SO(3), with the maximal tori of the axes u, gu and g^2 u.

The program checks that the turn by t about gu is g R g^-1 for the turn R by t about u, that turns about one axis
commute, and that the vectors pi u and -pi u give the same rotation.
"""

import math

import numpy as np

from _mtor import T, draw, loop
from _sutw import Eye
from mhb.figlib import FULL, figure


def turn(u, t):
    k = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return np.eye(3) + math.sin(t) * k + (1 - math.cos(t)) * k @ k


def axis(az, el):
    a, e = math.radians(az), math.radians(el)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


G = turn(np.array([0.0, 0.0, 1.0]), math.radians(115))
U = [axis(75, 25)]
U += [G @ U[0], G @ G @ U[0]]
for i in range(2):
    for t in (0.4, 1.9, math.pi):
        assert np.allclose(turn(U[i + 1], t), G @ turn(U[i], t) @ G.T)
for u in U:
    assert np.allclose(turn(u, math.pi), turn(-u, math.pi)) and np.allclose(turn(u, 1) @ turn(u, 2), turn(u, 3))
ALT = ("A ball with three diameters in different directions, labeled u, gu and g squared u. An arrow on the sphere "
       "leads from the end of the first diameter to the end of the second one.")


@figure("g12-mtor-tori", size=(0.7 * FULL, 2.9), alt=ALT)
def picture(c):
    eye = Eye()
    c.circle((0, 0), math.pi, color="ink", width=0.9)
    draw(c, eye, math.pi * loop((0, 0, 0), [1, 0, 0], [0, 1, 0]))
    s = np.linspace(75, 190, 100)[4:-4]
    p = math.pi * np.array([axis(a, 25) for a in s])
    cut = int(np.argmax(p @ eye.eye < 0))
    c.path(eye.page(p[:cut + 1]), color="ink", width=0.6)
    c.path(eye.page(p[cut:]), color="ink", width=0.6, dash="dashed", arrow="->")
    m = eye.page(p[cut - 14])
    c.label(m, "g", pos="right", gap=4)
    for u, name in zip(U, ("u", "gu", "g^2u")):
        a = eye.page(math.pi * u)
        c.path([-a, a], color="accent", width=1.2)
        c.point(a, color="accent", r=1.8)
        c.point(-a, color="accent", r=1.8)
        c.label(a, name, pos=-60 if name == "u" else math.degrees(math.atan2(a[1], a[0])), gap=6)
    c.point((0, 0), r=1.6)
    c.label((0, 0), "e", pos="below", gap=4)
