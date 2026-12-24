"""N20, Chapter 8, fig:curr-homotopy. A moving curve and what it sweeps out, and the cone over a closed curve.

(a) h(t, x) moves the curve T up. The boundary of the swept region runs along g(T), down the right side, back along T and up the left
side. The program checks with the area that this curve is clockwise. (b) The cone over a closed curve with the vertex a.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X = np.linspace(0, 2.2, 67)
LOW = np.stack([X, 0.14 * np.sin(2.6 * X)], axis=1)
UP = np.stack([X + 0.25, 1.1 + 0.2 * np.sin(2.1 * X + 0.6)], axis=1)
LOOP = np.concatenate([UP, LOW[::-1]])


def area(p):
    x, y = p.T
    return (x * np.roll(y, -1) - y * np.roll(x, -1)).sum() / 2


assert area(LOOP) < 0
A = np.linspace(0, 2 * math.pi, 145)
RAD = 1 + 0.14 * np.cos(3 * A + 0.5)
CURVE = np.stack([RAD * np.cos(A), 0.38 * RAD * np.sin(A)], axis=1)
V = np.array((0.12, -1.25))
ALT = ("Two panels. (a) A wavy curve T at the bottom and a curve above it, joined by two short sides. The region between is "
       "shaded, and arrows run around it clockwise. (b) A closed curve seen from the side, and a point a below it. Thin segments "
       "join a to the curve and form a cone.")


def tip(c, p, k, color, width):
    c.arrow(p[k], p[k + 1], color=color, width=width)


@figure("n20-curr-homotopy", size=(FULL * 0.95, 2.3), panels=2, share=False, ratios=[1.25, 1], alt=ALT)
def draw(one, two):
    one.region(LOOP, color="light", k=0.6)
    one.path(LOW, color="series1", width=1.4)
    one.path(UP, color="series2", width=1.4)
    tip(one, LOW[::-1], 30, "series1", 1.4)
    tip(one, UP, 34, "series2", 1.4)
    for a, b in ((UP[-1], LOW[-1]), (LOW[0], UP[0])):
        one.segment(a, b, color="ink", width=1.0)
        one.arrow(a + 0.5 * (b - a), a + 0.56 * (b - a), color="ink", width=1.0)
    one.label(LOW[20], "T", pos="below", color="series1", gap=6)
    one.label(UP[20], r"g_\# T", pos="above", color="series2", gap=5)
    one.label((1.2, 0.55), "Q", pos="center")
    two.region(CURVE, color="series1", k=0.88)
    side = np.arctan2(CURVE[:, 0] - V[0], CURVE[:, 1] - V[1])
    left, right = int(np.argmin(side)), int(np.argmax(side))
    front = range(left, right + (len(CURVE) if right < left else 0), 4)
    for k in front[1:]:
        two.segment(V, CURVE[k % len(CURVE)], color="muted", width=0.5)
    for k in (left, right):
        two.segment(V, CURVE[k], color="ink", width=0.8)
    two.path(CURVE, closed=True, color="series1", width=1.4)
    tip(two, CURVE, 112, "series1", 1.4)
    tip(two, CURVE, 38, "series1", 1.4)
    two.point(V, r=1.9)
    two.label(V, "a", pos="below", gap=4)
    two.label(CURVE[14], "T", pos="above right", color="series1", gap=4)
