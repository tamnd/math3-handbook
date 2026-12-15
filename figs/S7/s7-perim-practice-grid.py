"""S7, Chapter 5, fig:perim-practice-grid. Three shapes on square paper with squares of 1 cm, for the exercises.
P: a T shape (a row of 5 squares on a stem of 3), perimeter 18 cm. Q: a staircase of 1 + 2 + 3 + 4 squares,
perimeter 16 cm. R: a rectangle 5 by 3 with a gap 1 square wide and 2 squares down, cut from the middle of the top,
perimeter 20 cm.

Method: each shape is a set of cells; boundary() counts the unit edges, and asserts check 18, 16 and 20 and the
number of squares (8, 10 and 13).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, boundary, fill_cells, grid, kid, outline_cells  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

P = [(x, 3) for x in range(5)] + [(2, y) for y in range(3)]
Q = [(x, y) for y in range(4) for x in range(4 - y)]
R = [(x, y) for x in range(5) for y in range(3) if not (x == 2 and y >= 1)]
assert [len(boundary(s)) for s in (P, Q, R)] == [18, 16, 20]
assert [len(s) for s in (P, Q, R)] == [8, 10, 13]


@figure("s7-perim-practice-grid", size=(FULL, 1.6), panels=3, share=True, alt="Three shapes on square paper: a T shape, a staircase of 4 steps and a rectangle 5 by 3 with a gap cut from the middle of the top side.")
def practice_grid(a, b, c):
    for cv, cells, name in ((a, P, "P"), (b, Q, "Q"), (c, R, "R")):
        kid(cv, "normalsize")
        grid(cv, -1, -1, 7, 6, color="light", width=0.3)
        fill_cells(cv, cells, fill=LIGHT)
        outline_cells(cv, cells, width=1.4)
        cv.caption = name
