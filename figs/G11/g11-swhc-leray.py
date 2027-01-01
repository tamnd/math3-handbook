"""G11, Chapter 2, fig:swhc-leray. The bundle over the disc and the two open pieces of step 5 of the proof of Leray-Hirsch.

(a) The disc X = D^2 with the cells e^0 = {(1, 0)}, e^1 = the circle without (1, 0), and e^2 = the open disc. A point (x, y) of the
disc is drawn at (x, K y) with K = 0.45, as a disc seen from the side, and the fibre over it as a vertical segment above it. There are
fibres over the centre, over four points of the circle of radius 0.55, and over eight points of the boundary.
(b) For n = 2 and one cell: U = X^1 with the points 1/2 < |z| <= 1, V = the open disc |z| < 1, W = the points 1/2 < |z| < 1. An
open edge is dashed. The program checks on a fine set of radii that U and V cover the disc and meet exactly in W.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi
K = 0.45                      # the squeeze of the disc seen from the side
FL = (0.0, 0.36)              # a fibre runs from this height to that one above its point


def inU(r):
    return 0.5 < r <= 1


def inV(r):
    return r < 1


def inW(r):
    return 0.5 < r < 1


for r in np.linspace(0, 1, 2001):
    assert inU(r) or inV(r)
    assert (inU(r) and inV(r)) == inW(r)
assert inU(1) and not inV(1) and not inU(0.5) and inV(0.5)

RING = math.radians(55)       # the turn of the ring, so that no fibre ends at another point
BASE = [(0.0, 0.0)] + [(0.55 * math.cos(TAU * k / 4 + RING), 0.55 * math.sin(TAU * k / 4 + RING)) for k in range(4)] + \
       [(math.cos(TAU * k / 8), math.sin(TAU * k / 8)) for k in range(8)]
for x, y in BASE:
    assert x * x + y * y <= 1 + 1e-12
B = BASE[4]                   # the point b with the marked fibre, on the ring at the front right


def P(x, y, z=0.0):
    return (x, K * y + z)


R, DX = 0.5, 1.28            # the radius of the small discs of (b), and the step between them

ALT = ("Two panels. On the left, a flat disc seen from the side, with short vertical segments above thirteen of its points: the "
       "fibres. The point e^0 is at the right end of the rim, the rest of the rim is the cell e^1 and the inside is the cell e^2. "
       "One fibre, over a point b, is marked E_b. Under the disc is the label X = D^2. On the right, three small discs labelled U, V and W. U is a shaded ring whose "
       "outer circle is solid and whose inner circle is dashed. V is a shaded disc with a dashed rim. W is a shaded ring with both "
       "circles dashed.")


@figure("g11-swhc-leray", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.55), alt=ALT)
def leray(a, b):
    rim = [P(math.cos(t), math.sin(t)) for t in np.linspace(0, TAU, 145)]
    a.region(rim, color="series3")
    a.path(rim, color="series1", width=1.1, closed=True)
    for x, y in BASE:
        if (x, y) == B:
            continue
        a.segment(P(x, y, FL[0]), P(x, y, FL[1]), color="muted", width=0.8)
        a.point(P(x, y), color="muted", r=1.0)
    a.segment(P(*B, FL[0]), P(*B, FL[1]), color="series2", width=1.1)
    a.point(P(*B), color="series2", r=1.4)
    a.label(P(*B), "b", pos="below", color="series2", gap=3)
    a.label(P(*B, FL[1]), "E_b", pos="right", color="series2", gap=3)
    a.point(P(1, 0), color="ink", r=1.8)
    a.label(P(1, 0), "e^0", pos="right", gap=4)
    a.label(P(math.cos(-2.3), math.sin(-2.3)), "e^1", pos="below left", color="series1", gap=3)
    a.label(P(-0.2, -0.67), "e^2", pos="center", color="ink")
    a.label(P(0, -1), "X = D^2", pos="below", gap=9)
    for i, (name, r0, in0, out0) in enumerate((("U", 0.5, False, True), ("V", 0.0, None, False), ("W", 0.5, False, False))):
        c = np.array([i * DX, 0.0])
        ts = np.linspace(0, TAU, 145)
        outer = [c + R * np.array([math.cos(t), math.sin(t)]) for t in ts]
        if r0 > 0:
            inner = [c + r0 * R * np.array([math.cos(t), math.sin(t)]) for t in ts[::-1]]
            b.region(outer + inner, color="series3")
            b.path(inner, color="series1", width=0.9, dash="dashed", closed=True)
        else:
            b.region(outer, color="series3")
        b.path(outer, color="series1", width=0.9, dash="solid" if out0 else "dashed", closed=True)
        b.label(c + np.array([0, -R]), name, pos="below", gap=4)
