"""S4, Chapter 5, fig:s4-lmul-grid-six. The grid for 128 x 34, not to scale: 128 is cut into 100, 20 and 8, and 34
into 30 and 4. The row of 30 holds 3000 + 600 + 240 = 3840, the row of 4 holds 400 + 80 + 32 = 512, and 3840 + 512 =
4352.

Method: area([100, 20, 8], [30, 4]) writes the six products; the program adds each row and checks the rows against
partials(128, 34) = [512, 3840].
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import area, check, partials  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

COLS, ROWS = [100, 20, 8], [30, 4]
SUMS = [sum(k * r for k in COLS) for r in ROWS]
check("row sums", SUMS, [3840, 512])
check("long rows", partials(128, 34), [512, 3840])
check("128 x 34", sum(SUMS), 4352)


@figure("s4-lmul-grid-six", size=(FULL, 2.3), alt="A grid for 128 times 34 with six parts. The row of 30 holds 3000, 600 and 240, which make 3840. The row of 4 holds 400, 80 and 32, which make 512. The product is 3840 + 512 = 4352.")
def grid_six(c):
    kid(c)
    g = area(c, COLS, ROWS, [2.6, 1.5, 1.1], [1.4, 0.8])
    xr = g["xe"][-1] + 0.3
    for i, s in enumerate(SUMS):
        c.label((xr, (g["ye"][i] + g["ye"][i + 1]) / 2), f"= {s}", pos="right")
    c.label((g["xe"][-1] / 2, g["ye"][-1] - 0.5), f"{SUMS[0]} + {SUMS[1]} = {sum(SUMS)}", pos="center")
