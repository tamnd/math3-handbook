"""S7, Chapter 5, fig:perim-game. The game "Twelve sticks": four shapes on square paper, each with a fence of 12
matchsticks of 1 unit. (a) 3 by 3, 9 squares inside. (b) 4 by 2, 8 squares. (c) 3 by 3 with a corner square out,
8 squares. (d) A cross, 5 squares. The perimeter is 12 each time, but the number of squares inside changes.

Method: each shape is a set of cells; boundary() finds the unit edges, and asserts check 12 sticks and the count of
squares for each shape.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import PALE, cells_of, fill_cells, grid, kid, sticks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SHAPES = [
    cells_of(0, 0, 3, 3),
    cells_of(0, 0, 4, 2),
    [p for p in cells_of(0, 0, 3, 3) if p != (2, 2)],
    [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],
]
INSIDE = [9, 8, 8, 5]
assert [len(s) for s in SHAPES] == INSIDE


@figure("s7-perim-game", size=(FULL, 1.4), panels=4, ratios=(1, 1.3, 1, 1), share=True, alt="Four shapes, each fenced by 12 matchsticks: a 3 by 3 square with 9 squares inside, a 4 by 2 rectangle with 8 squares, a 3 by 3 square with a corner missing with 8 squares, and a cross with 5 squares.")
def game(a, b, c, d):
    for cv, cells, n in zip((a, b, c, d), SHAPES, INSIDE):
        kid(cv, "normalsize")
        w = max(x for x, _ in cells) + 1
        grid(cv, -1, -1, w + 2, 5, color="light", width=0.3)
        fill_cells(cv, cells, fill=PALE, color="light")
        assert sticks(cv, cells) == 12
        cv.caption = f"{n} squares"
