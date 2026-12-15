"""S15, Chapter 2, fig:surd-opening.

(a) A square of area 50 with its corners at grid points: the side vector (7, 1) has the length sqrt(50), since
7^2 + 1^2 = 50. (b) The same area as the tilted square with corners (5, 0), (10, 5), (5, 10), (0, 5), cut into 25
small squares whose sides are diagonals of grid squares; each has the area 2, and the big side is 5 sqrt(2).
"""
from mhb.figlib import FULL, figure, style

A = [(1, 0), (8, 1), (7, 8), (0, 7)]


def shoelace(p):
    return abs(sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))) / 2


assert shoelace(A) == 50 and 7 ** 2 + 1 ** 2 == 50
B = [(5, 0), (10, 5), (5, 10), (0, 5)]
assert shoelace(B) == 50
SMALL = [(5, 0), (6, 1), (5, 2), (4, 1)]
assert shoelace(SMALL) == 2 and 25 * shoelace(SMALL) == shoelace(B)


def grid(c, n):
    for k in range(n + 1):
        c.segment((k, 0), (k, n), color="muted!50", width=style.CONSTR)
        c.segment((0, k), (n, k), color="muted!50", width=style.CONSTR)


@figure("s15-surd-opening", size=(FULL, 2.7), panels=2, share=False, aspect="equal", alt="Left: a tilted square on a grid with corners at grid points; one side goes 7 right and 1 up, and the area is 50. Right: a diamond-shaped square on a 10 by 10 grid, cut into 25 small tilted squares; one small square is shaded.")
def opening(a, b):
    grid(a, 8)
    a.region(A, color="accent", k=0.85, edge="accent")
    a.segment((1, 0), (8, 0), color="ink", width=style.VECTOR, dash="dashed")
    a.segment((8, 0), (8, 1), color="ink", width=style.VECTOR, dash="dashed")
    a.label((4.5, 0), "7", pos="below", size="footnotesize")
    a.label((8, 0.5), "1", pos="right", size="footnotesize")
    a.label((4, 4), r"50", pos="center")
    a.caption = "a side of $\\sqrt{50}$"
    grid(b, 10)
    b.region(B, color="accent", k=0.9, edge="accent")
    for k in range(1, 5):
        p, q = (5 + k, k), (k, 5 + k)          # parallel to the side from (5, 0) to (0, 5)
        b.segment(p, q, color="accent", width=style.CONSTR)
        p, q = (5 - k, k), (10 - k, 5 + k)     # parallel to the side from (5, 0) to (10, 5)
        b.segment(p, q, color="accent", width=style.CONSTR)
    b.region(SMALL, color="accent", k=0.55, edge="accent")
    b.label((5, 1), "2", pos="center", size="scriptsize")
    b.label((7.5, 2.5), r"5\sqrt{2}", pos="below right", size="footnotesize")
    b.caption = "25 small squares of area 2"
