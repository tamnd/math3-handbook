"""S7, Chapter 7, fig:cutm-para-same. Parallelograms with the same base and the same height have the same area.
(a) Three parallelograms with bases of 4 cm between the same two parallel lines, 3 cm apart: each is 12 cm². (b) and
(c) The proof for a parallelogram that leans far: from the shape ABCF, take away the triangle AFD and the
parallelogram ABCD is left; take away the triangle BEC and the rectangle ABEF is left. The two triangles are the same
triangle moved 4 cm along.

Method: A(0,0), B(4,0), E(4,3), F(0,3), D(6,3), C(10,3). The asserts check the areas and that BEC is AFD moved by AB.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, PALE, area, dim, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

FAMILY = [rect(0, 0, 4, 3), [(6, 0), (10, 0), (12, 3), (8, 3)], [(13, 0), (17, 0), (22, 3), (18, 3)]]
assert all(area(p) == 12 for p in FAMILY)
A, B, E, F, D, C = (0, 0), (4, 0), (4, 3), (0, 3), (6, 3), (10, 3)
BIG = [A, B, C, F]
T1 = [A, F, D]
T2 = [B, E, C]
assert [(x + 4, y) for x, y in T1] == T2
assert area(BIG) - area(T1) == area([A, B, C, D]) == 12
assert area(BIG) - area(T2) == area([A, B, E, F]) == 12


def names(c, pts):
    for p, n, pos in pts:
        c.label(p, n, pos=pos)


@figure("s7-cutm-para-same", size=(FULL, 1.9), panels=3, ratios=(2.1, 1, 1), alt="(a) Two long parallel lines 3 cm apart. Between them stand a rectangle and two parallelograms, each with a base of 4 cm on the lower line, and each with an area of 12 square centimetres. (b) A shape ABCF with the triangle AFD dashed; the parallelogram ABCD that is left is shaded. (c) The same shape ABCF with the triangle BEC dashed; the rectangle ABEF that is left is shaded.")
def cutm_para_same(a, b, c):
    for k in (a, b, c):
        kid(k)
    a.segment((-0.6, 0), (22.6, 0), width=0.6)
    a.segment((-0.6, 3), (22.6, 3), width=0.6)
    for p in FAMILY:
        a.polygon(p, fill=LIGHT, width=0.9)
    for x in (0, 6, 13):
        dim(a, (x, 0), (x + 4, 0), "4 cm", "below", size="small")
    a.arrow((-1.4, 0), (-1.4, 3), width=0.5, both=True)
    a.text((-1.4, 1.5), "3 cm", pos="left", size="small")
    a.caption = "each one is 12 cm²"
    for k, keep, gone, cap in ((b, [A, B, C, D], T1, "take away AFD"), (c, [A, B, E, F], T2, "take away BEC")):
        k.polygon(keep, fill=LIGHT, color=None)
        k.polygon(gone, fill=PALE, width=0.6, dash="dashed")
        k.polygon(BIG, fill=None, width=0.9)
        k.polygon(keep, fill=None, width=0.9)
        names(k, [(A, "A", "below left"), (B, "B", "below right"), (C, "C", "above right"), (F, "F", "above left")])
        k.caption = cap
    names(b, [(D, "D", "above")])
    names(c, [(E, "E", "above")])
