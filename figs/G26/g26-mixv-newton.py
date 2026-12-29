"""G26, Chapter 6, fig:mixv-newton. Newton polygons of f1 = xy - 6 and f2 = xy + x + y - 11 and their sum.

The program checks that the sum of the segment [0, (1, 1)] and the unit square is the hexagon of area 3, that the
square and the two mixed cells tile it, and that 2 V = 3 - 0 - 1 = 2 is the number of zeros (2, 3) and (3, 2).
"""

from mhb.figlib import FULL, figure

SEG = [(0, 0), (1, 1)]
SQ = [(0, 0), (1, 0), (1, 1), (0, 1)]
HEX = [(0, 0), (1, 0), (2, 1), (2, 2), (1, 2), (0, 1)]
M1 = [(1, 0), (2, 1), (2, 2), (1, 1)]
M2 = [(0, 1), (1, 1), (2, 2), (1, 2)]


def area(pts):
    return abs(0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])))


assert {(p[0] + q[0], p[1] + q[1]) for p in SEG for q in SQ} >= set(HEX)
assert area(HEX) == 3 and area(M1) == 1 and area(M2) == 1 and area(SQ) + area(M1) + area(M2) == 3
zeros = [(x, 5 - x) for x in range(-20, 21) if x != 0 and 5 - x != 0 and x * (5 - x) == 6]
assert zeros == [(2, 3), (3, 2)]
assert all(x * y + x + y - 11 == 0 for x, y in zeros)
assert area(HEX) - 0 - area(SQ) == len(zeros)

ALT = ("Two panels. Left: on a grid, a segment from (0, 0) to (1, 1) with dots at its ends, and a unit square with dots "
       "at its four corners. Right: a hexagon with vertices (0, 0), (1, 0), (2, 1), (2, 2), (1, 2) and (0, 1), cut "
       "into the unit square and two slanted parallelograms, which are shaded as mixed cells.")


@figure("g26-mixv-newton", size=(FULL, 2.0), panels=2, share=False, ratios=(1.4, 1.0), alt=ALT)
def newtonfig(a, b):
    a.view(-0.4, 3.4, -0.4, 1.5)
    a.grid(-0.2, 3.2, -0.2, 1.3, step=1.0)
    a.segment(SEG[0], SEG[1], color="accent", width=1.2)
    a.points(SEG)
    sq = [(x + 2.0, y) for x, y in SQ]
    a.region(sq, color="muted", k=0.4, edge="ink")
    a.points(sq)
    a.label((0.5, 0.5), "P_1", pos="below right", size="footnotesize")
    a.label((2.5, 0.5), "P_2", pos="center", size="footnotesize")
    b.view(-0.4, 2.4, -0.4, 2.4)
    b.region(SQ, color="muted", k=0.4, edge="ink")
    b.region(M1, color="accent", k=0.5, edge="accent")
    b.region(M2, color="accent", k=0.5, edge="accent")
    b.polygon(HEX, color="ink", width=1.0)
    b.label((0.5, 0.5), "P_2", pos="center", size="footnotesize")
