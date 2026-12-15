"""S7, Chapter 4, fig:symm-regular. (a) A regular pentagon has 5 lines of symmetry: each goes from a corner to the
middle of the side across. (b) A regular hexagon has 6: 3 join opposite corners and 3 join the middles of opposite
sides. (c) A circle: every line through the centre is a line of symmetry; 8 of them are drawn.

Method: regular() gives the corners; every line drawn is a line through the centre at a multiple of 180/n degrees,
and an assert checks with reflect() and same_set() that it sends the corners onto the corners.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, kid, mirror, polar, reflect, regular, same_set  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R = 1.0
CENTRES = {5: (0.0, 0.0), 6: (3.2, 0.0)}
SHAPES = {n: regular(n, CENTRES[n], R, 90) for n in (5, 6)}
LINES = {}
for n in (5, 6):
    o = CENTRES[n]
    LINES[n] = [(polar(o, 1.3 * R, 90 + 180 * k / n), polar(o, 1.3 * R, 270 + 180 * k / n)) for k in range(n)]
    for a, b in LINES[n]:
        assert same_set([reflect(p, a, b) for p in SHAPES[n]], SHAPES[n])
    assert len(LINES[n]) == n
O3 = (6.4, 0.0)


@figure("s7-symm-regular", size=(FULL, 1.6), alt="A regular pentagon with 5 lines of symmetry, a regular hexagon with 6 lines of symmetry, and a circle with 8 lines through its centre drawn, with the words every line through the centre.")
def symm_regular(c):
    kid(c, "normalsize")
    for n, name in ((5, "(a) pentagon: 5 lines"), (6, "(b) hexagon: 6 lines")):
        c.polygon(SHAPES[n], fill=LIGHT, width=0.9)
        for a, b in LINES[n]:
            mirror(c, a, b, width=0.9)
        c.text((CENTRES[n][0], -1.6), name, size="normalsize")
    c.circle(O3, R, fill=LIGHT, width=0.9)
    for k in range(8):
        mirror(c, polar(O3, 1.3 * R, 22.5 * k), polar(O3, 1.3 * R, 180 + 22.5 * k), width=0.9)
    c.point(O3, r=1.5)
    c.text((O3[0], -1.6), "(c) circle: every line", size="normalsize")
    c.text((O3[0], -1.95), "through the centre", size="normalsize")
