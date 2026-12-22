"""T2, Chapter 8, fig:qfld-composition. For d = -23 the ideals p2, its square, and its conjugate.

A number (x + y sqrt(-23))/2 is the pair (x, y). The program computes the products of the generators, checks that they
span Z4 + Z(5 + s)/2 of index 4, and that the factor (-3 + s)/4 of norm 2 carries the basis 2, (1 - s)/2 of the
conjugate to the basis (-3 + s)/2, (5 + s)/2 of the square, whose norms are 8 and 12.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure

D = -23


def mul(u, v):
    return (F(u[0] * v[0] + D * u[1] * v[1], 2), F(u[0] * v[1] + u[1] * v[0], 2))


def norm(u):
    return F(u[0] * u[0] - D * u[1] * u[1], 4)


def in_p(u):                                          # Z2 + Z(1 + s)/2
    return (u[0] - u[1]) % 4 == 0


def in_p_conj(u):
    return (u[0] + u[1]) % 4 == 0


def in_square(u):                                     # Z4 + Z(5 + s)/2
    return (u[0] - 5 * u[1]) % 8 == 0


INTS = [(x, y) for x in range(-20, 21) for y in range(-5, 6) if (x - y) % 2 == 0]
GEN = [(4, 0), (1, 1)]
PROD = [mul(u, v) for u in GEN for v in GEN]
assert all(in_square(u) for u in PROD)
dets = [abs(u[0] * v[1] - u[1] * v[0]) for u in PROD for v in PROD]
assert math.gcd(*(int(t) for t in dets)) == 8         # 8 = 4 * 2, and 2 belongs to all integers: the index is 4
FACTOR = (F(-3, 2), F(1, 2))
assert norm(FACTOR) == 2
assert mul(FACTOR, (4, 0)) == (-3, 1) and mul(FACTOR, (1, -1)) == (5, 1)
assert in_p_conj((4, 0)) and in_p_conj((1, -1)) and in_square((-3, 1)) and in_square((5, 1))
assert norm((-3, 1)) == 8 and norm((5, 1)) == 12 and norm((4, 0)) == 4 and norm((1, -1)) == 6

ALT = ("Three panels with the lattice of integers for -23 in grey and an ideal in colour with one shaded cell. Left and "
       "right the cell has the horizontal side 2, and the two pictures are mirror images. In the middle the points of "
       "the ideal are half as dense, and the cell stands on its corner 0. It has the same shape as the right cell and "
       "is larger.")

H = math.sqrt(-D) / 2


@figure("t2-qfld-composition", size=(FULL, 2.4), panels=3, alt=ALT)
def plot(*cs):
    data = ((in_p, (4, 0), (1, 1), r"$\mathfrak{p}_2$"), (in_square, (-3, 1), (5, 1), r"$\mathfrak{p}_2^2$"),
            (in_p_conj, (4, 0), (-1, 1), r"$\mathfrak{p}_2'$"))
    for c, (inside, u, v, name) in zip(cs, data):
        assert inside(u) and inside(v)
        cell = [(0, 0), u, (u[0] + v[0], u[1] + v[1]), v]
        c.region([(x / 2, y * H) for x, y in cell], color="accent", edge="accent", width=0.8)
        for x, y in INTS:
            if -7 <= x <= 9 and -1 <= y <= 2:
                c.point((x / 2, y * H), color="accent" if inside((x, y)) else "muted",
                        r=2.1 if inside((x, y)) else 0.9)
        c.label((0, 0), "0", pos="below", size="footnotesize")
        c.caption = name
