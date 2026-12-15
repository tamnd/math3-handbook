"""A3, Chapter 11, fig:pres-dihedral-relations. The relations of D_4 as closed walks in its Cayley graph.

D_4 acts on the corners 0, 1, 2, 3 of a square: r turns i to i + 1 and s sends i to -i. An edge joins x to xr and x to
xs. The program builds the eight elements, checks that the walk from e that reads r r r r closes (the inner square),
and that the walk e, s, sr, srs, srsr closes and visits e, s, r^3 s, r^3, as drawn. The relator s s gives the walk
along one spoke and back.
"""

import math

from mhb.figlib import figure

N = 4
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

walk = [E]
for g in (S, R, S, R):
    walk.append(mul(walk[-1], g))
assert walk == [E, REF[0], REF[3], ROT[3], E]
x = E
for _ in range(4):
    x = mul(x, R)
assert x == E and mul(S, S) == E


def at(k, r):
    t = math.radians(90 + 90 * k)
    return (r * math.cos(t), r * math.sin(t))


def pw(k):
    return "e" if k == 0 else ("r" if k == 1 else f"r^{k}")


ALT = ("The Cayley graph of D_4: an inner square of rotations e, r, r squared, r cubed with counterclockwise arrows, an "
       "outer square of reflections with clockwise arrows, and four dashed spokes. The inner square is shaded as the "
       "closed walk r r r r. A second shaded quadrilateral through e, s, r cubed s and r cubed is the closed walk "
       "s r s r.")


def shrink(p, q, d=0.17):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    return [(p[0] + d * dx / L, p[1] + d * dy / L), (q[0] - d * dx / L, q[1] - d * dy / L)]


@figure("a3-pres-dihedral-relations", size=(3.0, 2.9), alt=ALT)
def dihedral(c):
    r0, r1 = 0.8, 1.75
    c.region([at(k, r0) for k in range(N)], color="series1", k=0.82)
    c.region([at(0, r0), at(0, r1), at(3, r1), at(3, r0)], color="series2", k=0.75)
    for k in range(N):
        c.path(shrink(at(k, r0), at(k + 1, r0)), color="series1", width=0.8, arrow="->")
        c.path(shrink(at(k, r1), at(k - 1, r1)), color="series1", width=0.8, arrow="->")
        c.path(shrink(at(k, r0), at(k, r1)), color="series2", width=0.8, dash="dashed")
    for k in range(N):
        c.point(at(k, r0), r=1.8)
        c.point(at(k, r1), r=1.8)
        c.label(at(k, r0 - 0.3), pw(k), pos="center", size="footnotesize")
        c.label(at(k, r1 + 0.32), ("" if k == 0 else pw(k)) + "s", pos="center", size="footnotesize")
    c.label((0, 0), "r^4", pos="center", size="footnotesize", color="series1")
    m = [(at(0, r0)[i] + at(0, r1)[i] + at(3, r1)[i] + at(3, r0)[i]) / 4 for i in range(2)]
    c.label(m, "(sr)^2", pos="center", size="footnotesize", color="series2")
