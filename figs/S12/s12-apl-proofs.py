"""S12, Chapter 1, fig:apl-proofs. The proofs of the two theorems on parallel lines. (a) The angle x at B and the
angle at A in the same position are corresponding, so the angle at A is x too; its vertically opposite angle is x,
and that angle and the angle at B are alternate. (b) The angle at A next to x on the line t is 180 - x, and it and
the angle at B are co-interior.

Method: the parallel lines are y = 1.6 and y = 0, the transversal goes through A at 60 degrees. The code checks
the sizes 60, 60, 60 in (a) and 60 and 120 in (b).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, full_line, kid, mark, meet, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TD = 60
A = (1.6, 1.6)
B = meet(A, TD, (0.0, 0.0), 0)
assert between(0, TD) == between(180, 180 + TD) == 60 and between(180 + TD, 360) == 180 - 60


@figure("s12-apl-proofs", size=(WIDE, 2.0), panels=2, share=True, alt="Two copies of two parallel lines l and m and a transversal t. In the first, the angle x at B, the corresponding angle x at A and the vertically opposite angle x at A are marked. In the second, the angle x at B, the angle x at A, and the angle 180 minus x at A below it are marked.")
def apl_proofs(a, b):
    for c in (a, b):
        kid(c)
        full_line(c, A, 0, 2.2, 1.8, name="l", pos="right")
        full_line(c, B, 0, 1.4, 2.6, name="m", pos="right")
        full_line(c, B, TD, 0.6, 2.7, name="t", pos="above")
        par_marks(c, polar(A, -1.6, 0), 0)
        par_marks(c, polar(B, -0.9, 0), 0)
        c.point(A, "A", pos=150)
        c.point(B, "B", pos=-30)
        mark(c, B, 0, TD, label="x", r=13)
        mark(c, A, 0, TD, label="x", r=13, color="ink")
    mark(a, A, 180, 180 + TD, label="x", r=13)
    mark(b, A, 180 + TD, 360, label=r"180^\circ - x", r=13)
