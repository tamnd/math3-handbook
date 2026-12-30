"""F12, Chapter 4, fig:arch-neusis. Book of Lemmas, Proposition 8 (Heath 1897, pp. 309-310): the chord AB of the
circle with center O is produced to C so that BC equals the radius; CO meets the circle at D and again at E.
Then the arc AE is three times the arc BD. The figure takes the angle BOD = 20 degrees. The program checks that
A, B and C lie on one line and that the angle AOE is 60 degrees."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

x = math.radians(20)
O = (0.0, 0.0)
C = (2 * math.cos(x), 0.0)
B = (math.cos(x), math.sin(x))
D, E = (1.0, 0.0), (-1.0, 0.0)
A = (math.cos(math.pi - 3 * x), math.sin(math.pi - 3 * x))
assert math.isclose(math.hypot(B[0] - C[0], B[1] - C[1]), 1.0)
cross = (B[0] - C[0]) * (A[1] - C[1]) - (B[1] - C[1]) * (A[0] - C[0])
assert abs(cross) < 1e-12
assert math.isclose(math.degrees(math.atan2(A[1], A[0])), 180 - 60)

ALT = ("A circle with center O. A chord AB, with A at the upper left, is produced beyond B to a point C outside "
       "the circle, with BC equal to the radius. The line from C through O meets the circle at D, near C, and "
       "again at E. The angle at C is marked x, and the angle AOE is marked 3x.")


@figure("f12-arch-neusis", size=(3.0, 1.9), aspect="equal", alt=ALT)
def draw(cv):
    cv.circle(O, 1.0, color="ink", width=style.CURVE)
    cv.segment(A, C, color="ink", width=style.VECTOR)
    cv.segment(E, C, color="ink", width=style.VECTOR)
    cv.segment(O, B, color="ink", width=style.CTRL)
    cv.segment(O, A, color="ink", width=style.CTRL)
    cv.equal_marks(O, B, 1)
    cv.equal_marks(B, C, 1)
    cv.angle(C, B, O, label="x", r=24)
    cv.angle(O, A, E, label="3x", r=12)
    cv.point(O, "O", pos="below")
    cv.point(A, "A", pos="above left")
    cv.point(B, "B", pos="above right")
    cv.point(C, "C", pos="below right")
    cv.point(D, "D", pos="below left")
    cv.point(E, "E", pos="left")
