"""S12, Chapter 1, fig:apl-ex-angles. Four pictures for the exercises. (a) Three lines through one point with the
angles 50 and 70 degrees and an unknown x (60). (b) Two crossing lines with the vertically opposite angles 4x and
x + 60 degrees (x = 20). (c) Two parallel lines with the alternate angles (2y + 10) and 70 degrees (y = 30). (d) Two
lines and a transversal with the co-interior angles 75 and 105 degrees; the exercise asks if the lines are
parallel (they are).

Method: each picture is drawn at the directions that its answer gives, and the code checks each answer.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, full_line, kid, mark, meet, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = (0.0, 0.0)
assert between(0, 50) == 50 and between(50, 120) == 70 and between(120, 180) == 60
XB = 20
assert 4 * XB == XB + 60 == between(0, 80) == between(180, 260)
YC, TC = 30, 70
assert 2 * YC + 10 == 70 == between(0, TC) == between(180, 180 + TC)
TD = 75
assert between(0, TD) + between(180 + TD, 360) == 180 and between(180 + TD, 360) == 105
A = (1.1, 1.3)


@figure("s12-apl-ex-angles", size=(WIDE, 1.6), panels=4, share=True, alt="Four pictures for the exercises. First, three lines through one point with the angles 50 degrees, 70 degrees and x. Second, two crossing lines with the opposite angles 4x and x plus 60 degrees. Third, two parallel lines and a transversal with the alternate angles 2y plus 10 and 70 degrees. Fourth, two lines and a transversal with the angles 75 and 105 degrees.")
def apl_ex_angles(a, b, c, d):
    for cv in (a, b, c, d):
        kid(cv, "normalsize")
    for deg in (0, 50, 120):
        full_line(a, O, deg, 1.0, 1.0)
    mark(a, O, 0, 50, label=r"50^\circ", r=14)
    mark(a, O, 50, 120, label=r"70^\circ", r=12, color="ink")
    mark(a, O, 120, 180, label="x", r=14)

    full_line(b, O, 0, 1.1, 1.1)
    full_line(b, O, 80, 1.0, 1.0)
    mark(b, O, 0, 80, label=r"4x^\circ", r=12)
    mark(b, O, 180, 260, label=r"(x + 60)^\circ", r=12)

    for cv, td in ((c, TC), (d, TD)):
        B = meet(A, td, (0.0, 0.0), 0)
        full_line(cv, A, 0, 1.1, 1.0)
        full_line(cv, B, 0, 0.9, 1.3)
        full_line(cv, B, td, 0.35, 1.75)
    B = meet(A, TC, (0.0, 0.0), 0)
    par_marks(c, polar(A, 0.7, 0), 0)
    par_marks(c, polar(B, 0.9, 0), 0)
    mark(c, A, 180, 180 + TC, label=r"(2y + 10)^\circ", r=11)
    mark(c, B, 0, TC, label=r"70^\circ", r=11)
    B = meet(A, TD, (0.0, 0.0), 0)
    mark(d, A, 180 + TD, 360, label=r"105^\circ", r=8)
    mark(d, B, 0, TD, label=r"75^\circ", r=8)
