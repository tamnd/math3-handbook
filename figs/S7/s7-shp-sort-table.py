"""S7, Chapter 3, fig:shp-sort-table. The table of Section 3 that sorts triangles two ways: by sides (the rows:
equilateral, isosceles, scalene) and by angles (the columns: acute, right, obtuse). Seven of the nine boxes hold a
triangle. The equilateral row has a cross under "right" and "obtuse": each angle of an equilateral triangle is 60
degrees, so it is always acute.

Method: each triangle is built from its base and base angles; asserts check that each one is of the kind of its row
and its column.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, corner, corner_arc, kid, side, square_mark, ticks  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

CW, CH, X0 = 2.2, 1.45, 2.4      # cell width, cell height, the left edge of the first column
ROWS = ["equilateral", "isosceles", "scalene"]
COLS = ["acute", "right", "obtuse"]
# (row, column): the base angles in degrees, the base length
SHAPES = {(0, 0): (60, 60, 1.25), (1, 0): (70, 70, 0.8), (1, 1): (45, 45, 1.7), (1, 2): (30, 30, 1.8),
          (2, 0): (50, 70, 1.25), (2, 1): (90, 35, 1.2), (2, 2): (25, 40, 1.8)}


def apex(a, b, da, db):
    ta, tb = math.tan(math.radians(da)), math.tan(math.radians(db))
    x = (b[0] - a[0]) * tb / (ta + tb) if da != 90 else 0.0
    return (a[0] + x, a[1] + (x * ta if da != 90 else (b[0] - a[0]) * tb))


def tri(r, k):
    da, db, base = SHAPES[(r, k)]
    x = X0 + CW * k + (CW - base) / 2
    y = CH * (2 - r) + 0.2
    a, b = (x, y), (x + base, y)
    return [a, b, apex(a, b, da, db)]


def kind_of(t):
    ls = sorted(math.dist(*side(t, i)) for i in range(3))
    by_sides = 0 if ls[2] - ls[0] < 1e-6 else (1 if min(ls[1] - ls[0], ls[2] - ls[1]) < 1e-6 else 2)
    big = max(corner(t, i) for i in range(3))
    by_angles = 1 if abs(big - 90) < 1e-6 else (0 if big < 90 else 2)
    return by_sides, by_angles


for key in SHAPES:
    t = tri(*key)
    assert kind_of(t) == key, (key, kind_of(t))
    assert max(p[1] for p in t) < CH * (3 - key[0]) - 0.1, key


@figure("s7-shp-sort-table", size=(WIDE, 2.0), alt="A table with three rows, equilateral, isosceles and scalene, and three columns, acute, right and obtuse. Each box holds a triangle of that kind, with ticks on its equal sides, except two boxes in the equilateral row, under right and obtuse, which hold a cross.")
def shp_sort_table(c):
    kid(c, "normalsize")
    for k in range(4):
        c.segment((X0 + CW * k, 0), (X0 + CW * k, 3 * CH + 0.5), color="muted", width=0.5)
    for r in range(4):
        c.segment((0, CH * r), (X0 + 3 * CW, CH * r), color="muted", width=0.5)
    for k, name in enumerate(COLS):
        c.text((X0 + CW * k + CW / 2, 3 * CH + 0.25), name, size="normalsize")
    for r, name in enumerate(ROWS):
        c.text((X0 - 0.15, CH * (2 - r) + CH / 2), name, pos="left", size="normalsize")
    for key in SHAPES:
        t = tri(*key)
        c.polygon(t, fill=LIGHT, color="ink", width=0.7)
        ls = [math.dist(*side(t, i)) for i in range(3)]
        for i in range(3):
            if any(abs(ls[i] - ls[j]) < 1e-6 for j in range(3) if j != i):
                ticks(c, *side(t, i), s=0.07)
        for i in range(3):
            a = corner(t, i)
            if abs(a - 90) < 1e-6:
                square_mark(c, t, i, s=0.14)
            elif a > 90:
                corner_arc(c, t, i, r=0.2)
    for k in (1, 2):
        cx, cy = X0 + CW * k + CW / 2, 2 * CH + CH / 2
        c.segment((cx - 0.3, cy - 0.3), (cx + 0.3, cy + 0.3), color="muted", width=1.0)
        c.segment((cx - 0.3, cy + 0.3), (cx + 0.3, cy - 0.3), color="muted", width=1.0)
