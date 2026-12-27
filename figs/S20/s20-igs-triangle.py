"""S20, Chapter 11, fig:igs-triangle (03-igs-pictures.md).

An equilateral triangle of side 1. At each of five levels the current top triangle is cut into four by its midpoints:
the bottom left part is dark, the middle part grey, the bottom right part white, and the top part is cut again. The
asserts check with the shoelace formula that the three parts of each level have equal areas, a quarter of the
triangle that was cut, and that the dark parts of five levels add to (1 - 1/4^5)/3 of the whole.
"""
import math
from fractions import Fraction as Q

from mhb.figlib import figure

H = math.sqrt(3) / 2


def area(p):
    return abs(sum(p[i][0] * p[(i + 1) % 3][1] - p[(i + 1) % 3][0] * p[i][1] for i in range(3))) / 2


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


LEVELS = []
A, B, C = (0.0, 0.0), (1.0, 0.0), (0.5, H)
for _ in range(5):
    ab, bc, ca = mid(A, B), mid(B, C), mid(C, A)
    dark, grey, white, top = (A, ab, ca), (ab, bc, ca), (ab, B, bc), (ca, bc, C)
    whole = area((A, B, C))
    assert all(abs(area(t) - whole / 4) < 1e-12 for t in (dark, grey, white, top))
    LEVELS.append((dark, grey, white))
    A, B, C = top
total = sum(area(lv[0]) for lv in LEVELS)
assert abs(total / area(((0, 0), (1, 0), (0.5, H))) - float((1 - Q(1, 4 ** 5)) / 3)) < 1e-12


@figure("s20-igs-triangle", size=(2.4, 2.1), alt="A large triangle split into smaller and smaller triangles towards its top corner. At each level the bottom left triangle is dark, the middle one is light and the bottom right one is white, so the three shades cover equal areas.")
def triangle(c):
    for dark, grey, white in LEVELS:
        c.region(list(dark), color="accent", k=0.35, edge="ink", width=0.5)
        c.region(list(grey), color="accent", k=0.8, edge="ink", width=0.5)
        c.region(list(white), color="white", k=0.0, edge="ink", width=0.5)
    c.label(((0.0 + 0.5 + 0.25) / 3, (0 + 0 + H / 2) / 3), "\\tfrac14", pos="center", size="footnotesize",
            color="white")
