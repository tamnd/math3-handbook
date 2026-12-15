"""S15, Chapter 4, fig:sp-square-sum.

A square of side a + b with a = 3, b = 1.3: the parts a^2, b^2 and two rectangles ab (shaded).
"""
from mhb.figlib import HALF, figure, style

A, B = 3.0, 1.3
assert abs((A + B) ** 2 - (A * A + 2 * A * B + B * B)) < 1e-12


def rect(c, x0, y0, x1, y1, lab, k):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge="ink")
    c.label(((x0 + x1) / 2, (y0 + y1) / 2), lab, pos="center", size="footnotesize")


@figure("s15-sp-square-sum", size=(HALF, 2.0), alt="A square split by one vertical and one horizontal line. The lower left part is a square a squared, the upper right part is a small square b squared, and the two other parts are rectangles ab, shaded. Braces give the sides a and b.")
def square_sum(c):
    rect(c, 0, 0, A, A, "a^2", 0.95)
    rect(c, A, 0, A + B, A, "ab", 0.75)
    rect(c, 0, A, A, A + B, "ab", 0.75)
    rect(c, A, A, A + B, A + B, "b^2", 0.95)
    c.brace((A, -0.1), (0, -0.1), "a", size="footnotesize")
    c.brace((A + B, -0.1), (A, -0.1), "b", size="footnotesize")
    c.brace((-0.1, 0), (-0.1, A), "a", size="footnotesize")
    c.brace((-0.1, A), (-0.1, A + B), "b", size="footnotesize")
