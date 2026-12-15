"""S4, Chapter 4, fig:s4-tens4-array. 30 x 400 as a rectangle 30 by 400, cut into 3 rows and 4 columns of blocks of
10 by 100. Each block is 1000, and there are 3 x 4 = 12 blocks, so 30 x 400 = 12 000.

Method: the rectangle is drawn to scale across (400) and is stretched up (30) so that the blocks can be read; the
code checks 3 x 4 = 12 and 10 x 100 = 1000 and 12 x 1000 = 30 x 400.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_tens4 import FILL, LIGHT, LINE, THIN, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

ROWS, COLS = 3, 4
assert ROWS * COLS == 12 and 10 * 100 == 1000 and 12 * 1000 == 30 * 400 == 12_000
BW, BH = 1.05, 0.55


@figure("s4-tens4-array", size=(FULL * 0.85, 2.3), alt="A rectangle 400 long and 30 high, cut into 3 rows and 4 columns of blocks. Each block is 100 long and 10 high and holds 1000. There are 12 blocks, so the rectangle is 12 000.")
def array(c):
    kid(c)
    for i in range(ROWS):
        for j in range(COLS):
            x, y = j * BW, i * BH
            c.polygon([(x, y), (x + BW, y), (x + BW, y + BH), (x, y + BH)], color="ink", width=THIN,
                      fill=FILL if (i + j) % 2 == 0 else LIGHT)
            c.label((x + BW / 2, y + BH / 2), "1000", pos="center", size="small")
    c.polygon([(0, 0), (COLS * BW, 0), (COLS * BW, ROWS * BH), (0, ROWS * BH)], color="ink", width=LINE)
    for j in range(COLS):
        c.label(((j + 0.5) * BW, ROWS * BH), "100", pos="above", size="small", gap=1.5)
    for i in range(ROWS):
        c.label((0, (i + 0.5) * BH), "10", pos="left", size="small", gap=1.5)
    c.brace((0, ROWS * BH + 0.35), (COLS * BW, ROWS * BH + 0.35), "400", size="normalsize")
    c.brace((-0.45, 0), (-0.45, ROWS * BH), "30", size="normalsize")
    c.label((COLS * BW + 0.2, ROWS * BH / 2), f"12 \\times 1000 = {tex(12_000)}", pos="right", size="normalsize")
