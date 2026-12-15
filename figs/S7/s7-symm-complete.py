"""S7, Chapter 4, fig:symm-complete. Completing a picture on square paper. (a) Half a rocket is shaded on the left of
a line of symmetry. (b) Each shaded square is copied to the square that is as far from the line on the other side;
the copies are in the darker shade and the rocket is complete.

Method: the square (i, j) of the 8 by 6 grid goes to (7 - i, j) in the line x = 4; an assert checks that every copy
is on the right of the line and that the finished picture is its own mirror image.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, SHADE, cells, grid, kid, mirror  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

NX, NY, MID = 8, 6, 4
HALF = [(3, 5), (3, 4), (2, 4), (3, 3), (2, 3), (3, 2), (2, 2), (3, 1), (2, 1), (1, 1), (1, 0), (2, 0)]
COPY = [(NX - 1 - i, j) for i, j in HALF]
assert all(i < MID for i, _ in HALF) and all(i >= MID for i, _ in COPY)
WHOLE = set(HALF) | set(COPY)
assert {(NX - 1 - i, j) for i, j in WHOLE} == WHOLE
DX = 9.5                                            # the second grid starts here
CELL = 0.5


@figure("s7-symm-complete", size=(FULL, 1.75), alt="Two grids of 8 by 6 squares with a line of symmetry down the middle. In the first, half of a rocket is shaded on the left. In the second, the squares are copied across the line and the rocket is whole.")
def symm_complete(c):
    kid(c, "normalsize")
    for x0, done in ((0.0, False), (DX * CELL, True)):
        cells(c, HALF, at=(x0, 0), cell=CELL, fill=LIGHT)
        if done:
            cells(c, COPY, at=(x0, 0), cell=CELL, fill=SHADE)
        grid(c, x0, 0, NX, NY, cell=CELL)
        mirror(c, (x0 + MID * CELL, -0.25), (x0 + MID * CELL, NY * CELL + 0.25))
    c.text((MID * CELL, -0.55), "(a) half a rocket", size="normalsize")
    c.text(((DX + MID) * CELL, -0.55), "(b) the copy makes it whole", size="normalsize")
