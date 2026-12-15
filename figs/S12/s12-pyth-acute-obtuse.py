"""S12, Chapter 9, fig:pyth-acute-obtuse. The foot H of the perpendicular from B to the line CA. (a) The angle at C
is acute, and H lies on the ray from C through A, at the distance x from C, so HA = b - x. (b) The angle at C is obtuse, and H lies
on the other side of C, at the distance x from C.

Method: C = (0, 0) and A = (b, 0) on the x-axis, so H is B with the y-coordinate 0. The code checks the rule of the
chapter, c^2 = a^2 + b^2 - 2bx in (a) and c^2 = a^2 + b^2 + 2bx in (b), with the drawn points.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, dist2, tri  # noqa: E402

from mhb.figlib import figure  # noqa: E402

C = np.array([0.0, 0.0])
CASES = [(np.array([4.5, 0.0]), np.array([1.4, 2.3]), -1), (np.array([3.4, 0.0]), np.array([-1.3, 2.1]), 1)]
for A, B, sign in CASES:
    H = np.array([B[0], 0.0])
    x = abs(B[0])
    a2, b2, c2 = dist2(C, B), dist2(C, A), dist2(A, B)
    assert abs(c2 - (a2 + b2 + sign * 2 * A[0] * x)) < 1e-9


@figure("s12-pyth-acute-obtuse", size=(4.25, 1.8), panels=2, ratios=(4.5, 4.7), alt="Two triangles ABC with the side CA on a horizontal line and a dashed perpendicular from B down to the point H of this line. In the first, the angle at C is acute and H lies between C and A. In the second, the angle at C is obtuse and H lies on the line to the left of C.")
def acute_obtuse(p, q):
    for c, (A, B, sign) in zip((p, q), CASES):
        H = np.array([B[0], 0.0])
        tri(c, [C, A, B], fill=LIGHT)
        if sign > 0:
            c.segment(tuple(H), tuple(C), color="muted", dash="dashed")
        c.segment(tuple(B), tuple(H), color="ink", dash="dashed")
        c.right_angle(tuple(H), tuple(A) if sign < 0 else tuple(C), tuple(B))
        c.point(tuple(C), "C", pos="below", r=1.2)
        c.point(tuple(A), "A", pos="below right", r=1.2)
        c.point(tuple(B), "B", pos="above", r=1.2)
        c.point(tuple(H), "H", pos="below", r=1.2)
        c.label(tuple(B / 2), "a", pos="above left" if sign < 0 else "right")
        c.label(tuple((B + H) / 2), "h", pos="left")
        c.label(tuple((C + H) / 2), "x", pos="above" if sign > 0 else "below")
        if sign < 0:
            c.label(tuple((H + A) / 2), "b - x", pos="below")
        else:
            c.label(tuple((C + A) / 2), "b", pos="below")
        c.label(tuple((A + B) / 2), "c", pos="above right")
