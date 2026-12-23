"""G12, Chapter 7, fig:pewe-kernel.

Convolution on the circle, drawn over the angles from -180 to 180 degrees. Left: k is a triangle over [-30, 30] degrees
with the integral 1 for dt/(2 pi). Right: the step h of the arc [-90, 90] degrees and k * h.

The program compares k * h by a Riemann sum with the exact formula (two parabolas at each jump), and checks that k * h = h
at a distance of 30 degrees or more from the jumps.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = math.pi / 6
TOP = 2 * math.pi / R


def k(t):
    return TOP * max(0.0, 1 - abs(t) / R)


def h(t):
    t = (t + math.pi) % (2 * math.pi) - math.pi
    return 1.0 if abs(t) < math.pi / 2 else 0.0


def smooth(t):
    """k * h: the integral of k up to the signed distance to the jump."""
    u = (math.pi / 2 - abs(t)) / R
    if u <= -1 or u >= 1:
        return 0.0 if u < 0 else 1.0
    return (1 + u) ** 2 / 2 if u < 0 else 1 - (1 - u) ** 2 / 2


GRID = (np.arange(6000) + 0.5) / 6000 * 2 * R - R
assert abs(TOP - 12) < 1e-12
assert abs(np.mean([k(s) for s in GRID]) * 2 * R / (2 * math.pi) - 1) < 1e-6
for t in (0, 1.2, 1.4, math.pi / 2, 1.8, 2.05, 2.2, -1.7, 3.1):
    assert abs(np.mean([k(s) * h(t - s) for s in GRID]) * 2 * R / (2 * math.pi) - smooth(t)) < 1e-3
ALT = ("Left: a graph over the circle that is zero except for a narrow triangle around 0. Right: a dashed step of height 1 "
       "and a continuous curve that follows it, with a slope near each jump.")
X = 2.0 / math.pi


@figure("g12-pewe-kernel", size=(FULL, 1.95), panels=2, alt=ALT)
def picture(l, r):
    for c, ticks, labs in ((l, (-R, R), (r"-30^\circ", r"30^\circ")),
                           (r, (-math.pi / 2, math.pi / 2), (r"-90^\circ", r"90^\circ"))):
        c.path([(-2.15, 0), (2.3, 0)], color="ink", width=0.6, layer=0)
        c.path([(0, 0), (0, 2.1)], color="muted", width=0.5, layer=0)
        for t, s in zip(ticks, labs):
            c.tick((X * t, 0), (0, 1))
            c.label((X * t, 0), s, pos="below left" if c is l and t < 0 else "below right" if c is l else "below",
                    size="footnotesize", gap=2.4)
        c.label((0, 0), "e", pos="below", gap=3)
    l.curve([(-2, 0), (-X * R, 0), (0, 1.8), (X * R, 0), (2, 0)])
    l.label((X * R / 2, 0.9), "k", pos="right", gap=4, color="accent")
    H = 1.35
    a = X * math.pi / 2
    r.path([(-2, 0), (-a, 0), (-a, H), (a, H), (a, 0), (2, 0)], color="ink", dash="dashed", width=0.9)
    r.curve([(X * t, H * smooth(t)) for t in np.linspace(-math.pi, math.pi, 241)])
    r.label((X * 1.95, H * smooth(1.95)), "k * h", pos="above right", gap=4, color="accent")
    r.label((-a, H), "h", pos="above left", gap=2)
