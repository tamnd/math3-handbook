"""S12, Chapter 9, fig:pyth-not-right. Squares on the sides of two triangles that have no right angle. (a) The
angle at C is acute: 10 + 16 = 26, more than 18. (b) The angle at C is obtuse: 5 + 16 = 21, less than 29.

Method: whole-number corners C = (0, 0), A = (4, 0) and B = (1, 3) or B = (-1, 2); the squares come from square_on,
outside the triangle. The code checks the three areas of each panel and the sign of the dot product at C (positive
for an acute angle, negative for an obtuse one).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import DARK, LIGHT, LINE, MID, centre, poly_area, square_on, tri  # noqa: E402

from mhb.figlib import figure  # noqa: E402

C, A = (0, 0), (4, 0)
CASES = [((1, 3), (10, 16, 18)), ((-1, 2), (5, 16, 29))]
for B, areas in CASES:
    got = (poly_area(square_on(C, B)), poly_area(square_on(A, C)), poly_area(square_on(B, A)))
    assert got == areas
dots = [float(np.dot(np.subtract(A, C), np.subtract(B, C))) for B, _ in CASES]
assert dots[0] > 0 > dots[1]


@figure("s12-pyth-not-right", size=(4.25, 2.3), panels=2, alt="Two triangles with squares on their three sides. In the first triangle the angle at C is acute, and the squares have the areas 10, 16 and 18. In the second the angle at C is obtuse, and the squares have the areas 5, 16 and 29.")
def not_right(p, q):
    for c, (B, (sa, sb, sc)) in zip((p, q), CASES):
        sq_a, sq_b, sq_c = square_on(C, B), square_on(A, C), square_on(B, A)
        for sq in (sq_a, sq_b):
            c.polygon([tuple(x) for x in sq], fill=MID, color="ink", width=LINE)
        c.polygon([tuple(x) for x in sq_c], fill=DARK, color="ink", width=LINE)
        tri(c, [C, A, B], fill=LIGHT)
        c.angle(C, A, B, r=8)
        c.label(tuple(centre(sq_a)), str(sa), halo=True)
        c.label(tuple(centre(sq_b)), str(sb), halo=True)
        c.label(tuple(centre(sq_c)), str(sc), halo=True)
        if c is p:
            c.point(C, "C", pos="above left", r=1.2)
        else:
            # the obtuse panel: put C in the middle of the gap between the 5 square and the 16 square
            c.point(C, r=1.2)
            c.label(C, "C", pos=240, gap=3)
