"""F12, Chapter 3, fig:eucl-descent. The first step of the descent for the side and the diagonal of a square
(Heath 1908, vol. III, pp. 19-20): on the diagonal AC of the square ABCD mark AE = AB, and draw EF at right
angles to AC. Then BF = FE = EC, and CEFG is a smaller square with side EC = d - s and diagonal CF = 2s - d.
The program checks these lengths."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

r2 = math.sqrt(2)
A, B, C, D = (0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)
s, d = 1.0, r2  # side and diagonal
E = (1 / r2, 1 / r2)  # on AC with AE = AB
F = (1.0, r2 - 1)  # EF at right angles to AC meets BC here
G = (C[0] + F[0] - E[0], C[1] + F[1] - E[1])  # fourth corner of the small square


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


assert math.isclose(dist(A, E), s)
assert abs((F[0] - E[0]) * (C[0] - A[0]) + (F[1] - E[1]) * (C[1] - A[1])) < 1e-12  # EF is at right angles to AC
assert math.isclose(dist(B, F), dist(F, E)) and math.isclose(dist(F, E), dist(E, C))
assert math.isclose(dist(E, C), d - s) and math.isclose(dist(C, F), 2 * s - d)
assert math.isclose(dist(C, G), dist(E, C)) and math.isclose(dist(G, F), dist(E, C))
assert dist(E, C) < s / 2  # the side falls by more than half in each step

ALT = ("A square ABCD with its diagonal AC. The point E on AC has AE equal to the side AB. A segment from E at "
       "right angles to AC meets the side BC at F. A small tinted square CEFG has the side EC and the diagonal "
       "CF; its corner G lies outside the big square. Equal marks show that BF, FE and EC are equal.")


@figure("f12-eucl-descent", size=(3.0, 2.4), aspect="equal", alt=ALT)
def draw(cv):
    cv.region([C, E, F, G], color="series1")
    cv.polygon([A, B, C, D], color="ink", width=style.CURVE)
    cv.segment(A, C, color="ink", width=style.CURVE)
    cv.segment(A, F, color="muted", width=style.CTRL, dash="dashed")
    cv.polygon([C, E, F, G], color="series1", width=style.VECTOR)
    cv.segment(C, F, color="series1", width=style.VECTOR, dash="dashed")
    cv.right_angle(E, C, F)
    cv.equal_marks(B, F, n=1)
    cv.equal_marks(F, E, n=1)
    cv.equal_marks(E, C, n=1)
    cv.point(A, "A", pos="below left")
    cv.point(B, "B", pos="below right")
    cv.point(C, "C", pos="above right")
    cv.point(D, "D", pos="above left")
    cv.point(E, "E", pos="above left")
    cv.point(F, "F", pos="right")
    cv.point(G, "G", pos="right")
