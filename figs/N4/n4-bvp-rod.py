"""N4, Chapter 7, fig:bvp-rod. The steady temperature -u'' = f in a rod [0, 1] with both ends at temperature 0.

Two sources with the same total heat 1: f = 1 along the whole rod, and f = 3 on the middle third. The temperatures
come from the finite difference method of alg:bvp-tridiagonal with 600 intervals, and the program checks them against
the exact solutions u = t(1 - t)/2 to 1e-12 and the piecewise quadratic of ex:bvp-rod to 1e-9, and the peaks
1/8 and 5/24. At the two jumps of the block source the program uses its mean value 3/2.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

N = 600
TS = np.linspace(0.0, 1.0, N + 1)


def f2(t):
    """The block source, with the mean value 3/2 at the two jumps, which are grid points for N = 600."""
    if min(abs(t - 1 / 3), abs(t - 2 / 3)) < 1e-12:
        return 1.5
    return 3.0 if 1 / 3 < t < 2 / 3 else 0.0


def thomas(l, d, u, r):
    n = len(d)
    c, x = np.zeros(n), np.zeros(n)
    m = d[0]
    x[0] = r[0] / m
    for i in range(1, n):
        c[i - 1] = u[i - 1] / m
        m = d[i] - l[i] * c[i - 1]
        x[i] = (r[i] - l[i] * x[i - 1]) / m
    for i in range(n - 2, -1, -1):
        x[i] -= c[i] * x[i + 1]
    return x


def solve(f):
    h = 1.0 / N
    k = N - 1
    r = np.array([h * h * f(t) for t in TS[1:-1]])
    y = thomas(-np.ones(k), 2 * np.ones(k), -np.ones(k), r)
    return np.concatenate([[0.0], y, [0.0]])


def exact2(t):
    s = min(t, 1 - t)
    return s / 2 if s <= 1 / 3 else s / 2 - 1.5 * (s - 1 / 3) ** 2


U1 = solve(lambda t: 1.0)
U2 = solve(f2)
assert np.max(np.abs(U1 - TS * (1 - TS) / 2)) < 1e-12
assert np.max(np.abs(U2 - np.array([exact2(t) for t in TS]))) < 1e-9
assert abs(U1[N // 2] - 1 / 8) < 1e-12 and abs(exact2(0.5) - 5 / 24) < 1e-15

ALT = ("Two panels over a rod from 0 to 1. Left: two heat sources, a constant level 1 along the whole rod (solid) "
       "and a block of height 3 on the middle third (dashed). Right: the two temperatures, both zero at the ends. "
       "The solid one is a parabola with peak 1/8, and the dashed one rises in straight lines to the middle third "
       "and has the higher peak 5/24.")
H_IN = 2.0


@figure("n4-bvp-rod", size=(FULL, H_IN), panels=2, aspect="auto", share=False, alt=ALT)
def rod(a, b):
    a.view(-0.12, 1.15, -0.45, 3.6)
    a.axes(0, 1.08, 0, 3.4, xlabel="t", ylabel="f", xticks=[1 / 3, 2 / 3, 1], yticks=[1, 2, 3],
           xticklabels=["1/3", "2/3", "1"], over=0.05)
    a.path([(0, 1), (1, 1)], color="series1", width=style.CURVE)
    a.path([(0, 0), (1 / 3, 0), (1 / 3, 3), (2 / 3, 3), (2 / 3, 0), (1, 0)], color="series2",
           width=style.CURVE, dash="dashed")
    a.caption = "the heat sources"
    b.view(-0.12, 1.15, -0.03, 0.245)
    b.axes(0, 1.08, 0, 0.23, xlabel="t", ylabel="u", xticks=[0.5, 1], yticks=[0.1, 0.2], over=0.012)
    b.path(list(zip(TS, U1)), color="series1", width=style.CURVE)
    b.path(list(zip(TS, U2)), color="series2", width=style.CURVE, dash="dashed")
    b.caption = "the temperatures"
