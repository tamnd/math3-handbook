"""S21, Chapter 4, fig:pas-paths. The grid from (0, 0) to (4, 3). Next to each point is the number of lattice
paths from (0, 0) to the point, and one path RRURUUR to (4, 3) is in colour."""

from math import comb

from mhb.figlib import FULL, figure

A, B = 4, 3
PATH = "RRURUUR"


def counts():
    """The number of paths to each point, by the sum of the counts at the point on the left and the point below."""
    f = {}
    for x in range(A + 1):
        for y in range(B + 1):
            f[x, y] = 1 if x == 0 or y == 0 else f[x - 1, y] + f[x, y - 1]
    return f


@figure("s21-pas-paths", size=(FULL * 0.6, 2.2), alt="A grid of points with x from 0 to 4 and y from 0 to 3. Next to each point is a number. The bottom row and the left column show 1. The row y = 1 shows 1, 2, 3, 4, 5. The row y = 2 shows 1, 3, 6, 10, 15. The row y = 3 shows 1, 4, 10, 20, 35. A path in colour goes right, right, up, right, up, up, right, from (0, 0) to (4, 3).")
def paths(c):
    f = counts()
    assert all(f[x, y] == comb(x + y, x) for x in range(A + 1) for y in range(B + 1))
    assert PATH.count("R") == A and PATH.count("U") == B
    for x in range(A + 1):
        c.path([(x, 0), (x, B)], color="light", width=0.6)
    for y in range(B + 1):
        c.path([(0, y), (A, y)], color="light", width=0.6)
    pts = [(0, 0)]
    for s in PATH:
        x, y = pts[-1]
        pts.append((x + 1, y) if s == "R" else (x, y + 1))
    c.path(pts, color="accent", width=2.0)
    for x in range(A + 1):
        for y in range(B + 1):
            c.point((x, y), color="ink", r=1.6)
            c.label((x, y), str(f[x, y]), pos="above left", size="footnotesize", gap=1.5)
    c.label((0, 0), "(0, 0)", pos="below", size="footnotesize", gap=4)
    c.label((A, B), "(4, 3)", pos="right", size="footnotesize", gap=4)
