"""S12, Chapter 1, fig:apl-ex-shapes. Three pictures for the exercises. (a) A bent path between two parallel lines
with the angles 45 degrees at C and x at E, and 80 degrees at P (x = 35). (b) A parallelogram ABCD with the angle
70 degrees at A. (c) Three lines l, m and n and a transversal t with the angles 72, 72 and 70 degrees: l and m are
parallel, n is not parallel to them.

Method: (a) as in fig:apl-zigzag with the angles 45 and 35. (b) D is at the distance 1.4 from A in the direction 70
and C = B + D - A. (c) l, m are at the direction 0 and n at the direction 2 degrees; the code computes each angle as
a difference of directions.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, direction, full_line, kid, mark, meet, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

P = (1.6, 1.0)
C = (P[0] - 1.0 / math.tan(math.radians(45)), 2.0)
E = (P[0] - 1.0 / math.tan(math.radians(35)), 0.0)
assert abs(between(direction(P, C), direction(P, E)) - 80) < 1e-9

PA, PB = (0.0, 0.0), (2.0, 0.0)
PD = polar(PA, 1.3, 70)
PC = (PB[0] + PD[0], PB[1] + PD[1])
assert abs(direction(PA, PD) - direction(PB, PC)) < 1e-9 and abs(direction(PD, PC)) < 1e-9

TT = 72
T0 = (0.9, 2.0)
assert between(0, TT) == 72 and between(2, TT) == 70


@figure("s12-apl-ex-shapes", size=(WIDE, 1.8), panels=3, share=True, alt="Three pictures for the exercises. First, a bent path from C on a line l to P and on to E on a parallel line m, with the angles 45 degrees at C, 80 degrees at P and x at E. Second, a parallelogram ABCD with the angle 70 degrees at A. Third, three lines l, m and n crossed by a transversal t with the angles 72, 72 and 70 degrees.")
def apl_ex_shapes(a, b, c):
    for cv in (a, b, c):
        kid(cv, "normalsize")
    full_line(a, (-0.6, 2.0), 0, 0, 2.9, name="l", pos="right")
    full_line(a, (-0.6, 0.0), 0, 0, 2.9, name="m", pos="right")
    par_marks(a, (1.9, 2.0), 0)
    par_marks(a, (1.9, 0.0), 0)
    a.path([C, P, E], color="ink", width=1.2)
    mark(a, C, direction(C, P), 360, label=r"45^\circ", r=13)
    mark(a, E, 0, direction(E, P), label="x", r=15)
    mark(a, P, direction(P, C), direction(P, E), label=r"80^\circ", r=11, color="ink")
    a.point(C, "C", pos="above")
    a.point(E, "E", pos="below")
    a.point(P, "P", pos="right")

    b.polygon([PA, PB, PC, PD], color="ink", width=1.0)
    par_marks(b, (1.0, 0.0), 0)
    par_marks(b, ((PD[0] + PC[0]) / 2, PD[1]), 0)
    par_marks(b, polar(PA, 0.65, 70), 70, n=2)
    par_marks(b, polar(PB, 0.65, 70), 70, n=2)
    mark(b, PA, 0, 70, label=r"70^\circ", r=13)
    for p, name, pos in ((PA, "A", "below"), (PB, "B", "below"), (PC, "C", "above"), (PD, "D", "above")):
        b.point(p, name, pos=pos)

    lines = [((0.0, 2.0), 0, "l"), ((0.0, 1.0), 0, "m"), ((0.0, 0.0), 2, "n")]
    for p, deg, name in lines:
        full_line(c, p, deg, 0.0, 2.6, name=name, pos="right")
        v = meet(T0, TT, p, deg)
        mark(c, v, deg, TT, label=rf"{between(deg, TT)}^\circ", r=11)
    full_line(c, T0, TT, 0.4, 0.0)
    full_line(c, meet(T0, TT, (0.0, 0.0), 2), TT, 0.3, 2.5, name="t", pos="above")
