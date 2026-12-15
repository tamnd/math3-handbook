"""S4, Chapter 5, fig:s4-lmul-rect. A rectangle of 24 by 15 squares on squared paper, cut after 20 squares across
and after 10 squares down. The four parts hold 20 x 10 = 200, 4 x 10 = 40, 20 x 5 = 100 and 4 x 5 = 20 squares.

Method: squared(24, 15, cut_x=(20,), cut_y=(10,)) draws each square; the program counts the squares of each part from
the cuts and checks that the four parts make 24 x 15 = 360.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import check, squared  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

W, H, CX, CY = 24, 15, 20, 10
PARTS = [[CX * CY, (W - CX) * CY], [CX * (H - CY), (W - CX) * (H - CY)]]
check("parts", PARTS, [[200, 40], [100, 20]])
check("24 x 15", sum(map(sum, PARTS)), 360)


@figure("s4-lmul-rect", size=(WIDE, 2.6), alt="A rectangle of 24 by 15 small squares, cut into four parts: 20 by 10 is 200 squares, 4 by 10 is 40, 20 by 5 is 100 and 4 by 5 is 20. Together they make 360.")
def rect(c):
    kid(c)
    u = 0.2
    xe, ye = squared(c, W, H, u=u, cut_x=(CX,), cut_y=(CY,))
    for j, t in enumerate(("20", "4")):
        c.label(((xe[j] + xe[j + 1]) / 2, H * u + 0.3), t, pos="center")
    for i, t in enumerate(("10", "5")):
        c.label((-0.35, (ye[i] + ye[i + 1]) / 2), t, pos="center")
    for i in range(2):
        for j in range(2):
            c.label(((xe[j] + xe[j + 1]) / 2, (ye[i] + ye[i + 1]) / 2), str(PARTS[i][j]), pos="center",
                    size="Large", halo=True)
