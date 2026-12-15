"""S4, Chapter 1, fig:s4-mil-pattern. The shapes come back: cube, column, slab for 1, 10 and 100; the same three
shapes, made of big cubes, for 1000, 10 000 and 100 000; and a cube again for 1 000 000. Each block is ten of the
block before it.

Method: block k (k = 0 to 6) is drawn with the shape k mod 3 (cube, column, slab) at the scale of its row
(1 small cube, 1 big cube of 1000, 1 giant cube of 1 000 000). The code checks that each value is 10 times the one
before and that the value of the block is the count of its cells times the value of one cell.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import box, tex, width  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

SHAPES = [(1, 1, 1), (1, 10, 1), (10, 10, 1)]           # cells across, up, deep
ROWS = [("ones", 1), ("thousands", 1000), ("millions", 1_000_000)]
US = [0.075, 0.13]           # the side of one cell in the row of ones and in the row of thousands
VALUES = [10 ** k for k in range(7)]
for k, v in enumerate(VALUES):
    nx, ny, nz = SHAPES[k % 3]
    assert v == nx * ny * nz * ROWS[k // 3][1]
assert all(VALUES[k + 1] == 10 * VALUES[k] for k in range(6))
XS = [0.0, 1.2, 2.9]
ROW_Y = [2.4, 0.0]


@figure("s4-mil-pattern", size=(FULL, 3.2), panels=2, ratios=(1.8, 1), share=False, alt="Two rows of base ten shapes. The top row is a small cube for 1, a column for 10 and a slab for 100. The next row has the same three shapes made of big cubes, for 1000, 10 000 and 100 000. A cube of big cubes is 1 000 000.")
def pattern(a, b):
    kid(a)
    kid(b)
    for k in range(6):
        nx, ny, nz = SHAPES[k % 3]
        u = US[k // 3]
        x, y = XS[k % 3], ROW_Y[k // 3]
        box(a, x, y, nx * u, ny * u, nz * u, cells=(nx, ny, nz), u=u)
        a.text((x + width(nx * u, nz * u) / 2, y - 0.3), f"${tex(VALUES[k])}$", pos="center", size="normalsize")
        if k % 3 < 2:
            xm = (x + width(nx * u, nz * u) + XS[k % 3 + 1]) / 2
            a.text((xm, y + 0.35), "$\\times 10$", pos="center", size="small", color="accent")
    a.text((-0.4, 2.4 + 0.4), "ones", pos="left", size="normalsize")
    a.text((-0.4, 0.75), "thousands", pos="left", size="normalsize")
    a.text((-0.4, 0.35), "(each cube 1000)", pos="left", size="small")
    a.caption = "the same three shapes"
    u = US[1]
    box(b, 0.0, 0.0, 10 * u, 10 * u, 10 * u, cells=(10, 10, 10), u=u)
    b.text((width(10 * u, 10 * u) / 2, -0.3), f"${tex(VALUES[6])}$", pos="center", size="normalsize")
    b.caption = "a million"
