"""N6, Chapter 11, fig:cvar-box-muller. Uniform points of the square carried to Gaussian points by Box and Muller.

Left: 300 points (u1, u2), uniform in the unit square (a fixed seed). Right: their images
(x, y) = sqrt(-2 ln u1) (cos 2 pi u2, sin 2 pi u2). The line u1 = 1/2 goes to the circle of radius sqrt(2 ln 2), about
1.177, and the line u2 = 1/8 to the half line y = x, x > 0; both are drawn in the accent colour. The points with u1 > 1/2
land inside the circle.

The points that would cover a tick mark or a tick label are left out.

The program checks the radius, that each point with u1 > 1/2 lands inside the circle, and that the 300 images have a
mean near 0 and a variance near 1 in each coordinate.
"""

import math
import random

from mhb.figlib import FULL, figure

rng = random.Random(6)
U = [(1 - rng.random(), rng.random()) for _ in range(300)]


def bm(u1, u2):
    r = math.sqrt(-2 * math.log(u1))
    return (r * math.cos(2 * math.pi * u2), r * math.sin(2 * math.pi * u2))


X = [bm(*u) for u in U]
R = math.sqrt(2 * math.log(2))
assert abs(R - 1.177) < 1e-3
for (u1, _), (x, y) in zip(U, X):
    assert (u1 > 0.5) == (math.hypot(x, y) < R)
for k in (0, 1):
    m = sum(p[k] for p in X) / len(X)
    v = sum((p[k] - m) ** 2 for p in X) / len(X)
    assert abs(m) < 0.05 and abs(v - 1) < 0.05, (m, v)
# The line u2 = 1/8 goes to the half line at the angle pi/4.
assert all(abs(c - math.sqrt(2) / 2) < 1e-12 for c in bm(math.exp(-0.5), 1 / 8))
# Tick marks and their labels (the last four points are the marks): x ticks at (+-2, 0) with labels below, y ticks at (0, +-2) with labels to the left.
TICKS = [(-2, -0.25), (2, -0.25), (-0.35, -2), (-0.35, 2), (-2, 0), (2, 0), (0, -2), (0, 2)]
SHOWN = [p for p in X if max(abs(p[0]), abs(p[1])) < 3.2 and all(math.hypot(p[0] - t[0], p[1] - t[1]) > 0.4
                                                                  for t in TICKS)]
assert len(SHOWN) > 280

ALT = ("Two panels. Left: 300 dots spread evenly over the unit square, with a vertical line at u1 = 1/2 and a "
       "horizontal line at u2 = 1/8. Right: their images, a round cloud of dots dense at the centre and thin "
       "outside, with a circle of radius about 1.18 and the half line y = x, x > 0, drawn.")


@figure("n6-cvar-box-muller", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.5), alt=ALT)
def boxmuller(a, b):
    a.axes(0, 1, 0, 1, xlabel="u_1", ylabel="u_2", xticks=[0.5, 1], yticks=[0.5, 1], over=0.1)
    a.segment((0.5, 0), (0.5, 1), color="accent", width=1.0)
    a.segment((0, 0.125), (1, 0.125), color="accent", width=1.0)
    for p in U:
        a.point(p, r=0.8)
    a.caption = "uniform points"
    b.view(-3.3, 3.3, -3.3, 3.3)
    b.axes(-3.2, 3.2, -3.2, 3.2, xlabel="x", ylabel="y", xticks=[-2, 2], yticks=[-2, 2], over=0.1, zero="")
    b.circle((0, 0), R, color="accent", width=1.0)
    b.segment((0, 0), (2.25, 2.25), color="accent", width=1.0)
    for p in SHOWN:
        b.point(p, r=0.8)
    b.caption = "their images"
