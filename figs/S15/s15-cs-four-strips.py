"""S15, Chapter 7, fig:cs-four-strips (02-cs-completing.md).

Al-Khwarizmi's figure for x^2 + 10x = 39, to scale with x = 3 and unit S = 0.4: the square x by x, a strip of
5/2 by x on each of its four sides, and four corners of 5/2 by 5/2 (accent, 25 together). Outer side x + 5 = 8.
"""
from mhb.figlib import HALF, figure

S = 0.4
X, W = 3 * S, 2.5 * S
assert 3 * 3 + 4 * 2.5 * 3 == 39 and 4 * 2.5 ** 2 == 25 and (3 + 5) ** 2 == 64


def rect(c, x0, y0, x1, y1, k):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge="ink")


@figure("s15-cs-four-strips", size=(HALF, 2.4), alt="A square x by x in the middle with a strip on each of its four sides, each strip five halves wide. The four corners, squares of side five halves, are shaded darker. Braces below give five halves, x and five halves; a brace on the left gives x plus 5 equals 8.")
def four_strips(c):
    rect(c, 0, 0, X, X, 0.8)
    for x0, y0, x1, y1 in [(X, 0, X + W, X), (-W, 0, 0, X), (0, X, X, X + W), (0, -W, X, 0)]:
        rect(c, x0, y0, x1, y1, 0.92)
    for x0, y0 in [(X, X), (-W, X), (-W, -W), (X, -W)]:
        rect(c, x0, y0, x0 + W, y0 + W, 0.6)
        c.label((x0 + W / 2, y0 + W / 2), r"\frac{25}{4}", pos="center", size="scriptsize")
    c.label((X / 2, X / 2), "x^2", pos="center", size="footnotesize")
    c.brace((0, -W - 0.06), (-W, -W - 0.06), r"\frac{5}{2}", size="footnotesize")
    c.brace((X, -W - 0.06), (0, -W - 0.06), "x", size="footnotesize")
    c.brace((X + W, -W - 0.06), (X, -W - 0.06), r"\frac{5}{2}", size="footnotesize")
    c.brace((-W - 0.06, -W), (-W - 0.06, X + W), "x + 5 = 8", size="footnotesize")
