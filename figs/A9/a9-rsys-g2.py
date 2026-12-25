"""A9, Chapter 7, fig:rsys-g2. The twelve roots of G_2 as the corners of two hexagons.

The program checks that the six short roots and the six long roots are the corners of regular hexagons, that the ratio
of the lengths is the square root of 3, that the second hexagon is turned by 30 degrees, and that alpha_1 is short.
"""

import math

from mhb.figlib import figure, tint

S3 = math.sqrt(3)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def reflect(v, a):
    """s_a(v) = v - 2(v, a)/(a, a) a. The coefficient has to be an integer for two roots."""
    c = 2 * dot(v, a) / dot(a, a)
    return (v[0] - c * a[0], v[1] - c * a[1]), c


def closure(simple):
    """The root system of the simple roots, by reflections. Every coefficient is checked to be an integer."""
    roots = list(simple)
    for b in roots:
        for a in simple:
            r, c = reflect(b, a)
            assert abs(c - round(c)) < 1e-9
            if all(math.dist(r, s) > 1e-9 for s in roots):
                roots.append(r)
    return roots


A1, A2 = (1.0, 0.0), (-1.5, S3 / 2)
ROOTS = closure([A1, A2])
direction = {r: round(math.degrees(math.atan2(r[1], r[0]))) % 360 for r in ROOTS}
SHORT = sorted((r for r in ROOTS if abs(dot(r, r) - 1) < 1e-9), key=direction.get)
LONG = sorted((r for r in ROOTS if abs(dot(r, r) - 3) < 1e-9), key=direction.get)
assert [direction[r] for r in SHORT] == [0, 60, 120, 180, 240, 300]
assert [direction[r] for r in LONG] == [30, 90, 150, 210, 270, 330]
assert A1 in SHORT and A2 in LONG

ALT = ("Two regular hexagons with the center at the origin. The outer one is larger by the factor square root of 3 and "
       "turned by 30 degrees. Six short arrows go to the corners of the inner hexagon and six long arrows to the "
       "corners of the outer one, at angles of 30 degrees. The short root alpha_1 points to the right, and the long "
       "root alpha_2 points to the upper left at 150 degrees.")


@figure("a9-rsys-g2", size=(3.2, 2.9), alt=ALT)
def g2(c):
    c.view(-2.1, 2.1, -1.9, 1.9)
    c.polygon(LONG, fill=None, color="muted", width=0.5)
    c.polygon(SHORT, fill=tint("accent", 0.88), color="muted", width=0.5)
    for r in LONG:
        c.arrow((0, 0), r, color="ink", width=1.3 if r == A2 else 0.8)
    for r in SHORT:
        c.arrow((0, 0), r, color="accent", width=1.3 if r == A1 else 0.8)
    c.point((0, 0), r=1.2)
    c.label(A1, r"\alpha_1", pos=0, color="accent")
    c.label(A2, r"\alpha_2", pos=150)
