"""A9, Chapter 7, fig:rsys-a2. The six roots of A_2 with the three mirror lines, and the reflection of beta.

The program checks the six roots, that each mirror sends the set to itself, and that s_alpha(beta) = alpha + beta.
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


A, B = (1.0, 0.0), (-0.5, S3 / 2)
ROOTS = closure([A, B])
AB = (A[0] + B[0], A[1] + B[1])
assert len(ROOTS) == 6
assert math.dist(reflect(B, A)[0], AB) < 1e-12
for a in ROOTS:
    assert all(min(math.dist(reflect(b, a)[0], r) for r in ROOTS) < 1e-9 for b in ROOTS)
MIRRORS = sorted({round(math.degrees(math.atan2(y, x)) + 90) % 180 for x, y in ROOTS})
assert MIRRORS == [30, 90, 150]

ALT = ("Six arrows of equal length from the origin to the corners of a regular hexagon, the roots alpha, alpha + beta, "
       "beta and their negatives. Three dashed lines through the origin at 30, 90 and 150 degrees are the mirrors. "
       "The vertical one is the mirror of alpha. A dotted arrow parallel to alpha goes from the tip of beta across "
       "the vertical mirror to the tip of alpha + beta.")


@figure("a9-rsys-a2", size=(2.9, 2.6), alt=ALT)
def a2(c):
    c.view(-1.55, 1.55, -1.4, 1.4)
    for d in MIRRORS:
        c.segment(polar(-1.36, d), polar(1.36, d), color="muted", width=0.5, dash="dashed")
    for r in ROOTS:
        c.arrow((0, 0), r, color="accent" if r in (A, B) else "ink", width=0.9)
    c.arrow(B, AB, color="accent", width=0.8, dash="dotted")
    c.point((0, 0), r=1.2)
    c.label(A, r"\alpha", pos=0, color="accent")
    c.label(B, r"\beta", pos=150, color="accent")
    c.label(AB, r"\alpha + \beta", pos=20)
    c.label((-1, 0), r"-\alpha", pos=180)
    c.label((-B[0], -B[1]), r"-\beta", pos=-30)
    c.label((-AB[0], -AB[1]), r"-\alpha - \beta", pos=200)
