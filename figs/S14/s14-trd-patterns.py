"""S14, Chapter 9, fig:trd-patterns. Three scatter plots: the points rise, the points fall, and the points show
no trend."""

from mhb.figlib import FULL, figure
from _s14 import dot, plane

BOX = (0, 10, 0, 10)
U = 0.17
GAP = 4.0
RISE = [(1, 2), (2, 2), (3, 4), (4, 3), (5, 5), (6, 6), (7, 6), (8, 8), (9, 8)]
FALL = [(1, 9), (2, 8), (3, 8), (4, 6), (5, 6), (6, 4), (7, 4), (8, 3), (9, 1)]
NONE = [(1, 5), (2, 8), (3, 3), (4, 6), (5, 2), (6, 7), (7, 4), (8, 8), (9, 3)]


@figure("s14-trd-patterns", size=(FULL * 0.95, 2.0), alt="Three small scatter plots side by side, each with nine dots. In the left plot, arm span against height, the dots rise from the lower left to the upper right. In the middle plot, the age of a bike against its price, the dots fall from the upper left to the lower right. In the right plot, the day of the birthday against height, the dots are spread with no pattern.")
def patterns(c):
    panels = ((RISE, ("arm span", "height"), "rise"), (FALL, ("age", "price"), "fall"),
              (NONE, ("birthday", "height"), "no trend"))
    for i, (data, names, words) in enumerate(panels):
        P = plane(c, *BOX, ux=U, xstep=2, ystep=2, grid=False, numbers=False, names=names, at=(i * GAP, 0))
        for p in data:
            dot(c, P, p, r=2.0)
        c.text(P((5, 0)), words, pos="below", size="footnotesize", gap=8)
    # the first panel rises and the second falls, judged by the means of the halves
    assert sum(y for _, y in RISE[:4]) < sum(y for _, y in RISE[5:])
    assert sum(y for _, y in FALL[:4]) > sum(y for _, y in FALL[5:])
