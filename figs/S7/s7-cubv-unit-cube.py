"""S7, Chapter 10, fig:cubv-unit-cube. Squares measure area and cubes measure volume. (a) A unit square with sides of
1 cm: its area is 1 square centimetre. (b) A unit cube with edges of 1 cm: its volume is 1 cubic centimetre.

Method: the square is the page square (0,0) to (1,1); the cube is s7_cubv.box(1, 1, 1). The asserts check that the
front face of the cube is the same unit square, so the two pictures match in size.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import FRONT, P, box, dim, faces, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SQ = [(0, 0), (1, 0), (1, 1), (0, 1)]
front, top, side = faces(0, 0, 0, 1, 1, 1)
assert front == [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
assert all(abs(p[0] - q[0]) < 1e-12 and abs(p[1] - q[1]) < 1e-12 for p, q in zip(front, SQ))


@figure("s7-cubv-unit-cube", size=(FULL * 0.6, 1.3), panels=2, share=True, alt="(a) A square with sides of 1 cm. Its area is 1 square centimetre. (b) A cube with edges of 1 cm. Its volume is 1 cubic centimetre.")
def cubv_unit_cube(a, b):
    kid(a)
    kid(b)
    a.polygon(SQ, fill=FRONT, width=0.9)
    dim(a, (0, 0), (1, 0), "1 cm", "below")
    dim(a, (0, 0), (0, 1), "1 cm", "left")
    a.caption = "1 cm$^2$"
    box(b, 1, 1, 1)
    dim(b, P(0, 0, 0), P(1, 0, 0), "1 cm", "below")
    dim(b, P(0, 0, 0), P(0, 0, 1), "1 cm", "left")
    dim(b, P(1, 0, 0), P(1, 1, 0), "1 cm", "below right")
    b.caption = "1 cm$^3$"
