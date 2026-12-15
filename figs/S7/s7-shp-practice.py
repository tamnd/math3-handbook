"""S7, Chapter 3, fig:shp-practice. Eight shapes for the exercises, lettered A to H. A: a right triangle with two
equal sides. B: an obtuse triangle with three different sides. C: a rhombus standing on a corner. D: a trapezoid with
two right angles. E: a kite. F: an equilateral triangle. G: a parallelogram. H: a square turned to stand on a corner.

Method: the marks are drawn from the facts; asserts check each mark (equal sides, right angles, parallel sides).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import (LIGHT, LINE, chevrons, corner, corner_arc, is_parallel, kid, length, polar, side,  # noqa: E402
                    square_mark, ticks)

from mhb.figlib import FULL, figure  # noqa: E402

STEP, ROW = 2.6, 2.2
SHAPES = {
    "A": [(0.3, 0.2), (1.8, 0.2), (0.3, 1.7)],
    "B": [(0.0, 0.2), (1.3, 0.2), polar((1.3, 0.2), 0.9, 40)],
    "C": [(1.0, 0.0), (1.6, 0.9), (1.0, 1.8), (0.4, 0.9)],
    "D": [(0.2, 0.2), (2.0, 0.2), (1.3, 1.5), (0.2, 1.5)],
    "E": [(1.0, 0.0), (1.7, 1.2), (1.0, 1.7), (0.3, 1.2)],
    "F": [(0.2, 0.2), (1.9, 0.2), (1.05, 0.2 + 1.7 * math.sqrt(3) / 2)],
    "G": [(0.0, 0.4), (1.5, 0.1), (2.1, 1.3), (0.6, 1.6)],
    "H": [polar((1.0, 0.9), 0.85, 270 + 90 * k) for k in range(4)],
}
EQ = {"A": [1, 0, 1], "B": [0, 0, 0], "C": [1, 1, 1, 1], "D": [0, 0, 0, 0], "E": [1, 2, 2, 1], "F": [1, 1, 1],
      "G": [1, 2, 1, 2], "H": [1, 1, 1, 1]}
RIGHT = {"A": [0], "D": [0, 3], "H": [0, 1, 2, 3]}
PAR = {"D": [1, 0, 1, 0], "G": [1, 2, 1, 2]}
for k, pts in SHAPES.items():
    eq = EQ[k]
    for g in set(eq) - {0}:
        ls = [length(*side(pts, i)) for i in range(len(pts)) if eq[i] == g]
        assert max(ls) - min(ls) < 1e-9, k
    for i in RIGHT.get(k, []):
        assert abs(corner(pts, i) - 90) < 1e-9, k
    par = PAR.get(k, [])
    for g in set(par) - {0}:
        ss = [side(pts, i) for i in range(4) if par[i] == g]
        assert is_parallel(*ss[0], *ss[1], tol=1e-9), k
assert corner(SHAPES["B"], 1) > 90
assert all(abs(corner(SHAPES["C"], i) - 90) > 10 for i in range(4))


@figure("s7-shp-practice", size=(FULL, 2.2), alt="Eight shapes lettered A to H with ticks, arrow heads and square marks. A is a right triangle with two equal sides. B is a triangle with one wide angle. C is a rhombus on a corner. D has two square corners and one pair of parallel sides. E is a kite. F is an equilateral triangle. G is a parallelogram. H is a square standing on a corner.")
def shp_practice(c):
    kid(c, "normalsize")
    for n, (k, pts) in enumerate(SHAPES.items()):
        dx, dy = STEP * (n % 4), ROW * (1 - n // 4)
        p = [(x + dx, y + dy) for x, y in pts]
        c.polygon(p, fill=LIGHT, color="ink", width=LINE)
        par = PAR.get(k, [0] * len(p))
        for i, m in enumerate(EQ[k]):
            if m:
                ticks(c, *side(p, i), n=m, at=0.3 if par[i] else 0.5)
        for i, m in enumerate(par):
            if m:
                chevrons(c, *side(p, i), n=m, at=0.68 if EQ[k][i] else 0.5)
        for i in RIGHT.get(k, []):
            square_mark(c, p, i)
        if k == "B":
            corner_arc(c, p, 1, r=0.22)
        c.text((dx + 2.2, dy + 1.6), k, size="normalsize")
