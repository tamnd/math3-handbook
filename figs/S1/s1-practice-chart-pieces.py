"""S1, Chapter 9, fig:practice-chart-pieces. Four pieces of a hundred chart, (a) to (d), each with some numbers missing.

Method: each piece is a set of cells around a centre number; a cell's number is the centre plus 1 to the right, minus 1 to the left, minus 10 up and plus 10 down; the hidden cells are chosen in the code.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

CELL = 0.75
PIECES = [(45, [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)], {(0, 0), (1, 0)}),
          (28, [(0, 0), (1, 0), (0, 1), (1, 1), (0, -1)], {(1, 1), (0, -1)}),
          (62, [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)], {(2, 0), (2, 2)}),
          (89, [(0, 0), (1, 0), (0, 1), (-1, 1)], {(1, 0), (-1, 1)})]


ALT = ("Four pieces of a hundred chart with some blank cells. (a) A cross: 35 above, 44 on the left, 55 below; the "
       "middle cell and the right cell are blank. (b) A blank cell above 28, with 29 to the right of 28, 38 below "
       "28, and a blank cell to the right of 38. (c) A row with 62, 63 and a blank cell; below the blank cell "
       "stands 74, and below 74 another blank cell. (d) 89 with a blank cell to its right; below 89 stands 99, "
       "with a blank cell to its left.")


@figure("s1-practice-chart-pieces", alt=ALT)
def tikz(_canvas) -> str:
    o, cx = "", 0.6
    for k, (n0, cells, hidden) in enumerate(PIECES):
        left = min(dc for dc, dr in cells)
        right = max(dc for dc, dr in cells)
        x0 = cx - left * CELL
        for dc, dr in cells:
            n = n0 + dc + 10 * dr
            assert 1 <= n <= 100 and (n0 - 1) // 10 + dr == (n - 1) // 10
            x, y = x0 + dc * CELL, -dr * CELL
            o += f"\\fill[white,draw=ink,{LINE}] {pt(x, y)} rectangle {pt(x + CELL, y + CELL)};\n"
            if (dc, dr) not in hidden:
                o += text(x + CELL / 2, y + CELL / 2, f"${n}$", "\\large")
        o += text(cx - 0.1, 2 * CELL + 0.1, f"({'abcd'[k]})", anchor="east")
        cx += (right - left + 1) * CELL + 1.0
    return scaled(o, SCALE)
