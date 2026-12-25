"""A9, Chapter 7, fig:rsys-b2. The root system B_2 in a square, with its four mirror lines.

The program checks that the short roots are the middles of the sides of the square with the corners (1, 1), (-1, 1),
(-1, -1) and (1, -1), that the long roots are the corners, and that each mirror line contains two roots.
"""

import math

from mhb.figlib import figure, tint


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


ROOTS = closure([(1.0, -1.0), (0.0, 1.0)])
SQUARE = [(1.0, 1.0), (-1.0, 1.0), (-1.0, -1.0), (1.0, -1.0)]
MIDDLES = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(SQUARE, SQUARE[1:] + SQUARE[:1])]
assert len(ROOTS) == 8
assert {(round(x), round(y)) for x, y in ROOTS} == {(round(x), round(y)) for x, y in SQUARE + MIDDLES}
MIRRORS = sorted({round(math.degrees(math.atan2(y, x)) + 90) % 180 for x, y in ROOTS})
assert MIRRORS == [0, 45, 90, 135]
for d in MIRRORS:
    assert sum(abs(dot(r, polar(1, d + 90))) < 1e-9 for r in ROOTS) == 2

ALT = ("A square with the center at the origin. Four short arrows go from the origin to the middles of the sides, and "
       "four long arrows go to the corners. The arrows to epsilon_1, epsilon_2, epsilon_1 + epsilon_2 and epsilon_1 - "
       "epsilon_2 are labeled. Four dashed lines at 0, 45, 90 and 135 degrees are the mirrors, and each contains two "
       "of the arrows.")


@figure("a9-rsys-b2", size=(2.9, 2.7), alt=ALT)
def b2(c):
    c.view(-1.75, 1.75, -1.62, 1.62)
    c.polygon(SQUARE, fill=tint("accent", 0.92), color="muted", width=0.5)
    for d in MIRRORS:
        e = 1.55 if d % 90 == 0 else 1.95
        c.segment(polar(-e, d), polar(e, d), color="muted", width=0.5, dash="dashed")
    for r in ROOTS:
        c.arrow((0, 0), r, color="ink" if dot(r, r) > 1.5 else "accent", width=0.9)
    c.point((0, 0), r=1.2)
    c.label((1, 0), r"\varepsilon_1", pos=35, color="accent")
    c.label((0, 1), r"\varepsilon_2", pos=50, color="accent")
    c.label((1, 1), r"\varepsilon_1 + \varepsilon_2", pos=100, halo=True)
    c.label((1, -1), r"\varepsilon_1 - \varepsilon_2", pos=-100, halo=True)
