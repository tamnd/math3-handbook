"""S7, Chapter 4, fig:symm-practice-complete. Two pictures to complete for the exercises. (a) A 6 by 5 grid with an
up and down line of symmetry; four shaded squares on the left. (b) A 5 by 5 grid with a line of symmetry from the
bottom left corner to the top right corner; four shaded squares below the line.

Method: the squares are listed as (i, j); the asserts check that every shaded square is on one side of its line.
The answers are in the solution of exr:symm-complete-grid.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import SHADE, cells, grid, kid, mirror  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A = [(2, 0), (2, 1), (1, 2), (0, 4)]
B = [(1, 0), (3, 0), (3, 2), (4, 3)]
assert all(i < 3 for i, _ in A) and all(i > j for i, j in B)
CELL = 0.5
BX = 8 * CELL


@figure("s7-symm-practice-complete", size=(WIDE, 1.65), alt="Two grids. The first is 6 by 5 with an up and down line of symmetry and four shaded squares on the left. The second is 5 by 5 with a line of symmetry from corner to corner and four shaded squares below the line.")
def symm_practice_complete(c):
    kid(c, "normalsize")
    cells(c, A, cell=CELL, fill=SHADE)
    grid(c, 0, 0, 6, 5, cell=CELL)
    mirror(c, (3 * CELL, -0.2), (3 * CELL, 5 * CELL + 0.2))
    cells(c, B, at=(BX, 0), cell=CELL, fill=SHADE)
    grid(c, BX, 0, 5, 5, cell=CELL)
    mirror(c, (BX - 0.2, -0.2), (BX + 5 * CELL + 0.2, 5 * CELL + 0.2))
    c.text((3 * CELL, -0.55), "(a)", size="normalsize")
    c.text((BX + 2.5 * CELL, -0.55), "(b)", size="normalsize")
