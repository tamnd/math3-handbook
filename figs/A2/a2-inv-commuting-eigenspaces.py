"""A2, Chapter 4, fig:inv-commuting-eigenspaces. A matrix that commutes with A maps each eigenspace of A into itself.

A = diag(1, 1, 2), with the eigenspace E (the plane z = 0) for 1 and the z-axis for 2. B turns the plane z = 0 by
60 degrees and stretches the z-axis by 3/2. The method: the program checks AB = BA, that B maps E into E (the image
of u has z = 0), and that B maps the z-axis into itself.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, style

A = np.diag([1.0, 1.0, 2.0])
TH = math.radians(60)
B = np.array([[math.cos(TH), -math.sin(TH), 0.0], [math.sin(TH), math.cos(TH), 0.0], [0.0, 0.0, 1.5]])
assert np.allclose(A @ B, B @ A)
U = np.array([1.1, 0.0, 0.0])
BU = B @ U
assert abs(BU[2]) < 1e-12                                   # Bu stays in E
E3 = np.array([0.0, 0.0, 0.8])
assert np.allclose(np.cross(B @ E3, E3), 0)                  # the z-axis goes into itself
O = np.zeros(3)
VIEW = (-60, 22)

ALT = ("A horizontal plane E through the origin with an arrow u and its image Bu, both in the plane. A vertical "
       "axis with a short arrow e3 and a longer arrow Be3 on the same axis.")


@figure("a2-inv-commuting-eigenspaces", size=(HALF + 0.6, 2.4), view=VIEW, alt=ALT)
def commuting(c):
    s = 1.5
    c.polygon3([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], k=0.88, edge="muted")
    c.label((s, -s, 0), "E", pos="below right", color="muted")
    c.segment3((0, 0, -0.6), (0, 0, 1.6), color="muted", width=style.CONSTR)
    c.arrow3(O, B @ E3, color="accent", label="Be_3", pos="right")
    c.arrow3(O, E3, label="e_3", pos="left")
    c.arrow3(O, U, label="u", pos="below")
    c.arrow3(O, BU, color="accent", label="Bu", pos="right")
    c.point(O)
