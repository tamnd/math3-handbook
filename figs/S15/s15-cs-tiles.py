"""S15, Chapter 7, fig:cs-tiles (02-cs-completing.md).

(a) The tiles of x^2 + 6x (x = 2, unit 0.5): the square, three upright strips on the right, three lying strips on
top; the corner 3 by 3 is empty (dashed). (b) Nine unit squares fill the corner: a square of side x + 3.
"""
from mhb.figlib import WIDE, figure

X, U = 2.0, 0.5
assert X * X + 6 * X * U + 9 * U * U == (X + 3 * U) ** 2


def tile(c, x0, y0, w, h, k):
    c.region([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="accent", k=k, edge="ink")


def layout(c):
    tile(c, 0, 0, X, X, 0.8)
    for i in range(3):
        tile(c, X + i * U, 0, U, X, 0.9)
        tile(c, 0, X + i * U, X, U, 0.9)
    c.label((X / 2, X / 2), "x^2", pos="center", size="footnotesize")
    c.brace((X, -0.08), (0, -0.08), "x", size="footnotesize")
    c.brace((X + 3 * U, -0.08), (X, -0.08), "3", size="footnotesize")
    c.brace((-0.08, 0), (-0.08, X), "x", size="footnotesize")
    c.brace((-0.08, X), (-0.08, X + 3 * U), "3", size="footnotesize")


@figure("s15-cs-tiles", size=(WIDE, 1.9), panels=2, share=True, alt="Left: a large square tile, three strips on its right and three strips on top; the upper right corner, 3 by 3, is empty and dashed with a question mark. Right: the same tiles with nine small squares in the corner, forming a square of side x plus 3.")
def tiles(a, b):
    layout(a)
    a.path([(X, X), (X + 3 * U, X), (X + 3 * U, X + 3 * U), (X, X + 3 * U)], closed=True, color="muted",
           dash="dashed")
    a.text((X + 1.5 * U, X + 1.5 * U), "?", size="normalsize", color="muted")
    a.caption = r"$x^2 + 6x$"
    layout(b)
    for i in range(3):
        for j in range(3):
            tile(b, X + i * U, X + j * U, U, U, 0.6)
    b.caption = r"$x^2 + 6x + 9 = (x + 3)^2$"
