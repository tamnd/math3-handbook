"""F12, Chapter 4, fig:arch-lever. Method, Proposition 1 (Heath 1912, pp. 15-18), in coordinates: the segment of
the parabola y = c x (b - x) on the chord AC from A = (0, 0) to C = (b, 0), the tangent CF at C with F on the
vertical line through A, the midpoint K of AF, the lever CKH with KH = CK, and a slice OPM at abscissa x. The
program checks MO : OP = CA : AO and the two areas."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

b, c = 2.0, 0.5
x0 = 1.4


def s(x):
    return c * x * (b - x)


def t(x):
    return c * b * (b - x)


A, C, F = (0.0, 0.0), (b, 0.0), (0.0, c * b * b)
K = (0.0, F[1] / 2)
H = (2 * K[0] - C[0], 2 * K[1] - C[1])
B = (b / 2, s(b / 2))
O, P, M = (x0, 0.0), (x0, s(x0)), (x0, t(x0))
# K lies on the line CB, and H is at the distance b to the left of the line AF.
assert abs((B[1] - C[1]) * (K[0] - C[0]) - (K[1] - C[1]) * (B[0] - C[0])) < 1e-12
assert abs(H[0] + b) < 1e-12
assert abs((M[1] - O[1]) / (P[1] - O[1]) - b / x0) < 1e-12
# Area of the segment c b^3 / 6 is one third of the triangle CFA, c b^3 / 2.
assert abs(c * b ** 3 / 6 - (b * F[1] / 2) / 3) < 1e-12
TG = (H, (H[0], H[1] - (P[1] - O[1])))
xs = [b * k / 100 for k in range(101)]
arc = [(x, s(x)) for x in xs]

ALT = ("A parabola arch over the chord AC, with top point B. The tangent at C rises to F, above A. K is the "
       "midpoint of AF, and the line CK goes on to H, with KH equal to CK. A vertical slice at O meets the arch "
       "at P and the tangent at M. At H hangs a short segment TG as long as OP.")


@figure("f12-arch-lever", size=(4.25, 2.3), aspect="equal", alt=ALT)
def draw(cv):
    cv.region([A, C, F], color="series1")
    cv.region([(x, 0.0) for x in xs[::-1]] + arc, color="series2")
    cv.curve(arc, color="ink", width=style.CURVE)
    cv.polygon([A, C, F], color="ink", width=style.VECTOR)
    cv.segment(C, H, color="ink", width=style.VECTOR)
    cv.segment(O, M, color="ink", width=style.CTRL)
    cv.segment(*TG, color="series3", width=style.CURVE)
    cv.point(A, "A", pos="below left")
    cv.point(C, "C", pos="below right")
    cv.point(F, "F", pos="above left")
    cv.point(K, "K", pos="above left")
    cv.point(H, "H", pos="above")
    cv.point(B, "B", pos="above")
    cv.point(O, "O", pos="below")
    cv.point(P, "P", pos="below right")
    cv.point(M, "M", pos="right")
    cv.label(TG[1], "TG", pos="below", math=False)
