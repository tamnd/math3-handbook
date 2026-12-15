"""S12, Chapter 9, fig:pyth-which. Two right triangles in turned positions. (a) The legs are 8 and 15, and the
hypotenuse is unknown. (b) The hypotenuse is 10 and one leg is 6, and the other leg is unknown.

Method: each triangle is built from its legs along two perpendicular directions, then turned, so that the right
angle is not at the lower left. The code checks 8^2 + 15^2 = 17^2 and 6^2 + 8^2 = 10^2 with the drawn corners.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, dist2, tri  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def right_tri(p, q, turn_deg, at=(0.0, 0.0)):
    t = math.radians(turn_deg)
    u = np.array([math.cos(t), math.sin(t)])
    v = np.array([-u[1], u[0]])
    C = np.asarray(at, float)
    return C, C + p * u, C + q * v


C1, A1, B1 = right_tri(15 / 4, 8 / 4, 200, at=(3.8, 2.6))
C2, A2, B2 = right_tri(6 / 4, 8 / 4, 120, at=(1.3, 0.0))
assert abs(dist2(A1, B1) * 16 - 17 ** 2) < 1e-9
assert abs(dist2(A2, B2) * 16 - 10 ** 2) < 1e-9


@figure("s12-pyth-which", size=(4.0, 2.0), panels=2, alt="Two right triangles in turned positions. In the first, the legs are 8 and 15 and the hypotenuse is marked with a question mark. In the second, the hypotenuse is 10, one leg is 6, and the other leg is marked with a question mark.")
def which(p, q):
    tri(p, [C1, A1, B1], fill=LIGHT)
    p.right_angle(C1, A1, B1)
    p.label(tuple((C1 + A1) / 2), "15", pos="above left")
    p.label(tuple((C1 + B1) / 2), "8", pos="right")
    p.label(tuple((A1 + B1) / 2), "?", pos="below left")
    tri(q, [C2, A2, B2], fill=LIGHT)
    q.right_angle(C2, A2, B2)
    q.label(tuple((C2 + A2) / 2), "6", pos="right")
    q.label(tuple((C2 + B2) / 2), "?", pos="below right")
    q.label(tuple((A2 + B2) / 2), "10", pos="left")
