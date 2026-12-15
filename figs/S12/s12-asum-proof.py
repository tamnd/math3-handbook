"""S12, Chapter 2, fig:asum-proof. The proof of the angle sum. The line l through C is parallel to AB. The angle a at
A and the angle DCA are alternate (transversal AC), and the angle b at B and the angle ECB are alternate
(transversal BC). At C the angles a, c and b fill the straight angle DCE.

Method: A = (0, 0), B = (4, 0), C = (1.4, 2.2), and l is the line y = 2.2. The code checks the two pairs of
alternate angles and that the three angles at C add up to 180 degrees.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import angle_at, direction, full_line, kid, mark, par_marks  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, C = np.array((0.0, 0.0)), np.array((4.0, 0.0)), np.array((1.4, 2.2))
D, E = np.array((-0.6, 2.2)), np.array((4.2, 2.2))
a, b, c_ = angle_at(A, B, C), angle_at(B, A, C), angle_at(C, A, B)
assert abs(angle_at(C, D, A) - a) < 1e-9 and abs(angle_at(C, E, B) - b) < 1e-9
assert abs(angle_at(C, D, A) + c_ + angle_at(C, E, B) - 180) < 1e-9


@figure("s12-asum-proof", size=(WIDE, 2.1), alt="A triangle ABC with a line l through C parallel to AB. The angle a at A and the angle a at C on the left are alternate angles. The angle b at B and the angle b at C on the right are alternate angles. The angle c of the triangle at C lies between them.")
def asum_proof(c):
    kid(c)
    full_line(c, D, 0, 0.3, 5.1, name="l", pos="right")
    c.polygon([A, B, C], color="ink", width=1.3)
    par_marks(c, (0.4, 2.2), 0)
    par_marks(c, (3.0, 0.0), 0)
    dca, dcb = direction(C, A), direction(C, B)
    mark(c, A, 0, direction(A, C), label="a", r=16)
    mark(c, B, direction(B, C), 180, label="b", r=16)
    mark(c, C, 180, dca, label="a", r=16)
    mark(c, C, dcb, 360, label="b", r=16)
    mark(c, C, dca, dcb, label="c", r=12, color="ink")
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="below right")
    c.point(C, "C", pos="above")
    c.point(D, "D", pos="above")
    c.point(E, "E", pos="above")
