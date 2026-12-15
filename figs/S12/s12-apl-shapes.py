"""S12, Chapter 1, fig:apl-shapes. The three pairs of angles on two parallel lines as shapes of letters. (a) The
corresponding angles 1 and 5 sit in an F. (b) The alternate angles 3 and 5 sit in a Z. (c) The co-interior angles 4
and 5 sit in a C. The arrowheads mark the parallel lines.

Method: the lines are y = 1.6 and y = 0, and the transversal goes through A at 60 degrees. Each shape is a thick
path along the transversal and two arms along the lines. The code checks the sizes 60 and 60, 60 and 60, 120 and
60 of the marked pairs.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import THICK, between, full_line, kid, mark, meet, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TD = 60
A = (1.6, 1.6)
B = meet(A, TD, (0.0, 0.0), 0)
ARMLEN = 1.2
assert between(0, TD) == 60 and between(180, 180 + TD) == 60 and between(180 + TD, 360) == 120

SHAPES = [
    ("F: corresponding", [[polar(A, 0.8, TD), B], [A, polar(A, ARMLEN, 0)], [B, polar(B, ARMLEN, 0)]],
     [(A, 0, TD), (B, 0, TD)]),
    ("Z: alternate", [[polar(A, -ARMLEN, 0), A, B, polar(B, ARMLEN, 0)]], [(A, 180, 180 + TD), (B, 0, TD)]),
    ("C: co-interior", [[polar(A, ARMLEN, 0), A, B, polar(B, ARMLEN, 0)]], [(A, 180 + TD, 360), (B, 0, TD)]),
]


@figure("s12-apl-shapes", size=(WIDE, 1.8), panels=3, share=True, alt="Three copies of two parallel lines and a transversal. In the first, a thick F shape joins two corresponding angles. In the second, a thick Z shape joins two alternate angles. In the third, a thick C shape joins two co-interior angles.")
def apl_shapes(*cs):
    for c, (cap, strokes, marks) in zip(cs, SHAPES):
        kid(c)
        full_line(c, A, 0, 1.6, 1.6)
        full_line(c, B, 0, 1.6, 1.6)
        full_line(c, B, TD, 0.5, 2.6)
        par_marks(c, polar(A, -1.1, 0), 0)
        par_marks(c, polar(B, -1.1, 0), 0)
        for s in strokes:
            c.path(s, color="accent", width=THICK)
        for v, a0, a1 in marks:
            mark(c, v, a0, a1, r=11, fill=True)
        c.caption = cap
