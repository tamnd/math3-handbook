"""S7, Chapter 8, fig:circum-practice. Shapes for the exercises. (a): a rectangle 6 cm by 4 cm with a semicircle on one
4 cm side (22.28 cm round). (b): a quarter circle with a radius of 10 cm (35.7 cm round). (c): a square with sides of
4 cm with a semicircle cut out of one side (18.28 cm round). (d): a leaf made of two quarter circles with a radius of
4 cm, inside a square with sides of 4 cm (12.56 cm round).

Method: drawing units are centimetres. Each outline is a polyline of straight parts and many short pieces of arcs;
the asserts check its length against the value with pi and the answer with 3.14 to 0.01 of the given numbers.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, PALE, PI, circ, kid, length  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

# A: rectangle 6 by 4, semicircle on the right side
A = [(6, 4), (0, 4), (0, 0), (6, 0)] + circ((6, 2), 2, -90, 90, n=200)[1:-1]
# B: quarter circle, radius 10, drawn at a third of the size
B = [(0, 0)] + circ((0, 0), 10, 0, 90, n=200)
# C: square 4 with a semicircle of diameter 4 cut into the top side
C = [(0, 0), (4, 0), (4, 4)] + circ((2, 4), 2, 0, -180, n=200)[1:-1] + [(0, 4)]
# D: leaf of two quarter circles in a square of side 4
D = circ((0, 4), 4, -90, 0, n=200) + circ((4, 0), 4, 90, 180, n=200)[1:-1]
EXACT = {"A": 16 + 2 * math.pi, "B": 20 + 5 * math.pi, "C": 12 + 2 * math.pi, "D": 4 * math.pi}
ANSW = {"A": 22.28, "B": 35.7, "C": 18.28, "D": 12.56}
for k, ps in zip("ABCD", (A, B, C, D)):
    assert abs(length(ps, closed=True) - EXACT[k]) < 1e-3
assert abs(16 + 2 * PI - ANSW["A"]) < 1e-9 and abs(20 + 5 * PI - ANSW["B"]) < 1e-9
assert abs(12 + 2 * PI - ANSW["C"]) < 1e-9 and abs(4 * PI - ANSW["D"]) < 1e-9
S = 0.4                                        # B is drawn at 0.4 of its size
B = [(x * S, y * S) for x, y in B]


@figure("s7-circum-practice", size=(FULL, 1.65), panels=4, ratios=(8.6, 4.6, 4.6, 4.6), share=True, alt="Four shapes. A: a rectangle 6 cm by 4 cm with a semicircle on one short side. B: a quarter circle with a radius of 10 cm. C: a square with sides of 4 cm with a semicircle cut out of the top side. D: a leaf made of two quarter circles in a square with sides of 4 cm.")
def circum_practice(a, b, c, d):
    for cv in (a, b, c, d):
        kid(cv)
    a.polygon(A, fill=LIGHT, width=1.1)
    a.text((3, -0.05), "6 cm", pos="below")
    a.text((-0.05, 2), "4 cm", pos="left")
    a.caption = "a round end"
    b.polygon(B, fill=LIGHT, width=1.1)
    b.right_angle((0, 0), (1, 0), (0, 1), s=5)
    b.text((2, -0.05), "10 cm", pos="below")
    b.caption = "a quarter circle"
    c.polygon(C, fill=LIGHT, width=1.1)
    c.text((2, -0.05), "4 cm", pos="below")
    c.text((-0.05, 2), "4 cm", pos="left")
    c.caption = "a bite"
    d.polygon([(0, 0), (4, 0), (4, 4), (0, 4)], fill=PALE, color="muted", width=0.6, dash="dashed")
    d.polygon(D, fill=LIGHT, width=1.1)
    d.text((2, -0.05), "4 cm", pos="below")
    d.caption = "a leaf"
