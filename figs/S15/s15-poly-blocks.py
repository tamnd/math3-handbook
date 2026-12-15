"""S15, Chapter 3, fig:poly-blocks.

The area model for (x + 2)(x + 3) at x = 10: a rectangle of 13 by 12 unit squares. One square 10 by 10 (shaded),
3 + 2 = 5 strips of 10, and 2 * 3 = 6 unit squares: 12 * 13 = 156.
"""
from mhb.figlib import WIDE, figure, style

X = 10
A, B = 3, 2   # horizontal x + 3, vertical x + 2
assert (X + A) * (X + B) == 156 == X * X + (A + B) * X + A * B
U = 0.2


def box(c, x0, y0, x1, y1, k):
    c.region([(x0 * U, y0 * U), (x1 * U, y0 * U), (x1 * U, y1 * U), (x0 * U, y1 * U)], color="accent", k=k,
             edge="ink")


@figure("s15-poly-blocks", size=(WIDE, 1.9), alt="A rectangle 13 small squares wide and 12 high on a light grid. A 10 by 10 square at the lower left is shaded. To its right are three strips of 10, above it two strips of 10, and in the upper right corner six small squares.")
def blocks(c):
    for i in range(X + A + 1):
        c.segment((i * U, 0), (i * U, (X + B) * U), color="muted!50", width=style.CONSTR)
    for j in range(X + B + 1):
        c.segment((0, j * U), ((X + A) * U, j * U), color="muted!50", width=style.CONSTR)
    box(c, 0, 0, X, X, 0.7)
    for i in range(A):
        box(c, X + i, 0, X + i + 1, X, 0.9)
    for j in range(B):
        box(c, 0, X + j, X, X + j + 1, 0.9)
    for i in range(A):
        for j in range(B):
            box(c, X + i, X + j, X + i + 1, X + j + 1, 0.97)
    c.label((X * U / 2, X * U / 2), "100", pos="center")
    c.brace((0, (X + B) * U + 0.05), (X * U, (X + B) * U + 0.05), "x = 10", size="footnotesize")
    c.brace((X * U, (X + B) * U + 0.05), ((X + A) * U, (X + B) * U + 0.05), "3", size="footnotesize")
    c.brace((-0.05, 0), (-0.05, X * U), "x = 10", size="footnotesize")
    c.brace((-0.05, X * U), (-0.05, (X + B) * U), "2", size="footnotesize")
    c.text(((X + A) * U + 0.3, (X + B) * U / 2), r"$100 + 50 + 6 = 156$", pos="right", size="footnotesize")
