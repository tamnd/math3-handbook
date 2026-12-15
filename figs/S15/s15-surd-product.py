"""S15, Chapter 2, fig:surd-product.

A rectangle on a grid with the corners (0, 2), (1, 3), (3, 1), (2, 0): sides sqrt(2) and sqrt(8). Its area is the
3 by 3 square minus four right triangles of areas 1/2, 2, 1/2, 2, so 9 - 5 = 4 = sqrt(16).
"""
from fractions import Fraction

from mhb.figlib import WIDE, figure, style

R = [(0, 2), (1, 3), (3, 1), (2, 0)]


def area(p):
    return Fraction(abs(sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))), 2)


TRI = [[(0, 2), (0, 3), (1, 3)], [(1, 3), (3, 3), (3, 1)], [(3, 1), (3, 0), (2, 0)], [(2, 0), (0, 0), (0, 2)]]
assert [area(t) for t in TRI] == [Fraction(1, 2), 2, Fraction(1, 2), 2]
assert area(R) == 4 == 9 - sum(area(t) for t in TRI)
assert (1 ** 2 + 1 ** 2, 2 ** 2 + 2 ** 2) == (2, 8)


def grid(c):
    for k in range(4):
        c.segment((k, 0), (k, 3), color="muted!50", width=style.CONSTR)
        c.segment((0, k), (3, k), color="muted!50", width=style.CONSTR)


@figure("s15-surd-product", size=(WIDE, 1.9), panels=2, alt="Left: a tilted rectangle on a 3 by 3 grid, with one short side along a diagonal of one square and one long side along the diagonals of two squares. Right: the same rectangle inside the 3 by 3 square, with four right triangles in the corners shaded grey.")
def product(a, b):
    grid(a)
    a.region(R, color="accent", k=0.8, edge="accent")
    a.label((0.5, 2.5), r"\sqrt{2}", pos="above left", size="footnotesize")
    a.label((2, 2), r"\sqrt{8}", pos="above right", size="footnotesize")
    a.label((1.5, 1.5), "4", pos="center")
    a.caption = "sides $\\sqrt{2}$ and $\\sqrt{8}$"
    grid(b)
    for t in TRI:
        b.region(t, color="muted", k=0.8, edge="muted")
    b.region(R, color="accent", k=0.8, edge="accent")
    b.label((0.3, 2.7), r"\tfrac{1}{2}", pos="center", size="scriptsize")
    b.label((2.35, 2.35), "2", pos="center", size="scriptsize")
    b.label((2.7, 0.3), r"\tfrac{1}{2}", pos="center", size="scriptsize")
    b.label((0.65, 0.65), "2", pos="center", size="scriptsize")
    b.caption = "$9 - 5 = 4$"
