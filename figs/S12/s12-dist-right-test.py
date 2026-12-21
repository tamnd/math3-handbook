"""S12, Chapter 10, fig:dist-right-test. The triangle with the corners A(-1, 0), B(3, 2) and C(1, 6). The squares of
the sides are 20, 20 and 40, so the angle at B is a right angle and AB = BC.

Method: the plane of the kit. The asserts check 20 + 20 = 40.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import LIGHT, dist2, plane  # noqa: E402

from mhb.figlib import FILL, figure  # noqa: E402

A, B, C = (-1, 0), (3, 2), (1, 6)
assert dist2(A, B) == 20 and dist2(B, C) == 20 and dist2(A, C) == 40


@figure("s12-dist-right-test", size=(2.2, 2.6), alt="A coordinate plane from -2 to 4 across and -1 to 7 up. A triangle has the corners A at (-1, 0), B at (3, 2) and C at (1, 6). The sides AB and BC have equal marks, and a right angle is marked at B.")
def right_test(c):
    P = plane(c, -2, 4, -1, 7, unit=0.4, numbers=False)
    c.polygon([P(A), P(B), P(C)], fill=LIGHT, color=None, layer=FILL)    # under the axes
    c.polygon([P(A), P(B), P(C)], color="accent", width=1.2)
    c.right_angle(P(B), P(A), P(C), s=5)
    c.equal_marks(P(A), P(B), 1)
    c.equal_marks(P(B), P(C), 1)
    c.point(P(A), "A(-1, 0)", pos="above left", color="accent", r=2.0, size="footnotesize")
    c.point(P(B), "B(3, 2)", pos="right", color="accent", r=2.0, size="footnotesize")
    c.point(P(C), "C(1, 6)", pos="above", color="accent", r=2.0, size="footnotesize")
