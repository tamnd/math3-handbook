"""A9, Chapter 11, fig:hwm-lattice-a2. The weight lattice and the root lattice of A_2.

The program solves <omega_i, alpha_j> = delta_ij, sorts the points a omega_1 + b omega_2 by the class of a - b modulo 3,
and checks that the class of 0 is the root lattice and that a cell of Q holds one point of each class.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
S = 0.95


def roots(a, b):
    """The coefficients of a omega_1 + b omega_2 on alpha_1 and alpha_2."""
    return F(2 * a + b, 3), F(a + 2 * b, 3)


def at(a, b):
    """The point a omega_1 + b omega_2, with omega_1 = eps_1 and omega_2 = -eps_3."""
    return tuple(S * (a * EPS[0][i] - b * EPS[2][i]) for i in (0, 1))


for i, (a, b) in enumerate([(1, 0), (0, 1)]):
    x, y = roots(a, b)
    assert (2 * x - y, -x + 2 * y) == ((1, 0), (0, 1))[i]
GRID = [(a, b) for a in range(-9, 10) for b in range(-9, 10)]
for a, b in GRID:
    assert ((a - b) % 3 == 0) == all(x.denominator == 1 for x in roots(a, b))
CELL = [(a, b) for a, b in GRID if all(0 <= x < 1 for x in roots(a, b))]
assert sorted((a - b) % 3 for a, b in CELL) == [0, 1, 2]
W, H = 3.1, 2.0
SHOWN = [p for p in GRID if abs(at(*p)[0]) <= W and abs(at(*p)[1]) <= H]
ALT = ("A triangular lattice of points. Large dots form the root lattice Q, a coarser triangular lattice that contains 0. "
       "Small dots and small rings are its two other cosets, those of omega_1 and omega_2. Arrows from 0: alpha_1 to the "
       "right, alpha_2 up and to the left at 120 degrees, omega_1 at 30 degrees and omega_2 straight up. The parallelogram "
       "of alpha_1 and alpha_2 is shaded and holds one point of each coset.")


@figure("a9-hwm-lattice-a2", size=(FULL, 3.4), alt=ALT)
def lattice(c):
    c.polygon([at(0, 0), at(2, -1), at(1, 1), at(-1, 2)], fill=tint("accent", 0.88), color="muted", width=0.5)
    for a, b in SHOWN:
        k = (a - b) % 3
        if k == 0:
            c.circle(at(a, b), 0.075, fill="ink", color="ink", width=0.5)
        elif k == 1:
            c.circle(at(a, b), 0.04, fill="accent", color="accent", width=0.5)
        else:
            c.circle(at(a, b), 0.055, fill="white", color="accent", width=0.9)
    for (a, b), color, name, pos in (((2, -1), "ink", r"\alpha_1", "below"), ((-1, 2), "ink", r"\alpha_2", "left"),
                                     ((1, 0), "accent", r"\omega_1", "right"), ((0, 1), "accent", r"\omega_2", "right")):
        p = at(a, b)
        d = math.hypot(*p)
        c.arrow((0, 0), (p[0] * (1 - 0.09 / d), p[1] * (1 - 0.09 / d)), color=color, width=1.2)
        c.label(p, name, pos=pos, size="small", gap=7, color=color)
    c.label((0, 0), "0", pos="below", size="small", gap=7)
