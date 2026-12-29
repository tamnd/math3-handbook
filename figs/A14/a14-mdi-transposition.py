"""A14, Chapter 2, fig:mdi-transposition. Two transposed intervals [a meet b, b] and [a, a join b] as opposite sides
of a parallelogram, with x -> x join a and y -> y meet b drawn as arrows. Checked: in the divisors of 60 with a = 12
and b = 10, the two maps are inverse bijections between the two intervals, as the picture claims for a modular
lattice; the two intervals are drawn parallel; each arrow goes from the first interval to the second or back."""

import math

from mhb.figlib import figure

A, B = 12, 10
DIV = [d for d in range(1, 61) if 60 % d == 0]
LOW = [d for d in DIV if B % d == 0 and d % math.gcd(A, B) == 0]          # [a meet b, b]
HIGH = [d for d in DIV if math.lcm(A, B) % d == 0 and d % A == 0]         # [a, a join b]
PHI = {x: math.lcm(x, A) for x in LOW}
PSI = {y: math.gcd(y, B) for y in HIGH}
assert sorted(PHI.values()) == sorted(HIGH) and all(PSI[PHI[x]] == x for x in LOW)

M, P_A, P_B = (0.0, 0.0), (1.5, 0.8), (-0.9, 1.3)
TOP = (P_A[0] + P_B[0], P_A[1] + P_B[1])


def along(p, q, t):
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


X, XA = along(M, P_B, 0.3), along(P_A, TOP, 0.3)
Y, YB = along(P_A, TOP, 0.7), along(M, P_B, 0.7)
assert abs((P_B[0] - M[0]) * (TOP[1] - P_A[1]) - (P_B[1] - M[1]) * (TOP[0] - P_A[0])) < 1e-12   # parallel

ALT = ("A parallelogram with a meet b at the bottom, b on the left, a on the right and a join b at the top. The left "
       "lower side and the right upper side are drawn thick and in color. An arrow labeled phi goes from a point x "
       "on the left side to the point x join a on the right side, and an arrow labeled psi goes from a higher point "
       "y on the right side back to y meet b on the left side.")


@figure("a14-mdi-transposition", size=(2.8, 2.0), alt=ALT)
def transposition(c):
    c.segment(M, P_A, color="muted", width=0.5)
    c.segment(P_B, TOP, color="muted", width=0.5)
    c.segment(M, P_B, color="accent", width=1.2)
    c.segment(P_A, TOP, color="accent", width=1.2)
    c.arrow(X, XA, color="ink")
    c.arrow(Y, YB, color="ink")
    c.label(along(X, XA, 0.5), r"\varphi", pos="below")
    c.label(along(Y, YB, 0.5), r"\psi", pos="above")
    c.point(M, label=r"a \wedge b", pos="below", r=2.0)
    c.point(P_A, label="a", pos="right", r=2.0)
    c.point(P_B, label="b", pos="left", r=2.0)
    c.point(TOP, label=r"a \vee b", pos="above", r=2.0)
    c.point(X, label="x", pos="left", r=1.6)
    c.point(XA, label=r"x \vee a", pos="right", r=1.6)
    c.point(Y, label="y", pos="right", r=1.6)
    c.point(YB, label=r"y \wedge b", pos="left", r=1.6)
