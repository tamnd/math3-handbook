"""S12, Chapter 2, fig:asum-ex. Two pictures for the exercises. (a) A triangle ABC with the side BC extended to D; the
exterior angle at C is 115 degrees, the angle at B is 48 degrees and the angle at A is x. (b) Parallel lines l and m,
P on l, Q and R on m; the angle between l and PQ is 50 degrees and the angle between l and PR is 65 degrees.

Method: in (a), B = (0, 0), C = (3, 0) and A is where the ray from B at 48 degrees meets the ray from C at 115
degrees, so x = 67. In (b), l is the line y = 1.8, m is the x axis and P = (2, 1.8); Q and R are where the rays from
P at 230 and 295 degrees meet m. The code checks the angles in both pictures.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import angle_at, direction, full_line, kid, mark, meet, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

B, C, D = np.array((0.0, 0.0)), np.array((3.0, 0.0)), np.array((4.3, 0.0))
A = meet(B, polar(B, 1, 48), C, polar(C, 1, 115))
assert abs(angle_at(C, A, D) - 115) < 1e-9 and abs(angle_at(B, A, C) - 48) < 1e-9
assert abs(angle_at(A, B, C) - 67) < 1e-9

H = 1.8
P = np.array((2.0, H))
Q = meet(P, polar(P, 1, 230), (0, 0), (1, 0))
R = meet(P, polar(P, 1, 295), (0, 0), (1, 0))
assert abs(angle_at(P, Q, P - (1, 0)) - 50) < 1e-9 and abs(angle_at(P, R, P + (1, 0)) - 65) < 1e-9
assert abs(angle_at(Q, P, R) - 50) < 1e-9 and abs(angle_at(R, P, Q) - 65) < 1e-9
assert abs(angle_at(P, Q, R) - 65) < 1e-9


@figure("s12-asum-ex", size=(WIDE, 1.9), panels=2, alt="Left: a triangle ABC with BC extended beyond C to D. The angle at B is 48 degrees, the angle at A is x and the exterior angle at C between CA and CD is 115 degrees. Right: two parallel lines l above and m below. P is on l, and Q and R are on m. The angle between l and PQ on the left of P is 50 degrees, and the angle between l and PR on the right of P is 65 degrees.")
def asum_ex(a, b):
    kid(a)
    kid(b)
    a.polygon([A, B, C], color="ink", width=1.3)
    a.segment(C, D, color="ink", width=1.0)
    mark(a, A, direction(A, B), direction(A, C), label="x", r=14)
    mark(a, B, 0, 48, label=r"48^\circ", r=16)
    mark(a, C, 0, 115, label=r"115^\circ", r=14)
    a.point(A, "A", pos="above")
    a.point(B, "B", pos="below left")
    a.point(C, "C", pos="below")
    a.point(D, "D", pos="below")
    full_line(b, P, 0, 2.3, 2.3, name="l", pos="right")
    full_line(b, np.array((2.0, 0.0)), 0, 2.3, 2.3, name="m", pos="right")
    par_marks(b, np.array((3.6, H)), 0)
    par_marks(b, np.array((3.6, 0.0)), 0)
    b.polygon([P, Q, R], color="ink", width=1.3)
    mark(b, P, 180, 230, label=r"50^\circ", r=16)
    mark(b, P, 295, 360, label=r"65^\circ", r=16)
    b.point(P, "P", pos="above")
    b.point(Q, "Q", pos="below")
    b.point(R, "R", pos="below")
