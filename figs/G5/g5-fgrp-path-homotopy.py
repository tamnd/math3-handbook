"""G5, Chapter 2, fig:fgrp-path-homotopy. A homotopy of paths with fixed ends, as a square and in the plane.

(a) The square I x I with s across and t up: the path f on the bottom side, g on the top side, and the constant
paths at x_0 and x_1 on the left and the right sides. (b) The plane without the open disc of radius 0.3 about
(0, 1.15). The paths are f(s) = (-1.5 + 3 s, -0.8 sin pi s) and g(s) = (-1.5 + 3 s, 0.5 sin pi s), and the dashed
paths are the stages t = 1/4, 1/2, 3/4 of the straight line homotopy H(s, t) = (1 - t) f(s) + t g(s). The program
checks that H fixes both ends and that no stage meets the disc.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

HOLE, RH = np.array([0.0, 1.15]), 0.3


def f(s):
    return np.array([-1.5 + 3 * s, -0.8 * math.sin(math.pi * s)])


def g(s):
    return np.array([-1.5 + 3 * s, 0.5 * math.sin(math.pi * s)])


def H(s, t):
    return (1 - t) * f(s) + t * g(s)


S = np.linspace(0, 1, 121)
for t in np.linspace(0, 1, 41):
    assert np.allclose(H(0, t), (-1.5, 0)) and np.allclose(H(1, t), (1.5, 0))
    assert min(np.linalg.norm(H(s, t) - HOLE) for s in S) > RH + 0.1

ALT = ("Two pictures. On the left a square: the bottom side is marked f, the top side g, the left side x_0 and the "
       "right side x_1. On the right two points x_0 and x_1 in the plane, joined by a lower path f and an upper "
       "path g, with three dashed paths between them. A small round hole lies above all the paths.")


@figure("g5-fgrp-path-homotopy", size=(FULL * 0.9, 1.9), panels=2, ratios=(1, 2.1), alt=ALT)
def plot(a, b):
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent")
    a.segment((0, 0), (1, 0), color="accent", width=1.2)
    a.segment((0, 1), (1, 1), color="accent", width=1.2)
    a.segment((0, 0), (0, 1), color="ink", width=0.8)
    a.segment((1, 0), (1, 1), color="ink", width=0.8)
    a.label((0.5, 0), "f", pos="below")
    a.label((0.5, 1), "g", pos="above")
    a.label((0, 0.5), "x_0", pos="left")
    a.label((1, 0.5), "x_1", pos="right")
    a.arrow((1.5, 0.1), (1.5, 0.9), color="muted", width=0.5, label="t", pos="right", at=0.5)
    a.arrow((0.1, -0.45), (0.9, -0.45), color="muted", width=0.5, label="s", pos="below", at=0.5)
    b.region([(-1.9, -1.0), (1.9, -1.0), (1.9, 1.55), (-1.9, 1.55)], color="accent", k=0.93)
    b.circle(HOLE, RH, color="ink", width=0.6, fill="white")
    for t in (0.25, 0.5, 0.75):
        b.path([H(s, t) for s in S], color="muted", width=0.6, dash="dashed")
    b.curve([f(s) for s in S], color="accent")
    b.curve([g(s) for s in S], color="accent")
    b.label(f(0.5), "f", pos="below")
    b.label(g(0.5), "g", pos="above")
    b.point((-1.5, 0), "x_0", pos="left")
    b.point((1.5, 0), "x_1", pos="right")
