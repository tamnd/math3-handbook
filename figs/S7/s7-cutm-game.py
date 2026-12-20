"""S7, Chapter 7, fig:cutm-game. The game "Six squares" after four turns: on dot paper, Lan and Ben draw shapes with
an area of 6 squares and their corners on dots. A rectangle 3 by 2, a parallelogram with base 3 and height 2, a
triangle with base 4 and height 3 and a trapezoid with parallel sides 4 and 2 and height 2.

Method: the dots are the points of the grid; the asserts check that each shape has area 6 and its corners on dots.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, SHADE, area, kid, mid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SHAPES = [
    [(0, 0), (3, 0), (3, 2), (0, 2)],
    [(5, 0), (8, 0), (9, 2), (6, 2)],
    [(10, 0), (14, 0), (11, 3)],
    [(15, 0), (19, 0), (18, 2), (16, 2)],
]
assert all(area(s) == 6 for s in SHAPES)
assert all(float(x).is_integer() and float(y).is_integer() for s in SHAPES for x, y in s)
WHO = ["Lan", "Ben", "Lan", "Ben"]


@figure("s7-cutm-game", size=(FULL, 1.3), alt="Dot paper with four shapes, each with an area of 6 squares and its corners on dots: a rectangle 3 by 2, a parallelogram with base 3 and height 2, a triangle with base 4 and height 3, and a trapezoid with parallel sides 4 and 2 and height 2. Under them, the names Lan, Ben, Lan and Ben show who drew each one.")
def cutm_game(c):
    kid(c)
    for x in range(0, 20):
        for y in range(0, 4):
            c.point((x, y), r=1.0, color="muted")
    for k, (s, who) in enumerate(zip(SHAPES, WHO)):
        c.polygon(s, fill=LIGHT if k % 2 == 0 else SHADE, width=1.0)
        xs = [p[0] for p in s]
        c.text(((min(xs) + max(xs)) / 2, -0.15), who, pos="below", size="small")
        m = mid(s)
        if abs(m[0] - round(m[0])) < 0.01 and abs(m[1] - round(m[1])) < 0.01:
            m = (m[0] + 0.5, m[1])                     # keep the number off the dot under it
        c.text(m, "6", size="small")
