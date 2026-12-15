"""S12, Chapter 9, fig:pyth-grid. A right triangle with the legs 4 and 3 on squared paper, and the square on each
of its three sides. The square on the hypotenuse is tilted; the dashed square of side 7 around it gives its area.

Method: the corners are whole points of the grid, C = (0, 0), A = (4, 0), B = (0, 3), and each square comes from
square_on, outside the triangle. The code checks the areas 16, 9 and 25 with the shoelace sum, and checks that the
tilted square is the dashed square of area 49 less four triangles of area 6.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import DARK, LIGHT, LINE, MID, centre, poly_area, square_on, tri  # noqa: E402

from mhb.figlib import figure  # noqa: E402

C, A, B = (0, 0), (4, 0), (0, 3)
sq_b = square_on(A, C)
sq_a = square_on(C, B)
sq_c = square_on(B, A)
assert (poly_area(sq_b), poly_area(sq_a), poly_area(sq_c)) == (16, 9, 25)
box = [(0, 0), (7, 0), (7, 7), (0, 7)]
xs = [p[0] for p in sq_c]
ys = [p[1] for p in sq_c]
assert (min(xs), max(xs), min(ys), max(ys)) == (0, 7, 0, 7)
assert poly_area(box) - 4 * 6 == poly_area(sq_c)


@figure("s12-pyth-grid", size=(3.0, 3.2), alt="Squared paper with a right triangle whose legs are 4 squares and 3 squares long. A square of 16 small squares is drawn on the bottom leg, a square of 9 on the left leg, and a tilted square of 25 on the hypotenuse. A dashed square of side 7 surrounds the tilted square.")
def grid(c):
    c.grid(-3, 7, -4, 7, step=1.0)
    c.polygon(box, color="muted", width=LINE, dash="dashed")
    c.polygon([tuple(p) for p in sq_b], fill=MID, color="ink", width=LINE)
    c.polygon([tuple(p) for p in sq_a], fill=MID, color="ink", width=LINE)
    c.polygon([tuple(p) for p in sq_c], fill=DARK, color="ink", width=LINE)
    tri(c, [C, A, B], fill=LIGHT)
    c.right_angle(C, A, B)
    c.label(tuple(centre(sq_b)), "16", halo=True)
    c.label(tuple(centre(sq_a)), "9", halo=True)
    c.label(tuple(centre(sq_c)), "25", halo=True)
    c.point(C, "C", pos="below left", r=1.2)
    c.point(A, "A", pos="below right", r=1.2)
    c.point(B, "B", pos="above left", r=1.2)
