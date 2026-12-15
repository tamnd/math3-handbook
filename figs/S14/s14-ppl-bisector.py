"""S14, Chapter 5, fig:ppl-bisector. The segment from A = (1, 2) to B = (5, 4), its midpoint M = (3, 3), the
perpendicular bisector y = -2x + 9, and the point C = (4, 1) of the bisector, as far from A as from B."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import LINE, dot, line, plane

A, B = (1, 2), (5, 4)
C = (4, 1)
BOX = (-1, 7, -1, 7)


def d2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


@figure("s14-ppl-bisector", size=(FULL * 0.55, 3.0), alt="A coordinate plane from -1 to 7 across and -1 to 7 up. A thick segment joins A = (1, 2) and B = (5, 4), with its midpoint M = (3, 3). The line y = -2x + 9 falls steeply through M, with a square mark for the right angle at M. Dotted segments join the point C = (4, 1) of this line to A and to B.")
def bisector(c):
    P = plane(c, *BOX, ux=0.4, uy=0.4)
    Mid = (Fraction(A[0] + B[0], 2), Fraction(A[1] + B[1], 2))
    assert Mid == (3, 3)
    s = Fraction(B[1] - A[1], B[0] - A[0])
    m = -1 / s
    b = Mid[1] - m * Mid[0]
    assert (m, b) == (-2, 9) and d2(C, A) == d2(C, B)
    line(c, P, m, b, BOX, label="y = -2x + 9", pos="right")
    c.path([P(A), P(B)], color="ink", width=LINE * 1.4)
    for X in (A, B):
        c.path([P(C), P(X)], color="ink", width=0.7, dash="dotted")
    c.right_angle(P(Mid), P(B), P((2, 5)))
    dot(c, P, A, label="A", pos="left", color="ink")
    dot(c, P, B, label="B", pos="right", color="ink")
    dot(c, P, Mid, label="M", pos=160, check=(m, b))
    dot(c, P, C, label="C", pos="right", check=(m, b))
