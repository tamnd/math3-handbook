"""S15, Chapter 7, fig:cs-odd (02-cs-completing.md).

Completing the square in x^2 + 5x (x = 2, unit 0.5): two strips of 5/2 by x on the right and on top, and the
corner of side 5/2 and area 25/4 (accent).
"""
from mhb.figlib import HALF, figure

X, U = 2.0, 0.5
H = 2.5 * U
assert abs(X * X + 5 * X * U + H * H - (X + H) ** 2) < 1e-12


def rect(c, x0, y0, x1, y1, k):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge="ink")


@figure("s15-cs-odd", size=(HALF, 2.0), alt="A square of side x with a strip of width five halves on its right and a strip of height five halves on top. The upper right corner is a square of side five halves, shaded darker and labelled 25 over 4.")
def odd(c):
    rect(c, 0, 0, X, X, 0.8)
    rect(c, X, 0, X + H, X, 0.92)
    rect(c, 0, X, X, X + H, 0.92)
    rect(c, X, X, X + H, X + H, 0.6)
    c.label((X / 2, X / 2), "x^2", pos="center", size="footnotesize")
    c.label((X + H / 2, X / 2), r"\frac{5}{2}x", pos="center", size="footnotesize")
    c.label((X / 2, X + H / 2), r"\frac{5}{2}x", pos="center", size="footnotesize")
    c.label((X + H / 2, X + H / 2), r"\frac{25}{4}", pos="center", size="footnotesize")
    c.brace((X, -0.08), (0, -0.08), "x", size="footnotesize")
    c.brace((X + H, -0.08), (X, -0.08), r"\frac{5}{2}", size="footnotesize")
    c.brace((-0.08, 0), (-0.08, X), "x", size="footnotesize")
    c.brace((-0.08, X), (-0.08, X + H), r"\frac{5}{2}", size="footnotesize")
