"""S15, Chapter 5, fig:fac-tiles-two.

The tiles of 2x^2 + 7x + 3 (x = 2, unit 0.5) in one rectangle of width x + 3 and height 2x + 1: two squares on top
of each other in the left column, one lying strip on top of them, two columns of three upright strips each on their
right (six strips), and three unit squares in the upper right corner.
"""
from mhb.figlib import HALF, figure, style

X, U = 2.0, 0.5
assert 2 * X * X + 7 * X * U + 3 * U * U == (2 * X + U) * (X + 3 * U)


def tile(c, x0, y0, w, h, k):
    c.region([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="accent", k=k, edge="ink")


@figure("s15-fac-tiles-two", size=(HALF, 2.1), alt="A rectangle of tiles. In the left column two large squares stand on top of each other with one lying strip above them. To their right are six upright strips in two layers of three, and three small squares fill the upper right corner. Braces give the width x plus 3 and the height 2x plus 1.")
def tiles_two(c):
    for j in range(2):
        tile(c, 0, j * X, X, X, 0.8)
        for i in range(3):
            tile(c, X + i * U, j * X, U, X, 0.9)
    tile(c, 0, 2 * X, X, U, 0.9)
    for i in range(3):
        tile(c, X + i * U, 2 * X, U, U, 0.97)
    c.brace((X, -0.08), (0, -0.08), "x", size="footnotesize")
    c.brace((X + 3 * U, -0.08), (X, -0.08), "3", size="footnotesize")
    c.brace((-0.08, 0), (-0.08, 2 * X), "2x", size="footnotesize")
    c.brace((-0.08, 2 * X), (-0.08, 2 * X + U), "1", size="footnotesize")
