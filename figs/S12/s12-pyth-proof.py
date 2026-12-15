"""S12, Chapter 9, fig:pyth-proof. The proof by moving four triangles, for the legs a = 1.6 and b = 3. (a) Four
copies of the right triangle in a square of side a + b leave a tilted shape of side c in the middle. (b) The same
four triangles in a square of side a + b form two rectangles a by b, and leave a square of side a and a square of
side b.

Method: the corners come from a and b, with values that are not a known triple, so that the picture shows a general
case. The code checks that the pieces of each panel fill the big square (the areas add up to (a + b)^2), that the
inner shape of (a) has four sides c and right angles, and that a^2 + b^2 = c^2 within rounding.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, LINE, MID, centre, dist2, poly_area, tri  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

a, b = 1.6, 3.0
s = a + b
P, Q, R, S = (a, 0.0), (s, a), (b, s), (0.0, b)
inner = [P, Q, R, S]
tris_a = [[(0, 0), P, S], [(s, 0), Q, P], [(s, s), R, Q], [(0, s), S, R]]
tris_b = [[(a, 0), (s, 0), (s, a)], [(a, 0), (s, a), (a, a)], [(0, a), (a, a), (a, s)], [(0, a), (a, s), (0, s)]]
sq_a = [(0, 0), (a, 0), (a, a), (0, a)]
sq_b = [(a, a), (s, a), (s, s), (a, s)]
c2 = dist2(P, Q)
assert all(abs(dist2(u, v) - c2) < 1e-9 for u, v in zip(inner, inner[1:] + inner[:1]))
for i in range(4):
    u = np.subtract(inner[i - 1], inner[i])
    v = np.subtract(inner[(i + 1) % 4], inner[i])
    assert abs(u @ v) < 1e-9
for t in tris_a + tris_b:
    assert abs(poly_area(t) - a * b / 2) < 1e-9
assert abs(sum(map(poly_area, tris_a)) + poly_area(inner) - s * s) < 1e-9
assert abs(sum(map(poly_area, tris_b)) + poly_area(sq_a) + poly_area(sq_b) - s * s) < 1e-9
assert abs(a * a + b * b - c2) < 1e-9


@figure("s12-pyth-proof", size=(WIDE, 2.3), panels=2, alt="Two equal squares of side a plus b. In the first, four right triangles sit in the corners and leave a tilted square of side c, with the area c squared. In the second, the same four triangles form two rectangles a by b, and leave a square a by a and a square b by b.")
def proof(p, q):
    for t in tris_a:
        tri(p, t, fill=LIGHT)
    p.polygon(inner, fill=MID, color="ink", width=LINE)
    p.label((a / 2, 0), "a", pos="below")
    p.label(((a + s) / 2, 0), "b", pos="below")
    p.label((0, b + a / 2), "a", pos="left")
    p.label((0, b / 2), "b", pos="left")
    p.label(((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2), "c", pos="above left")
    p.label(tuple(centre(inner)), "c^2")
    for t in tris_b:
        tri(q, t, fill=LIGHT)
    q.polygon(sq_a, fill=MID, color="ink", width=LINE)
    q.polygon(sq_b, fill=MID, color="ink", width=LINE)
    q.label((a / 2, 0), "a", pos="below")
    q.label(((a + s) / 2, 0), "b", pos="below")
    q.label((0, a / 2), "a", pos="left")
    q.label((0, a + b / 2), "b", pos="left")
    q.label((a / 2, a / 2), "a^2")
    q.label(((a + s) / 2, (a + s) / 2), "b^2")
