"""S14, Chapter 11, fig:hpl-workshop. The plans of the workshop: 2x + y <= 20, x + y <= 12, x >= 0, y >= 0,
with the earnings 30x + 20y at the four corners."""

from mhb.figlib import FILL, figure, tint
from _s14 import dot, line, meet, plane

BOX = (0, 13, 0, 21)
CORNERS = [(0, 0), (10, 0), (8, 4), (0, 12)]
earn = lambda p: 30 * p[0] + 20 * p[1]


@figure("s14-hpl-workshop", size=(3.0, 2.8), alt="A coordinate plane with tables x across, from 0 to 13, and chairs y up, from 0 to 21. The solid lines 2x + y = 20 and x + y = 12 cross at (8, 4). The region under both lines, down to the axes, is shaded, with the corners (0, 0), (10, 0), (8, 4) and (0, 12). The earnings at the corners are 0, 300, 320 and 240, and the corner (8, 4) with 320 is the best.")
def workshop(c):
    assert meet(-2, 20, -1, 12) == (8, 4)
    assert [earn(p) for p in CORNERS] == [0, 300, 320, 240]
    P = plane(c, *BOX, ux=0.2, uy=0.12, xstep=1, ystep=2, xevery=2, yevery=2, names=("tables", "chairs"))
    c.polygon([P(p) for p in CORNERS], fill=tint("accent", 0.8), color=None, layer=FILL)
    line(c, P, -2, 20, BOX, color="ink", label="2x + y = 20", at=1.5, pos="right")
    line(c, P, -1, 12, BOX, color="ink", label="x + y = 12", at=11.5, pos="above right")
    dot(c, P, (0, 0), label="0", pos="above right")
    dot(c, P, (10, 0))
    c.label(P((10, 0)), "300", pos="above left", size="small", gap=4.4, halo=True)   # two lines and the axis meet here
    dot(c, P, (8, 4), label="320", pos="left")
    dot(c, P, (0, 12), label="240", pos="above right")
