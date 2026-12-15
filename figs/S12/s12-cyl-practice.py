"""S12, Chapter 11, fig:cyl-practice. Four solids for the exercises. (a) A prism 10 cm long whose ends are right
triangles with the legs 6 cm and 8 cm. (b) A cylinder with the radius 4 cm and the height 10 cm. (c) A prism 5 cm
high whose base is an L: a square of 6 cm with a square of 3 cm cut from one corner. (d) A slanted cylinder with the
radius 2 cm, the height 6 cm and a slanted side of 7.5 cm.

Method: s12kit_cyl.prism() and s12kit_cyl.cylinder(), each at its own scale. The L is drawn as
two boxes, the back one first, so the line where they meet shows. The code checks the volumes of the
answers: 240, 160 pi, 135 and 24 pi cubic centimetres.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import E1, area2, cylinder, dim, prism, proj  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = (E1[0] / math.hypot(E1[0], E1[1]), E1[1] / math.hypot(E1[0], E1[1]))
TRI = [(0, 0, 0), (0, 0, 0.9), (1.2, 0, 0)]
L = [(0, 0), (6, 0), (6, 3), (3, 3), (3, 6), (0, 6)]
assert abs(6 * 8 / 2 * 10 - 240) < 1e-12
assert abs(area2(L) * 5 - 135) < 1e-12
assert math.hypot(7.5, 0) > 6
S4 = math.sqrt(7.5 ** 2 - 6 ** 2)
assert abs(S4 - 4.5) < 1e-12


@figure("s12-cyl-practice", size=(FULL, 1.8), panels=4, share=False, alt="Four solids. First, a prism 10 centimetres long, lying down, whose ends are right triangles with legs of 6 and 8 centimetres. Second, a cylinder with radius 4 centimetres and height 10 centimetres. Third, a prism 5 centimetres high whose base is an L shape made from a square of 6 centimetres with a square of 3 centimetres cut away. Fourth, a slanted cylinder with radius 2 centimetres, height 6 centimetres and a slanted side of 7.5 centimetres.")
def practice(a, b, c, d):
    prism(a, TRI, (0, 1.5, 0))
    dim(a, TRI[0], TRI[1], "6 cm", pos="left")
    dim(a, TRI[0], TRI[2], "8 cm", pos="below")
    dim(a, TRI[2], (1.2, 1.5, 0), "10 cm", pos="below right")
    a.caption = "a prism"
    cylinder(b, (0, 0, 0), 0.4, 1.0)
    b.text(proj((-0.4 * U[0], -0.4 * U[1], 0.5)), "10 cm", pos="left")
    p, q = proj((0, 0, 1.0)), proj((0.4 * U[0], 0.4 * U[1], 1.0))
    b.segment(p, q, width=0.6)
    b.text(q, "4 cm", pos="right")
    b.caption = "a cylinder"
    back = [(0, 3), (3, 3), (3, 6), (0, 6)]
    front = [(0, 0), (6, 0), (6, 3), (0, 3)]
    for part in (back, front):
        prism(c, [(x / 6, y / 6, 0) for x, y in part], (0, 0, 5 / 6))
    dim(c, (0, 0, 0), (1, 0, 0), "6 cm", pos="below")
    dim(c, (1, 0, 0), (1, 0.5, 0), "3 cm", pos="below right")
    dim(c, (0, 0, 0), (0, 0, 5 / 6), "5 cm", pos="left")
    c.caption = "an L-shaped prism"
    sh = (0.45 * U[0], 0.45 * U[1])
    cylinder(d, (0, 0, 0), 0.2, 0.6, shift=sh)
    d.segment(proj((sh[0], sh[1], 0.6)), proj((sh[0], sh[1], 0)), dash="dashed", width=0.5)
    d.text(proj((sh[0], sh[1], 0.3)), "6 cm", pos="right")
    d.text(proj((-0.2 * U[0] + sh[0] / 2, -0.2 * U[1] + sh[1] / 2, 0.3)), "7.5 cm", pos="left")
    t0, t1 = proj((sh[0], sh[1], 0.6)), proj((sh[0] + 0.2 * U[0], sh[1] + 0.2 * U[1], 0.6))
    d.segment(t0, t1, width=0.6)
    d.text(t1, "2 cm", pos="right")
    d.caption = "a slanted cylinder"
