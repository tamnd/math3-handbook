"""C7, Chapter 5, fig:wmat-t-join. A T-join in a grid: two paths and a cycle without common edges.

The program checks that the three parts have no common edge and that exactly the four vertices of T have an odd degree."""

from collections import Counter

from mhb.figlib import WIDE, figure

SOLID = [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (4, 3), (5, 3)]
DASHED = [(3, 0), (3, 1), (3, 2), (3, 3), (2, 3), (2, 4)]
DOTTED = [(4, 1), (5, 1), (5, 2), (4, 2), (4, 1)]
T = {SOLID[0], SOLID[-1], DASHED[0], DASHED[-1]}


def edges(way):
    for p, q in zip(way, way[1:]):
        assert abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1 and 0 <= min(p + q)
    return [frozenset(e) for e in zip(way, way[1:])]


J = edges(SOLID) + edges(DASHED) + edges(DOTTED)
assert len(set(J)) == len(J) == 16
DEG = Counter(v for e in J for v in e)
assert {v for v, d in DEG.items() if d % 2} == T and len(T) == 4

ALT = ("A grid of 7 by 5 points with thin edges. Four points are filled squares: (0, 1), (5, 3), (3, 0) and (2, 4). A thick solid path "
       "goes from (0, 1) over (2, 1), (2, 2) and (4, 2) to (5, 3). A thick dashed path goes from (3, 0) over (3, 3) and (2, 3) to "
       "(2, 4) and crosses the solid path at (3, 2). A thick dotted cycle goes around the square with the corners (4, 1), (5, 1), "
       "(5, 2) and (4, 2).")


@figure("c7-wmat-t-join", size=(WIDE, 2.4), alt=ALT)
def join(c):
    for x in range(7):
        c.segment((x, 0), (x, 4), color="muted", width=0.4)
    for y in range(5):
        c.segment((0, y), (6, y), color="muted", width=0.4)
    for way, dash, color in ((SOLID, "solid", "accent"), (DASHED, "dashed", "ink"), (DOTTED, "dotted", "accent")):
        for e in zip(way, way[1:]):
            c.segment(*e, color="white", width=3.0)
        c.path(way, color=color, width=2.2, dash=dash)
    for x in range(7):
        for y in range(5):
            if (x, y) in T:
                h = 0.13
                c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="ink", width=0.4)
            else:
                c.point((x, y), r=1.4)
