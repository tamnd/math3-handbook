"""S7, Chapter 4, fig:symm-shapes-lines. The lines of symmetry of five shapes: a rectangle (2), a square (4), an
equilateral triangle (3), an isosceles triangle (1) and a scalene triangle (none).

Method: for every line drawn, an assert checks that reflect() sends the corners of the shape onto its corners
(same_set); for the scalene triangle an assert checks that no line through a corner and the midpoint of the side
across, and no perpendicular bisector of a side, is a line of symmetry.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, kid, mirror, reflect, regular, same_set  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

E_ = 0.25                                         # how far a drawn line runs past the shape
RECT = [(0, 0), (2.2, 0), (2.2, 1.4), (0, 1.4)]
SQ = [(3.0, 0), (4.4, 0), (4.4, 1.4), (3.0, 1.4)]
EQ = regular(3, (6.05, 0.62), 0.9, 90)
ISO = [(7.6, 0), (9.0, 0), (8.3, 1.5)]
SCA = [(9.8, 0), (11.6, 0), (10.3, 1.2)]

LINES = {
    "rect": [((1.1, -E_), (1.1, 1.4 + E_)), ((-E_, 0.7), (2.2 + E_, 0.7))],
    "sq": [((3.7, -E_), (3.7, 1.4 + E_)), ((3.0 - E_, 0.7), (4.4 + E_, 0.7)),
           ((3.0 - E_, -E_), (4.4 + E_, 1.4 + E_)), ((3.0 - E_, 1.4 + E_), (4.4 + E_, -E_))],
    "eq": [],
    "iso": [((8.3, -E_), (8.3, 1.5 + E_))],
}
for k in range(3):                                # each corner of EQ to the middle of the side across
    v, a, b = EQ[k], EQ[(k + 1) % 3], EQ[(k + 2) % 3]
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    d = (m[0] - v[0], m[1] - v[1])
    LINES["eq"].append(((v[0] - 0.2 * d[0], v[1] - 0.2 * d[1]), (m[0] + 0.25 * d[0], m[1] + 0.25 * d[1])))

for key, shape in (("rect", RECT), ("sq", SQ), ("eq", EQ), ("iso", ISO)):
    for a, b in LINES[key]:
        assert same_set([reflect(p, a, b) for p in shape], shape), key


def candidates(t):
    for k in range(3):
        v, a, b = t[k], t[(k + 1) % 3], t[(k + 2) % 3]
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        yield v, m                                                   # corner to middle of the side across
        yield m, (m[0] - (b[1] - a[1]), m[1] + (b[0] - a[0]))         # the perpendicular bisector of a side


assert not any(same_set([reflect(p, a, b) for p in SCA], SCA) for a, b in candidates(SCA))
assert sum(same_set([reflect(p, a, b) for p in ISO], ISO) for a, b in candidates(ISO)) == 2   # one line, found twice


@figure("s7-symm-shapes-lines", size=(FULL, 1.45), alt="Five shapes with their lines of symmetry drawn: a rectangle with 2 lines, a square with 4, an equilateral triangle with 3, an isosceles triangle with 1 and a scalene triangle with none.")
def symm_shapes_lines(c):
    kid(c, "normalsize")
    for key, shape, name, x in (("rect", RECT, "rectangle: 2", 1.1), ("sq", SQ, "square: 4", 3.7),
                                ("eq", EQ, "equilateral: 3", 6.05), ("iso", ISO, "isosceles: 1", 8.3),
                                (None, SCA, "scalene: 0", 10.7)):
        c.polygon(shape, fill=LIGHT, width=0.9)
        for a, b in LINES.get(key, []):
            mirror(c, a, b, width=1.0)
        c.text((x, -0.65), name, size="normalsize")
