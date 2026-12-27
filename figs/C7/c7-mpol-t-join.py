"""C7, Chapter 6, fig:mpol-t-join. A T-join and a T-cut in a grid.

The program checks the degrees of the T-join, that U has three vertices of T, and that three edges are in the cut."""

from collections import Counter

from mhb.figlib import WIDE, figure

WAYS = [[(1, 1), (1, 0), (2, 0), (3, 0), (3, 1)], [(2, 2), (3, 2), (4, 2), (5, 2), (5, 3)]]
T = {(1, 1), (3, 1), (2, 2), (5, 3)}
U = {(x, y) for x in (1, 2, 3) for y in (1, 2, 3)}
J = [e for w in WAYS for e in zip(w, w[1:])]
DEG = Counter(v for e in J for v in e)
assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1 for p, q in J) and {v for v, d in DEG.items() if d % 2} == T
CUT = [e for e in J if (e[0] in U) != (e[1] in U)]
assert len(U & T) == 3 and len(CUT) == 3

ALT = ("A grid of 7 by 5 points with thin edges. Four points are filled squares: (1, 1), (3, 1), (2, 2) and (5, 3). A thick path goes from "
       "(1, 1) down to the lowest row and up to (3, 1). A second thick path goes from (2, 2) to the right to (5, 2) and up to (5, 3). A dashed "
       "square with the label U surrounds the nine points from (1, 1) to (3, 3). The thick paths cross it three times.")


@figure("c7-mpol-t-join", size=(WIDE, 2.3), alt=ALT)
def join(c):
    for x in range(7):
        c.segment((x, 0), (x, 4), color="muted", width=0.4)
    for y in range(5):
        c.segment((0, y), (6, y), color="muted", width=0.4)
    for w in WAYS:
        c.path(w, color="accent", width=2.4)
    c.polygon([(0.5, 0.5), (3.5, 0.5), (3.5, 3.5), (0.5, 3.5)], color="ink", width=1.1, dash="dashed")
    c.label((3.5, 3.5), "U", pos="above right")
    for x in range(7):
        for y in range(5):
            if (x, y) in T:
                h = 0.13
                c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="ink", width=0.4)
            else:
                c.point((x, y), r=1.4)
