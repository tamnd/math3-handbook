"""S7, Chapter 7, fig:cutm-base-height. One parallelogram ABCD with two choices of base. (a) Base AB = 6 cm; the
height from D to AB is 4 cm; 6 x 4 = 24. (b) Base AD = 5 cm; the height from B to the line AD is 4.8 cm, and its foot
lies on AD; 5 x 4.8 = 24. Both choices give the same area.

Method: A(0,0), B(6,0), C(9,4), D(3,4), so AD = 5 (a 3, 4, 5 slope). The foot of the height to AD is computed with
foot(); the asserts check the lengths, the right angles and the area.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, area, dim, dist, foot, height, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B, C, D = (0, 0), (6, 0), (9, 4), (3, 4)
P = [A, B, C, D]
F1 = (3, 0)
F2 = foot(B, A, D)
assert area(P) == 24
assert dist(A, D) == 5
assert abs(dist(B, F2) - 4.8) < 1e-9
assert abs((B[0] - F2[0]) * (D[0] - A[0]) + (B[1] - F2[1]) * (D[1] - A[1])) < 1e-9
assert 0 < dist(A, F2) < dist(A, D)
assert abs(5 * 4.8 - area(P)) < 1e-9


def corners(c):
    for p, n, pos in ((A, "A", "below left"), (B, "B", "below right"), (C, "C", "above right"), (D, "D", "above left")):
        c.label(p, n, pos=pos)


@figure("s7-cutm-base-height", size=(FULL, 1.75), panels=2, share=True, alt="The same parallelogram ABCD twice. (a) The base is AB, 6 cm, and a dashed height of 4 cm goes from D straight down to AB. (b) The base is AD, 5 cm, and a dashed height of 4.8 cm goes from B to AD and meets it at a right angle.")
def cutm_base_height(a, b):
    for k in (a, b):
        kid(k)
        k.polygon(P, fill=LIGHT, width=0.9)
        corners(k)
    a.segment(A, B, width=2.0)
    dim(a, A, B, "base 6 cm", "below")
    height(a, D, F1, A, "4 cm", pos="right")
    a.caption = "base AB"
    b.segment(A, D, width=2.0)
    dim(b, A, D, "base 5 cm", "above left")
    height(b, B, F2, A)
    m = ((B[0] + F2[0]) / 2 + 0.45, (B[1] + F2[1]) / 2 + 0.6)
    b.text(m, "4.8 cm")
    b.caption = "base AD"
