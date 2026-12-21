"""S14, Chapter 11, fig:hpl-triangle. The region of y >= 1, y <= x + 1 and x + y <= 7: a triangle with the
corners (0, 1), (6, 1) and (3, 4)."""

from mhb.figlib import FILL, figure, tint
from _s14 import dot, line, meet, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

BOX = (-1, 8, -1, 7)
CORNERS = [(0, 1), (6, 1), (3, 4)]


@figure("s14-hpl-triangle", size=(2.8, 2.6), alt="A coordinate plane from -1 to 8 across and from -1 to 7 up. Three solid lines: the horizontal line y = 1, the rising line y = x + 1 and the falling line x + y = 7. The triangle between them is shaded, with corners (0, 1), (6, 1) and (3, 4) marked by dots.")
def triangle(c):
    assert meet(0, 1, 1, 1) == (0, 1) and meet(0, 1, -1, 7) == (6, 1) and meet(1, 1, -1, 7) == (3, 4)
    P = plane(halo(c), *BOX, ux=0.27, xevery=2, yevery=2)
    c.polygon([P(p) for p in CORNERS], fill=tint("accent", 0.8), color=None, layer=FILL)
    line(c, P, 0, 1, BOX, color="ink", label="y = 1", at=7.8, pos="above left")
    line(c, P, 1, 1, BOX, color="ink", label="y = x + 1", at=5.5, pos="right")
    line(c, P, -1, 7, BOX, color="ink", label="x + y = 7", at=1, pos="right")
    dot(c, P, (0, 1), label="(0, 1)", pos="below right")
    dot(c, P, (6, 1), label="(6, 1)", pos="below left")
    dot(c, P, (3, 4))
    c.label(P((3, 4)), "(3, 4)", pos="right", size="small", gap=6)   # the two lines leave room on the right
