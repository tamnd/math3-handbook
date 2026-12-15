"""S12, Chapter 1, fig:apl-not-parallel. Corresponding angles with and without parallel lines. (a) The lines are
parallel, and the two corresponding angles are both 60 degrees. (b) The lower line is turned by 12 degrees; the
lines are not parallel, and the corresponding angles are 60 and 48 degrees.

Method: the transversal goes at 60 degrees through A on y = 1.5; the lower line is at the direction 0 in (a) and
12 in (b). The code computes each angle as the difference of two directions.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, full_line, kid, mark, meet, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TD = 60
A = (1.5, 1.5)
assert between(0, TD) == 60 and between(12, TD) == 48


@figure("s12-apl-not-parallel", size=(WIDE, 1.8), panels=2, share=True, alt="Two pictures of two lines and a transversal. In the first the lines are parallel and two corresponding angles are both 60 degrees. In the second the lower line is tilted, and the corresponding angles are 60 and 48 degrees.")
def apl_not_parallel(a, b):
    for c, low in ((a, 0), (b, 12)):
        kid(c)
        B = meet(A, TD, (0.0, 0.0), low)
        full_line(c, A, 0, 1.6, 1.8)
        full_line(c, B, low, 1.6, 1.8)
        full_line(c, B, TD, 0.5, 2.5)
        mark(c, A, 0, TD, label=r"60^\circ", r=14)
        mark(c, B, low, TD, label=rf"{between(low, TD)}^\circ", r=14)
        if low == 0:
            par_marks(c, polar(A, -1.1, 0), 0)
            par_marks(c, polar(B, -1.1, 0), 0)
    a.caption = "parallel: equal"
    b.caption = "not parallel: different"
