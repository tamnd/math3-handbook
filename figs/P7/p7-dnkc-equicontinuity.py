"""P7, Chapter 7, fig:dnkc-equicontinuity. The path of sqrt(n) (F_n(t) - t) for n = 10 and n = 1000 uniform values, and the
place where it changes most over a distance below 0.05. The program finds the largest changes and compares them.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DELTA = 0.05


def path(n, seed):
    x = np.sort(np.random.default_rng(seed).random(n))
    pts = [(0.0, 0.0)]
    for i, v in enumerate(x):
        pts += [(float(v), math.sqrt(n) * (i / n - v)), (float(v), math.sqrt(n) * ((i + 1) / n - v))]
    return pts + [(1.0, 0.0)]


def largest(pts):
    """The largest change over a distance below DELTA, and the middle of the two places."""
    best, middle = 0.0, 0.0
    for i, (s, a) in enumerate(pts):
        for t, b in pts[i:]:
            if t - s >= DELTA:
                break
            if abs(b - a) > best:
                best, middle = abs(b - a), (s + t) / 2
    return best, middle


SMALL, LARGE = path(10, 6), path(1000, 6)
(CHANGE_10, AT_10), (CHANGE_1000, AT_1000) = largest(SMALL), largest(LARGE)
assert CHANGE_10 > 1.4 * CHANGE_1000
EDGE = 1.25
assert all(max(abs(z) for _, z in p) < EDGE for p in (SMALL, LARGE))

ALT = ("Two paths that start and end at 0. (a) A path of straight falling pieces with ten large jumps up, and a shaded strip at "
       "the place of the largest change. (b) A rough path with a thousand small jumps, and a strip of the same width where the "
       "change is smaller.")


@figure("p7-dnkc-equicontinuity", size=(FULL, 2.0), panels=2, aspect="auto", alt=ALT)
def equicontinuity(a, b):
    for c, pts, at, n in ((a, SMALL, AT_10, 10), (b, LARGE, AT_1000, 1000)):
        lo, hi = at - DELTA / 2, at + DELTA / 2
        c.region([(lo, -EDGE), (hi, -EDGE), (hi, EDGE), (lo, EDGE)], k=0.8)
        c.axes(0, 1, -EDGE, EDGE, xlabel="t", ylabel="", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], over=0.05, zero="",
               origin=(0, -EDGE))
        c.segment((0, 0), (1, 0), color="muted", width=0.4)
        c.curve(pts, color="ink", width=0.8 if n == 10 else 0.5)
        c.caption = f"$n = {n}$"
