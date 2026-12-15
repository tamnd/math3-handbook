"""S7, Chapter 3, fig:shp-game. Six cards for the game "Guess my shape" (Section 5), lettered P to U: a square, a
rectangle, a rhombus, a parallelogram, a trapezoid and a kite, each with the marks of its family. One player picks a
card in secret; the others ask questions that have the answer yes or no.

Method: the shapes and their marks come from QUADS in s7_shp.py; asserts check the marks and that each shape fits on
its card.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import QUADS, check_marks, kid, marked  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CARDS = [("P", "square"), ("Q", "rectangle"), ("R", "rhombus"), ("S", "parallelogram"), ("T", "trapezoid"),
         ("U", "kite")]
W, H, STEP, SC = 2.3, 1.75, 2.5, 0.9
for _, n in CARDS:
    check_marks(n)
    pts = QUADS[n][0]
    assert SC * max(x for x, _ in pts) < W - 0.2 and SC * max(y for _, y in pts) < H - 0.45


@figure("s7-shp-game", size=(FULL, 1.05), alt="Six cards lettered P to U. Each shows a four sided shape with its marks: a square, a rectangle, a rhombus, a parallelogram, a trapezoid and a kite.")
def shp_game(c):
    kid(c, "normalsize")
    for i, (letter, name) in enumerate(CARDS):
        x0 = STEP * i
        c.rounded_rect(x0, 0, x0 + W, H, 0.15, color="ink", width=0.6, fill="white")
        pts = QUADS[name][0]
        w, h = max(x for x, _ in pts), max(y for _, y in pts)
        marked(c, name, x0 + (W - SC * w) / 2, 0.15 + (H - 0.45 - SC * h) / 2, SC)
        c.text((x0 + W - 0.2, H - 0.22), letter, size="normalsize")
