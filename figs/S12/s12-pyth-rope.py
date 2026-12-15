"""S12, Chapter 9, fig:pyth-rope. A loop of rope with 12 knots at equal distances, pulled tight round three pegs,
so that the sides have 3, 4 and 5 parts. The angle between the sides of 3 and 4 parts is a right angle.

Method: one part is one unit. The knots are the points at the distances 0, 1, ..., 11 along the loop C, A, B. The
code checks that there are 12 knots, that each step between two knots is 1, and that 3^2 + 4^2 = 5^2.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

C, A, B = np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([0.0, 3.0])
knots = [C + k * (A - C) / 4 for k in range(4)] + [A + k * (B - A) / 5 for k in range(5)]
knots += [B + k * (C - B) / 3 for k in range(3)]
assert len(knots) == 12
for p, q in zip(knots, knots[1:] + knots[:1]):
    assert abs(dist2(p, q) - 1) < 1e-9
assert 3 ** 2 + 4 ** 2 == 5 ** 2


@figure("s12-pyth-rope", size=(2.4, 1.9), alt="A loop of rope pulled into a triangle round three pegs. Twelve knots divide the rope into twelve equal parts: 4 parts along the bottom, 3 parts up the left side, and 5 parts along the slanted side. The corner between the sides of 3 and 4 parts is a right angle.")
def rope(c):
    c.polygon([tuple(C), tuple(A), tuple(B)], color="accent", width=1.6)
    for k in knots:
        c.point(tuple(k), r=2.0)
    c.right_angle(tuple(C), tuple(A), tuple(B), s=7)
    c.text((2.0, -0.15), "4 parts", pos="below", size="footnotesize")
    c.text((-0.15, 1.5), "3 parts", pos="left", size="footnotesize")
    c.text((2.15, 1.6), "5 parts", pos="above right", size="footnotesize")
