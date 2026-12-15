"""S4, Chapter 1, fig:s4-mil-ten-thousand. Big cubes make bigger blocks in the same way that small cubes do:
(a) ten big cubes in a column make ten thousand; (b) ten such columns side by side make a hundred thousand.

Method: a big cube is drawn as one cell of side B; the column is 1 x 10 x 1 cells and the slab 10 x 10 x 1 cells.
The code counts the cells and checks 10 x 1000 = 10 000 and 10 x 10 000 = 100 000.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import box, tex, width  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

B = 0.2
COLUMN = 1 * 10 * 1
SLAB = 10 * 10 * 1
assert COLUMN * 1000 == 10_000 and SLAB * 1000 == 100_000 == 10 * 10_000


@figure("s4-mil-ten-thousand", size=(FULL * 0.8, 2.5), panels=2, ratios=(1, 2.4), share=True, alt="Ten big cubes in a column make ten thousand. Ten such columns side by side make a hundred thousand.")
def ten_thousand(a, b):
    kid(a)
    kid(b)
    box(a, 0.0, 0.0, B, 10 * B, B, cells=(1, 10, 1), u=B)
    a.text((width(B, B) / 2, 10 * B + 0.4), f"${tex(10 * 1000)}$", pos="center", size="normalsize")
    a.caption = "10 thousands"
    box(b, 0.0, 0.0, 10 * B, 10 * B, B, cells=(10, 10, 1), u=B)
    b.text((width(10 * B, B) / 2, 10 * B + 0.4), f"${tex(100 * 1000)}$", pos="center", size="normalsize")
    b.caption = "100 thousands"
