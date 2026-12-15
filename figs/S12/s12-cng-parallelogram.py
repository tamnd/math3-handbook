"""S12, Chapter 5, fig:cng-parallelogram. A parallelogram ABCD. (a) The diagonal AC cuts it into the triangles ABC
and CDA; the alternate angles at A and C are equal, one arc and two arcs. (b) The diagonals cross at M; each one is
cut into two equal halves.

Method: A = (0, 0), B = (3, 0), D = (1, 2), C = B + D. M is the midpoint of AC. The code checks that ABCD has
two pairs of parallel sides, that the alternate angles are equal, and that M is the midpoint of BD too.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, cr, dist, draw_tri, mark_angle, mid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, D = P(0, 0), P(3.0, 0), P(1.0, 2.0)
C = B + D
M = mid(A, C)
assert abs(cr(B - A, C - D)) < 1e-9 and abs(cr(D - A, C - B)) < 1e-9
assert abs(angle_at(A, B, C) - angle_at(C, D, A)) < 1e-9 and abs(angle_at(C, B, A) - angle_at(A, D, C)) < 1e-9
assert dist(M, mid(B, D)) < 1e-9

NAMES = ["A", "B", "C", "D"]
POS = ["below left", "below right", "above right", "above left"]


@figure("s12-cng-parallelogram", size=(WIDE, 1.5), panels=2, alt="Two panels with a parallelogram ABCD. First, the diagonal AC; the angles BAC and DCA carry one arc, and the angles BCA and DAC carry two arcs. Second, both diagonals cross at M; AM and MC carry one stroke, BM and MD carry two strokes.")
def parallelogram(a, b):
    draw_tri(a, [A, B, C, D])
    a.segment(A, C)
    mark_angle(a, A, B, C, n=1, r=14)
    mark_angle(a, C, D, A, n=1, r=14)
    mark_angle(a, C, B, A, n=2, r=10)
    mark_angle(a, A, D, C, n=2, r=10)
    a.points([A, B, C, D], NAMES, pos=POS)
    a.caption = "one diagonal"

    draw_tri(b, [A, B, C, D])
    b.segment(A, C)
    b.segment(B, D)
    b.equal_marks(A, M, n=1)
    b.equal_marks(M, C, n=1)
    b.equal_marks(B, M, n=2)
    b.equal_marks(M, D, n=2)
    b.points([A, B, C, D], NAMES, pos=POS)
    b.point(M, "M", pos="below")
    b.caption = "both diagonals"
