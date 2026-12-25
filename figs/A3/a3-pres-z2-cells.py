"""A3, Chapter 11, fig:pres-z2-cells. The group Z^2 as a grid whose squares are bounded by the relator.

The vertex (i, j) is a^i b^j. The edge for a goes from (i, j) to (i + 1, j) and the edge for b from (i, j) to
(i, j + 1). The program walks a, b, a^-1, b^-1 from every vertex of the window and checks that it returns to its start,
so the boundary of each unit square reads a b a^-1 b^-1.
"""

from mhb.figlib import figure

MOVE = {"a": (1, 0), "b": (0, 1), "A": (-1, 0), "B": (0, -1)}
for i in range(-2, 3):
    for j in range(-1, 2):
        p = (i, j)
        for x in "abAB":
            p = (p[0] + MOVE[x][0], p[1] + MOVE[x][1])
        assert p == (i, j)

ALT = ("A square grid of dots for the pairs (i, j) with i from minus 2 to 2 and j from minus 1 to 1. Horizontal "
       "arrows to the right are labelled a and vertical arrows up are labelled b. The square with corners (0, 0) and "
       "(1, 1) is shaded, and a circular arrow inside it runs counterclockwise, for the word a b a inverse b inverse.")


@figure("a3-pres-z2-cells", size=(3.6, 2.3), alt=ALT)
def grid(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="series3", k=0.8)
    d = 0.1
    for i in range(-2, 3):
        for j in range(-1, 2):
            if i < 2:
                c.path([(i + d, j), (i + 1 - d, j)], color="series1", width=0.8, arrow="->")
            if j < 1:
                c.path([(i, j + d), (i, j + 1 - d)], color="series2", width=0.8, arrow="->")
            c.point((i, j), r=1.6)
    c.arc((0.5, 0.5), 0.24, 200, 520, color="series3", width=0.7, arrow="->")
    c.label((0.5, 0), "a", pos="below", size="footnotesize", color="series1")
    c.label((1, 0.5), "b", pos="right", size="footnotesize", color="series2")
    c.label((0.5, 1), "a", pos="above", size="footnotesize", color="series1")
    c.label((0, 0.5), "b", pos="left", size="footnotesize", color="series2")
    c.label((0, 0), "e", pos="below left", size="footnotesize")
    c.label((2, 1), "a^2 b", pos="above right", size="footnotesize")
    c.label((-2, -1), "a^{-2} b^{-1}", pos="below", size="footnotesize")
