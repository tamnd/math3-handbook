"""A9, Chapter 7, fig:rsys-opening. The four root systems of rank 2, drawn at one scale.

The program builds each root system from two simple roots by reflections and checks the numbers 4, 6, 8 and 12 of the
roots, the lengths, and that the directions of the 2m roots are the multiples of 180/m degrees. The long roots of (c)
and (d) are drawn in ink and the short roots in the accent color.
"""

import math

from mhb.figlib import FULL, figure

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


SIMPLE = {"A_1 \\times A_1": [(1.0, 0.0), (0.0, 1.0)], "A_2": [(1.0, 0.0), (-0.5, S3 / 2)],
          "B_2": [(1.0, 0.0), (-1.0, 1.0)], "G_2": [(1.0, 0.0), (-1.5, S3 / 2)]}
ROOTS = {t: closure(s) for t, s in SIMPLE.items()}
assert [len(r) for r in ROOTS.values()] == [4, 6, 8, 12]
LONG = {"B_2": 2.0, "G_2": 3.0}
for t, rs in ROOTS.items():
    n = len(rs)
    angles = sorted(round(math.degrees(math.atan2(y, x))) % 360 for x, y in rs)
    assert angles == [k * 360 // n for k in range(n)]
    assert {round(dot(r, r), 9) for r in rs} == ({1.0, LONG[t]} if t in LONG else {1.0})

ALT = ("Four panels with arrows from the origin to the roots of a root system of rank 2, at one scale. Panel (a), "
       "A_1 x A_1: four arrows of equal length along two orthogonal lines. Panel (b), A_2: six arrows of equal length "
       "at angles of 60 degrees. Panel (c), B_2: four short arrows along the axes and four long arrows along the "
       "diagonals. Panel (d), G_2: twelve arrows at angles of 30 degrees, six short and six long in turn. In (a) and "
       "(b) all roots are in the accent color. In (c) and (d) the long roots are in ink and the short roots in the "
       "accent color.")


@figure("a9-rsys-opening", size=(FULL, 2.0), panels=4, alt=ALT)
def opening(*panels):
    for c, (t, rs) in zip(panels, ROOTS.items()):
        c.view(-1.8, 1.8, -2.35, 1.8)
        for r in rs:
            long = t in LONG and dot(r, r) > 1.5
            c.arrow((0, 0), r, color="ink" if long else "accent", width=0.8)
        c.point((0, 0), r=1.2)
        c.label((0, -2.15), t, pos="center", size="small")
