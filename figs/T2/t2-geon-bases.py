"""T2, Chapter 5, fig:geon-bases. A lattice of covolume 5 with two bases and their cells.

The program checks the change of basis with the rows 2, 3 and 1, 2, whose columns are the coordinates of the new vectors,
its determinant 1, the area 5 of both cells, and that both bases give the same points.
"""

from mhb.figlib import WIDE, figure

OLD = ((2, 1), (-1, 2))
NEW = ((3, 4), (4, 7))
U = ((2, 3), (1, 2))


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def spanned(a, b, p):
    d = det(a, b)
    return det(p, b) % d == 0 and det(a, p) % d == 0


for j in (0, 1):
    assert NEW[j] == tuple(U[0][j] * OLD[0][k] + U[1][j] * OLD[1][k] for k in (0, 1))
assert det(*U) == 1 and det(*OLD) == det(*NEW) == 5
GRID = [(x, y) for x in range(-20, 21) for y in range(-20, 21)]
assert all(spanned(*OLD, p) == spanned(*NEW, p) for p in GRID)

ALT = ("Dots of a square pattern that is turned against the axes. A shaded square has the sides (2, 1) and (-1, 2). A "
       "long thin shaded parallelogram goes from 0 to (3, 4), (7, 11) and (4, 7), and it has the same area.")


@figure("t2-geon-bases", size=(WIDE, 3.4), alt=ALT)
def plot(c):
    for (a, b) in (OLD, NEW):
        c.region([(0, 0), a, (a[0] + b[0], a[1] + b[1]), b], color="accent", k=0.85 if a == OLD[0] else 0.7)
    for p in GRID:
        if spanned(*OLD, p) and -5 <= p[0] <= 11 and -1 <= p[1] <= 11:
            c.point(p, color="accent", r=1.9)
    for v in OLD:
        c.arrow((0, 0), v, color="accent", width=0.9)
    for v in NEW:
        c.arrow((0, 0), v, color="ink", width=0.9)
        c.segment(v, (7, 11), color="ink", width=0.5)
    c.label((0, 0), "0", pos="below", size="footnotesize")
    c.label((2, 1), "(2, 1)", pos="right", size="footnotesize", gap=4)
    c.label((-1, 2), "(-1, 2)", pos="left", size="footnotesize", gap=4)
    c.label((3, 4), "(3, 4)", pos="right", size="footnotesize", gap=4)
    c.label((4, 7), "(4, 7)", pos="left", size="footnotesize", gap=4)
