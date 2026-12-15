"""S7, Chapter 4, fig:symm-practice-shapes. Six shapes for the exercises, marked A to F: a kite, a rhombus, a
parallelogram, an arrow, a regular octagon and a plus sign. No lines are drawn; the reader finds them.

Method: for each shape an assert counts the lines of symmetry among the lines through its centre (or, for the kite
and the arrow, through its middle) at every multiple of 7.5 degrees, with reflect() and same_set(): kite 1, rhombus
2, parallelogram 0, arrow 1, octagon 8, plus sign 4. These are the answers in the solutions.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, kid, polar, reflect, regular, same_set  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SHAPES = {
    "A": [(0.0, 1.1), (0.6, 0.45), (0.0, -1.1), (-0.6, 0.45)],
    "B": [(0.0, 1.1), (0.7, 0.0), (0.0, -1.1), (-0.7, 0.0)],
    "C": [(-1.0, -0.6), (0.45, -0.6), (1.0, 0.6), (-0.45, 0.6)],
    "D": [(0.0, 1.1), (0.75, 0.3), (0.3, 0.3), (0.3, -1.0), (-0.3, -1.0), (-0.3, 0.3), (-0.75, 0.3)],
    "E": regular(8, (0, 0), 1.0, 22.5),
    "F": [(0.3, 1.0), (0.3, 0.3), (1.0, 0.3), (1.0, -0.3), (0.3, -0.3), (0.3, -1.0), (-0.3, -1.0), (-0.3, -0.3),
          (-1.0, -0.3), (-1.0, 0.3), (-0.3, 0.3), (-0.3, 1.0)],
}
COUNT = {"A": 1, "B": 2, "C": 0, "D": 1, "E": 8, "F": 4}
for k, pts in SHAPES.items():
    o = (0.0, 0.0)
    n = sum(same_set([reflect(p, o, polar(o, 1, 7.5 * j)) for p in pts], pts) for j in range(24))
    assert n == COUNT[k], (k, n)
XS = [2.6 * k for k in range(6)]


@figure("s7-symm-practice-shapes", size=(FULL, 1.4), alt="Six shapes marked A to F: a kite, a rhombus, a parallelogram, an arrow pointing up, a regular octagon and a plus sign.")
def symm_practice_shapes(c):
    kid(c, "normalsize")
    for x, (k, pts) in zip(XS, SHAPES.items()):
        c.polygon([(x + a, b) for a, b in pts], fill=LIGHT, width=0.9)
        c.text((x, -1.45), k, size="normalsize")
