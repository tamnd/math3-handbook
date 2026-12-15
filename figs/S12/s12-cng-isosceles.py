"""S12, Chapter 5, fig:cng-isosceles. An isosceles triangle read in two ways: (a) the triangle ABC with AB = AC;
(b) the same triangle with the names of the two lower corners swapped, read as ACB.

Method: A = (1.5, 2.6), B = (0, 0), C = (3, 0), so AB = AC. In (b) the lower corners keep their places and swap
their names. The code checks AB = AC and that the base angles are equal.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, dist, draw_tri, mark_angle  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

A, B, C = P(1.5, 2.6), P(0, 0), P(3, 0)
assert abs(dist(A, B) - dist(A, C)) < 1e-9
assert abs(angle_at(B, A, C) - angle_at(C, A, B)) < 1e-9


def tri(ax, names):
    draw_tri(ax, [A, B, C])
    ax.equal_marks(A, B, n=1)
    ax.equal_marks(A, C, n=1)
    mark_angle(ax, A, B, C, r=10)
    ax.points([A, B, C], names, pos=["above", "below left", "below right"])


@figure("s12-cng-isosceles", size=(HALF, 1.6), panels=2, alt="Two copies of an isosceles triangle with equal sides from the top corner A. In the first, the lower corners are B on the left and C on the right. In the second, the lower corners are named C on the left and B on the right.")
def isosceles(a, b):
    tri(a, ["A", "B", "C"])
    a.caption = "ABC"
    tri(b, ["A", "C", "B"])
    b.caption = "read as ACB"
