"""N8, Chapter 5, fig:ftr-gaussian. The rectangle with corners -R, R, R + i xi, -R + i xi of the first proof.

Drawn for R = 2.5 and xi = 0.8. The program checks that the integral of e^{-pi z^2} around the rectangle is 0 to
1e-12 (Cauchy's theorem), with each side computed by the midpoint rule, and that the integral along the top side,
from -R + i xi to R + i xi, equals the integral along [-R, R] up to the two vertical sides, each at most
xi e^{-pi (R^2 - xi^2)} in size.
"""

import cmath
import math

from mhb.figlib import figure

PI = math.pi
R, XI = 2.5, 0.8


def side(a, b, m=20000):
    h = (b - a) / m
    return sum(cmath.exp(-PI * (a + (k + 0.5) * h) ** 2) for k in range(m)) * h


CORNERS = [complex(-R, 0), complex(R, 0), complex(R, XI), complex(-R, XI)]
sides = [side(CORNERS[k], CORNERS[(k + 1) % 4]) for k in range(4)]
assert abs(sum(sides)) < 1e-12
bound = XI * math.exp(-PI * (R * R - XI * XI))
assert abs(sides[1]) <= bound and abs(sides[3]) <= bound
assert abs(-sides[2] - sides[0] - (sides[1] + sides[3])) < 1e-12

ALT = ("The complex plane with a long thin rectangle: its bottom side is the segment from -R to R of the real axis, "
       "its top side the segment from -R + i xi to R + i xi. Arrows run around it counterclockwise.")


@figure("n8-ftr-gaussian", size=(3.4, 1.5), aspect="equal", alt=ALT)
def gaussian(c):
    c.axes(-3.2, 3.2, -0.3, 1.3, xlabel=r"\operatorname{Re} z", ylabel=r"\operatorname{Im} z", xticks=[], yticks=[],
           over=0.2, zero="")
    pts = [(z.real, z.imag) for z in CORNERS]
    for k in range(4):
        p, q = pts[k], pts[(k + 1) % 4]
        c.segment(p, q, color="series1", width=0.9)
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.arrow(p, mid, color="series1", width=0.9)
    for (x, y), lab, pos in zip(pts, ("-R", "R", r"R + i\xi", r"-R + i\xi"),
                                ("below", "below", "above", "above")):
        c.point((x, y), r=1.2, color="series1")
        c.label((x, y), lab, pos=pos, size="scriptsize", gap=3)
