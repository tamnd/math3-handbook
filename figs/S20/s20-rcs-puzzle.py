"""S20, Chapter 7, fig:rcs-puzzle (04-rcs-patterns.md).

Left: the 8 x 8 square. The top 8 x 3 part is cut by a diagonal into two right triangles with legs 8 and 3. The bottom
8 x 5 part is cut by the segment from (5,0) to (3,5) into two right trapezoids with parallel sides 5 and 3 and height
5. Right: the pieces in the 13 x 5 rectangle. The lower pieces lie under the broken line (0,5)-(5,3)-(13,0), and the
upper pieces lie over the broken line (0,5)-(8,2)-(13,0). Between the two lines is a thin gap. The code computes the
areas: 64 for the square, 65 for the rectangle and 1 for the gap.
"""
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def area(pts):
    return abs(sum(Fr(x0) * y1 - Fr(x1) * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))) / 2


SQ = [
    [(0, 5), (8, 5), (0, 8)],                 # triangle
    [(8, 5), (8, 8), (0, 8)],                 # triangle
    [(0, 0), (5, 0), (3, 5), (0, 5)],         # trapezoid
    [(5, 0), (8, 0), (8, 5), (3, 5)],         # trapezoid
]
RE = [
    [(5, 0), (13, 0), (5, 3)],                # triangle
    [(8, 5), (0, 5), (8, 2)],                 # triangle
    [(0, 0), (5, 0), (5, 3), (0, 5)],         # trapezoid
    [(13, 5), (8, 5), (8, 2), (13, 0)],       # trapezoid
]
GAP = [(0, 5), (5, 3), (13, 0), (8, 2)]
assert sum(area(p) for p in SQ) == 64
assert sum(area(p) for p in RE) == 64 and area(GAP) == 1 and 13 * 5 == 65
assert [sorted(map(area, SQ))] == [sorted(map(area, RE))]
assert Fr(3, 8) != Fr(2, 5)
K = [0.75, 0.75, 0.55, 0.55]


@figure("s20-rcs-puzzle", size=(FULL * 0.9, 1.9), panels=2, ratios=(8, 13), alt="Left: a square of 8 by 8, cut into two long thin triangles at the top and two trapezoids at the bottom. Right: the same four pieces in a rectangle of 13 by 5. The long edges of the pieces seem to form the diagonal of the rectangle, but there is a thin dark gap along it, with the shape of a long narrow parallelogram.")
def puzzle(a, b):
    for pts, k in zip(SQ, K):
        a.region(pts, color="accent", k=k, edge="ink", width=0.6)
    for pts, k in zip(RE, K):
        b.region(pts, color="accent", k=k, edge="ink", width=0.6)
    b.region(GAP, color="accent", k=0.0, edge="accent", width=0.4)
    a.brace((0, 8.3), (8, 8.3), "8", size="footnotesize")
    a.brace((8.3, 8), (8.3, 0), "8", size="footnotesize")
    b.brace((0, 5.3), (13, 5.3), "13", size="footnotesize")
    b.brace((13.3, 5), (13.3, 0), "5", size="footnotesize")
    a.caption = "area 64"
    b.caption = "area 65"
