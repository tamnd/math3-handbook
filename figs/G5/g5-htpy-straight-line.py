"""G5, Chapter 1, fig:htpy-straight-line. The straight line homotopy between two maps of the circle into the disc.

The maps are f(s) = (-0.45 + 0.3 cos s, 0.3 sin s), a small circle, and g(s) = (0.4 + 0.35 cos s, 0.35 sin 2s), a
curve that crosses itself. The grey segments join f(s) to g(s) for twelve values of s, and the dashed curves are the
stages H_{1/3} and H_{2/3} of H(s, t) = (1 - t) f(s) + t g(s). The program checks that every stage stays in the unit
disc D^2, which is convex, and that g
crosses itself: g(pi/2) = g(3 pi/2) = (0.4, 0).
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def f(s):
    return np.array([-0.45 + 0.3 * math.cos(s), 0.3 * math.sin(s)])


def g(s):
    return np.array([0.4 + 0.35 * math.cos(s), 0.35 * math.sin(2 * s)])


def H(s, t):
    return (1 - t) * f(s) + t * g(s)


S = np.linspace(0, 2 * math.pi, 241)
# every stage of the homotopy stays inside the disc
assert max(np.linalg.norm(H(s, t)) for s in S for t in np.linspace(0, 1, 21)) < 1
assert np.allclose(g(math.pi / 2), g(3 * math.pi / 2)) and np.allclose(g(math.pi / 2), (0.4, 0))
TWELVE = [2 * math.pi * k / 12 for k in range(12)]
assert len(TWELVE) == 12

ALT = ("A disc with a small circle on the left and a figure eight shaped curve on the right. Twelve grey "
       "segments join points of the circle to points of the curve, and two dashed curves lie between them.")


@figure("g5-htpy-straight-line", size=(WIDE, 2.6), alt=ALT)
def plot(c):
    c.circle((0, 0), 1.0, color="ink", width=0.6)
    c.label((0.71, -0.71), "D^2", pos="below right")
    for s in TWELVE:
        c.construction(f(s), g(s))
    for t in (1 / 3, 2 / 3):
        c.path([H(s, t) for s in S], color="muted", width=0.6, dash="dashed")
    c.curve([f(s) for s in S], color="accent")
    c.curve([g(s) for s in S], color="accent")
    c.label(f(2.4), "f", pos="above left")
    c.label(g(0), "g", pos="right")
