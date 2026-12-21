"""S14, Chapter 5, fig:ppl-turn. A quarter turn about P = (2, 1) moves the slope triangle P, E = (4, 1), A = (4, 5)
to the triangle P, E' = (2, 3), A' = (-2, 3). The line PA has slope 2, the line PA' has slope -1/2, and the angle at
P is a right angle."""

from fractions import Fraction

from mhb.figlib import FILL, FULL, figure, tint
from _s14 import dot, line, plane, slope_triangle
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

PP, A, E = (2, 1), (4, 5), (4, 1)
BOX = (-3, 6, -1, 6)


def turn(pt):
    """The quarter turn about PP: (p + u, q + v) goes to (p - v, q + u)."""
    u, v = pt[0] - PP[0], pt[1] - PP[1]
    return (PP[0] - v, PP[1] + u)


@figure("s14-ppl-turn", size=(FULL * 0.6, 3.0), alt="A coordinate plane from -3 to 6 across and -1 to 6 up. A shaded right triangle has the corners P = (2, 1), (4, 1) and A = (4, 5), with a run of 2 and a rise of 4. A second shaded triangle has the corners P, (2, 3) and A' = (-2, 3), with a vertical side of 2 and a horizontal side of 4. The line through P and A rises steeply, the line through P and A' falls gently, and a square mark shows a right angle at P.")
def quarter(c):
    P = plane(halo(c), *BOX, ux=0.4, uy=0.4)
    E2, A2 = turn(E), turn(A)
    assert E2 == (2, 3) and A2 == (-2, 3)
    m1 = slope_triangle(c, P, PP, A, run="")
    c.label(P((3, 1)), "2", pos="above", size="small", gap=2)
    assert m1 == 2
    c.polygon([P(PP), P(E2), P(A2)], fill=tint("accent", 0.7), color=None, layer=FILL)
    c.path([P(PP), P(E2), P(A2)], color="ink", width=0.7, dash="dashed")
    c.label(P((2, 2)), "2", pos="left", size="small", gap=2)
    c.label(P((-1, 3)), "4", pos="above", size="small", gap=2)
    m2 = Fraction(A2[1] - PP[1], A2[0] - PP[0])
    assert m1 * m2 == -1
    line(c, P, m1, PP[1] - m1 * PP[0], BOX, label="y = 2x - 3", at=Fraction(9, 2), pos="right")
    line(c, P, m2, PP[1] - m2 * PP[0], BOX, dash="dashed", label="y = -\\tfrac{1}{2}x + 2", at=6, pos="below")
    c.right_angle(P(PP), P(A), P(A2))
    dot(c, P, PP, label="P", pos=200)
    dot(c, P, A, label="A", pos="right")
    dot(c, P, A2, label="A'", pos="below left")
