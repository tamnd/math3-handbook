"""S12, Chapter 11, fig:cyl-pool. A swimming pool 25 m long and 10 m wide. The water depth is 1 m at one end and 3 m
at the other, and the bottom slopes evenly. The water is a prism that lies on its side: its base is the
trapezium at the side of the pool, and its height is the width, 10 m.

Method: the water is s12kit_cyl.prism() with the trapezium (0, 0), (25, 0), (25, -3), (0, -1) in the plane y = 0 and
the slide (0, 10, 0), drawn at the scale of 1 to 5 across and with the depths drawn twice as large, so that the
slope shows. The labels give the true lengths. The code checks the area 50 square metres and the volume 500 cubic
metres.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import dim, poly_area, prism, proj  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TRUE = [(0, 0, 0), (25, 0, 0), (25, 0, -3), (0, 0, -1)]
assert abs(poly_area(TRUE) - 50) < 1e-12 and abs(poly_area(TRUE) * 10 - 500) < 1e-12
SX, SZ = 0.2, 0.4
END = [(x * SX, y, z * SZ) for x, y, z in TRUE]
WIDTH = (0, 10 * SX, 0)


@figure("s12-cyl-pool", size=(WIDE, 1.5), alt="The water of a swimming pool, drawn as a solid. It is 25 metres long and 10 metres wide. The front side is a trapezium: the water depth is 1 metre at the left end and 3 metres at the right end.")
def pool(c):
    prism(c, END, WIDTH)
    dim(c, END[0], END[1], "25 m", pos="below")
    c.text(proj((END[1][0], WIDTH[1] * 0.5, 0)) + (0.45, -0.05), "10 m", pos="right")
    dim(c, END[0], END[3], "1 m", pos="left")
    dim(c, END[1], END[2], "3 m", pos="left")
