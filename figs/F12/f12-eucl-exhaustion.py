"""F12, Chapter 3, fig:eucl-exhaustion. The inscribed polygons of Elements XII.2 in a circle of radius 1: the
square, the octagon and the 16-gon. Each doubling of the sides removes more than half of the part of the circle
outside the polygon. The program computes the areas from the corners and checks them against 2, 2.828427 and
3.061467 and against the rule of more than half."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402


def gon(n):
    return [(math.cos(2 * math.pi * k / n + math.pi / 4), math.sin(2 * math.pi * k / n + math.pi / 4))
            for k in range(n)]


def area(pts):
    return 0.5 * abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1]
                         for i in range(len(pts))))


A = {n: area(gon(n)) for n in (4, 8, 16)}
for n, v in ((4, 2.0), (8, 2.828427), (16, 3.061467)):
    assert abs(A[n] - v) < 1e-6
assert A[4] > math.pi / 2  # the square is more than half the circle
for n in (4, 8):
    assert A[2 * n] - A[n] > (math.pi - A[n]) / 2

ALT = ("Three copies of a circle side by side. In the first a square is inscribed, in the second an octagon and "
       "in the third a polygon of 16 sides, each tinted. The parts of the circle outside the polygon, which the "
       "next step cuts down, stay white, and they get smaller from left to right.")

GAP = 2.4


@figure("f12-eucl-exhaustion", size=(4.4, 1.5), aspect="equal", alt=ALT)
def draw(cv):
    for i, n in enumerate((4, 8, 16)):
        ox = i * GAP
        pts = [(ox + x, y) for x, y in gon(n)]
        cv.region(pts, color="series1", k=0.75)
        cv.polygon(pts, color="series1", width=style.VECTOR)
        cv.circle((ox, 0.0), 1.0, color="ink", width=style.CURVE)
        cv.label((ox, -1.0), f"{n}" + r"\text{ sides}", pos="below", size="footnotesize")
