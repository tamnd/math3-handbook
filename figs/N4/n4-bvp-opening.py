"""N4, Chapter 7, fig:bvp-opening. Shooting for y'' = 3/2 y^2 on [0, 1] with y(0) = 4 and y(1) = 1.

Each curve is the solution of the initial value problem with y(0) = 4 and the slope y'(0) = m, from the classical
Runge-Kutta method with 2000 steps (alg:foe-rk4). The secant method on m (alg:bvp-shooting) finds the two slopes that
hit the target. The program checks that the slope -8 gives the exact solution 4/(1 + t)^2 to 1e-9, that the second
slope is -35.8585 to 1e-4, and that the misses of the other slopes have the signs the caption describes.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style
from n4kit import rk4

N = 2000


def shoot(m):
    ts, xs = rk4(lambda t, x: np.array([x[1], 1.5 * x[0] ** 2]), [4.0, m], 0.0, 1.0, N)
    return ts, xs[:, 0]


def miss(m):
    return shoot(m)[1][-1] - 1.0


def secant(m0, m1):
    f0, f1 = miss(m0), miss(m1)
    while abs(f1) > 1e-11:
        m0, m1 = m1, m1 - f1 * (m1 - m0) / (f1 - f0)
        f0, f1 = f1, miss(m1)
    return m1


M1, M2 = secant(-7.0, -9.0), secant(-30.0, -40.0)
assert abs(M1 + 8) < 1e-9 and abs(M2 + 35.8585) < 1e-4, (M1, M2)
TS, Y1 = shoot(M1)
assert np.max(np.abs(Y1 - 4 / (1 + TS) ** 2)) < 1e-9
MISSES = [-44.0, -40.0, -30.0, -20.0, -12.0, -4.0]
SIGNS = [np.sign(miss(m)) for m in MISSES]
assert SIGNS == [1, 1, -1, -1, -1, 1], SIGNS
_, Y2 = shoot(M2)
assert -10.8 < Y2.min() < -10.6

ALT = ("Curves that all start at height 4 at t = 0 with different downward slopes and bend upward. Thin grey curves "
       "end above or below the target point at t = 1, height 1. Two thick curves end exactly at the target: one "
       "falls gently, and the other dives to about minus 10.7 before it climbs back.")
H_IN = 2.4
TOP = 6.5


def clip(ts, ys):
    return [(float(t), float(y)) for t, y in zip(ts, ys) if y <= TOP]


@figure("n4-bvp-opening", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def opening(c):
    c.view(-0.08, 1.12, -12.5, 7.4)
    c.axes(0, 1.06, -12, 7, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[-10, -5, 4], over=0.05, halo=True)
    for m in MISSES:
        c.path(clip(*shoot(m)), color="muted", width=style.CTRL)
    c.path(clip(TS, Y1), color="series1", width=style.CURVE)
    c.path(clip(*shoot(M2)), color="series2", width=style.CURVE, dash="dashed")
    c.point((0.0, 4.0), color="ink")
    c.point((1.0, 1.0), color="ink", r=2.2)
    c.label((1.0, 1.0), "(1, 1)", pos="right", size="footnotesize", halo=True)
    c.label((0.28, 2.1), "m = -8", pos="above right", color="series1", size="footnotesize", halo=True)
    c.label((0.8, -11.0), "m = -35.86", pos="right", color="series2", size="footnotesize", halo=True)
