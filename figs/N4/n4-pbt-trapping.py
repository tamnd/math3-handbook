"""N4, Chapter 12, fig:pbt-trapping. The trapping region of prop:pbt-van-der-pol for mu = 1 in the Lienard plane
x' = y - F(x), y' = -x with F(x) = x^3/3 - x.

The half orbit from (0, alpha) with alpha = 4 runs by rk4 with h = 0.001 until x changes sign, and the end point
(0, -beta) is found by linear interpolation. The program checks that beta < alpha (beta is 2.187 to three places), that y
decreases along the half orbit, that the field (y, 0) on the segments {0} x [beta, alpha] and {0} x [-alpha, -beta]
points into the region, and that the cycle (the fixed point of the return map to the positive x axis) lies inside
the region and reaches |y| = 2.17 to two places. The proof's own bound needs alpha > 18.3, which the program
computes from the constant c of eq:pbt-lienard-balance.
"""

import math

import numpy as np
from n4kit import frame
from pbtkit import cycle, lienard, solve

from mhb.figlib import WIDE, figure, style

MU, ALPHA = 1.0, 4.0
F = lienard(MU)
P = solve(F, (0.0, ALPHA), 8.0, 8000)
k = next(i for i in range(1, len(P)) if P[i, 0] < 0)
fr = P[k - 1, 0] / (P[k - 1, 0] - P[k, 0])
END = P[k - 1] + fr * (P[k] - P[k - 1])
HALF = np.vstack([P[:k], [[0.0, END[1]]]])
BETA = -END[1]
assert abs(BETA - 2.187) < 1e-3, BETA
assert np.all(np.diff(HALF[:, 1]) < 0)
for y in np.linspace(BETA, ALPHA, 9):
    assert F(np.array([0.0, y]))[0] > 0 and F(np.array([0.0, -y]))[0] < 0
C = (2 * math.sqrt(3) / 5 + 36 * math.sqrt(3)) * MU + (108 + 4 * math.sqrt(3)) * MU ** 2
assert abs(C / ((6 * math.sqrt(3) - 2 / 3) * MU) - 18.3) < 0.05
S, T, CYC = cycle(F, (0, 0), (1, 0), 1.5, 2.5, 0.004)
assert abs(np.abs(CYC[:, 1]).max() - 2.17) < 0.01
REGION = [tuple(map(float, p)) for p in HALF[::10]] + [(0.0, -ALPHA)] + \
         [tuple(map(float, -p)) for p in HALF[::10]] + [(0.0, ALPHA)]


def inside(p):
    """The point p lies in K: |y| <= alpha and between the two half orbits at its height."""
    x, y = p
    if abs(y) > ALPHA:
        return False
    xr = np.interp(-y, -HALF[:, 1], HALF[:, 0], left=0.0, right=0.0)
    xl = -np.interp(y, -HALF[:, 1], HALF[:, 0], left=0.0, right=0.0)
    return xl - 1e-9 <= x <= xr + 1e-9


assert all(inside(p) for p in CYC[::50])
BOX = (-3.0, 3.0, -4.6, 4.6)
XS = np.linspace(-2.6, 2.6, 200)

ALT = ("A tall window with the two axes. A grey region is bounded on the right by an orbit that starts at (0, 4), "
       "bulges right across a dashed S-shaped cubic and returns to the vertical axis lower down, on the left by the "
       "mirror image of this orbit, and by two short pieces of the vertical axis. An accent closed loop lies inside "
       "the region.")


@figure("n4-pbt-trapping", size=(WIDE, 2.8), alt=ALT)
def trapping(c):
    c.region(REGION, color="muted", k=0.88)
    frame(c, *BOX)
    cub = [(float(x), float(x ** 3 / 3 - x)) for x in XS if abs(x ** 3 / 3 - x) < 4.5]
    c.path(cub, color="muted", width=style.CTRL, dash="dashed")
    c.path([tuple(map(float, p)) for p in HALF[::10]], color="ink", width=style.VECTOR)
    c.path([tuple(map(float, -p)) for p in HALF[::10]], color="ink", width=style.VECTOR)
    c.path([tuple(map(float, p)) for p in CYC[::6]], color="accent", width=style.CURVE, closed=True)
    c.point((0, ALPHA), r"(0, \alpha)", pos="above right", r=1.8)
    c.point((0, -BETA), r"(0, -\beta)", pos="below right", r=1.8)
    c.point((0, -ALPHA), r"(0, -\alpha)", pos="below left", r=1.8)
    c.point((0, BETA), r"(0, \beta)", pos="above left", r=1.8)
    c.point((0, 0), color="ink", r=1.6)
    c.label((2.35, 2.35 ** 3 / 3 - 2.35), "y = F(x)", pos="right", size="scriptsize", halo=True)
