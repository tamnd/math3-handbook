"""S14, Chapter 5, fig:ppl-perp. The lines y = 2x - 1 and y = -1/2 x + 4 meet at (2, 3) at a right angle; the points
A = (3, 5) and B = (4, 2) give PA^2 + PB^2 = AB^2."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

L1, L2 = (2, -1), (Fraction(-1, 2), 4)
A, B = (3, 5), (4, 2)
BOX = (-1, 6, -1, 6)


def d2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


@figure("s14-ppl-perp", size=(FULL * 0.55, 3.0), alt="A coordinate plane from -1 to 6 across and -1 to 6 up. The line y = 2x - 1 rises steeply and the line y = -one half x + 4 falls gently. They meet at P = (2, 3), where a square mark shows a right angle. The point A = (3, 5) is on the first line and B = (4, 2) is on the second, and a dotted segment joins A and B.")
def perp(c):
    P = plane(halo(c), *BOX, ux=0.42, uy=0.42)
    assert L1[0] * L2[0] == -1
    line(c, P, *L1, BOX, label="y = 2x - 1", pos="right")
    line(c, P, *L2, BOX, label="y = -\\tfrac{1}{2}x + 4", at=5, pos="above right")
    Q = meet(*L1, *L2)
    assert Q == (2, 3)
    assert d2(Q, A) + d2(Q, B) == d2(A, B)
    c.path([P(A), P(B)], color="ink", width=0.7, dash="dotted")
    c.right_angle(P(Q), P(A), P(B))
    dot(c, P, Q, label="P", pos="below left", check=L1)
    dot(c, P, A, label="A", pos="left", check=L1)
    dot(c, P, B, label="B", pos="below", check=L2)
