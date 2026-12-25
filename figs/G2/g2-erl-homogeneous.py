"""G2, Chapter 12, fig:erl-homogeneous. The stabilizer O(2) of the base point in the three planes.

The base point is o = e3. The matrices diag(Q, 1) with Q in O(2) keep the form diag(1, 1, eps) and fix o. The program
checks this for the rotation g by 100 degrees that the figure draws, and checks that the orbit of y = point(0.8, -30
degrees) is the circle of the points at the distance 0.8 from o: in E^2 the circle of radius 0.8, on S^2 the circle
x3 = cos 0.8, and in the Klein model the circle of radius tanh 0.8.
"""

import math

import numpy as np

from erlkit import E3, J, chart, dist, point
from mhb.figlib import FULL, figure
from sphkit import View, slerp

R0, T0, TURN = 0.8, math.radians(-30), math.radians(100)
G = np.array([[math.cos(TURN), -math.sin(TURN), 0], [math.sin(TURN), math.cos(TURN), 0], [0, 0, 1]])
ORBIT = {e: [point(e, R0, t) for t in np.linspace(0, 2 * math.pi, 241)] for e in (1, 0, -1)}
for e in (1, 0, -1):
    assert np.allclose(G.T @ J(e) @ G, J(e)) and np.allclose(G @ E3, E3)
    y = point(e, R0, T0)
    assert np.allclose(G @ y, point(e, R0, T0 + TURN))
    assert all(abs(dist(e, E3, x) - R0) < 1e-12 for x in ORBIT[e])
assert all(abs(x[2] - math.cos(R0)) < 1e-12 for x in ORBIT[1])
assert all(abs(np.linalg.norm(chart(x)) - math.tanh(R0)) < 1e-12 for x in ORBIT[-1])

V = View(62, -90)
assert all(V.front(x) for x in ORBIT[1])

ALT = ("Three panels. Left: a plane with a point o and the circle of radius 0.8 about it. Middle: a sphere with the "
       "point o and a small circle about it. Right: a disc with o at the centre and a circle about it. In each panel a "
       "point y on the circle is joined to o, and an arrow beside the circle leads from y to its image g y under a "
       "rotation about o.")


def draw(c, P, e, outline):
    outline()
    arc = [P(point(e, R0 + 0.14, t)) for t in np.linspace(T0 + 0.12, T0 + TURN - 0.12, 40)]
    c.path([P(x) for x in ORBIT[e]], color="accent", width=1.0)
    c.path(arc, color="ink", width=0.7, arrow="->")
    y, gy = point(e, R0, T0), G @ point(e, R0, T0)
    c.path([P(x) for x in (slerp(E3, y, 30) if e == 1 else (E3, y))], color="muted", width=0.7)
    c.point(P(E3), "o", pos="above left")
    c.point(P(y), "y", pos="below right")
    c.point(P(gy))
    if e == 0:
        c.label(P(gy), "g y", pos="above")
    else:   # the boundary circle runs near g y, so the label gets a halo
        c.label(P(gy), "g y", pos="above right", halo=True)


@figure("g2-erl-homogeneous", size=(FULL, 1.9), panels=3, alt=ALT)
def homogeneous(a, b, c):
    draw(a, chart, 0, lambda: None)
    draw(b, V.P, 1, lambda: V.outline(b))
    draw(c, chart, -1, lambda: c.circle((0, 0), 1.0, color="ink", width=0.8))
