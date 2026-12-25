"""G13, Chapter 3, fig:schm-pieces. A closed curve X with three points, and its three affine pieces. Each piece leaves out
two of the three points.

The program checks that the three pieces cover X and that no two of them do.
"""

import math

from mhb.figlib import FULL, figure

MARKS = (90, 210, 330)                  # the angles of the three points
PIECES = [set(MARKS) - {m} for m in MARKS]      # the points that the piece i leaves out
assert set.intersection(*PIECES) == set()
assert all(PIECES[i] & PIECES[j] for i in range(3) for j in range(i))


def at(c, a, s=1.0):
    t = math.radians(a)
    r = 1 + 0.12 * math.cos(3 * t)
    return c[0] + 1.35 * s * r * math.cos(t), c[1] + 0.75 * s * r * math.sin(t)


def loop(c, s=1.0):
    return [at(c, a, s) for a in range(0, 360, 3)]


TOP, LOW = (0.0, 0.0), [(-4.2, -2.9), (0.0, -2.9), (4.2, -2.9)]

ALT = ("Above, a closed curve X with three marked points. Below, three copies of the curve. Each copy has one of the marked "
       "points as a filled dot, and hollow dots at the two other places, where the points are missing. The copies are named "
       "Spec A_1, Spec A_2 and Spec A_3, and an arrow goes from each copy up to X.")


@figure("g13-schm-pieces", size=(FULL, 2.4), alt=ALT)
def pieces(c):
    c.curve(loop(TOP), closed=True)
    for m in MARKS:
        c.point(at(TOP, m), color="ink", r=2.2)
    c.label((1.55, 0.1), "X", pos="right", gap=4)
    for i, low in enumerate(LOW):
        c.curve(loop(low), closed=True)
        for m in MARKS:
            c.point(at(low, m), color="ink", r=2.2 if m == MARKS[i] else 2.6, hollow=m != MARKS[i])
        c.label((low[0], low[1] - 0.95), rf"\operatorname{{Spec}} A_{i + 1}", pos="below", gap=5)
    for p, q in (((-3.3, -1.95), (-1.75, -0.75)), ((0, -1.9), (0, -1.0)), ((3.3, -1.95), (1.75, -0.75))):
        c.arrow(p, q, color="ink", width=0.8)
