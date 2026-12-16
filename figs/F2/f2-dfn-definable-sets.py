"""F2, Chapter 9, fig:dfn-definable-sets. Three subsets of the real plane that are definable in (R, +, .) without
parameters: the closed unit disc, the parabola y = x x and the half-plane y <= x.

The program checks sample points against the defining formulas: a point lies in the disc when 1 - x x - y y is a
square, and in the half-plane when x - y is a square.
"""

import math

from mhb.figlib import FULL, figure


def in_disc(x, y):
    return 1 - x * x - y * y >= 0


def in_half(x, y):
    return x - y >= 0


assert in_disc(0.6, 0.7) and not in_disc(0.8, 0.8)
assert in_half(1.0, 0.0) and not in_half(0.0, 1.0)

ALT = ("Three small coordinate frames side by side. Left: a shaded disc centred at the origin, labelled x squared "
       "plus y squared at most 1. Middle: the parabola y equals x squared, drawn as a curve. Right: the half-plane "
       "below the diagonal line y equals x, shaded, labelled y at most x.")

H_IN = 1.6
S = 1.25


@figure("f2-dfn-definable-sets", size=(FULL, H_IN), alt=ALT)
def definable_sets(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    cy = H - 1.55
    centers = [W / 6, W / 2, 5 * W / 6]
    for cx in centers:
        c.segment((cx - S, cy), (cx + S, cy), color="muted", width=0.4)
        c.segment((cx, cy - S), (cx, cy + S), color="muted", width=0.4)
    r = 1.0
    cx = centers[0]
    pts = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in [2 * math.pi * k / 96 for k in range(96)]]
    c.region(pts, color="accent", edge="accent")
    cx = centers[1]
    xs = [-1.0 + k / 40 for k in range(81)]
    c.path([(cx + 1.1 * x, cy + 1.2 * x * x) for x in xs], color="accent", width=1.0)
    cx = centers[2]
    c.region([(cx - S, cy - S), (cx + S, cy - S), (cx + S, cy + S)], color="accent")
    c.segment((cx - S, cy - S), (cx + S, cy + S), color="accent", width=1.0)
    labels = [r"x^2 + y^2 \leq 1", r"y = x^2", r"y \leq x"]
    for cx, t in zip(centers, labels):
        c.label((cx, 0.25), t, pos="center", size="footnotesize")
