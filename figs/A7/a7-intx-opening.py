"""A7, Chapter 5, fig:intx-opening. The lattice Z[omega] with omega = (1 + sqrt(-3))/2, and Z[sqrt(-3)] inside it.

The point a + b omega sits at (a + b/2, b sqrt(3)/2). It lies in Z[sqrt(-3)] exactly when b is even, since
sqrt(-3) = 2 omega - 1. Filled points are Z[sqrt(-3)], hollow points the rest of Z[omega]. The program checks that
omega is a root of x^2 - x + 1, that sqrt(-3) = 2 omega - 1, and that the sublattice has index 2.
"""

import math

from mhb.figlib import WIDE, figure

OMEGA = complex(0.5, math.sqrt(3) / 2)
assert abs(OMEGA ** 2 - OMEGA + 1) < 1e-12
ROOT = 2 * OMEGA - 1
assert abs(ROOT ** 2 + 3) < 1e-12   # sqrt(-3) = 2 omega - 1, so a + b omega is in Z[sqrt(-3)] iff b is even
# basis 1, omega of Z[omega] and basis 1, 2 omega - 1 of Z[sqrt(-3)]: the change of basis has determinant 2
assert 1 * 2 - 0 * (-1) == 2

ALT = ("A triangular lattice of dots in the complex plane. Rows alternate: the rows through 0 and through sqrt(-3) "
       "have filled dots, the rows between them have hollow dots. The dots 0, 1, omega and sqrt(-3) are labeled.")

COL = "accent"
XMAX = 2.3


def spot(a, b):
    z = a + b * OMEGA
    return (z.real, z.imag)


@figure("a7-intx-opening", size=(WIDE * 0.75, 2.3), alt=ALT)
def opening(c):
    c.segment((-XMAX - 0.2, 0), (XMAX + 0.2, 0), color="muted", width=0.4)
    c.segment((0, -1.9), (0, 1.9), color="muted", width=0.4)
    for b in range(-2, 3):
        for a in range(-4, 5):
            x, y = spot(a, b)
            if abs(x) <= XMAX:
                c.point((x, y), color=COL, hollow=b % 2 != 0, r=2.0)
    c.label(spot(0, 0), "0", pos="below left", size="footnotesize")
    c.label(spot(1, 0), "1", pos="below", size="footnotesize")
    c.label(spot(0, 1), r"\omega", pos="right", size="footnotesize", halo=True)
    c.label(spot(-1, 2), r"\sqrt{-3}", pos="right", size="footnotesize", halo=True)
