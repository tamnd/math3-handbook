"""A5, Chapter 3, fig:rcc-neusis. Archimedes' trisection with a marked ruler.

O is the centre of a circle of radius r = 1, A = 1 on it and B = e^(3ix), so the angle AOB is 3x; here x = 20 deg.
The ruler through B carries marks C and D at distance r. With C on the circle and D on the line OA, the triangles
DCO and CBO are isosceles, and the angle at D is x. The program checks that B, C, D are collinear, that |CD| = r,
and that the angle at D is x.
"""

import cmath
import math

from mhb.figlib import figure

X = math.radians(20)
B = cmath.exp(3j * X)
C = cmath.exp(1j * (math.pi - X))
D = complex(-2 * math.cos(X), 0)
assert abs(abs(C - D) - 1) < 1e-12
assert abs(((B - D) / (C - D)).imag) < 1e-12  # collinear
assert abs(cmath.phase(B - D) - X) < 1e-12

ALT = ("A circle with centre O and the line through O extended to the left. B is on the circle up and to the right, "
       "making the angle 3x with the right half of the line. A highlighted ruler from B passes through C on the "
       "circle and ends at D on the line, with CD equal to the radius r. The angle at D is marked x.")


def p(z):
    return (z.real, z.imag)


@figure("a5-rcc-neusis", size=(3.6, 1.8), alt=ALT)
def neusis(c):
    c.circle((0, 0), 1, color="ink", width=0.6)
    c.segment((D.real - 0.25, 0), (1.25, 0), color="ink", width=0.6)
    c.segment((0, 0), p(B), color="ink", width=0.6)
    c.segment((0, 0), p(C), color="muted", width=0.5)
    c.segment(p(D), p(B), color="accent", width=1.1)
    c.equal_marks(p(D), p(C), color="accent")
    c.equal_marks((0, 0), p(C))
    c.equal_marks((0, 0), p(B))
    c.angle((0, 0), (1, 0), p(B), r=10, label="3x")
    c.angle(p(D), (0, 0), p(B), r=16, color="accent", label="x")
    c.point((0, 0), "O", pos="below", r=1.8)
    c.point((1, 0), "A", pos="below right", r=1.6)
    c.point(p(B), "B", pos="above right", r=1.8)
    c.point(p(C), "C", pos="above left", r=2.0, color="accent", lcolor="ink")
    c.point(p(D), "D", pos="below", r=2.0, color="accent", lcolor="ink")
