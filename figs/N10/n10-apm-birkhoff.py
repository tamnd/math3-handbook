"""N10, Chapter 12, fig:apm-birkhoff. The two periodic orbits of type 1/3 of the standard map at K = 0.8, between two
invariant circles.

The program follows orbits from (pi, r) for 13 values of r from 2.1 to 2.7, 3000 steps each on the lift, and marks the
cells of a grid of 200 by 72 on [0, 2 pi] x [1.2, 3.2] that they visit. The orbits from r = 2.1 and r = 2.7 are
drawn in the accent: the program checks that along both a tangent vector grows slowly (mean log stretch below 0.01)
and that their rotation numbers, (theta_n - theta_0)/(2 pi n), are 0.291 and 0.425 to three digits, on either side
of 1/3. The dots are the orbit of type 1/3 through theta = pi (residue 0.15 to two digits, elliptic: it sits in the
middle of three islands) and the hollow dots the one through theta = 0 (residue -0.15 to two digits, hyperbolic:
it sits where the islands meet), both found by Newton's method.
"""

import math

import numpy as np

from apmkit import TWO_PI, orbit_points, periodic_orbit, residue, standard_lift, stretch
from chaokit import draw_cells

from mhb.figlib import FULL, figure, style

K = 0.8
Y0, Y1, NX, NY = 1.2, 3.2, 200, 72
RS = np.linspace(2.1, 2.7, 13)
th, r = np.full_like(RS, math.pi), RS.copy()
TH, RR = [th], [r]
for _ in range(3000):
    th, r = standard_lift(K, th, r)
    TH.append(th)
    RR.append(r)
TH, RR = np.array(TH), np.array(RR)
ROT = (TH[-1] - TH[0]) / (TWO_PI * 3000)
assert round(ROT[0], 3) == 0.291 and round(ROT[-1], 3) == 0.425
LY = stretch(K, np.full(2, math.pi), RS[[0, -1]], 3000)
assert np.all(LY < 0.01)


def grid(t, y):
    t = np.mod(t, TWO_PI)
    keep = (y >= Y0) & (y < Y1)
    i = (t[keep] / TWO_PI * NX).astype(int)
    j = ((y[keep] - Y0) / (Y1 - Y0) * NY).astype(int)
    return set(zip(i.tolist(), j.tolist()))


INNER = grid(TH[:, 1:-1].ravel(), RR[:, 1:-1].ravel())
E = periodic_orbit(K, 1, 3, math.pi)
H = periodic_orbit(K, 1, 3, 0.0)
RE, RH = residue(K, E), residue(K, H)
assert round(RE, 2) == 0.15 and round(RH, 2) == -0.15
EP, HP = orbit_points(E, 1), orbit_points(H, 1)


def circle(k):
    t, y = np.mod(TH[:, k], TWO_PI), RR[:, k]
    o = np.argsort(t)
    return list(zip(t[o], y[o]))


ALT = ("A strip of the (theta, r) cylinder, theta from 0 to 2 pi and r from 1.2 to 3.2. Two accent wavy lines cross "
       "it, the lower one swinging between r = 1.35 and r = 2.4 and the upper one between r = 2.35 and r = 3.15. "
       "Between them, grey rings form a chain of three islands around r = 2.2, with other small islands; a dot sits "
       "in the middle of each island, and a hollow dot between each two neighbouring islands.")


@figure("n10-apm-birkhoff", size=(FULL, 2.1), aspect="auto", alt=ALT)
def birkhoff(c):
    c.view(-0.8, TWO_PI + 0.2, Y0 - 0.35, Y1 + 0.05)
    draw_cells(c, INNER, 0, TWO_PI, Y0, Y1, NX, NY, color="ink", k=0.55)
    c.path([(0, Y0), (TWO_PI, Y0), (TWO_PI, Y1), (0, Y1)], color="muted", closed=True, width=style.AXIS)
    for k in (0, -1):
        c.path(circle(k), color="accent", width=style.CURVE)
    for p in zip(*EP):
        c.point(p, r=2.0)
    for t, y in zip(*HP):
        for tt in (t, t - TWO_PI) if t > 6 else (t,):
            c.point((tt, y), r=2.0, hollow=True)
    for t, s in ((0, "0"), (math.pi, r"\pi"), (TWO_PI, r"2\pi")):
        c.label((t, Y0), s, pos="below", size="footnotesize")
    for y in (2.0, 2.5, 3.0):
        c.label((0, y), f"{y:g}", pos="left", size="footnotesize")
    c.label((-0.55, (Y0 + Y1) / 2), "r", pos="left")
