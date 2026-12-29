"""F12, Chapter 4, fig:arch-symptoms. The symptoms of Conics I.11-13 (Heath 1896, pp. 8-11) for the case in which
the diameter is an axis: with P the vertex, PV along the diameter and QV an ordinate, the square on QV equals the
rectangle on PL and PV for the parabola, falls short of it for the ellipse, and exceeds it for the hyperbola.
Here PL = 1 and PP' = 3. The program checks y^2 = x + c x^2 at the marked points."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

ELL, D = 1.0, 3.0
CASES = [("parabola", 0.0, 0.0, 2.0, 1.4), ("ellipse", 3.0, -ELL / D, D, 1.2), ("hyperbola", 7.0, ELL / D, 1.8, 1.2)]


def branch(c, x1, shift, sign):
    pts = []
    for k in range(121):
        u = x1 * (k / 120) ** 2
        v = max(ELL * u + c * u * u, 0.0)
        pts.append((shift + u, sign * math.sqrt(v)))
    return pts


panels = []
for name, shift, c, x1, x0 in CASES:
    y0 = math.sqrt(ELL * x0 + c * x0 * x0)
    sq, rect = y0 * y0, ELL * x0
    assert (c == 0 and math.isclose(sq, rect)) or (c < 0 and sq < rect) or (c > 0 and sq > rect)
    panels.append((name, shift, c, x1, x0, y0))
assert math.isclose(math.sqrt(ELL * D / 4), math.sqrt(0.75))  # the half minor axis of the ellipse

ALT = ("Three curves side by side, each with its vertex P on the left and its axis horizontal: a parabola, an "
       "ellipse and one branch of a hyperbola. At each P a segment PL of length 1 stands upright. A point Q on "
       "the curve has its foot V on the axis, and the rectangle on PV and PL is tinted.")


@figure("f12-arch-symptoms", size=(4.25, 1.9), aspect="equal", alt=ALT)
def draw(cv):
    for name, shift, c, x1, x0, y0 in panels:
        P, L, V, Q = (shift, 0.0), (shift, ELL), (shift + x0, 0.0), (shift + x0, y0)
        cv.region([P, V, (shift + x0, ELL), L], color="series1")
        upper, lower = branch(c, x1, shift, 1), branch(c, x1, shift, -1)
        cv.curve(lower[::-1] + upper[1:], color="ink", width=style.CURVE)
        cv.segment(P, (shift + x1 + 0.2, 0.0), color="muted", width=style.AXIS)
        cv.segment(P, L, color="ink", width=style.VECTOR)
        cv.segment(V, Q, color="series2", width=style.CURVE)
        cv.point(P, "P", pos="left")
        cv.point(L, "L", pos="left")
        cv.point(V, "V", pos="below right")
        cv.point(Q, "Q", pos="above right")
        cv.text((shift + 1.0, -1.75), name)
        if c < 0:
            cv.point((shift + D, 0.0), "P'", pos="right")
