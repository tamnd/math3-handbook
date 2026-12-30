"""F12, Chapter 4, fig:arch-polygons. The first step of Measurement of a Circle, Proposition 3 (Heath 1897,
pp. 93-94): the tangent CA at A, the angle AOC of 30 degrees, so that AC is half a side of the circumscribed
hexagon, and the bisector OD of the angle AOC, so that AD is half a side of the circumscribed 12-gon. The
inscribed hexagon is drawn for comparison. The program checks the two half-sides."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

R = 1.0
O = (0.0, 0.0)
A = (R, 0.0)
C = (R, R * math.tan(math.radians(30)))
D = (R, R * math.tan(math.radians(15)))


def ring(n, rad, start):
    return [(rad * math.cos(math.radians(start + 360 * k / n)), rad * math.sin(math.radians(start + 360 * k / n)))
            for k in range(n)]


hex_out = ring(6, R / math.cos(math.radians(30)), 30)
dod_out = ring(12, R / math.cos(math.radians(15)), 15)
hex_in = ring(6, R, 0)
assert math.isclose(hex_out[0][0], C[0]) and math.isclose(hex_out[0][1], C[1])
assert math.isclose(dod_out[0][0], D[0]) and math.isclose(dod_out[0][1], D[1])
# The bisector rule (Elements VI.3): OA : AD = (OC + OA) : AC.
OC = math.hypot(*C)
assert math.isclose(R / D[1], (OC + R) / C[1])
# Half the perimeter of the outer hexagon, 12-gon and inner hexagon, for diameter 1.
assert math.isclose(6 * C[1], 2 * math.sqrt(3)) and math.isclose(12 * D[1], 12 * (2 - math.sqrt(3)))

ALT = ("A circle with center O. Around it are a regular hexagon and a regular 12-gon, and inside it is a regular "
       "hexagon. On the right, the tangent at A is vertical. The point C is a vertex of the outer hexagon, so the "
       "angle AOC is 30 degrees. The line OD bisects the angle AOC, and D is a vertex of the outer 12-gon.")


@figure("f12-arch-polygons", size=(2.6, 2.6), aspect="equal", alt=ALT)
def draw(cv):
    cv.region([O, A, C], color="series1")
    cv.polygon(hex_out, color="muted", width=style.CTRL)
    cv.polygon(dod_out, color="series2", width=style.CTRL)
    cv.polygon(hex_in, color="muted", width=style.CTRL, dash="dashed")
    cv.circle(O, R, color="ink", width=style.CURVE)
    cv.segment(O, A, color="ink", width=style.VECTOR)
    cv.segment(O, C, color="ink", width=style.VECTOR)
    cv.segment(O, D, color="ink", width=style.VECTOR)
    cv.segment(A, C, color="ink", width=style.VECTOR)
    cv.right_angle(A, O, C)
    cv.point(O, "O", pos="left")
    cv.point(A, "A", pos="below right")
    cv.point(C, "C", pos="above right")
    cv.point(D, "D", pos="right")
