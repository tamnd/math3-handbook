"""S10, Chapter 11, fig:quad-opening. A town map: two roads cross at the town hall, east and north are positive.
The school is at (3, 2), the park at (-3, 2) and the pond at (-2, -3). The way to the school is 3 signs east, then
2 signs north."""

from mhb.figlib import FULL, figure
from _s10 import plane

PLACES = [((3, 2), "school", "above right"), ((-3, 2), "park", "above left"), ((-2, -3), "pond", "below left")]


@figure("s10-quad-opening", size=(FULL, 3.3), alt="A map with a grid. Two roads cross at the town hall in the middle; east is to the right and north is up. The school is 3 signs east and 2 signs north, the park 3 signs west and 2 signs north, the pond 2 signs west and 3 signs south. Arrows show the way to the school: 3 east, then 2 north.")
def opening(c):
    P = plane(c, -5, 5, -4, 4, unit=0.4, names=("", ""))
    c.text(P((5.6, 0)), "east", pos="right", size="footnotesize")
    c.text(P((0, 4.6)), "north", pos="above", size="footnotesize")
    c.path([P((0, 0)), P((3, 0))], color="accent", width=1.1, arrow="->")
    c.path([P((3, 0)), P((3, 2))], color="accent", width=1.1, arrow="->")
    c.label(P((1.5, 0)), "3", pos="above", color="accent", size="footnotesize", gap=1.5)
    c.label(P((3, 1)), "2", pos="right", color="accent", size="footnotesize", gap=1.5)
    c.point(P((0, 0)), color="ink", r=2.6)
    c.text(P((0, 0)), "town hall", pos="above left", size="footnotesize", gap=3)
    for (a, b), name, pos in PLACES:
        c.point(P((a, b)), color="accent", r=2.6)
        c.label(P((a, b)), rf"\text{{{name}}}\ ({a}, {b})", pos=pos, size="footnotesize", gap=3)
