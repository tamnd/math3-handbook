"""N24, Chapter 12, fig:nyst-log. The logarithmic kernel of Symm's equation on an ellipse, split in two parts.

The curve is gamma(s) = (2 cos s, sin s), and t = 1. The kernel is -(1/2 pi) log |gamma(1) - gamma(s)|. The first part is
-(1/4 pi) log(4 sin^2((1 - s)/2)), and the program checks that the rest is -(1/4 pi) log((5 - 3 cos(1 + s))/2).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = 1.0


def whole(s):
    return -math.log(math.hypot(2 * math.cos(T) - 2 * math.cos(s), math.sin(T) - math.sin(s))) / (2 * math.pi)


def first(s):
    return -math.log(4 * math.sin((T - s) / 2) ** 2) / (4 * math.pi)


def rest(s):
    return -math.log((5 - 3 * math.cos(T + s)) / 2) / (4 * math.pi)


_g = [0.013 + 2 * math.pi * i / 400 for i in range(400)]
assert max(abs(whole(s) - first(s) - rest(s)) for s in _g) < 1e-12
LOW, HIGH = min(map(rest, _g)), max(map(rest, _g))
assert abs(LOW + math.log(4) / (4 * math.pi)) < 1e-4 and abs(HIGH) < 1e-4

ALT = ("Three curves over s from 0 to 2 pi. The solid curve and the dashed curve both have a sharp peak at s = 1 that goes "
       "to infinity. The solid curve lies below the dashed one or on it. The dotted curve has no peak: it goes smoothly "
       "between -0.11 and 0.")
TOP = 0.62


def branch(f):
    out = []
    for lo, hi in ((0, T), (T, 2 * math.pi)):
        d = np.concatenate([np.geomspace(1e-7, 0.3, 140), np.linspace(0.31, hi - lo, 120)])
        s = hi - d if hi == T else lo + d
        out.append([(float(x), f(float(x))) for x in s if -1e-12 <= x <= 2 * math.pi + 1e-12 and f(float(x)) <= TOP])
    return out


@figure("n24-nyst-log", size=(FULL * 0.72, 2.5), aspect="auto", alt=ALT)
def log(c):
    c.axes(0, 6.6, -0.3, TOP, xlabel="s", ylabel="", xticks=[1, math.pi, 2 * math.pi], xticklabels=["1", r"\pi", r"2\pi"],
           yticks=[-0.2, 0, 0.2, 0.4], yticklabels=["-.2", "0", ".2", ".4"], over=0.1, zero="", origin=(0, -0.3))
    c.segment((0, 0), (6.6, 0), color="muted", width=0.4)
    for p in branch(whole):
        c.polyline(p, color="series1", width=1.2)
    for p in branch(first):
        c.polyline(p, color="series2", width=1.0, dash="dashed")
    c.function(rest, 0, 2 * math.pi, n=200, color="series3", width=1.2, dash="dotted")
