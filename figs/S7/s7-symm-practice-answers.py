"""S7, Chapter 4, the figure without a label in the solution of exr:symm-complete-grid. The answers to fig:symm-practice-complete: each shaded square with its
mirror square (lighter) on the other side of the line. In (a) the square (i, j) goes to (5 - i, j); in (b) it goes
to (j, i).

Method: the same square lists as in fig:symm-practice-complete; the asserts check that each finished picture is its
own mirror image.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, SHADE, cells, grid, kid, mirror  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A = [(2, 0), (2, 1), (1, 2), (0, 4)]
B = [(1, 0), (3, 0), (3, 2), (4, 3)]
A2 = [(5 - i, j) for i, j in A]
B2 = [(j, i) for i, j in B]
assert {(5 - i, j) for i, j in A + A2} == set(A + A2)
assert {(j, i) for i, j in B + B2} == set(B + B2)
CELL = 0.5
BX = 8 * CELL


@figure("s7-symm-practice-answers", size=(WIDE, 1.65), alt="The two grids of the practice pictures, now finished: each shaded square has a lighter mirror square on the other side of the line.")
def symm_practice_answers(c):
    kid(c, "normalsize")
    cells(c, A, cell=CELL, fill=SHADE)
    cells(c, A2, cell=CELL, fill=LIGHT)
    grid(c, 0, 0, 6, 5, cell=CELL)
    mirror(c, (3 * CELL, -0.2), (3 * CELL, 5 * CELL + 0.2))
    cells(c, B, at=(BX, 0), cell=CELL, fill=SHADE)
    cells(c, B2, at=(BX, 0), cell=CELL, fill=LIGHT)
    grid(c, BX, 0, 5, 5, cell=CELL)
    mirror(c, (BX - 0.2, -0.2), (BX + 5 * CELL + 0.2, 5 * CELL + 0.2))
    c.text((3 * CELL, -0.55), "(a)", size="normalsize")
    c.text((BX + 2.5 * CELL, -0.55), "(b)", size="normalsize")
