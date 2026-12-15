"""S7, Chapter 5, fig:perim-practice-shapes. Shapes for the exercises. A: a triangle with sides 6 cm, 5 cm and 5 cm.
B: a rectangle 12 m by 7.5 m. C: a shape with steps; the bottom is 9 cm, the left side 7 cm, the top 6 cm and the
right side 4 cm, and two sides are not given. D: a regular pentagon with sides of 3 cm.

Method: the corners are computed from the lengths (the apex of A over the middle of the base at the height
sqrt(5^2 - 3^2) = 4, the pentagon on a circle); asserts check each labelled side and the perimeters 16, 39, 32 and 15.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, kid, perimeter, side_label, sides  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A = [(0, 0), (6, 0), (3, math.sqrt(25 - 9))]
B = [(0, 0), (12, 0), (12, 7.5), (0, 7.5)]
C = [(0, 0), (9, 0), (9, 4), (6, 4), (6, 7), (0, 7)]
r = 3 / (2 * math.sin(math.pi / 5))
D = [(r * math.cos(math.radians(-90 - 36 + 72 * k)), r * math.sin(math.radians(-90 - 36 + 72 * k))) for k in range(5)]
assert [round(s, 9) for s in sides(A)] == [6, 5, 5] and round(perimeter(A), 9) == 16
assert perimeter(B) == 39
assert sides(C) == [9, 4, 3, 3, 6, 7] and perimeter(C) == 32 == 2 * (9 + 7)
assert all(abs(s - 3) < 1e-9 for s in sides(D)) and abs(perimeter(D) - 15) < 1e-9


@figure("s7-perim-practice-shapes", size=(FULL, 1.9), panels=4, ratios=(1.1, 1.2, 1.2, 0.9), share=False, alt="Four shapes for the exercises: a triangle with sides 6, 5 and 5 centimetres; a rectangle 12 metres by 7.5 metres; a shape with steps with sides 9, 4, 6 and 7 centimetres and two sides not given; a regular pentagon with sides of 3 centimetres.")
def practice_shapes(a, b, c, d):
    for cv, P, labels, name in ((a, A, ["6 cm", "5 cm", "5 cm"], "A"),
                                (b, B, ["12 m", "7.5 m", None, None], "B"),
                                (c, C, ["9 cm", "4 cm", None, None, "6 cm", "7 cm"], "C"),
                                (d, D, ["3 cm", None, None, None, None], "D")):
        kid(cv, "small")
        cv.polygon(P, fill=LIGHT, width=1.0)
        for p, q, t in zip(P, P[1:] + P[:1], labels):
            if t:
                side_label(cv, p, q, t, math_=False, gap=3)
        cv.caption = name
    for p, q in zip(D, D[1:] + D[:1]):
        d.equal_marks(p, q, 1)
    for k in range(4):
        b.right_angle(B[k], B[(k + 1) % 4], B[k - 1], s=4)
