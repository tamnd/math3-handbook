"""A3, Chapter 2, fig:cos-cayley-dihedral. The Cayley graph of D_6 for the generators r and s.

D_6 acts on the vertices 0, ..., 5 of a regular hexagon: r turns i to i + 1 and s sends i to -i. An edge joins x to xr
(an arrow) and x to xs (a dashed line). The program builds the twelve elements as permutations, puts r^k on the inner
hexagon and r^k s on the outer one at the same angle, and checks the two facts that the picture shows: (r^k s) r is
r^(k-1) s, so the outer arrows run the other way, and (r^k) s is r^k s, so each dashed line is a spoke.
"""

import math

from mhb.figlib import figure

N = 6
E = tuple(range(N))
R = tuple((i + 1) % N for i in range(N))
S = tuple((-i) % N for i in range(N))


def mul(p, q):
    return tuple(p[q[i]] for i in range(N))        # first q, then p


ROT = [E]
for _ in range(N - 1):
    ROT.append(mul(R, ROT[-1]))
REF = [mul(x, S) for x in ROT]
assert len(set(ROT + REF)) == 2 * N
for k in range(N):
    assert mul(REF[k], R) == REF[(k - 1) % N]
    assert mul(ROT[k], R) == ROT[(k + 1) % N]


def at(k, r):
    t = math.radians(90 + 60 * k)
    return (r * math.cos(t), r * math.sin(t))


def pw(k):
    return "e" if k == 0 else ("r" if k == 1 else f"r^{k}")


ALT = ("Two concentric hexagons. The inner hexagon has the vertices e, r, r squared up to r to the fifth, joined by "
       "arrows going counterclockwise. The outer hexagon has the vertices s, rs, up to r to the fifth s, joined by "
       "arrows going clockwise. Six dashed spokes join r to the k to r to the k times s.")


def shrink(p, q, d=0.17):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    return [(p[0] + d * dx / L, p[1] + d * dy / L), (q[0] - d * dx / L, q[1] - d * dy / L)]


@figure("a3-cos-cayley-dihedral", size=(3.0, 2.9), alt=ALT)
def dihedral(c):
    r0, r1 = 0.85, 1.75
    for k in range(N):
        c.path(shrink(at(k, r0), at(k + 1, r0)), color="series1", width=0.8, arrow="->")
        c.path(shrink(at(k, r1), at(k - 1, r1)), color="series1", width=0.8, arrow="->")
        c.path(shrink(at(k, r0), at(k, r1)), color="series2", width=0.8, dash="dashed")
    for k in range(N):
        c.point(at(k, r0), r=1.8)
        c.point(at(k, r1), r=1.8)
        c.label(at(k, r0 - 0.3), pw(k), pos="center", size="footnotesize")
        c.label(at(k, r1 + 0.32), ("" if k == 0 else pw(k)) + "s", pos="center", size="footnotesize")
