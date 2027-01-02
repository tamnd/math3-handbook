"""C13, Chapter 7, fig:mhgs-opening. Random walk Metropolis on the banana density proportional to
exp(-x^2/2 - (y - x^2)^2/2), from (0, 0), with the normal proposal of covariance h^2 I for h = 0.1, 2 and 30, with
numpy's generator and the seed 71. Each panel shows the first 1000 steps over the level curves that hold 50, 90 and
99 percent of the mass. Since (x, y - x^2) is a standard normal vector under pi, the curve x^2 + (y - x^2)^2 = R^2
holds the mass 1 - exp(-R^2/2). Checked: the curves hold the stated masses by a Monte Carlo test with 2 * 10^5
exact draws, to 0.005; over 10^5 steps the acceptance rates lie within 0.02 of the rates 0.928, 0.247 and 0.0018
of the Go program, which uses another generator; the chain with h = 30 makes no move in its first 1000 steps."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

HS = (0.1, 2.0, 30.0)
LEVELS = (0.5, 0.9, 0.99)


def logpi(x, y):
    return -x * x / 2 - (y - x * x) ** 2 / 2


def run(h, n, seed=71):
    rng = np.random.default_rng(seed)
    z = np.zeros(2)
    lz = logpi(*z)
    path = np.empty((n + 1, 2))
    path[0] = z
    acc = 0
    steps = rng.standard_normal((n, 2)) * h
    us = rng.random(n)
    for k in range(n):
        w = z + steps[k]
        lw = logpi(*w)
        if lw >= lz or us[k] < math.exp(lw - lz):
            z, lz = w, lw
            acc += 1
        path[k + 1] = z
    return path, acc / n


def level(p, n=400):
    """The closed curve x^2 + (y - x^2)^2 = R^2 that holds the mass p."""
    r = math.sqrt(-2 * math.log(1 - p))
    t = np.linspace(0, 2 * math.pi, n)
    x, e = r * np.cos(t), r * np.sin(t)
    return np.c_[x, x * x + e]


RNG = np.random.default_rng(7)
XS = RNG.standard_normal(200000)
YS = XS * XS + RNG.standard_normal(200000)
for p in LEVELS:
    r2 = -2 * math.log(1 - p)
    assert abs(np.mean(XS ** 2 + (YS - XS ** 2) ** 2 <= r2) - p) < 0.005

PATHS = []
for h, want in zip(HS, (0.928, 0.247, 0.0018)):
    long_path, rate = run(h, 100000)
    assert abs(rate - want) < 0.02, (h, rate)
    PATHS.append((long_path[:1001], rate))
assert np.all(PATHS[2][0] == 0)

X0, X1, Y0, Y1 = -3.2, 3.2, -3.5, 10.5
for path, _ in PATHS:
    assert path[:, 0].min() > X0 and path[:, 0].max() < X1 and path[:, 1].min() > Y0 and path[:, 1].max() < Y1

ALT = ("Three panels, each with three nested closed curves in the shape of a banana: they follow the parabola "
       "y = x squared, open upward, from about y = minus 3 at the bottom to about y = 10 at the tips. Left: a "
       "short tangled path of tiny steps near the origin. Middle: a path that spreads over the whole banana, "
       "into both arms. Right: no path, only the starting point at the origin, because no proposal is "
       "accepted in the first 1000 steps.")


@figure("c13-mhgs-opening", size=(FULL, 2.6), panels=3, aspect="auto", share=False, alt=ALT)
def draw(a, b, c):
    for cv, (path, _), h in zip((a, b, c), PATHS, HS):
        cv.axes(X0, X1, Y0, Y1, xlabel="x", ylabel="y", xticks=[-3, 0, 3], yticks=[0, 4, 8], origin=(X0, Y0),
                over=0.2)
        for p in LEVELS:
            cv.path(level(p), color="muted", width=style.CTRL, closed=True)
        cv.polyline(path, color="series1", width=style.CTRL)
        cv.point((0, 0), r=1.4)
        cv.label((1.6, -2.6), f"h = {h:g}", pos="right")
