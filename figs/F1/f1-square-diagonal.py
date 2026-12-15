"""F1, Chapter 3, fig:pf-square-diagonal. The unit square, its diagonal d, and the square on the diagonal of area 2.

The square on the diagonal is made of four halves of the unit square, so its area is 2 and d squared is 2. The program
checks the area of the tilted square with the shoelace formula.
"""

from mhb.figlib import WIDE, figure, tint

U = [(0, 0), (1, 0), (1, 1), (0, 1)]
T = [(0, 0), (1, 1), (0, 2), (-1, 1)]   # the square on the diagonal from (0,0) to (1,1)


def area(pts):
    n = len(pts)
    return abs(sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))) / 2


assert area(U) == 1 and area(T) == 2

ALT = ("Left: a unit square with sides 1 and its diagonal d. Right: the same square with a tilted square drawn on the "
       "diagonal. The tilted square is cut into four right triangles, each half of a unit square, so its area is 2.")

S = 1.1


def sc(pts, dx=0.0):
    return [(dx + S * x, S * y) for x, y in pts]


@figure("f1-square-diagonal", size=(WIDE, 1.9), panels=2, alt=ALT)
def diag(a, b):
    a.polygon(sc(U), color="ink", width=0.7, fill=tint("muted", 0.9))
    a.segment((0, 0), (S, S), color="accent", width=1.1)
    a.label((S / 2, -0.05), "1", pos="below", size="footnotesize")
    a.label((S + 0.05, S / 2), "1", pos="right", size="footnotesize")
    a.label((S / 2 - 0.05, S / 2 + 0.05), "d", pos="above left", size="footnotesize", color="accent")
    a.caption = r"$d^2 = 1^2 + 1^2 = 2$"
    b.polygon(sc(T), color="accent", width=0.9, fill=tint("accent", 0.88))
    b.polygon(sc(U), color="ink", width=0.7)
    for p, q in (((0, 0), (0, 2)), ((-1, 1), (1, 1))):
        b.segment((S * p[0], S * p[1]), (S * q[0], S * q[1]), color="muted", width=0.5, dash="dashed")
    b.caption = r"four halves: area $2 = d^2$"
