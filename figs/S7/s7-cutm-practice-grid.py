"""S7, Chapter 7, fig:cutm-practice-grid. Shapes on square paper for the exercises; each square is 1 cm². A: the
triangle (1,0), (5,2), (2,4), 7 cm². B: the parallelogram (0,0), (4,0), (6,3), (2,3), 12 cm². C: the house (0,0),
(4,0), (4,3), (2,5), (0,3), 16 cm². D: the kite (2,0), (4,2), (2,5), (0,2), 10 cm².

Method: corners on grid points; the asserts check the areas with the shoelace formula.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, area, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SHAPES = {
    "A": [(1, 0), (5, 2), (2, 4)],
    "B": [(0, 0), (4, 0), (6, 3), (2, 3)],
    "C": [(0, 0), (4, 0), (4, 3), (2, 5), (0, 3)],
    "D": [(2, 0), (4, 2), (2, 5), (0, 2)],
}
assert [area(s) for s in SHAPES.values()] == [7, 12, 16, 10]


@figure("s7-cutm-practice-grid", size=(FULL, 1.45), panels=4, share=True, alt="Four shapes on square paper with their corners on the corners of the squares. A: a slanted triangle. B: a parallelogram 4 squares along the bottom and 3 squares high. C: a house shape, a square base 4 by 3 with a roof 2 squares high. D: a kite 4 squares wide and 5 squares high.")
def cutm_practice_grid(a, b, c, d):
    for k, (name, s) in zip((a, b, c, d), SHAPES.items()):
        kid(k)
        k.grid(-0.5, 6.5, -0.5, 5.5, step=1)
        k.polygon(s, fill=LIGHT, width=1.0)
        k.caption = name
