"""S7, Chapter 7, fig:cutm-grid-surround. Shapes on square paper with no side along the lines: put a rectangle round
the shape and take away the right triangles in its corners. (a) The triangle (0,1), (4,0), (3,4) in a 4 by 4 square:
16 - 2 - 2 - 4.5 = 7.5 squares. (b) The quadrilateral (1,0), (5,1), (4,4), (0,3) in a 5 by 4 rectangle:
20 - 2 - 1.5 - 2 - 1.5 = 13 squares.

Method: the corner triangles are right triangles with sides along the grid; the asserts check their areas against the
shoelace area of the shape.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import PALE, SHADE, area, dist, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

S1 = [(0, 1), (4, 0), (3, 4)]
C1 = [[(0, 0), (4, 0), (0, 1)], [(4, 0), (4, 4), (3, 4)], [(3, 4), (0, 4), (0, 1)]]
assert [area(t) for t in C1] == [2, 2, 4.5]
assert 16 - sum(area(t) for t in C1) == area(S1) == 7.5
S2 = [(1, 0), (5, 1), (4, 4), (0, 3)]
C2 = [[(1, 0), (5, 0), (5, 1)], [(5, 1), (5, 4), (4, 4)], [(4, 4), (0, 4), (0, 3)], [(0, 3), (0, 0), (1, 0)]]
assert [area(t) for t in C2] == [2, 1.5, 2, 1.5]
assert 20 - sum(area(t) for t in C2) == area(S2) == 13


def incentre(t):
    """The centre of the circle inside the triangle t: the roomiest place for its label."""
    (a, b, c) = t
    la, lb, lc = dist(b, c), dist(c, a), dist(a, b)
    s = la + lb + lc
    return ((la * a[0] + lb * b[0] + lc * c[0]) / s, (la * a[1] + lb * b[1] + lc * c[1]) / s)


def fmt(x):
    return str(int(x)) if x == int(x) else str(x)


@figure("s7-cutm-grid-surround", size=(FULL, 2.0), panels=2, share=True, alt="Two shapes on square paper, each inside a dashed rectangle. (a) A slanted triangle inside a square 4 by 4. The three pale corner triangles have areas 2, 2 and 4.5. (b) A slanted quadrilateral inside a rectangle 5 by 4. The four pale corner triangles have areas 2, 1.5, 2 and 1.5.")
def cutm_grid_surround(a, b):
    for k, s, cs, w in ((a, S1, C1, 4), (b, S2, C2, 5)):
        kid(k)
        k.grid(-0.5, w + 0.5, -0.5, 4.5, step=1)
        for t in cs:
            k.polygon(t, fill=PALE, color=None)
            k.text(incentre(t), fmt(area(t)), size="small")
        k.polygon(rect(0, 0, w, 4), fill=None, width=0.6, dash="dashed")
        k.polygon(s, fill=SHADE, width=1.0)
    a.caption = "16 - 8.5 = 7.5"
    b.caption = "20 - 7 = 13"
