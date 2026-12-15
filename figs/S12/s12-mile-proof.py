"""S12, milestone check, fig:s12-mile-proof. The proof of Pythagoras by moving four triangles, for the legs a = 3
and b = 4 (so c = 5). (a) The four right triangles in a square of side a + b leave a tilted square of side c in the
middle. (b) The same four triangles in a square of side a + b form two rectangles a by b, and leave a square of side
a and a square of side b.

Method: the corners come from a and b; the code checks that the pieces of each panel fill the big square exactly
(the areas add up to (a + b)^2), that the inner shape of (a) has four sides c and right angles, and that the two
left-over squares of (b) have the areas a^2 and b^2, so that a^2 + b^2 = c^2.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mile import LINE, SQ, TRI, poly_area, tri_area  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

a, b = 3.0, 4.0
s = a + b
c = float(np.hypot(a, b))
assert c == 5.0

# (a) the four triangles at the corners, and the tilted square of the corners P, Q, R, S
P, Q, R, S = (a, 0.0), (s, a), (b, s), (0.0, b)
tris_a = [[(0, 0), P, S], [(s, 0), Q, P], [(s, s), R, Q], [(0, s), S, R]]
inner = [P, Q, R, S]
assert all(abs(tri_area(*t) - a * b / 2) < 1e-9 for t in tris_a)
sides = [np.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(inner, inner[1:] + inner[:1])]
assert all(abs(d - c) < 1e-9 for d in sides)
v1, v2 = np.subtract(Q, P), np.subtract(S, P)
assert abs(np.dot(v1, v2)) < 1e-9
assert abs(sum(tri_area(*t) for t in tris_a) + poly_area(inner) - s * s) < 1e-9

# (b) two rectangles a by b cut along a diagonal, a square a by a at the bottom left and b by b at the top right
tris_b = [[(a, 0), (s, 0), (s, a)], [(a, 0), (s, a), (a, a)], [(0, a), (a, a), (a, s)], [(0, a), (a, s), (0, s)]]
sq_a = [(0, 0), (a, 0), (a, a), (0, a)]
sq_b = [(a, a), (s, a), (s, s), (a, s)]
assert all(abs(tri_area(*t) - a * b / 2) < 1e-9 for t in tris_b)
assert abs(sum(tri_area(*t) for t in tris_b) + poly_area(sq_a) + poly_area(sq_b) - s * s) < 1e-9
assert abs(poly_area(sq_a) + poly_area(sq_b) - poly_area(inner)) < 1e-9


@figure("s12-mile-proof", size=(WIDE, 2.6), panels=2, alt="Two equal squares of side a plus b. In the first, four right triangles sit in the corners and leave a tilted square of side c. In the second, the same four triangles form two rectangles and leave a square of side a and a square of side b.")
def mile_proof(p, q):
    for t in tris_a:
        p.polygon(t, fill=TRI, color="ink", width=LINE)
    p.polygon(inner, fill=SQ, color="ink", width=LINE)
    p.label((a / 2, 0), "a", pos="below")
    p.label(((a + s) / 2, 0), "b", pos="below")
    p.label(((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2), "c", pos="above left")
    p.label((s / 2, s / 2), "c^2")
    for t in tris_b:
        q.polygon(t, fill=TRI, color="ink", width=LINE)
    q.polygon(sq_a, fill=SQ, color="ink", width=LINE)
    q.polygon(sq_b, fill=SQ, color="ink", width=LINE)
    q.label((a / 2, 0), "a", pos="below")
    q.label(((a + s) / 2, 0), "b", pos="below")
    q.label((a / 2, a / 2), "a^2")
    q.label(((a + s) / 2, (a + s) / 2), "b^2")
