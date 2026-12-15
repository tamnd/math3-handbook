"""A3, Chapter 2, fig:cos-cayley-z2. The Cayley graph of Z^2 for the generators (1, 0) and (0, 1).

The vertices are the points with integer coordinates in a window, and an edge joins x to x + (1, 0) (an arrow to the
right) and x to x + (0, 1) (a dashed arrow up). The path from (0, 0) along (1, 0), (1, 0), (0, 1) and the path along
(0, 1), (1, 0), (1, 0) end at the same point (2, 1), because the group is abelian; both are drawn.
"""

from mhb.figlib import FULL, figure

XS, YS = range(-3, 4), range(-1, 3)
P1 = [(0, 0), (1, 0), (2, 0), (2, 1)]
P2 = [(0, 0), (0, 1), (1, 1), (2, 1)]
assert P1[-1] == P2[-1] == (sum(1 for a, b in zip(P1, P1[1:]) if b[0] > a[0]), 1)

ALT = ("A grid of dots for the points with integer coordinates from minus 3 to 3 across and minus 1 to 2 up. Short "
       "arrows go from each dot to the dot on its right, and dashed arrows go to the dot above it. Two paths from the "
       "origin to the point (2, 1) are drawn thicker in black: right, right, up, and up, right, right.")


@figure("a3-cos-cayley-z2", size=(FULL, 2.0), alt=ALT)
def grid(c):
    d = 0.12
    for x in XS:
        for y in YS:
            if x + 1 in XS:
                c.path([(x + d, y), (x + 1 - d, y)], color="series1", width=0.5, arrow="->")
            if y + 1 in YS:
                c.path([(x, y + d), (x, y + 1 - d)], color="series2", width=0.5, dash="dashed", arrow="->")
            c.point((x, y), r=1.5)
    for path in (P1, P2):
        for p, q in zip(path, path[1:]):
            c.path([(p[0] + d * (q[0] - p[0]), p[1] + d * (q[1] - p[1])),
                    (q[0] - d * (q[0] - p[0]), q[1] - d * (q[1] - p[1]))], color="ink", width=1.3, arrow="->")
    c.label((0, 0), "(0, 0)", pos="below left", size="footnotesize")
    c.label((2, 1), "(2, 1)", pos="above right", size="footnotesize")
