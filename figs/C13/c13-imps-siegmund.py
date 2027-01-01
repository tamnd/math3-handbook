"""C13, Chapter 4, fig:imps-siegmund. Paths of the walk with increments uniform on [-1.2, 1], with the level u = 10.
Five paths under the original law (mean -0.1) run for the longest tilted time, and five paths under the tilted law
e^(gamma x) dx/2.2 stop when they pass u. Path i of the original law uses numpy's default_rng([2026, 600 + i]), and
path i of the tilted law default_rng([2026, 610 + i]); tilted draws are by the inverse of the distribution
function. gamma solves (e^gamma - e^(-1.2 gamma))/(2.2 gamma) = 1, and the tilted mean is 0.098 (Section 4.7)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

A, B, U = -1.2, 1.0, 10.0


def mgf(g):
    return (math.exp(g * B) - math.exp(g * A)) / (g * (B - A))


def root():
    lo, hi = 1e-6, 5.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if mgf(mid) < 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


G = root()
# the mean of the tilted law: the integral of x e^(G x) dx/2.2 over [A, B]
TMEAN = ((B / G - 1 / G ** 2) * math.exp(G * B) - (A / G - 1 / G ** 2) * math.exp(G * A)) / (B - A)
assert abs(TMEAN - 0.098) < 0.0005, TMEAN


def tilted_path(i):
    rng = np.random.default_rng([2026, 610 + i])
    s, path = 0.0, [0.0]
    while s <= U:
        v = rng.random()
        s += math.log(math.exp(G * A) + v * (math.exp(G * B) - math.exp(G * A))) / G
        path.append(s)
    return path


TILT = [tilted_path(i) for i in range(5)]
T = max(len(p) for p in TILT) - 1
ORIG = [np.concatenate([[0.0], np.cumsum(np.random.default_rng([2026, 600 + i]).uniform(A, B, T))])
        for i in range(5)]
assert all(p.max() < U for p in ORIG)
LOW = min(min(p.min() for p in ORIG), min(min(p) for p in TILT))
YMIN = 10 * math.floor(LOW / 10)
assert T < 400 and YMIN >= -60

ALT = ("A plot of ten random walk paths against the step number, with a dashed line at the level 10. Five thin "
       "gray paths drift down and stay below the level. Five dark paths drift up and stop when they pass the "
       "level.")


@figure("c13-imps-siegmund", size=(FULL, 3.0), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, T, YMIN, 15, xlabel="n", ylabel="S_n", yticks=range(YMIN, 16, 10), origin=(0, YMIN),
           over=4)
    c.segment((0, 0), (T, 0), color="light", width=style.GRID)
    c.segment((0, U), (T, U), color="muted", width=style.CTRL, dash="dashed")
    c.label((T, U), "u", pos="right", size="footnotesize")
    for p in ORIG:
        c.polyline(list(enumerate(p)), color="muted", width=style.CONSTR)
    for p in TILT:
        c.polyline(list(enumerate(p)), color="ink", width=style.VECTOR)
