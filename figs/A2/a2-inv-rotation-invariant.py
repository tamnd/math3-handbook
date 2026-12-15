"""A2, Chapter 4, fig:inv-rotation-invariant. A rotation of R^3 about the axis L keeps L and the plane L-perp.

R turns by 70 degrees about the z-axis L. The method: the program checks that R fixes each vector of L, maps the
plane z = 0 into itself (the image of x has z = 0), keeps lengths, and that R x makes the angle 70 degrees with x.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, style

TH = math.radians(70)
R = np.array([[math.cos(TH), -math.sin(TH), 0.0], [math.sin(TH), math.cos(TH), 0.0], [0.0, 0.0, 1.0]])
E3 = np.array([0.0, 0.0, 1.0])
X = np.array([1.1, 0.0, 0.0])
RX = R @ X
assert np.allclose(R @ E3, E3) and abs(RX[2]) < 1e-12
assert np.allclose(R.T @ R, np.eye(3))
assert abs(math.degrees(math.acos(X @ RX / (X @ X))) - 70) < 1e-9
O = np.zeros(3)
VIEW = (-60, 22)

ALT = ("A vertical axis L and a round horizontal plane L-perp through the origin. An arrow x in the plane, its "
       "image Rx in the plane turned by an angle, and an arc from x to Rx.")


@figure("a2-inv-rotation-invariant", size=(HALF + 0.6, 2.4), view=VIEW, alt=ALT)
def rotation(c):
    a = np.linspace(0, 2 * math.pi, 72, endpoint=False)
    disk = [(1.6 * math.cos(t), 1.6 * math.sin(t), 0.0) for t in a]
    c.polygon3(disk, k=0.88, edge="muted")
    c.segment3((0, 0, -0.9), (0, 0, 1.5), color="accent", width=style.CURVE)
    c.label((0, 0, 1.5), "L", pos="above", color="accent")
    c.label(disk[45], "L^\\perp", pos="below left", color="muted")
    arc = [(0.6 * math.cos(t), 0.6 * math.sin(t), 0.0) for t in np.linspace(0, TH, 20)]
    for p, q in zip(arc, arc[1:]):
        c.segment3(p, q, color="muted", width=style.CTRL)
    c.arrow3(O, X, label="x", pos="below")
    c.arrow3(O, RX, color="accent", label="Rx", pos="right")
    c.point(O)
