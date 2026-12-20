"""S7, Chapter 4, fig:symm-rect-diagonal. The diagonal of a rectangle is not a line of symmetry. Fold the 3 by 2
rectangle ABCD along the diagonal AC: the half ABC lands on the dashed triangle AB'C, and the corner B' sticks out
past the side DC, so the halves do not match.

Method: B' = reflect(B, A, C); the asserts check that B' is not D and that B' lies above the line DC.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, kid, mirror, reflect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, C, D = (0.0, 0.0), (3.0, 0.0), (3.0, 2.0), (0.0, 2.0)
B2 = reflect(B, A, C)
assert math.dist(B2, D) > 0.5 and B2[1] > 2.0 + 0.3


@figure("s7-symm-rect-diagonal", size=(WIDE, 1.55), alt="A rectangle ABCD with its diagonal AC drawn as a fold line. The triangle ABC folded over AC lands on a dashed triangle whose corner B' sticks out above the top side DC.")
def symm_rect_diagonal(c):
    kid(c, "normalsize")
    c.polygon([A, B, C, D], fill=LIGHT, width=0.9)
    c.polygon([A, B2, C], fill=None, color="accent", width=0.9, dash="dashed")
    mirror(c, (-0.3, -0.2), (3.3, 2.2))
    for p, n, pos in ((A, "A", "below right"), (B, "B", "below right"), (C, "C", "below right"), (D, "D", "left"),
                      (B2, "B'", "above")):
        c.point(p, r=1.5)
        c.label(p, n, pos=pos)
