"""N1, Chapter 16, fig:elem-pi-bounds. Regular polygons inside and outside the unit circle trap pi.

For the regular n-gon inside the unit circle half the perimeter is n sin(pi/n); for the n-gon outside it is
n tan(pi/n); and n sin(pi/n) < pi < n tan(pi/n). The panels show n = 6 and n = 12. The method: the program checks
sin x < x < tan x at x = pi/n, the perimeters against the table of the text (n = 6, 12, 24, 48, 96), and that every
vertex of the inner polygon is on the circle and every side of the outer one touches it.
"""

import math

from mhb.figlib import FULL, figure, style

TABLE = {6: (3.0, 3.4641016151), 12: (3.1058285412, 3.2153903092), 24: (3.1326286133, 3.1596599421),
         48: (3.1393502030, 3.1460862151), 96: (3.1410319509, 3.1427145996)}
for n, (lo, hi) in TABLE.items():
    x = math.pi / n
    assert math.sin(x) < x < math.tan(x)
    assert abs(n * math.sin(x) - lo) < 1e-10 and abs(n * math.tan(x) - hi) < 1e-10
assert TABLE[96][0] > 3 + 10 / 71 and TABLE[96][1] < 22 / 7


def inner(n):
    return [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]


def outer(n):
    r = 1 / math.cos(math.pi / n)
    return [(r * math.cos(math.pi * (2 * k + 1) / n), r * math.sin(math.pi * (2 * k + 1) / n)) for k in range(n)]


for n in (6, 12):
    for p in inner(n):
        assert abs(math.hypot(*p) - 1) < 1e-12
    o = outer(n)
    for k in range(n):
        (x1, y1), (x2, y2) = o[k], o[(k + 1) % n]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        assert abs(math.hypot(mx, my) - 1) < 1e-12

ALT = ("Two panels, each a unit circle with a regular polygon inside it, its corners on the circle, and a "
       "regular polygon outside it, its sides touching the circle. The left panel uses hexagons, the right panel "
       "12-gons, which hug the circle more closely.")


@figure("n1-pi-bounds", size=(FULL, 2.4), panels=2, alt=ALT)
def pi_bounds(a, b):
    for c, n in ((a, 6), (b, 12)):
        c.polygon(outer(n), color="ink", width=style.VECTOR)
        c.circle((0, 0), 1, color="accent", width=style.CURVE)
        c.polygon(inner(n), color="ink", width=style.VECTOR, dash="dashed")
        c.point((0, 0), r=1.2)
        c.segment((0, 0), inner(n)[0], color="muted", width=style.CONSTR)
        c.segment((0, 0), inner(n)[1], color="muted", width=style.CONSTR)
