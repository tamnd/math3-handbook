"""D15, Chapter 8, fig:alll-clauses. The dependency graph of the ring formula of ex:alll-ring.

The clause C_i is (not x_{2i-1}) or x_{2i} or x_{2i+1}, for i = 1, ..., 8, with x_17 = x_1. The program builds the
clauses, checks that two clauses share a variable exactly when they are next to each other on the ring, that the
shared variable of C_i and C_{i+1} is x_{2i+1}, that two clauses which meet are never false together, and that
18464 of the 65536 assignments satisfy all clauses.
"""

import math

from mhb.figlib import FULL, figure, style


def var(i):
    """The index in 1, ..., 16 of the variable x_i, with x_17 = x_1."""
    return (i - 1) % 16 + 1


CLAUSES = [[-var(2 * i - 1), var(2 * i), var(2 * i + 1)] for i in range(1, 9)]


def false(c, x):
    return all(x[abs(lit)] == (1 if lit < 0 else 0) for lit in c)


SHARED = {}
for i in range(8):
    for j in range(i + 1, 8):
        s = {abs(lit) for lit in CLAUSES[i]} & {abs(lit) for lit in CLAUSES[j]}
        if s:
            SHARED[(i, j)] = s
assert sorted(SHARED) == sorted([(i, i + 1) for i in range(7)] + [(0, 7)])
assert all(SHARED[(i, i + 1)] == {var(2 * i + 3)} for i in range(7)) and SHARED[(0, 7)] == {1}
GOOD = 0
for s in range(1 << 16):
    x = {v: (s >> (v - 1)) & 1 for v in range(1, 17)}
    bad = [i for i in range(8) if false(CLAUSES[i], x)]
    assert all((i, j) not in SHARED for i in bad for j in bad if i < j)
    GOOD += not bad
assert GOOD == 18464

ALT = ("Eight dots on a circle, with the labels C1 at the top and C2 to C8 in the clockwise order. Each dot is "
       "joined to its two neighbours on the circle, so the edges form an octagon. Each edge carries, on the inner "
       "side, the shared variable: x3 between C1 and C2, x5 between C2 and C3, and so on up to x15 between C7 and "
       "C8, and x1 between C8 and C1.")


def pos(i):
    """The position of C_{i+1}, for i = 0, ..., 7, clockwise from the top."""
    a = math.pi / 2 - 2 * math.pi * i / 8
    return (math.cos(a), math.sin(a))


@figure("d15-alll-clauses", size=(0.8 * FULL, 2.6), aspect="equal", alt=ALT)
def draw(c):
    for i in range(8):
        p, q = pos(i), pos((i + 1) % 8)
        c.segment(p, q, color="series1", width=style.CURVE)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        shared = 2 * (i + 1) + 1 if i < 7 else 1
        ang = math.degrees(math.atan2(-m[1], -m[0]))
        c.label(m, "x_{%d}" % shared, pos=ang, size="footnotesize", color="series2", gap=3.0)
    for i in range(8):
        p = pos(i)
        c.point(p, r=2.4)
        ang = math.degrees(math.atan2(p[1], p[0]))
        c.label(p, "C_{%d}" % (i + 1), pos=ang, size="footnotesize", gap=4.0)
