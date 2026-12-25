"""A9, Chapter 7, fig:rsys-chambers-g2. The twelve Weyl chambers of G_2, with the fundamental chamber shaded.

The program finds the six mirrors from the roots, checks that neighboring mirrors form the angle 30 degrees, and finds
the sector on which alpha_1 (short) and alpha_2 (long) have positive inner products.
"""

import math

from mhb.figlib import figure

S3 = math.sqrt(3)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def reflect(v, a):
    """s_a(v) = v - 2(v, a)/(a, a) a. The coefficient has to be an integer for two roots."""
    c = 2 * dot(v, a) / dot(a, a)
    return (v[0] - c * a[0], v[1] - c * a[1]), c


def polar(r, degrees):
    return (r * math.cos(math.radians(degrees)), r * math.sin(math.radians(degrees)))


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
MIRRORS = sorted({round(math.degrees(math.atan2(y, x)) + 90) % 180 for x, y in ROOTS})
assert len(ROOTS) == 12 and MIRRORS == [0, 30, 60, 90, 120, 150]
FUND = [k for k in range(12) if dot(polar(1, 30 * k + 15), A1) > 0 and dot(polar(1, 30 * k + 15), A2) > 0]
assert FUND == [2]                # the sector from 60 to 90 degrees

ALT = ("Six dashed lines through the origin at angles of 30 degrees cut the plane into twelve sectors, the Weyl chambers "
       "of G_2. The twelve roots lie on these lines. The sector from 60 to 90 degrees is shaded and labeled C(Delta). "
       "The short simple root alpha_1 points to the right and the long simple root alpha_2 to the upper left at 150 "
       "degrees.")


@figure("a9-rsys-chambers-g2", size=(3.4, 3.1), alt=ALT)
def chambers_g2(c):
    c.view(-2.5, 2.5, -2.3, 2.45)
    c.region([(0, 0)] + [polar(2.2, 60 + 2 * k) for k in range(16)], color="accent", k=0.85)
    for d in MIRRORS:
        c.segment(polar(-2.2, d), polar(2.2, d), color="muted", width=0.6, dash="dashed")
    for r in ROOTS:
        c.arrow((0, 0), r, color="accent" if r in (A1, A2) else "muted", width=1.0)
    c.point((0, 0), r=1.2)
    c.label(A1, r"\alpha_1", pos=-50, color="accent", halo=True)
    c.label(A2, r"\alpha_2", pos=110, color="accent", halo=True)
    c.label(polar(2.2, 75), r"C(\Delta)", pos=75)
