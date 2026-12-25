"""A10, Chapter 6, fig:grco-opening. The four groups of order 8 with the cyclic subgroup <x> of order 4.

An element x^i u^e has the pair (i, e). A group is given by the sign of the action of u and by a with u^2 = x^a. The
program computes the squares of the coset and the numbers of elements of each order, which name the group.
"""

from collections import Counter
from math import cos, pi, sin

from mhb.figlib import FULL, figure

ALT = ("Four panels in two rows. Each panel has two rings of four dots. The left ring has the elements 1, x, x squared "
       "and x cubed, and the right ring has the elements u, x u, x squared u and x cubed u. Arrows lead from each dot "
       "of the right ring to its square in the left ring. For C4 times C2 the squares are 1 and x squared, for C8 they "
       "are x and x cubed, for D4 all squares are 1, and for Q8 all squares are x squared.")


def times(p, q, sign, a):
    (i, e), (j, f) = p, q
    return ((i + (sign * j if e else j) + (a if e and f else 0)) % 4, (e + f) % 2)


def order(p, sign, a):
    n, q = 1, p
    while q != (0, 0):
        q, n = times(q, p, sign, a), n + 1
    return n


GROUPS = [(r"C_4 \times C_2", 1, 0, {1: 1, 2: 3, 4: 4}), ("C_8", 1, 1, {1: 1, 2: 1, 4: 2, 8: 4}),
          ("D_4", -1, 0, {1: 1, 2: 5, 4: 2}), ("Q_8", -1, 2, {1: 1, 2: 1, 4: 6})]
for _, sg, a, profile in GROUPS:
    assert Counter(order((i, e), sg, a) for i in range(4) for e in range(2)) == profile

R = 0.72
POWER = ["{}", "x{}", "x^2{}", "x^3{}"]
A0, B0 = 62.0, 28.0                                     # the angle of 1 in the left ring and of u in the right ring


def ring(cx, cy, a0, i):
    t = (a0 - 90 * i) * pi / 180
    return cx + R * cos(t), cy + R * sin(t)


@figure("a10-grco-opening", size=(FULL, 2.75), alt=ALT)
def opening(c):
    for k, (name, sg, a, _) in enumerate(GROUPS):
        ox, oy = (k % 2) * 6.7, -(k // 2) * 3.35
        left, right = (ox - 1.65, oy), (ox + 1.65, oy)
        for m in (left, right):
            c.circle(m, R, color="light", width=0.8)
        for i in range(4):
            j, e = times((i, 1), (i, 1), sg, a)
            assert e == 0
            p, q = ring(*right, B0, i), ring(*left, A0, j)
            d = ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5
            f = 0.1 / d
            c.arrow((p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1])),
                    (q[0] + f * (p[0] - q[0]), q[1] + f * (p[1] - q[1])), color="accent", width=0.7)
        for i in range(4):
            c.point(ring(*left, A0, i), POWER[i].format("") if i else "1", pos=A0 - 90 * i, r=2.0, size="footnotesize",
                    halo=True)
            c.point(ring(*right, B0, i), POWER[i].format("u"), pos=B0 - 90 * i, r=2.0, size="footnotesize", halo=True)
        c.label((ox, oy + 1.25), name, pos="center")
        c.label((ox, oy - 1.3), ("uxu^{-1} = x" if sg == 1 else "uxu^{-1} = x^{-1}") + r",\ \ u^2 = "
                + ("1" if a == 0 else POWER[a].format("")), pos="center", size="footnotesize")
