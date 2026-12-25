"""A9, Chapter 7, fig:rsys-chambers-a2. The six Weyl chambers of A_2, with the fundamental chamber shaded.

The program checks the three mirrors, that the shaded sector consists of the vectors with positive inner products with
alpha_1 and alpha_2, and that alpha_1 + alpha_2 lies on its middle line.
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


A1, A2 = (1.0, 0.0), (-0.5, S3 / 2)
ROOTS = closure([A1, A2])
TOP = (A1[0] + A2[0], A1[1] + A2[1])
MIRRORS = [30, 90, 150]
for k in range(6):
    v = polar(1, 60 * k)          # the middle line of the chamber from 60k - 30 to 60k + 30 degrees
    assert all(abs(dot(r, v)) > 0.4 for r in ROOTS)
    assert (dot(v, A1) > 0 and dot(v, A2) > 0) == (k == 1)
assert math.dist(TOP, polar(1, 60)) < 1e-9
assert abs(dot(polar(1, 90), A1)) < 1e-9 and abs(dot(polar(1, 30), A2)) < 1e-9

ALT = ("Three dashed lines at 30, 90 and 150 degrees cut the plane into six sectors of 60 degrees, the Weyl chambers of "
       "A_2. The sector from 30 to 90 degrees is shaded and labeled C(Delta). The simple root alpha_1 points to the "
       "right, alpha_2 to the upper left at 120 degrees, and alpha_1 + alpha_2 at 60 degrees, along the middle line of "
       "the shaded sector. The mirrors of alpha_1 and alpha_2 are labeled P with the index of the root.")


@figure("a9-rsys-chambers-a2", size=(3.2, 2.8), alt=ALT)
def chambers_a2(c):
    c.view(-1.8, 1.8, -1.55, 1.7)
    c.region([(0, 0)] + [polar(1.45, 30 + 3 * k) for k in range(21)], color="accent", k=0.85)
    for d in MIRRORS:
        c.segment(polar(-1.45, d), polar(1.45, d), color="muted", width=0.6, dash="dashed")
    for r in ROOTS:
        c.arrow((0, 0), r, color="accent" if r in (A1, A2) else "ink" if r == TOP or math.dist(r, TOP) < 1e-9
                else "muted", width=1.0)
    c.point((0, 0), r=1.2)
    c.label(A1, r"\alpha_1", pos=0, color="accent")
    c.label(A2, r"\alpha_2", pos=130, color="accent")
    c.label(TOP, r"\alpha_1 + \alpha_2", pos=-15, halo=True)
    c.label(polar(1.18, 76), r"C(\Delta)", pos="center")
    c.label(polar(1.45, 90), r"P_{\alpha_1}", pos=90, color="muted")
    c.label(polar(1.45, 30), r"P_{\alpha_2}", pos=30, color="muted")
