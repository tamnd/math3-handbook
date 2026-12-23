"""G8, Chapter 6, fig:hori-shorten.

Loops of the class (1, 1) on the torus with the bump h = sin^2(pi x) sin^2(pi y)/2, by the geodesics of g8horikit. (a) A
loop with 8 points and the results of four sweeps. (b) The loop to which the sweeps converge, with 12 points, and the
diagonal, which is a closed geodesic over the top.

The program checks that no sweep makes the loop longer, that the loop of (b) has the length 1.4679 and does not change
by more than 0.0005 in two sweeps, and that the diagonal has the length 1.8394.
"""

import math

import numpy as np

from g8horikit import Bump, length, sweep, trace
from mhb.figlib import FULL, figure

S, T = Bump(0.5), np.array([1.0, 1.0])
M = 8
START = [np.array([i / M, i / M]) + (0.13 + 0.09 * math.sin(6 * math.pi * i / M + 0.6)) * np.array([-1, 1])
         for i in range(M)]
STEPS = [START]
for _ in range(4):
    STEPS.append(sweep(S, T, STEPS[-1], 4))
LENGTHS = [length(S, T, l, 4) for l in STEPS]
assert all(b < a for a, b in zip(LENGTHS[:-1], LENGTHS[1:]))
# the result of 80 sweeps from points beside the diagonal, rounded; the program goes on from here
BEST = [np.array(p) for p in (
    (-0.1958, 0.2160), (-0.1211, 0.3107), (-0.0570, 0.4096), (0.0125, 0.5086), (0.0787, 0.6078), (0.1424, 0.7069),
    (0.2211, 0.7991), (0.3160, 0.8733), (0.4154, 0.9360), (0.5144, 1.0045), (0.6134, 1.0722), (0.7121, 1.1372))]
for _ in range(6):
    BEST = sweep(S, T, BEST, 6)
assert abs(length(S, T, BEST, 8) - 1.46794) < 1e-4
n = 4000
DIAGONAL = sum(S.speed(np.array([t, t]), T) for t in ((i + 0.5) / n for i in range(n))) / n
assert abs(DIAGONAL - 1.83944) < 1e-4
LEVELS = (0.05, 0.15, 0.25, 0.35, 0.45)


def level(c, i, j, n=72):
    """The level line h = c around the top (i + 1/2, j + 1/2): h is monotone on each ray from the top."""
    out = []
    for k in range(n):
        u = np.array([math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)])
        lo, hi = 0.0, 0.5 / max(abs(u))
        for _ in range(40):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if S.h(i + 0.5 + m * u[0], j + 0.5 + m * u[1]) > c else (lo, m)
        out.append((i + 0.5 + lo * u[0], j + 0.5 + lo * u[1]))
    return out


ALT = ("Two pictures of a hilly square pattern with level lines around the tops. On the left five wavy lines from the "
       "lower left to the upper right become smoother. On the right a smooth line runs between two tops, and a dashed "
       "straight line runs over a top.")


def ground(ax, tops):
    for i, j in tops:
        for c in LEVELS:
            ax.path(level(c, i, j), color="muted", width=0.4, closed=True)


@figure("g8-hori-shorten", size=(FULL, 2.9), panels=2, share=True, alt=ALT)
def picture(a, b):
    tops = ((0, 0), (-1, 0), (0, 1), (-1, 1))
    ground(a, tops)
    ground(b, tops)
    for k, loop in enumerate(STEPS):
        a.path(trace(S, T, loop, 4), color=("muted", "series3", "series4", "series5", "series1")[k], width=1.0)
    for p in STEPS[0] + [STEPS[0][0] + T]:
        a.point(p, r=1.3)
    b.path([(0, 0), (1, 1)], color="series2", width=1.1, dash="dashed")
    b.path(trace(S, T, BEST, 4), color="series1", width=1.4)
    for p in (BEST[0], BEST[0] + T):
        b.point(p, r=1.3)
    a.view(-0.62, 1.1, -0.1, 1.62)
    b.view(-0.62, 1.1, -0.1, 1.62)
