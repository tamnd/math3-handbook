"""S15, Chapter 7, fig:cs-two-squares (03-cs-leading.md).

2x^2 + 12x as two copies of x^2 + 6x (x = 2, unit 0.5). Each copy: the square x by x, a strip 3 by x on the right
and one on top, and an empty corner 3 by 3 (dashed, labelled 9). Two corners of 9 make 18.
"""
from mhb.figlib import WIDE, figure

X, U = 2.0, 0.5
T = 3 * U
GAP = 1.2
assert 2 * (X * X + 6 * X * U) == 2 * (X + T) ** 2 - 18 * U * U


def rect(c, x0, y0, x1, y1, k):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge="ink")


def copy(c, ox, braces):
    rect(c, ox, 0, ox + X, X, 0.8)
    rect(c, ox + X, 0, ox + X + T, X, 0.92)
    rect(c, ox, X, ox + X, X + T, 0.92)
    c.path([(ox + X, X), (ox + X + T, X), (ox + X + T, X + T), (ox + X, X + T)], closed=True, color="muted",
           dash="dashed")
    c.label((ox + X / 2, X / 2), "x^2", pos="center", size="footnotesize")
    c.label((ox + X + T / 2, X / 2), "3x", pos="center", size="footnotesize")
    c.label((ox + X / 2, X + T / 2), "3x", pos="center", size="footnotesize")
    c.label((ox + X + T / 2, X + T / 2), "9", pos="center", size="footnotesize", color="muted")
    c.brace((ox + X, -0.08), (ox, -0.08), "x", size="footnotesize")
    c.brace((ox + X + T, -0.08), (ox + X, -0.08), "3", size="footnotesize")
    if braces:
        c.brace((ox - 0.08, 0), (ox - 0.08, X), "x", size="footnotesize")
        c.brace((ox - 0.08, X), (ox - 0.08, X + T), "3", size="footnotesize")


@figure("s15-cs-two-squares", size=(WIDE, 1.8), alt="Two equal figures side by side. Each is a square x by x with a strip 3 by x on its right and a strip x by 3 on top, labelled x squared, 3x and 3x; the upper right corner of each, 3 by 3, is empty, dashed and labelled 9.")
def two_squares(c):
    copy(c, 0, True)
    copy(c, X + T + GAP, False)
