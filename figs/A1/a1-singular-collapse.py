"""A1, Chapter 3, fig:singular-collapse. A singular matrix sends the plane onto a line.

M = [[1, 2], [2, 4]], whose second column is twice the first. (a) The grid and three points on the line x + 2y = 2.
(b) M sends every point onto the line through (1, 2), and the three points all to (2, 4). The method: the program
checks that det M = 0, that the points lie on x + 2y = 2, and computes their images.
"""

from mhb.figlib import FULL, figure, style

M = [[1, 2], [2, 4]]
assert M[0][0] * M[1][1] - M[0][1] * M[1][0] == 0
PTS = [(2, 0), (0, 1), (-2, 2)]
assert all(x + 2 * y == 2 for x, y in PTS)
IMG = [(M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y) for x, y in PTS]
assert IMG == [(2, 4)] * 3


ALT = ("(a) A grid with dots at (minus 2, 2), (0, 1) and (2, 0) on a dashed line labelled x + 2y = 2. (b) A line "
       "through the origin, an arrow a1 on it to (1, 2), and one large dot at (2, 4).")


@figure("a1-singular-collapse", size=(FULL, 2.6), panels=2, alt=ALT)
def collapse(a, b):
    a.view(-2.8, 2.8, -1.2, 3.0)
    a.grid(-3, 3, -2, 3)
    a.segment((-2.8, 0), (2.8, 0), color="muted", width=style.AXIS)
    a.segment((0, -1.2), (0, 3.0), color="muted", width=style.AXIS)
    a.segment((-2.8, 2.4), (2.8, -0.4), color="accent", width=style.CONSTR, dash="dashed")
    a.label((1.5, 1.1), "x + 2y = 2", pos="center", color="accent")
    for p in PTS:
        a.point(p, color="accent", r=2.2)
    a.caption = "three points"
    b.view(-1.8, 3.2, -1.2, 5.0)
    b.grid(-2, 4, -2, 5)
    b.segment((-1.8, 0), (3.2, 0), color="muted", width=style.AXIS)
    b.segment((0, -1.2), (0, 5.0), color="muted", width=style.AXIS)
    b.curve([(-0.6, -1.2), (2.5, 5.0)])
    b.arrow((0, 0), (M[0][0], M[1][0]), label=r"\mathbf{a}_1", pos="left")
    b.point(IMG[0], "(2, 4)", pos="right", color="accent", r=2.6)
    b.caption = "all of the plane on one line"
