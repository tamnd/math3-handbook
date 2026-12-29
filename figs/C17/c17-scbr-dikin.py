"""C17, Chapter 11, fig:scbr-dikin. Dikin ellipses of the logarithmic barrier of a triangle.

The triangle is x1 > 0, x2 > 0, 3 x1 + 4 x2 < 12. The program draws W(x) at three points, and it checks on 400
samples of each boundary that the closed ellipse lies inside the triangle, as Theorem 11.2 says.
"""

from _scbr import Polygon

from mhb.figlib import figure

T = Polygon([(-1, 0), (0, -1), (3, 4)], [0, 0, 12])
CORNERS = [(0, 0), (4, 0), (0, 3)]
POINTS = [(4 / 3, 1.0), (0.45, 0.4), (2.6, 0.55)]
for p in POINTS:
    assert T.inside(p)
    for q in T.ellipse(p, 1.0, 400):
        assert T.inside(q)

ALT = ("A right triangle with corners (0, 0), (4, 0) and (0, 3), shaded. Three tinted ellipses lie inside it, each "
       "with a dot at its centre. The ellipse at the centre of the triangle is the largest. The ellipse near the "
       "corner (0, 0) is small. The ellipse near the long side and the x_1 axis is long and thin, along the sides "
       "that are near it.")


@figure("c17-scbr-dikin", size=(3.0, 2.3), alt=ALT)
def dikin(a):
    a.region(CORNERS, color="muted", edge="ink")
    for p in POINTS:
        a.polygon(T.ellipse(p), fill=None, color="accent", width=1.2)
        a.region(T.ellipse(p), color="accent")
        a.point(p, color="accent")
    a.label((0, 0), "0", pos="below left", size="small")
    a.label((4, 0), "4", pos="below", size="small")
    a.label((0, 3), "3", pos="left", size="small")
    a.label((2.6, 1.95), "3x_1 + 4x_2 = 12", pos="above right", size="small")
