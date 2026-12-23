"""G17, Chapter 5, fig:gend-narrow.

The Cayley graph of Z with the generators 1 and 2, and two cuts: the numbers x >= 0, with three boundary edges, and the
numbers x >= 0 together with -2, with five. The program finds the boundary edges.
"""

import numpy as np

from mhb.figlib import FULL, figure

LO, HI = -7, 6
EDGES = [(x, x + s) for x in range(LO - 2, HI + 3) for s in (1, 2)]


def boundary(cut):
    return [(x, y) for x, y in EDGES if cut(x) != cut(y)]


CUTS = [lambda x: x >= 0, lambda x: x >= 0 or x == -2]
assert boundary(CUTS[0]) == [(-2, 0), (-1, 0), (-1, 1)]
assert boundary(CUTS[1]) == [(-4, -2), (-3, -2), (-2, -1), (-1, 0), (-1, 1)]


def way(x, y):
    """A step of 1 is a segment. A step of 2 is an arc, above the line for even numbers and below it for odd ones."""
    if y == x + 1:
        return [(x, 0), (y, 0)]
    side = 1 if x % 2 == 0 else -1
    return [(x + 1 - np.cos(t), side * 0.8 * np.sin(t)) for t in np.linspace(0, np.pi, 31)]


ALT = ("Two rows of the same graph: points on a line, joined to the next point and, by arcs, to the next but one. In the "
       "upper row all points from the middle on to the right are filled, and three thick edges lead from filled to hollow "
       "points. In the lower row one more point to the left is filled, and there are five thick edges.")


@figure("g17-gend-narrow", size=(FULL, 2.5), panels=2, cols=1, share=True, alt=ALT)
def narrow(a, b):
    for canvas, cut in ((a, CUTS[0]), (b, CUTS[1])):
        canvas.view(LO - 0.7, HI + 0.7, -1.45, 0.95)
        thick = boundary(cut)
        for x, y in EDGES:
            if (x, y) not in thick:
                canvas.path(way(x, y), color="muted", width=0.7)
        for x, y in thick:
            canvas.path(way(x, y), color="accent", width=1.9)
        for x in range(LO, HI + 1):
            canvas.point((x, 0), color="ink", hollow=not cut(x), r=2.1)
            canvas.label((x, -0.82), str(x), pos="below", size="footnotesize", color="muted", gap=1.5)
        canvas.caption = rf"$|\partial A| = {len(thick)}$"
