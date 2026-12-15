"""S15, Chapter 5, fig:fac-fail.

The tiles of x^2 + x + 1 (x = 2, unit 0.5). (a) The square and the strip form a rectangle x by (x + 1); the unit
square lies apart. (b) The square, an upright strip on the right and the unit square in the upper right corner: the
lying strip on top of the square is missing (dashed).
"""
from mhb.figlib import WIDE, figure, style

X, U = 2.0, 0.5
assert X * X + X * U + U * U != X * (X + U) and X * X + X * U + U * U < (X + U) ** 2


def tile(c, x0, y0, w, h, k):
    c.region([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="accent", k=k, edge="ink")


@figure("s15-fac-fail", size=(WIDE, 1.6), panels=2, share=True, alt="Left: a large square with one strip on its right side forms a rectangle; one small square lies apart. Right: a large square with a strip on its right and the small square in the upper right corner; the place of a strip on top of the square is empty and drawn dashed.")
def fail(a, b):
    tile(a, 0, 0, X, X, 0.8)
    tile(a, X, 0, U, X, 0.9)
    tile(a, X + U + 0.4, X + 0.3, U, U, 0.97)
    a.brace((X + U, -0.08), (0, -0.08), "x + 1", size="footnotesize")
    a.brace((-0.08, 0), (-0.08, X), "x", size="footnotesize")
    a.caption = "a unit square is left over"
    tile(b, 0, 0, X, X, 0.8)
    tile(b, X, 0, U, X, 0.9)
    tile(b, X, X, U, U, 0.97)
    b.path([(0, X), (X, X), (X, X + U), (0, X + U)], closed=True, color="muted", dash="dashed")
    b.label((X / 2, X + U / 2), "x", pos="center", size="scriptsize", color="muted")
    b.caption = "a strip is missing"
