"""T2, Chapter 7, fig:unth-regulator. Two cells of one unit lattice in the plane of the first two logarithms.

The field is Q(a) with a^3 + a^2 - 2a - 1 = 0. The program checks that the determinants of a, 1 + a and of a, a(1 + a)
are equal up to sign, 0.525...
"""

import math

from mhb.figlib import WIDE, figure

A = [2 * math.cos(2 * math.pi * k / 7) for k in (1, 2, 3)]
assert all(abs(a ** 3 + a ** 2 - 2 * a - 1) < 1e-12 for a in A) and int(1000 * A[0]) == 1246
V = [math.log(abs(a)) for a in A[:2]]
W = [math.log(abs(1 + a)) for a in A[:2]]
P = (V[0] + W[0], V[1] + W[1])


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


assert int(1000 * abs(det(V, W))) == 525 and math.isclose(abs(det(V, W)), abs(det(V, P)))
M, N = 1.75, 1.6
PTS = [(k * V[0] + n * W[0], k * V[1] + n * W[1]) for k in range(-9, 10) for n in range(-9, 10)]
PTS = [p for p in PTS if abs(p[0]) <= M and abs(p[1]) <= N]
S = (V[0] + P[0], V[1] + P[1])
U = (-V[0], -V[1])
ALT = ("A lattice of dots in the plane. Two shaded parallelograms with corners at lattice points share the origin. One is "
       "spanned by the vectors of a and 1 + a, the other by the vectors of a and a(1 + a). They have the same area.")


@figure("t2-unth-regulator", size=(WIDE * 0.9, 3.4), alt=ALT)
def plot(c):
    c.region([(0, 0), tuple(V), P, tuple(W)], color="accent")
    c.region([(0, 0), tuple(V), S, P], color="muted", k=0.75)
    c.axes(-M, M, -N, N, xlabel=r"x_1", ylabel=r"x_2", xticks=(), yticks=(), over=0.12, zero="")
    c.path([(0, 0), tuple(V), P, tuple(W)], closed=True, color="accent", width=0.8)
    c.path([(0, 0), tuple(V), S, P], closed=True, color="muted", width=0.8)
    for p in PTS:
        c.point(p, color="ink", r=1.8)
    c.arrow((0, 0), tuple(V), color="ink")
    c.arrow((0, 0), tuple(W), color="accent")
    c.arrow((0, 0), P, color="ink")
    c.label(tuple(V), "a", pos="left", size="footnotesize", gap=6)
    c.label(tuple(W), "1 + a", pos="above right", size="footnotesize", gap=5)
    c.label(P, "a(1 + a)", pos="right", size="footnotesize", gap=6)
