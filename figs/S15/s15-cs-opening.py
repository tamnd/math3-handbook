"""S15, Chapter 7, fig:cs-opening.

The figure for x^2 + 10x = 39 (al-Khwarizmi's problem), drawn to scale with x = 3 and the unit S = 0.4.
(a) The square x by x with a strip 5 by x on the right and a strip x by 5 on top. (b) The empty corner 5 by 5 is
added (accent, area 25). (c) The whole square of side x + 5 = 8 and area 64.
"""
from mhb.figlib import FULL, figure

S = 0.4
X, F = 3 * S, 5 * S
assert 3 * 3 + 10 * 3 == 39 and (3 + 5) ** 2 == 39 + 25 == 64


def rect(c, x0, y0, x1, y1, k, edge="ink"):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge=edge)


def base(c):
    rect(c, 0, 0, X, X, 0.8)
    rect(c, X, 0, X + F, X, 0.92)
    rect(c, 0, X, X, X + F, 0.92)
    c.label((X / 2, X / 2), "x^2", pos="center", size="footnotesize")
    c.label((X + F / 2, X / 2), "5x", pos="center", size="footnotesize")
    c.label((X / 2, X + F / 2), "5x", pos="center", size="footnotesize")


def braces(c):
    c.brace((X, -0.06), (0, -0.06), "x", size="footnotesize")
    c.brace((X + F, -0.06), (X, -0.06), "5", size="footnotesize")
    c.brace((-0.06, 0), (-0.06, X), "x", size="footnotesize")
    c.brace((-0.06, X), (-0.06, X + F), "5", size="footnotesize")


@figure("s15-cs-opening", size=(FULL, 1.9), panels=3, share=True, alt="Three panels. Left: a square x by x with a strip 5 by x on its right and a strip x by 5 on top; the upper right corner is empty and dashed. Middle: the same figure with the corner 5 by 5 filled and labelled 25. Right: one large square of side x plus 5 equals 8 and area 64.")
def opening(a, b, c):
    base(a)
    a.path([(X, X), (X + F, X), (X + F, X + F), (X, X + F)], closed=True, color="muted", dash="dashed")
    braces(a)
    a.caption = r"$x^2 + 10x = 39$"
    base(b)
    rect(b, X, X, X + F, X + F, 0.6)
    b.label((X + F / 2, X + F / 2), "25", pos="center", size="footnotesize")
    braces(b)
    b.caption = r"add the corner: $39 + 25 = 64$"
    rect(c, 0, 0, X + F, X + F, 0.75)
    c.label(((X + F) / 2, (X + F) / 2), "64", pos="center", size="normalsize")
    c.brace((X + F, -0.06), (0, -0.06), "x + 5 = 8", size="footnotesize")
    c.brace((-0.06, 0), (-0.06, X + F), "x + 5", size="footnotesize")
    c.caption = r"$(x + 5)^2 = 64$"
