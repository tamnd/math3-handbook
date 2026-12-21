"""A8, Chapter 6, fig:mck-lines. The 6 lines through 0 in the plane over Z/5 and the action of B.

The program lists the 6 lines of (Z/5)^2 as sets of vectors and lets each upper triangular matrix act on them. It
checks that each element of B fixes L_0 = <(1, 0)>, that B has the two orbits {L_0} and the other five lines, and that
the matrix [[1, 1], [0, 1]] sends <(x, 1)> to <(x + 1, 1)>. The arrows draw this 5-cycle.
"""

import itertools
import math

from mhb.figlib import figure

Q = 5
VECS = [v for v in itertools.product(range(Q), repeat=2) if v != (0, 0)]


def line(v):
    return frozenset(((k * v[0]) % Q, (k * v[1]) % Q) for k in range(1, Q))


L0 = line((1, 0))
LX = [line((x, 1)) for x in range(Q)]
LINES = {line(v) for v in VECS}
assert len(LINES) == Q + 1 and LINES == {L0, *LX}


def act(m, ln):
    return frozenset(((m[0] * a + m[1] * b) % Q, (m[2] * a + m[3] * b) % Q) for a, b in ln)


B = [(a, b, 0, d) for a in range(1, Q) for b in range(Q) for d in range(1, Q)]
assert len(B) == (Q - 1) ** 2 * Q
assert all(act(m, L0) == L0 for m in B)
assert {act(m, LX[0]) for m in B} == set(LX)
U1 = (1, 1, 0, 1)
assert all(act(U1, LX[x]) == LX[(x + 1) % Q] for x in range(Q))

ALT = ("Six points on a circle. The top point is the line L_0 spanned by (1, 0). The other five points, clockwise, are "
       "the lines spanned by (x, 1) for x = 0 to 4. Arrows go from x to x + 1 around these five points, showing the "
       "action of the matrix with b = 1 in U. The top point has no arrow, since B fixes it.")


@figure("a8-mck-lines", size=(3.6, 2.6), alt=ALT)
def lines(c):
    r = 2.6
    ang = {"L0": 90.0}
    for x in range(Q):
        ang[x] = 30.0 - 60.0 * x

    def pt(k, rad=r):
        a = math.radians(ang[k])
        return (rad * math.cos(a), rad * math.sin(a))

    c.circle((0, 0), r, color="light", width=0.5)
    c.point(pt("L0"), r=2.0, color="series2")
    c.label(pt("L0", r + 0.45), r"L_0", pos="center")
    for x in range(Q):
        c.point(pt(x), r=2.0, color="series1")
        c.label(pt(x, r + 0.55), r"\langle (%d, 1) \rangle" % x, pos="center", size="footnotesize")
    for x in range(Q):
        p, q = pt(x, r - 0.25), pt((x + 1) % Q, r - 0.25)
        d = (q[0] - p[0], q[1] - p[1])
        n = math.hypot(*d)
        s = 0.18 / n
        c.arrow((p[0] + s * d[0], p[1] + s * d[1]), (q[0] - s * d[0], q[1] - s * d[1]), color="series1", width=0.8)
