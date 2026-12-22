"""T2, Chapter 3, fig:idfn-norm. The ideal (1 + sqrt(-5)) of Z[sqrt(-5)] and its six cosets.

The point a + b s carries (a - b) mod 6. The program checks that a + b s is a multiple of 1 + s exactly when the digit
is 0, that two points have one digit exactly when their difference is such a multiple, and that the cell with the sides
1 + s and (1 + s)s = -5 + s has the determinant 6.
"""

import math

from mhb.figlib import WIDE, figure

S = math.sqrt(5)
PTS = [(a, b) for b in range(-1, 4) for a in range(-6, 6)]


def in_ideal(a, b):
    """(a + b s)/(1 + s) = (a + b s)(1 - s)/6 has integer coordinates."""
    return (a + 5 * b) % 6 == 0 and (b - a) % 6 == 0


assert all(in_ideal(a, b) == ((a - b) % 6 == 0) for a, b in PTS)
assert all(in_ideal(p[0] - q[0], p[1] - q[1]) == ((p[0] - p[1] - q[0] + q[1]) % 6 == 0) for p in PTS for q in PTS)
U, V = (1, 1), (-5, 1)                                   # 1 + s and (1 + s)s
assert abs(U[0] * V[1] - U[1] * V[0]) == 6 and in_ideal(*U) and in_ideal(*V)
assert U[0] * V[0] + 5 * U[1] * V[1] == 0                # the cell is a rectangle

ALT = ("Five rows of digits from 0 to 5 at the points of Z[sqrt(-5)]. Each row counts up by one from left to right, "
       "and each row is shifted by one step against the next. The digits 0 are circled. A large shaded rectangle has "
       "four of them as corners, and a small shaded rectangle is a cell of the ring.")


@figure("t2-idfn-norm", size=(WIDE - 0.25, 3.0), alt=ALT)
def plot(c):
    c.region([(x, y * S) for x, y in ((0, 0), U, (U[0] + V[0], U[1] + V[1]), V)], color="accent")
    c.region([(3, 0), (4, 0), (4, S), (3, S)], color="muted", k=0.7)
    for a, b in PTS:
        zero = (a - b) % 6 == 0
        if zero:
            c.circle((a, b * S), 0.36, color="accent", width=0.8, fill="white")
        c.label((a, b * S), str((a - b) % 6), pos="center", size="footnotesize", color="accent" if zero else "ink")
