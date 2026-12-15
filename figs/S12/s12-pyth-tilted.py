"""S12, Chapter 9, fig:pyth-tilted. The area of a tilted square on squared paper. (a) The legs are 1 and 2, the
square around has the side 3, and the tilted square has the area 9 - 4 = 5. (b) The legs are 2 and 3, the square
around has the side 5, and the tilted square has the area 25 - 12 = 13.

Method: for legs a and b, the corners (a, 0), (a + b, a), (b, a + b), (0, b) give the tilted square; the code
checks with the shoelace sum that its area is (a + b)^2 - 2ab = a^2 + b^2 for both panels.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import DARK, LIGHT, LINE, centre, poly_area, tri  # noqa: E402

from mhb.figlib import figure  # noqa: E402

CASES = [(1, 2), (2, 3)]


def parts(a, b):
    s = a + b
    inner = [(a, 0), (s, a), (b, s), (0, b)]
    tris = [[(0, 0), (a, 0), (0, b)], [(s, 0), (s, a), (a, 0)], [(s, s), (b, s), (s, a)], [(0, s), (0, b), (b, s)]]
    return s, inner, tris


for a, b in CASES:
    s, inner, tris = parts(a, b)
    assert poly_area(inner) == s * s - 2 * a * b == a * a + b * b
    assert all(poly_area(t) == a * b / 2 for t in tris)


@figure("s12-pyth-tilted", size=(3.6, 1.9), panels=2, ratios=(3, 5), alt="Two drawings on squared paper. In the first, a tilted square sits in a square of side 3, with four right triangles with legs 1 and 2 in the corners; the tilted square has the area 5. In the second, a tilted square sits in a square of side 5, with four triangles with legs 2 and 3; its area is 13.")
def tilted(p, q):
    for c, (a, b) in zip((p, q), CASES):
        s, inner, tris = parts(a, b)
        for t in tris:
            tri(c, t, fill=LIGHT)
        c.polygon(inner, fill=DARK, color="ink", width=LINE)
        for k in range(1, s):
            c.segment((k, 0), (k, s), color="muted", width=0.3)
            c.segment((0, k), (s, k), color="muted", width=0.3)
        for t in tris + [inner]:
            c.polygon(t, color="ink", width=LINE)
        c.label(tuple(centre(inner)), str(a * a + b * b), halo=True)
