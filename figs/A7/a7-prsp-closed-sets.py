"""A7, Chapter 1, fig:prsp-closed-sets. Three closed sets of Spec R[x, y], drawn by their real points.

With f = x^2 + y^2 - 1 and g = x - y: V(fg) is the circle and the line, V(f, g) is their two common points, and
V(f^2) is the circle. The program checks that the two points lie on both curves and that the circle and the line
have no other common point: on the line y = x, f = 2x^2 - 1 has the two roots +-1/sqrt(2).
"""

import math

from mhb.figlib import FULL, figure


def f(x, y):
    return x * x + y * y - 1


def g(x, y):
    return x - y


S = 1 / math.sqrt(2)
MEET = [(S, S), (-S, -S)]
assert all(abs(f(*p)) < 1e-12 and abs(g(*p)) < 1e-12 for p in MEET)
assert sorted(r for r in (S, -S) if abs(2 * r * r - 1) < 1e-12) == [-S, S]
CIRCLE = [(math.cos(2 * math.pi * k / 120), math.sin(2 * math.pi * k / 120)) for k in range(121)]
assert all(abs(f(*p)) < 1e-12 and abs(f(*p) ** 2) < 1e-12 for p in CIRCLE)

ALT = ("Three panels with faint axes. Left: the unit circle and the diagonal line y = x, labeled V(fg). Middle: the "
       "circle and the line drawn faint and dashed, with dots at their two common points, labeled V(f, g). Right: the "
       "unit circle again, labeled V(f^2).")

COL = "accent"
R = 1.5


def frame(c):
    c.segment((-R, 0), (R, 0), color="muted", width=0.4)
    c.segment((0, -R), (0, R), color="muted", width=0.4)


@figure("a7-prsp-closed-sets", size=(FULL, 2.0), panels=3, alt=ALT)
def closed_sets(left, mid, right):
    for c, name in ((left, "V(fg)"), (mid, "V(f, g)"), (right, "V(f^2)")):
        frame(c)
        c.label((0, -R - 0.15), name, pos="below", size="footnotesize")
    left.curve(CIRCLE, color=COL)
    left.curve([(-1.3, -1.3), (1.3, 1.3)], color=COL)
    mid.curve(CIRCLE, color="muted", width=0.5, dash="dashed")
    mid.curve([(-1.3, -1.3), (1.3, 1.3)], color="muted", width=0.5, dash="dashed")
    mid.points(MEET, color=COL)
    right.curve(CIRCLE, color=COL)
