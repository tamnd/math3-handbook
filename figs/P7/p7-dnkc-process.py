"""P7, Chapter 7, fig:dnkc-process. Paths of sqrt(n) (U_n(t) - t) for n = 10, 100 and 1000 uniform values, and a path of the
Brownian bridge at 1000 points, made from a random walk with normal steps. The program checks the ends and the range.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

EDGE = 1.3


def path(n, seed):
    x = np.sort(np.random.default_rng(seed).random(n))
    pts = [(0.0, 0.0)]
    for i, v in enumerate(x):
        pts += [(float(v), math.sqrt(n) * (i / n - v)), (float(v), math.sqrt(n) * ((i + 1) / n - v))]
    return pts + [(1.0, 0.0)]


def bridge(n, seed):
    w = np.concatenate([[0.0], np.cumsum(np.random.default_rng(seed).standard_normal(n)) / math.sqrt(n)])
    return [(i / n, float(w[i] - i / n * w[n])) for i in range(n + 1)]


PATHS = [path(10, 11), path(100, 12), path(1000, 13), bridge(1000, 14)]
for p in PATHS:
    assert p[0] == (0.0, 0.0) and p[-1][0] == 1.0 and abs(p[-1][1]) < 1e-9
    assert 0.4 < max(abs(z) for _, z in p) < EDGE

ALT = ("Four paths that start and end at 0, with the same vertical scale. With 10 values the path has straight falling pieces and "
       "large jumps, with 100 values the jumps are smaller, and with 1000 values the path looks as rough as the path of the "
       "Brownian bridge beside it.")


@figure("p7-dnkc-process", size=(FULL, 3.2), panels=4, cols=2, aspect="auto", alt=ALT)
def process(*panels):
    names = ["$n = 10$", "$n = 100$", "$n = 1000$", "Brownian bridge"]
    for c, pts, name in zip(panels, PATHS, names):
        c.axes(0, 1, -EDGE, EDGE, xlabel="t", ylabel="", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], over=0.05, zero="",
               origin=(0, -EDGE))
        c.segment((0, 0), (1, 0), color="muted", width=0.4)
        c.curve(pts, color="accent" if name == "Brownian bridge" else "ink", width=0.8 if len(pts) < 50 else 0.5)
        c.caption = name
