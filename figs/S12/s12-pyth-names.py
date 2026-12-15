"""S12, Chapter 9, fig:pyth-names. Two right triangles with their legs and hypotenuse named. In (a) the right angle
is at the lower left; in (b) the triangle is turned, and the hypotenuse is at the bottom.

Method: the corners are chosen so that the angle at C is right in both panels (the dot product of the legs is 0),
and the code checks that the side opposite C is the longest side in both.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, dist2, tri  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A1, B1, C1 = (3.0, 0.0), (0.0, 2.0), (0.0, 0.0)
# (b): the hypotenuse AB lies on the bottom and C is above it
A2, B2 = (0.0, 0.0), (3.6, 0.0)
t = 1.3 / 3.6
C2 = (3.6 * t, (3.6 * t * (3.6 - 3.6 * t)) ** 0.5)
for A, B, C in ((A1, B1, C1), (A2, B2, C2)):
    u, v = np.subtract(A, C), np.subtract(B, C)
    assert abs(u @ v) < 1e-9
    assert dist2(A, B) > max(dist2(A, C), dist2(B, C))


@figure("s12-pyth-names", size=(4.0, 1.7), panels=2, alt="Two right triangles ABC with the right angle at C. In the first, the right angle is at the lower left, and the legs are the bottom and the left side. In the second, the long side lies at the bottom and C is at the top. In both, the long side opposite C is the hypotenuse.")
def names(p, q):
    for c, (A, B, C) in ((p, (A1, B1, C1)), (q, (A2, B2, C2))):
        tri(c, [A, B, C], fill=LIGHT)
        c.right_angle(C, A, B)
        c.point(A, "A", pos="below right" if c is p else "below left", r=1.2)
        c.point(B, "B", pos="above left" if c is p else "below right", r=1.2)
        c.point(C, "C", pos="below left" if c is p else "above", r=1.2)
    p.text(((A1[0] + B1[0]) / 2 + 0.1, (A1[1] + B1[1]) / 2 + 0.1), "hypotenuse", pos="above right", size="footnotesize")
    p.text((1.5, 0.0), "leg", pos="below", size="footnotesize")
    p.text((0.0, 1.0), "leg", pos="left", size="footnotesize")
    q.text((1.8, 0.0), "hypotenuse", pos="below", size="footnotesize")
    q.text(((A2[0] + C2[0]) / 2, (A2[1] + C2[1]) / 2), "leg", pos="above left", size="footnotesize")
    q.text(((B2[0] + C2[0]) / 2, (B2[1] + C2[1]) / 2), "leg", pos="above right", size="footnotesize")
