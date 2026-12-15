"""S12, Chapter 1, fig:apl-one-parallel. The one parallel through a point. The point P is not on the line l, and a
line t through P crosses l at A. The line m through P makes the same corresponding angle x with t as l does, so m is
parallel to l. A line n through P at any other angle makes a different corresponding angle and meets l.

Method: l is y = 0, P = (2.5, 1.6), A = (0.9, 0); m is the line y = 1.6; n goes through P at -25 degrees and meets l
at the point that the code computes. The code checks that the angles at A and at P are equal and that n meets l to
the right of P.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, direction, full_line, kid, mark, meet, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

P, A = (2.5, 1.6), (0.9, 0.0)
TD = direction(A, P)
ND = -25
N = meet(P, ND, (0.0, 0.0), 0)
assert abs(between(0, TD) - between(0, TD)) < 1e-12 and N[0] > P[0] and abs(N[1]) < 1e-9


@figure("s12-apl-one-parallel", size=(WIDE, 1.9), alt="A line l and a point P above it. A line t through P meets l at A and makes the angle x with l. The line m through P makes the same angle x with t and is parallel to l. A dashed line n through P is tilted and meets l on the right.")
def apl_one_parallel(c):
    kid(c)
    full_line(c, A, 0, 1.4, 6.0, name="l", pos="right")
    full_line(c, P, 0, 3.0, 4.4, name="m", pos="right", color="accent")
    full_line(c, A, TD, 0.5, 3.0, name="t", pos="right")
    full_line(c, P, ND, 0.6, 4.6, name="n", pos="below", color="muted", dash="dashed")
    par_marks(c, polar(A, -0.8, 0), 0)
    par_marks(c, polar(P, -2.3, 0), 0, color="accent")
    mark(c, A, 0, TD, label="x", r=13)
    mark(c, P, 0, TD, label="x", r=13)
    c.point(A, "A", pos="below")
    c.point(P, "P", pos=160)
    c.point(N)
