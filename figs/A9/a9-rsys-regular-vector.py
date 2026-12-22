"""A9, Chapter 7, fig:rsys-regular-vector. A regular vector of A_2 and its positive half.

The program checks that gamma is on no mirror, that exactly three roots have a positive inner product with gamma, and
that the two outer ones are the roots that are not a sum of two of the three.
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


ROOTS = closure([(1.0, 0.0), (-0.5, S3 / 2)])
GAMMA = polar(1.25, 72)
assert all(abs(dot(r, GAMMA)) > 0.1 for r in ROOTS)
POS = [r for r in ROOTS if dot(r, GAMMA) > 0]
assert len(ROOTS) == 6 and len(POS) == 3
SUMS = [(p[0] + q[0], p[1] + q[1]) for p in POS for q in POS]
SIMPLE = [r for r in POS if all(math.dist(r, s) > 1e-9 for s in SUMS)]
assert len(SIMPLE) == 2 and abs(dot(*SIMPLE) + 0.5) < 1e-9
MIRRORS = [30, 90, 150]
assert all(any(abs(dot(r, polar(1, d))) < 1e-9 for r in ROOTS) for d in MIRRORS)

ALT = ("The six roots of A_2 with the three mirrors as dashed lines at 30, 90 and 150 degrees. The vector gamma has the "
       "direction 72 degrees and lies on none of them. The half-plane of the vectors with a positive inner product "
       "with gamma is shaded. The three roots in it, at 0, 60 and 120 degrees, are in the accent color, and the three "
       "negative roots are gray.")


@figure("a9-rsys-regular-vector", size=(3.1, 2.7), alt=ALT)
def regular_vector(c):
    c.view(-1.6, 1.6, -1.4, 1.45)
    u, n = polar(1, 72 - 90), polar(1, 72)
    # the half-plane, clipped to a circle of radius 1.38
    c.region([polar(1.38, 72 - 90 + 3 * k) for k in range(61)], color="accent", k=0.9)
    c.segment((-1.5 * u[0], -1.5 * u[1]), (1.5 * u[0], 1.5 * u[1]), color="accent", width=0.6, dash="solid")
    for d in MIRRORS:
        c.segment(polar(-1.38, d), polar(1.38, d), color="muted", width=0.5, dash="dashed")
    for r in ROOTS:
        c.arrow((0, 0), r, color="accent" if r in POS else "muted", width=0.9)
    c.arrow((0, 0), GAMMA, color="ink", width=1.4)
    c.point((0, 0), r=1.2)
    assert abs(dot(u, n)) < 1e-12
    c.label(GAMMA, r"\gamma", pos=20)
