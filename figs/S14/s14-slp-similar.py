"""S14, Chapter 2, fig:slp-similar. Two slope triangles on the line y = 1/2 x + 1: from A = (-2, 0) to B = (0, 1),
run 2 and rise 1, and from C = (2, 2) to D = (8, 5), run 6 and rise 3. The angles at A and C are marked equal."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane, slope_triangle

M, B = Fraction(1, 2), 1
BOX = (-3, 9, -1, 6)


@figure("s14-slp-similar", size=(FULL * 0.75, 2.5), alt="A line through A = (-2, 0), B = (0, 1), C = (2, 2) and D = (8, 5) on a grid. A small tinted triangle from A to B has the run 2 and the rise 1, with its right angle at E. A large tinted triangle from C to D has the run 6 and the rise 3, with its right angle at F. The angles at A and at C between the horizontal leg and the line carry the same mark.")
def similar(c):
    P = plane(c, *BOX, ux=0.32, numbers=False)
    line(c, P, M, B, BOX)
    a, b, cc, d = (-2, 0), (0, 1), (2, 2), (8, 5)
    s1 = slope_triangle(c, P, a, b)
    s2 = slope_triangle(c, P, cc, d)
    assert s1 == s2 == M
    for p, name in ((a, "A"), (b, "B"), (cc, "C"), (d, "D")):
        dot(c, P, p, check=(M, B), r=2.0)
        c.label(P(p), name, pos="above left", size="small", gap=4)
    for p, name in (((0, 0), "E"), ((8, 2), "F")):
        c.label(P(p), name, pos="below right", size="small", gap=2)
    c.angle(P(a), P((0, 0)), P(b), r=16, color="accent", fill=True)
    c.angle(P(cc), P((8, 2)), P(d), r=16, color="accent", fill=True)
