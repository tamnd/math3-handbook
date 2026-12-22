"""T2, Chapter 5, fig:geon-minkowski. An ellipse of area more than 4 * 5 and a lattice of covolume 5.

The program checks the area 20.4 of the ellipse, and that the points of the lattice in it are 0 and the pair (2, 1),
(-2, -1) only.
"""

import math

from mhb.figlib import WIDE, figure

V, W = (2, 1), (-1, 2)
A, B, TURN = 5.0, 1.2987, math.radians(12)


def value(x, y):
    """The point is in the closed ellipse when the value is at most 1."""
    u, v = x * math.cos(TURN) + y * math.sin(TURN), -x * math.sin(TURN) + y * math.cos(TURN)
    return (u / A) ** 2 + (v / B) ** 2


assert V[0] * W[1] - V[1] * W[0] == 5 and 20.35 < math.pi * A * B < 20.45
PTS = [(a * V[0] + b * W[0], a * V[1] + b * W[1]) for a in range(-9, 10) for b in range(-9, 10)]
INSIDE = sorted(p for p in PTS if value(*p) <= 1)
assert INSIDE == [(-2, -1), (0, 0), (2, 1)]
assert min(value(*p) for p in PTS if p not in INSIDE) > 1.3
CURVE = []
for k in range(181):
    t = 2 * math.pi * k / 180
    u, v = A * math.cos(t), B * math.sin(t)
    CURVE.append((u * math.cos(TURN) - v * math.sin(TURN), u * math.sin(TURN) + v * math.cos(TURN)))

ALT = ("Dots of a turned square pattern and a long flat ellipse around 0. Besides 0 it contains two dots, x at "
       "(2, 1) and its negative at (-2, -1), joined by a segment through 0.")


@figure("t2-geon-minkowski", size=(WIDE, 3.0), alt=ALT)
def plot(c):
    c.region(CURVE, color="accent")
    c.curve(CURVE, color="accent", width=1.0)
    for p in PTS:
        if abs(p[0]) <= 6 and abs(p[1]) <= 4:
            c.point(p, color="ink", r=2.2 if p in INSIDE else 1.5, hollow=p not in INSIDE)
    c.segment((-2, -1), (2, 1), color="ink", width=0.5, dash="dashed")
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=3)
    c.label((2, 1), "x", pos="right", size="footnotesize", gap=4)
    c.label((-2, -1), "-x", pos="left", size="footnotesize", gap=4)
