"""S12, Chapter 10, fig:dist-parallelogram. Three corners A(-2, -1), B(3, 0) and D(0, 3) of a parallelogram ABCD.
The diagonals halve each other, so C is the point with the same midpoint M(1.5, 1.5) as BD: C = (5, 4).

Method: the plane of the kit; C = 2M - A. The asserts check that AC and BD have the same midpoint and that the
opposite sides are equal.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import LIGHT, dist2, mid, plane  # noqa: E402

from mhb.figlib import FILL, figure  # noqa: E402

A, B, D = np.array([-2, -1]), np.array([3, 0]), np.array([0, 3])
M = mid(B, D)
C = 2 * M - A
assert tuple(C) == (5, 4) and tuple(mid(A, C)) == tuple(M)
assert dist2(A, B) == dist2(D, C) == 26 and dist2(B, C) == dist2(A, D) == 20


@figure("s12-dist-parallelogram", size=(2.8, 2.2), alt="A coordinate plane from -3 to 6 across and -2 to 5 up. A parallelogram has the corners A at (-2, -1), B at (3, 0), C at (5, 4) and D at (0, 3). The two diagonals AC and BD cross at M at (1.5, 1.5).")
def parallelogram(c):
    P = plane(c, -3, 6, -2, 5, unit=0.4, numbers=False)
    c.polygon([P(A), P(B), P(C), P(D)], fill=LIGHT, color=None, layer=FILL)    # under the axes
    c.polygon([P(A), P(B), P(C), P(D)], color="accent", width=1.2)
    c.segment(P(A), P(C), color="muted", width=0.8, dash="dashed")
    c.segment(P(B), P(D), color="muted", width=0.8, dash="dashed")
    c.point(P(M), "M", pos="below", r=1.8)
    for p, t, pos in ((A, "A(-2, -1)", "below left"), (B, "B(3, 0)", "below right"), (C, "C(5, 4)", "above right"),
                      (D, "D(0, 3)", "above left")):
        c.point(P(p), t, pos=pos, color="accent", r=2.0, size="footnotesize")
