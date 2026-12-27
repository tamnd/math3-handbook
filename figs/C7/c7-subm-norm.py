"""C7, Chapter 9, fig:subm-norm. The base polytope of the workshop in its own plane, with the point nearest to the origin.

The program computes the corners from the orders, the nearest point on the tight edge, and the averages of the method of Frank
and Wolfe. It checks with the greedy vector that no point of the polytope is nearer."""

from fractions import Fraction as Fr
from itertools import permutations
from math import sqrt

from mhb.figlib import FULL, figure, tint

F = [0, 2, 1, -3, 5, 3, 6, -2]


def corner(order):
    x, S = [0, 0, 0], 0
    for e in order:
        x[e] = F[S | 1 << e] - F[S]
        S |= 1 << e
    return tuple(x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def lowest(x):
    return corner(sorted(range(3), key=lambda e: x[e]))


CORNERS = {corner(p) for p in permutations(range(3))}
assert CORNERS == {(2, -5, 1), (-4, 1, 1), (-8, 1, 5), (-2, -5, 5)}
NEAR = (Fr(-3, 2), Fr(-3, 2), Fr(1))
assert min(dot(NEAR, x) for x in CORNERS) == dot(NEAR, NEAR) == Fr(11, 2)
assert all(sum(NEAR[e] for e in range(3) if S >> e & 1) <= F[S] for S in range(8))

STEPS, x = [], (Fr(0),) * 3
for k in range(4):
    s, g = lowest(x), Fr(2, k + 2)
    x = tuple(a + g * (b - a) for a, b in zip(x, s))
    STEPS.append(x)
assert STEPS[0] == (2, -5, 1) and STEPS[3] == (Fr(-12, 5), Fr(-7, 5), Fr(9, 5))


def flat(x):
    a, b, c = map(float, x)
    return ((b - a) / sqrt(2), (2 * c - a - b) / sqrt(6))


O = (Fr(-2, 3),) * 3
R = sqrt(sum((a - b) ** 2 for a, b in zip(map(float, NEAR), map(float, O))))
RING = [(2, -5, 1), (-4, 1, 1), (-8, 1, 5), (-2, -5, 5)]
ALT = ("A quadrilateral with the corners (2, -5, 1) and (-4, 1, 1) below and (-8, 1, 5) and (-2, -5, 5) above. The point O below the lower "
       "side is the foot of the origin in the plane. A circle around O touches the lower side at the point (-3/2, -3/2, 1). Four small hollow "
       "points with the numbers 1 to 4 show the averages. The first is the corner (2, -5, 1), and the fourth is near the nearest point.")


@figure("c7-subm-norm", size=(4.25, 2.9), alt=ALT)
def norm(c):
    c.view(-7.2, 8.6, -2.4, 8.0)
    c.polygon([flat(x) for x in RING], fill=tint("accent", 0.88), color="ink", width=1.2)
    c.circle(flat(O), R, color="muted", width=0.9, dash="dashed")
    c.point(flat(O), "O", pos="below", color="ink", size="footnotesize")
    c.segment(flat(O), flat(NEAR), color="accent", width=1.4)
    for x, pos in zip(RING, ("below", "below", "above", "above")):
        c.label(flat(x), "(" + ",".join(map(str, x)) + ")", pos=pos, size="scriptsize")
    for p, q in zip(STEPS, STEPS[1:]):
        c.segment(flat(p), flat(q), color="ink", width=0.7, dash="dotted")
    for i, x in enumerate(STEPS):
        c.point(flat(x), str(i + 1), pos=("above", "above", "above", "above right")[i], color="ink", hollow=True, size="scriptsize")
    c.point(flat(NEAR), "x^*", pos="below left", color="accent", size="footnotesize")
