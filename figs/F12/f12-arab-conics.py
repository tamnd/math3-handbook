"""F12, Chapter 6, fig:arab-conics. Khayyam's construction of x^3 + bx = c (Woepcke 1851, pp. 32-34, fig. 17) for
x^3 + 6x = 20, with the letters of the text: AB is the side of a square equal to b, BC is perpendicular to AB with
AB^2 * BC = c, the parabola HBD has vertex B, axis BZ and parameter AB, and the half circle on BC meets it at D. The
feet of the perpendiculars from D on BZ and BC are Z and E, and BE = 2 is the root. The plate of the scan does not
show fig. 17, so the picture follows the text. The program checks that D lies on both curves and that
BE^3 + b BE = c."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

b, c = 6.0, 20.0
p, q = math.sqrt(b), c / b  # AB and BC
lo, hi = 0.0, q
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mid ** 3 + b * mid < c else (lo, mid)
x = lo
y = x * x / p
assert math.isclose(x, 2.0, abs_tol=1e-12) and math.isclose(y, 4 / math.sqrt(6), rel_tol=1e-12)
assert math.isclose(x * x + y * y, q * x, rel_tol=1e-12)  # D on the circle on BC
assert math.isclose(p / x, x / y) and math.isclose(x / y, y / (q - x))  # AB : BE = BE : ED = ED : EC
assert math.isclose(x ** 3 + b * x, c)
A, B, C, D, E, Z = (0, -p), (0, 0), (q, 0), (x, y), (x, 0), (0, y)
H = (-1.7, 1.7 ** 2 / p)

ALT = ("A horizontal segment BC of length 10/3 with B on the left, and a segment BA of length the square root of 6 "
       "going down from B. A parabola with vertex B opens upward, from H on the left through B to D on the right. "
       "A half circle on BC above the segment meets the parabola at D. Dashed perpendiculars go from D to E on BC "
       "and to Z on the upward axis from B. BE has length 2, the root of x cubed plus 6x equals 20.")


@figure("f12-arab-conics", size=(3.2, 3.0), aspect="equal", alt=ALT)
def draw(cv):
    cv.curve([(t, t * t / p) for t in [H[0] + k * (2.45 - H[0]) / 160 for k in range(161)]], color="series1",
             width=style.CURVE)
    cv.arc((q / 2, 0), q / 2, 0, 180, color="series2", width=style.CURVE)
    cv.segment(A, B, color="ink", width=style.VECTOR)
    cv.segment(B, C, color="ink", width=style.VECTOR)
    cv.segment(B, (0, 2.3), color="muted", width=style.AXIS)
    cv.segment(D, E, color="ink", width=style.CTRL, dash="dashed")
    cv.segment(D, Z, color="ink", width=style.CTRL, dash="dashed")
    cv.right_angle(B, C, A)
    for P, n, pos in ((A, "A", "left"), (B, "B", "below left"), (C, "C", "below"), (E, "E", "below"),
                      (Z, "Z", "left"), (H, "H", "left")):
        cv.point(P, n, pos=pos)
    cv.point(D, "D", pos="above left", gap=5.5)  # clear of the parabola and of the half circle
