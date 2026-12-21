"""A8, Chapter 7, fig:bpq-lattice. The ring Z[omega] as a lattice in the plane.

The program stores a + b omega as the pair (a, b) and multiplies with omega^2 = -1 - omega. It checks that
(2 + omega)(1 - omega) = 3, that omega^3 = 1, and that the products of lattice points stay in the lattice (they are
pairs of integers). It also checks in floating point that the pair (a, b) sits at a + b omega in the plane.
"""

import cmath
import math

from mhb.figlib import WIDE, figure

W = cmath.exp(2j * math.pi / 3)


def mul(u, v):
    a, b = u
    c, d = v
    # (a + b w)(c + d w) = ac + (ad + bc) w + bd w^2, with w^2 = -1 - w
    return (a * c - b * d, a * d + b * c - b * d)


def at(u):
    z = u[0] + u[1] * W
    return (z.real, z.imag)


assert mul((2, 1), (1, -1)) == (3, 0)
assert mul(mul((0, 1), (0, 1)), (0, 1)) == (1, 0)
for u in ((2, 1), (1, -1), (-1, 2)):
    for v in ((0, 1), (3, -2)):
        z = (u[0] + u[1] * W) * (v[0] + v[1] * W)
        assert abs(complex(*at(mul(u, v))) - z) < 1e-12

ALT = ("Points of a triangular lattice, the numbers a plus b omega with integers a and b, in the plane. Arrows from "
       "0 to 1 and from 0 to omega mark the basis. The points 2 plus omega and 1 minus omega are marked, one above "
       "and one below the real axis, and their product 3 is marked on the real axis.")

PTS = [(a, b) for a in range(-4, 7) for b in range(-3, 4)]
X0, X1, Y0, Y1 = -2.3, 3.6, -1.9, 1.9


@figure("a8-bpq-lattice", size=(WIDE, 2.4), alt=ALT)
def lattice(c):
    c.view(X0, X1, Y0, Y1)
    c.segment((X0, 0), (X1, 0), color="light", width=0.4)
    c.segment((0, Y0), (0, Y1), color="light", width=0.4)
    for u in PTS:
        x, y = at(u)
        if X0 + 0.1 < x < X1 - 0.1 and Y0 + 0.1 < y < Y1 - 0.1:
            c.point((x, y), color="muted", r=1.2)
    c.arrow((0, 0), at((1, 0)), color="ink", width=0.9)
    c.arrow((0, 0), at((0, 1)), color="ink", width=0.9)
    c.label(at((1, 0)), "1", pos="below", gap=3)
    c.label(at((0, 1)), r"\omega", pos="left", gap=3)
    c.label((0, 0), "0", pos="below left", gap=3)
    c.point(at((2, 1)), r"2+\omega", pos="above", color="accent", r=2.2, halo=True)
    c.point(at((1, -1)), r"1-\omega", pos="below", color="accent", r=2.2, halo=True)
    c.point(at((3, 0)), "3", pos="above right", color="accent", r=2.2, halo=True)
