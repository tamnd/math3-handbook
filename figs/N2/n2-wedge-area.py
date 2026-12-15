"""N2, Chapter 16, fig:df-wedge-area.

(a) The vectors u = (2, 0.5) and v = (0.7, 1.5) span a shaded parallelogram of area 2.65, and a curved arrow turns
counterclockwise from u to v: (dx ^ dy)(u, v) = 2.65. (b) The same parallelogram with the arrow from v to u, which
turns clockwise: (dx ^ dy)(v, u) = -2.65.

The method: plain drawing in the plane with axes. The program computes the determinant u1 v2 - u2 v1 = 2.65, checks
that the shoelace area of the parallelogram is the same number, and checks that the angle of v is larger than the
angle of u, so the turn from u to v is counterclockwise.
"""

import math

from mhb.figlib import FULL, figure

U = (2.0, 0.5)
V = (0.7, 1.5)
DET = U[0] * V[1] - U[1] * V[0]
assert abs(DET - 2.65) < 1e-12
PTS = [(0, 0), U, (U[0] + V[0], U[1] + V[1]), V]
SHOE = 0.5 * sum(PTS[i][0] * PTS[i - 3][1] - PTS[i - 3][0] * PTS[i][1] for i in range(4))
assert abs(abs(SHOE) - DET) < 1e-12
AU = math.degrees(math.atan2(U[1], U[0]))
AV = math.degrees(math.atan2(V[1], V[0]))
assert 0 < AU < AV < 90
ALT = ("Two copies of a shaded parallelogram with a corner at the origin, spanned by u = (2, 0.5) and v = (0.7, 1.5). "
       "Left: a curved arrow turns counterclockwise from u to v, and the label says dx wedge dy of u, v equals 2.65. "
       "Right: the curved arrow turns clockwise from v to u, and the label says dx wedge dy of v, u equals -2.65.")


def draw(c, forward):
    c.axes(-0.3, 3.0, -0.3, 2.3, xticks=(), yticks=())
    c.region(PTS, color="accent", edge="accent")
    c.arrow((0, 0), U, label=r"\mathbf{u}", pos="below right")
    c.arrow((0, 0), V, label=r"\mathbf{v}", pos="left")
    if forward:
        c.arc((0, 0), 0.55, AU + 4, AV - 4, color="ink", width=0.7, arrow="->")
        c.label((1.35, 1.0), r"2.65")
        c.caption = r"$(dx \wedge dy)(\mathbf{u}, \mathbf{v}) = 2.65$"
    else:
        c.arc((0, 0), 0.55, AU + 4, AV - 4, color="ink", width=0.7, arrow="<-")
        c.label((1.35, 1.0), r"-2.65")
        c.caption = r"$(dx \wedge dy)(\mathbf{v}, \mathbf{u}) = -2.65$"


@figure("n2-wedge-area", size=(FULL, 2.0), panels=2, alt=ALT)
def wedge_area(a, b):
    draw(a, True)
    draw(b, False)
