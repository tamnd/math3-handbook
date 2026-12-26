"""N20, Chapter 7, fig:isop-sum. The sum of the closed unit square and a closed disc of radius r = 0.4.

The program counts the points of a fine grid whose distance from the square is at most r and compares the area with 1 + 4r + pi r^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

R = 0.4
AREA = 1 + 4 * R + math.pi * R * R
h = 0.002
g = np.arange(-0.5 + h / 2, 1.5, h)
x, y = np.meshgrid(g, g)
d = np.hypot(np.maximum(np.maximum(-x, x - 1), 0), np.maximum(np.maximum(-y, y - 1), 0))
assert abs((d <= R).sum() * h * h - AREA) < 2e-3 and abs(AREA - 3.103) < 5e-4
ALT = ("In (a) a unit square and, next to it, a small disc of radius r. In (b) the square with a rectangle of width r on each side and "
       "a quarter of the disc at each corner. The square has the label 1, each rectangle the label r, and one quarter shows its "
       "radius r.")


def fan(c, t0):
    t = np.radians(np.linspace(t0, t0 + 90, 31))
    return [c] + [(c[0] + R * math.cos(s), c[1] + R * math.sin(s)) for s in t]


@figure("n20-isop-sum", size=(FULL * 0.95, 2.3), panels=2, share=True, ratios=(1.15, 1), alt=ALT)
def draw(a, b):
    square = [(0, 0), (1, 0), (1, 1), (0, 1)]
    a.path(square, closed=True, color="ink", width=1.0, fill=tint("accent", 0.65), layer=1)
    a.label((0.5, 0.5), "1", pos="center")
    t = np.linspace(0, 2 * math.pi, 121)[:-1]
    a.path(np.stack([1.65 + R * np.cos(t), 0.5 + R * np.sin(t)], axis=1), closed=True, color="ink", width=1.0, fill=tint("ink", 0.85), layer=1)
    a.segment((1.65, 0.5), (1.65 + R * math.cos(0.6), 0.5 + R * math.sin(0.6)), color="ink", width=0.7)
    a.label((1.65 + 0.24 * math.cos(0.6), 0.5 + 0.24 * math.sin(0.6)), "r", pos="below right", gap=2)
    b.path(square, closed=True, color="ink", width=1.0, fill=tint("accent", 0.65), layer=1)
    b.label((0.5, 0.5), "1", pos="center")
    for p in ([(0, -R), (1, -R), (1, 0), (0, 0)], [(1, 0), (1 + R, 0), (1 + R, 1), (1, 1)], [(0, 1), (1, 1), (1, 1 + R), (0, 1 + R)],
              [(-R, 0), (0, 0), (0, 1), (-R, 1)]):
        b.path(p, closed=True, color="ink", width=0.6, fill=tint("accent", 0.88), layer=1)
        b.label((sum(q[0] for q in p) / 4, sum(q[1] for q in p) / 4), "r", pos="center")
    for c, t0 in (((1, 1), 0), ((0, 1), 90), ((0, 0), 180), ((1, 0), 270)):
        b.path(fan(c, t0), closed=True, color="ink", width=0.6, fill=tint("ink", 0.85), layer=1)
    s = math.radians(45)
    b.segment((1, 1), (1 + R * math.cos(s), 1 + R * math.sin(s)), color="ink", width=0.7, dash="dashed")
    b.label((1 + R * math.cos(s), 1 + R * math.sin(s)), "r", pos="above right", gap=2)
    b.caption = rf"$1 + 4r + \pi r^2 = {AREA:.3f}$"
