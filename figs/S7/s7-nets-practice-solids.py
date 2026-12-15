"""S7, Chapter 11, fig:nets-practice-solids. Three solids for exr:nets-solids-area. (a) A triangular prism 10 cm long whose
ends are right triangles with sides of 3, 4 and 5 cm. (b) A square pyramid with a bottom of 10 cm by 10 cm and
triangles 12 cm high. (c) A prism 2 cm deep whose ends are L shapes: a rectangle 6 cm by 4 cm with a corner 3 cm by
2 cm taken away.

Method: s7_nets builds the solids; (c) is not convex, so solid() gets its normals from prism_normals(). The asserts
check the answers of exr:nets-solids-area: 2 x 6 + 10 x 12 = 132, 100 + 4 x 60 = 340, and 2 x 18 + 2 x 20 = 76, where 18 is
the area and 20 the perimeter of the L.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, MID, SHADE, counts, kid, prism, prism_normals, proj, pyramid, solid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TRI = [(0, 0), (4, 0), (0, 3)]
A = prism(TRI, 10)
assert counts(*A) == (5, 6, 9)
assert math.dist(TRI[1], TRI[2]) == 5 and 2 * (3 * 4 / 2) + 10 * (3 + 4 + 5) == 132

B = pyramid([(0, 0), (10, 0), (10, 10), (0, 10)], (5, math.sqrt(12 * 12 - 5 * 5), 5))
assert math.isclose(math.dist(B[0][4], (5, 0, 0)), 12) and 100 + 4 * (10 * 12 / 2) == 340

L = [(0, 0), (6, 0), (6, 2), (3, 2), (3, 4), (0, 4)]
C = prism(L, 2)
LA = sum(L[i][0] * L[(i + 1) % 6][1] - L[(i + 1) % 6][0] * L[i][1] for i in range(6)) / 2
LP = sum(math.dist(L[i], L[(i + 1) % 6]) for i in range(6))
assert (LA, LP) == (18, 20) and 2 * LA + 2 * LP == 76 and counts(*C) == (8, 12, 18)


@figure("s7-nets-practice-solids", size=(FULL, 1.6), panels=3, ratios=(6.5, 7, 7.5), share=False, alt="(a) A triangular prism with right triangles at its ends. (b) A square pyramid. (c) A prism with L-shaped ends.")
def nets_practice_solids(a, b, c):
    for p in (a, b, c):
        kid(p)
    solid(a, *A, fills=[SHADE, SHADE, LIGHT, MID, LIGHT])
    a.text(proj((2, 0, 0)), "4 cm", pos="below", size="small")
    a.text(proj((0, 1.5, 0)), "3 cm", pos="left", size="small")
    a.text(proj((4, 0, 5)), "10 cm", pos="below right", size="small")
    solid(b, *B, fills=[MID, SHADE, LIGHT, LIGHT, LIGHT])
    b.text(proj((5, 0, 0)), "10 cm", pos="below", size="small")
    solid(c, *C, fills=[SHADE, SHADE, MID, LIGHT, MID, LIGHT, MID, LIGHT], normals=prism_normals(L))
    c.text(proj((3, 0, 0)), "6 cm", pos="below", size="small")
    c.text(proj((0, 2, 0)), "4 cm", pos="left", size="small")
    c.text(proj((6, 0, 1)), "2 cm", pos="below right", size="small")
