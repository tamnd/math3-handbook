"""N6, Chapter 7, fig:fub-rectangles. Finite unions of rectangles.

Left: two rectangles R = [0, 2] x [0, 1.2] and S = [1.2, 3] x [0.6, 1.8] that overlap. Their union is cut into three
disjoint rectangles along the vertical lines x = 1.2 and x = 2: [0, 1.2) x [0, 1.2], [1.2, 2] x [0, 1.8] and
(2, 3] x [0.6, 1.8]. Right: the complement of A x B in X x Y, for
X = Y = [0, 3], A = [1, 2] and B = [1, 2], is the disjoint union of (X - A) x Y and A x (Y - B), drawn in two tints.

The program checks on a grid of 300 x 300 points that the pieces are disjoint and cover the union (left) and the
complement (right), and that their areas add up: 2.4 + 2.16 - 0.48 = 4.08 and 9 - 1 = 8.
"""

from mhb.figlib import FULL, figure

R = (0.0, 2.0, 0.0, 1.2)
S = (1.2, 3.0, 0.6, 1.8)
LEFT = [(0.0, 1.2, 0.0, 1.2), (1.2, 2.0, 0.0, 1.8), (2.0, 3.0, 0.6, 1.8)]
RIGHT = [[(0.0, 1.0, 0.0, 3.0), (2.0, 3.0, 0.0, 3.0)], [(1.0, 2.0, 0.0, 1.0), (1.0, 2.0, 2.0, 3.0)]]


def inside(b, x, y):
    return b[0] <= x <= b[1] and b[2] <= y <= b[3]


def area(b):
    return (b[1] - b[0]) * (b[3] - b[2])


N = 300
for i in range(N):
    for j in range(N):
        x, y = 3 * (i + 0.5) / N, 3 * (j + 0.5) / N
        hits = sum(inside(b, x, y) for b in LEFT)
        assert hits == (1 if inside(R, x, y) or inside(S, x, y) else 0)
        hits = sum(inside(b, x, y) for part in RIGHT for b in part)
        assert hits == (0 if inside((1, 2, 1, 2), x, y) else 1)
assert abs(sum(map(area, LEFT)) - 4.08) < 1e-12
assert abs(sum(area(b) for part in RIGHT for b in part) - 8) < 1e-12

ALT = ("Two panels. Left: two overlapping rectangles, outlined, whose union is cut by dashed lines into three "
       "rectangles in three tints that do not overlap. Right: a square with a smaller square in its middle left "
       "white. The rest of the big square is split into a left and a right strip of full height, in one tint, and a "
       "piece below and a piece above the small square, in a second tint.")


def box(c, b, color, k, edge=None):
    c.region([(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])], color=color, k=k, edge=edge, width=0.5)


@figure("n6-fub-rectangles", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def rectangles(a, b):
    for piece, col in zip(LEFT, ("series1", "series2", "series3")):
        box(a, piece, col, 0.75)
    for r in (R, S):
        a.polygon([(r[0], r[2]), (r[1], r[2]), (r[1], r[3]), (r[0], r[3])], color="ink", width=0.8)
    a.helper((1.2, 0), (1.2, 1.8))
    a.helper((2.0, 0), (2.0, 1.8))
    a.label((0.3, 0.3), "R", pos="center", size="small")
    a.label((2.7, 1.5), "S", pos="center", size="small")
    a.caption = r"$R \cup S$ in three pieces"
    for part, col in zip(RIGHT, ("series1", "series2")):
        for piece in part:
            box(b, piece, col, 0.75)
    b.polygon([(0, 0), (3, 0), (3, 3), (0, 3)], color="ink", width=0.6)
    b.polygon([(1, 1), (2, 1), (2, 2), (1, 2)], color="ink", width=0.8)
    b.label((1.5, 1.5), r"A \times B", pos="center", size="footnotesize")
    b.label((0.5, 1.5), r"A^c \times Y", pos="center", size="footnotesize")
    b.label((1.5, 0.5), r"A \times B^c", pos="center", size="footnotesize")
    b.caption = r"the complement of $A \times B$"
