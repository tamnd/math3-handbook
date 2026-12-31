"""F12, Chapter 5, fig:cnin-liu-hui. Liu Hui's inequality (Mikami 1913, p. 49): one side AB of the regular hexagon
inscribed in the unit circle, the midpoint C of the arc AB, and the rectangle ABEF whose side EF touches the circle at
C. The program checks that the circular segment over AB lies in the rectangle, that the triangle ABC is half of the
rectangle, and that the triangle is (S_12 - S_6)/6."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

n = 6
h = math.pi / n
O = (0.0, 0.0)
A, B, C = (-math.sin(h), math.cos(h)), (math.sin(h), math.cos(h)), (0.0, 1.0)
E, F = (B[0], 1.0), (A[0], 1.0)
HEX = [(math.sin(2 * h * k - h), math.cos(2 * h * k - h)) for k in range(n)]
CIRCLE = [(math.sin(2 * math.pi * k / 240), math.cos(2 * math.pi * k / 240)) for k in range(241)]
ARC = [(math.sin(t), math.cos(t)) for t in [-h + 2 * h * k / 60 for k in range(61)]]

S6 = n * math.sin(2 * h) / 2
S12 = 2 * n * math.sin(h) / 2
assert math.isclose(S6, 3 * math.sqrt(3) / 2) and math.isclose(S12, 3.0)
rect = (B[0] - A[0]) * (1.0 - A[1])
tri = (B[0] - A[0]) * (C[1] - A[1]) / 2
assert math.isclose(tri, rect / 2)
assert math.isclose(tri, (S12 - S6) / n)
for x, y in ARC:
    assert A[0] - 1e-12 <= x <= B[0] + 1e-12 and A[1] - 1e-12 <= y <= 1.0 + 1e-12
# The segment's area, (angle - sin angle)/2, lies between the triangle and the rectangle.
seg = (2 * h - math.sin(2 * h)) / 2
assert tri < seg < rect

ALT = ("A unit circle with its centre O and an inscribed regular hexagon. On the top side AB of the hexagon stands a "
       "thin rectangle ABEF, whose upper side EF touches the circle at C, the midpoint of the arc AB. The triangle ABC "
       "is shaded darker inside the rectangle, and the arc from A to B runs inside the rectangle.")


@figure("f12-cnin-liu-hui", size=(2.6, 2.6), aspect="equal", alt=ALT)
def draw(c):
    c.region([A, B, E, F], color="series1")
    c.region([A, B, C], color="series2")
    c.curve(CIRCLE, color="ink", width=style.CURVE)
    c.polygon(HEX, color="ink", width=style.VECTOR)
    c.polygon([A, B, E, F], color="series3", width=style.VECTOR)
    c.segment(A, C, color="ink", width=style.CONSTR)
    c.segment(B, C, color="ink", width=style.CONSTR)
    c.segment(O, C, color="muted", width=style.CONSTR, dash="dashed")
    c.point(O, "O", pos="below")
    c.point(A, "A", pos="below right")
    c.point(B, "B", pos="below left")
    c.point(C, "C", pos="above")
    c.label(E, "E", pos="above right")
    c.label(F, "F", pos="above left")
