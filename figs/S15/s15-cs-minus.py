"""S15, Chapter 7, fig:cs-minus (02-cs-completing.md).

(x - 3)^2 = x^2 - 6x + 9, drawn with x = 7 and unit S = 0.4. The square of side x; a strip of width 3 on the right
and one on top (light); their overlap, the corner 3 by 3, is darker (removed twice); the square (x - 3)^2 is left.
"""
from mhb.figlib import HALF, figure

S = 0.4
X, T = 7 * S, 3 * S
assert (7 - 3) ** 2 == 7 * 7 - 6 * 7 + 9


def rect(c, x0, y0, x1, y1, k):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge="ink")


@figure("s15-cs-minus", size=(HALF, 2.4), alt="A square of side x. A square of side x minus 3 in its lower left part is shaded. A strip of width 3 along the right side and a strip of height 3 along the top are lighter; they overlap in the upper right corner, 3 by 3, which is darker and labelled 9.")
def minus(c):
    rect(c, 0, 0, X - T, X - T, 0.8)
    rect(c, X - T, 0, X, X - T, 0.94)
    rect(c, 0, X - T, X - T, X, 0.94)
    rect(c, X - T, X - T, X, X, 0.6)
    c.label(((X - T) / 2, (X - T) / 2), "(x - 3)^2", pos="center", size="footnotesize")
    c.label((X - T / 2, (X - T) / 2), "3x - 9", pos="center", size="scriptsize")
    c.label(((X - T) / 2, X - T / 2), "3x - 9", pos="center", size="scriptsize")
    c.label((X - T / 2, X - T / 2), "9", pos="center", size="footnotesize")
    c.brace((X - T, -0.06), (0, -0.06), "x - 3", size="footnotesize")
    c.brace((X, -0.06), (X - T, -0.06), "3", size="footnotesize")
    c.brace((-0.06, 0), (-0.06, X - T), "x - 3", size="footnotesize")
    c.brace((-0.06, X - T), (-0.06, X), "3", size="footnotesize")
