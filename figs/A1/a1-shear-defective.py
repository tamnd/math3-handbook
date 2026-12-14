"""A1, Chapter 8, fig:shear-defective. Arrows of M x on the unit circle for 2I and for J = [[2, 1], [0, 2]].

At 16 points x = (cos t, sin t) of the unit circle, an arrow from x to x + M x / 4. (a) For M = 2I each arrow lies on
the radius. (b) For M = J the arrow lies on the radius only at (1, 0) and (-1, 0) (in the accent): the cross product
of x and J x is -y^2. The method: the program asserts the cross products at the 16 points.
"""

import math

import numpy as np
from c8kit import field

from mhb.figlib import FULL, figure, style

TWO = 2 * np.eye(2)
J = np.array([[2.0, 1.0], [0.0, 2.0]])
for k in range(16):
    t = 2 * math.pi * k / 16
    x = np.array([math.cos(t), math.sin(t)])
    for M, want in ((TWO, 0.0), (J, -x[1] ** 2)):
        y = M @ x
        assert abs(x[0] * y[1] - x[1] * y[0] - want) < 1e-12
ALT = ("Two panels with arrows from points of a circle. Left: every arrow points straight out from the centre. "
       "Right: the arrows lean to the right above the centre and to the left below it, except at the two points on "
       "the horizontal axis.")


@figure("a1-shear-defective", size=(FULL, 2.4), panels=2, alt=ALT)
def shear_defective(a, b):
    for c in (a, b):
        c.view(-1.9, 1.9, -1.7, 1.7)
    field(a, TWO, n=16, s=0.25, color="accent")
    b.line((0, 0), (1, 0), color="accent", width=style.CTRL)
    field(b, J, n=16, s=0.25, extra=[(1, 0), (-1, 0)])
    a.caption = r"$2I$"
    b.caption = r"$J$"
