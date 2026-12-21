"""C4, Chapter 12, fig:ncvx-piyavskii. Piyavskii's sawtooth after 3, 6 and 12 evaluations.

f(x) = sin x + sin(10x/3) on [2.7, 7.5] has |f'| <= 1 + 10/3, so L = 13/3, three local minima, and its minimum
-1.8996 at x = 5.1457. Piyavskii's algorithm (alg:ncvx-piyavskii, a copy of Piyavskii in examples/C4/nonconvex)
evaluates f at 2.7 and 7.5 and then at the least point of the sawtooth max_i (f(x_i) - L|x - x_i|). Each panel draws f,
the sawtooth of the first k evaluations, and the evaluated points. The program checks that the sawtooth lies below f,
that its least value is a lower bound of the minimum, and that one of the twelve points is within 0.03 of the
minimizer."""

import math

import numpy as np

from _c4ncvx import piyavskii
from mhb.figlib import FULL, figure

A, B, L = 2.7, 7.5, 13 / 3


def f(x):
    return math.sin(x) + math.sin(10 * x / 3)


GRID = np.linspace(A, B, 48001)
FMIN = min(f(x) for x in GRID)
XMIN = GRID[[f(x) for x in GRID].index(FMIN)]
assert abs(FMIN + 1.8996) < 1e-4 and abs(XMIN - 5.1457) < 1e-3
assert max(abs(math.cos(x) + 10 / 3 * math.cos(10 * x / 3)) for x in GRID) <= L
PTS, _, _ = piyavskii(f, A, B, L, 0.0, 12)
assert len(PTS) == 12


def saw(pts):
    return lambda x: max(f(p) - L * abs(x - p) for p in pts)


for k in (3, 6, 12):
    s = saw(PTS[:k])
    vals = [s(x) for x in GRID]
    assert all(v <= f(x) + 1e-12 for v, x in zip(vals, GRID)) and min(vals) <= FMIN
assert min(abs(p - XMIN) for p in PTS[:12]) < 0.03

ALT = ("Three panels, each with the graph of sin x + sin(10x/3) on [2.7, 7.5], a wave with three valleys, the "
       "deepest near x = 5.15. Below the graph lies a sawtooth of straight pieces of slope 13/3 and -13/3 with its "
       "peaks at the evaluated points. After 3 evaluations the sawtooth is far below the curve; after 6 it is close "
       "near the evaluated points; after 12 the evaluations crowd into the deepest valley and the lowest tooth is "
       "close to the minimum.")


@figure("c4-ncvx-piyavskii", size=(FULL, 1.9), panels=3, aspect="auto", alt=ALT)
def sawtooth(a, b, c):
    for cv, k in zip((a, b, c), (3, 6, 12)):
        cv.view(2.3, 7.9, -7.6, 2.6)
        cv.axes(2.7, 7.5, -6.6, 2.2, ylabel="", origin=(2.7, -6.6), zero="", xticks=[3, 5, 7], yticks=[-6, -4, -2, 0, 2],
                over=0.2)
        cv.function(f, A, B, color="series1", n=300)
        s = saw(PTS[:k])
        q = sorted(PTS[:k])
        xs = q + [(u + v) / 2 + (f(u) - f(v)) / (2 * L) for u, v in zip(q, q[1:])]  # the peaks and the teeth
        xs = sorted(xs)
        cv.path([(x, s(x)) for x in xs], color="series2", width=0.8)
        for p in PTS[:k]:
            cv.point((p, f(p)), color="ink", r=1.2)
        cv.caption = f"{k} evaluations"
