"""N12, Chapter 1, fig:ubd-core. Cutting off phi(x) = 1/(1 + x^2) in the graph norm of -d^2/dx^2.

chi is the smooth step that is 1 on [-1, 1] and 0 outside [-2, 2], chi(x) = s(2 - |x|) for 1 < |x| < 2 with
s(t) = f(t)/(f(t) + f(1 - t)) and f(t) = exp(-1/t). The program computes the graph norm distance
d(R)^2 = ||w||^2 + ||w''||^2, w = (1 - chi(x/R)) phi, by Simpson's rule on [R, 2R] (with w'' by central differences)
and in closed form or on a logarithmic grid on [2R, infinity). It checks the closed form against the grid, that
d(R) R^{3/2} settles (it changes by less than 1 percent from R = 50 to R = 100), and that this limit is the one of
the L^2 norm alone, so that the term ||w''|| is negligible.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(t):
    return np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0.0)


def chi(x):
    t = np.abs(np.asarray(x, dtype=float))
    s = f(2 - t) / (f(2 - t) + f(t - 1))
    return np.where(t <= 1, 1.0, np.where(t >= 2, 0.0, s))


def phi(x):
    return 1 / (1 + x * x)


def phi2(x):   # the second derivative of phi
    return (6 * x * x - 2) / (1 + x * x) ** 3


def simpson(y, h):
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


def dist(R, m=4000):
    x = np.linspace(R, 2 * R, m + 1)
    h = 1e-4 * R
    w = lambda x: (1 - chi(x / R)) * phi(x)
    w2 = (w(x + h) - 2 * w(x) + w(x - h)) / (h * h)
    mid = simpson(w(x) ** 2 + w2 ** 2, R / m)
    a = 2 * R   # beyond 2R, w = phi
    tail_l2 = math.pi / 4 - (a / (2 * (1 + a * a)) + math.atan(a) / 2)
    t = np.linspace(math.log(a), math.log(a * 1e4), 20001)
    xs = np.exp(t)
    tail_d2 = simpson(phi2(xs) ** 2 * xs, t[1] - t[0])
    grid_l2 = simpson(phi(xs) ** 2 * xs, t[1] - t[0])
    assert abs(grid_l2 - tail_l2) < 1e-6 * tail_l2 + 1e-14
    return math.sqrt(2 * (mid + tail_l2 + tail_d2)), math.sqrt(2 * (simpson(w(x) ** 2, R / m) + tail_l2))


assert chi(0.5) == 1 and chi(2.5) == 0 and abs(chi(1.5) - 0.5) < 1e-12
RS = np.geomspace(1, 100, 25)
D = [dist(R)[0] for R in RS]
assert all(a > b for a, b in zip(D, D[1:]))
d50, l50 = dist(50)
d100, l100 = dist(100)
assert abs(d100 * 100 ** 1.5 / (d50 * 50 ** 1.5) - 1) < 0.01
assert abs(d100 / l100 - 1) < 1e-4   # the L^2 part carries the distance
K = d100 * 100 ** 1.5

ALT = ("Two panels. Left: on the interval from -5 to 5, the curve 1/(1 + x^2) with peak 1 at 0, and its cut-offs for "
       "R = 1 and R = 2, which agree with it on [-R, R] and fall to 0 by 2R. Right: on logarithmic scales, the graph "
       "norm distance between the cut-off and the function against R from 1 to 100. At R = 1 it lies well above a "
       "dashed straight line of slope -3/2, and from about R = 5 on it falls along this line.")


@figure("n12-ubd-core", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def core(left, right):
    left.axes(-5, 5, 0, 1.1, xlabel="x", ylabel="", xticks=[-4, -2, 2, 4], yticks=(), over=0.6, origin=(0, 0))
    left.function(phi, -5, 5, n=400, color="series1", width=0.9)
    for i, (R, dash) in enumerate(((1, "dashed"), (2, "dotted"))):
        left.function(lambda x, R=R: float(chi(x / R)) * phi(x), -5, 5, n=800, color=f"series{i + 2}",
                      width=0.9, dash=dash)
    left.label((0.7, phi(0.7)), r"\varphi", pos="above right", size="scriptsize", color="series1", gap=2)
    left.label((-4.8, 0.95), "R = 1", pos="right", size="scriptsize",
               color="series2", gap=0)
    left.label((-4.8, 0.8), "R = 2", pos="right", size="scriptsize",
               color="series3", gap=0)
    ly = [math.log10(d) for d in D]
    y0 = -3.6
    assert y0 < min(ly) and max(ly) < 0.5
    right.axes(0, 2, y0, 0.5, xlabel="R", ylabel="", xticks=[0, 1, 2], xticklabels=["1", "10", "100"],
               yticks=[-3, -2, -1, 0], yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.1,
               origin=(0, y0))
    right.path([(t, math.log10(K) - 1.5 * t) for t in (0, 2)],
               color="muted", width=0.6, dash="dashed")
    right.curve([(math.log10(R), y) for R, y in zip(RS, ly)], color="series1", width=0.9)
    for R, y in zip(RS[::4], ly[::4]):
        right.point((math.log10(R), y), color="series1", r=1.2)
    right.label((1.3, math.log10(K) - 1.95), r"R^{-3/2}", pos="below left", size="scriptsize", color="muted",
                gap=3)
