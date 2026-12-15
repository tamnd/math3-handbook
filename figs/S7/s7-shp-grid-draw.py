"""S7, Chapter 3, fig:shp-grid-draw. Drawing on square paper (Section 4). A trapezoid with a bottom side of 4 squares
and a top side of 2 squares, both level, so they are parallel. A parallelogram whose bottom and top sides are each 3
squares across, and whose two slanted sides each go 1 across and 2 up. A kite whose two lower sides each go 1 across
and 2 up or down, and whose two upper sides each go 1 across and 1 up or down.

Method: every corner is a corner of the squares; asserts check the parallel sides and the equal sides by counting.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, chevrons, is_parallel, kid, length, side, ticks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TRAP = [(1, 1), (5, 1), (4, 3), (2, 3)]
PARA = [(6, 1), (9, 1), (10, 3), (7, 3)]
KITE = [(12, 0), (13, 2), (12, 3), (11, 2)]
assert is_parallel(*side(TRAP, 0), *side(TRAP, 2)) and not is_parallel(*side(TRAP, 1), *side(TRAP, 3))
assert is_parallel(*side(PARA, 0), *side(PARA, 2)) and is_parallel(*side(PARA, 1), *side(PARA, 3))
assert length(*side(KITE, 0)) == length(*side(KITE, 3)) and length(*side(KITE, 1)) == length(*side(KITE, 2))
assert all(float(v).is_integer() for p in TRAP + PARA + KITE for v in p)


@figure("s7-shp-grid-draw", size=(FULL, 1.45), alt="Square paper, 14 squares across and 4 up, with three shapes whose corners sit on corners of the squares: a trapezoid, a parallelogram and a kite. Arrow heads mark the parallel sides and ticks mark the equal sides.")
def shp_grid_draw(c):
    kid(c, "normalsize")
    for i in range(15):
        c.segment((i, 0), (i, 4), color="muted", width=0.35)
    for j in range(5):
        c.segment((0, j), (14, j), color="muted", width=0.35)
    for pts in (TRAP, PARA, KITE):
        c.polygon(pts, fill=LIGHT, color="ink", width=LINE)
        for p in pts:
            c.point(p, r=1.5)
    chevrons(c, *side(TRAP, 0), s=0.15)
    chevrons(c, *side(TRAP, 2), s=0.15)
    for i, n in ((0, 1), (1, 2), (2, 1), (3, 2)):
        chevrons(c, *side(PARA, i), n=n, s=0.15)
    for i, n in ((0, 1), (1, 2), (2, 2), (3, 1)):
        ticks(c, *side(KITE, i), n=n, s=0.13)
