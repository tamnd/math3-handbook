"""S15, Chapter 5, fig:fac-perfect.

(a) The tiles of x^2 + 6x + 9 (x = 2, unit 0.5) as a square of side x + 3: the square, three upright strips on the
right, three lying strips on top, nine unit squares in the corner. (b) The tiles of x^2 + 6x + 8 in the same place:
the unit square in the upper right corner is missing (dashed).
"""
from mhb.figlib import WIDE, figure, style

X, U = 2.0, 0.5
assert X * X + 6 * X * U + 9 * U * U == (X + 3 * U) ** 2
assert X * X + 6 * X * U + 8 * U * U == (X + 2 * U) * (X + 4 * U)


def tile(c, x0, y0, w, h, k):
    c.region([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="accent", k=k, edge="ink")


def layout(c, missing):
    tile(c, 0, 0, X, X, 0.8)
    for i in range(3):
        tile(c, X + i * U, 0, U, X, 0.9)
        tile(c, 0, X + i * U, X, U, 0.9)
    for i in range(3):
        for j in range(3):
            if missing and (i, j) == (2, 2):
                x0, y0 = X + i * U, X + j * U
                c.path([(x0, y0), (x0 + U, y0), (x0 + U, y0 + U), (x0, y0 + U)], closed=True, color="muted",
                       dash="dashed")
            else:
                tile(c, X + i * U, X + j * U, U, U, 0.97)
    c.brace((X, -0.08), (0, -0.08), "x", size="footnotesize")
    c.brace((X + 3 * U, -0.08), (X, -0.08), "3", size="footnotesize")
    c.brace((-0.08, 0), (-0.08, X), "x", size="footnotesize")
    c.brace((-0.08, X), (-0.08, X + 3 * U), "3", size="footnotesize")


@figure("s15-fac-perfect", size=(WIDE, 1.8), panels=2, share=True, alt="Left: tiles in a square of side x plus 3: a large square, three strips on the right, three strips on top and nine small squares in the corner. Right: the same layout with one small square missing at the upper right corner, drawn dashed.")
def perfect(a, b):
    layout(a, False)
    a.caption = r"$x^2 + 6x + 9 = (x + 3)^2$"
    layout(b, True)
    b.caption = r"$x^2 + 6x + 8$: one unit short"
