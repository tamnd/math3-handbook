"""F8 Chapter 13, fig:omin-euler. The closed unit disc in two decompositions, with the Euler characteristic 1.

A column with k points of the disc's boundary has 2k + 1 cells, and the cells between the first and the last boundary
point belong to the disc. The program counts the cells of each dimension from the cuts.
"""

import math

from mhb.figlib import FULL, figure


def cells(cuts):
    """The numbers of cells of the dimensions 0, 1, 2 in the closed disc if we cut at the numbers in cuts."""
    n = [0, 0, 0]
    for a in cuts:
        if abs(a) == 1:
            n[0] += 1
        else:
            n[0] += 2
            n[1] += 1
    for _ in range(len(cuts) - 1):
        n[1] += 2
        n[2] += 1
    return n


assert cells([-1, 1]) == [2, 2, 1] and cells([-1, 0, 1]) == [4, 5, 2]
assert all(a - b + d == 1 for a, b, d in (cells([-1, 1]), cells([-1, 0, 1])))

ALT = ("Two shaded discs. The left one has two marked points, at the left and right end, and two arcs. Under it "
       "stands 2 - 2 + 1 = 1. The right one also has a vertical segment through its center and marked points at the "
       "top and the bottom. Under it stands 4 - 5 + 2 = 1.")


@figure("f8-omin-euler", size=(FULL * 0.85, 2.1), alt=ALT)
def euler(c):
    ring = [(math.cos(math.pi * k / 60), math.sin(math.pi * k / 60)) for k in range(121)]
    for ox, pts, text in ((0, [(-1, 0), (1, 0)], "2 - 2 + 1 = 1"),
                          (3.6, [(-1, 0), (1, 0), (0, 1), (0, -1)], "4 - 5 + 2 = 1")):
        c.region([(ox + x, y) for x, y in ring], "accent", 0.86)
        c.curve([(ox + x, y) for x, y in ring], color="accent", width=1.4)
        if len(pts) == 4:
            c.segment((ox, -1), (ox, 1), color="accent", width=1.4)
        for x, y in pts:
            c.point((ox + x, y), r=2.4)
        c.label((ox, -1.4), text, pos="center", size="small")
