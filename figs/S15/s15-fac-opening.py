"""S15, Chapter 5, fig:fac-opening.

(a) The loose tiles of x^2 + 5x + 6: one square x by x, five strips x by 1, six unit squares (drawn with x = 2,
unit 0.5). (b) The tiles in one rectangle: the square in the lower left corner, three upright strips on its right,
two lying strips on top, and the six unit squares in the upper right corner. Sides x + 3 and x + 2.
"""
from mhb.figlib import WIDE, figure, style

X, U = 2.0, 0.5
assert X * X + 5 * X * U + 6 * U * U == (X + 3 * U) * (X + 2 * U)


def tile(c, x0, y0, w, h, k):
    c.region([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="accent", k=k, edge="ink")


@figure("s15-fac-opening", size=(WIDE, 1.9), panels=2, share=True, alt="Left: loose tiles, one large square, five long strips and six small squares. Right: the same tiles in one rectangle; the large square is in the lower left corner, three upright strips stand to its right, two strips lie on top of it, and six small squares fill the upper right corner. Braces give the sides x plus 3 and x plus 2.")
def opening(a, b):
    tile(a, 0, 0, X, X, 0.8)
    for i in range(5):
        tile(a, X + 0.35 + i * (U + 0.15), 0, U, X, 0.9)
    for i in range(3):
        for j in range(2):
            tile(a, X + 0.35 + i * (U + 0.15), X + 0.3 + j * (U + 0.15), U, U, 0.97)
    a.caption = r"$x^2 + 5x + 6$"
    tile(b, 0, 0, X, X, 0.8)
    for i in range(3):
        tile(b, X + i * U, 0, U, X, 0.9)
    for j in range(2):
        tile(b, 0, X + j * U, X, U, 0.9)
    for i in range(3):
        for j in range(2):
            tile(b, X + i * U, X + j * U, U, U, 0.97)
    b.brace((X, -0.08), (0, -0.08), "x", size="footnotesize")
    b.brace((X + 3 * U, -0.08), (X, -0.08), "3", size="footnotesize")
    b.brace((-0.08, 0), (-0.08, X), "x", size="footnotesize")
    b.brace((-0.08, X), (-0.08, X + 2 * U), "2", size="footnotesize")
    b.caption = r"$(x + 2)(x + 3)$"
