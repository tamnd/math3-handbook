"""G8, Chapter 8, fig:chad-infinity.

(a) Rays of the hyperbolic plane from five points to the point 1 of the rim, with the points at the times 0, 1, 2, 3, and
one ray from the first point to another point of the rim (dashed). (b) Parallel rays of the plane from the same number of
points, with the points at the times 0, 1, 2, 3.

The program checks that the distances of points of the same time on the solid rays of (a) do not grow, and prints them for the
first and the second ray.
"""

import math

from g8chadkit import Disc, at, dist, move
from mhb.figlib import FULL, figure

START = [at(1.6, 180), at(1.9, 120), at(2.0, 235), at(1.0, 60), at(1.2, 290)]
END = 1 + 0j


def ray(p, t, e=END):
    u = move(-p, e)
    return move(p, u / abs(u) * math.tanh(t / 2))


for i, p in enumerate(START):
    for q in START[:i]:
        ds = [dist(ray(p, t), ray(q, t)) for t in range(6)]
        assert all(v <= u + 1e-9 for u, v in zip(ds, ds[1:]))
print("distances at the times 0 to 4", [round(dist(ray(START[0], t), ray(START[1], t)), 4) for t in range(5)])
ALT = ("On the left a disc with five curves from different points that all end at the same point of the rim, and a dashed curve "
       "that ends elsewhere. On the right five parallel arrows from different points.")


@figure("g8-chad-infinity", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def picture(a, b):
    d = Disc(a)
    d.seg(START[0], 1j, color="muted", width=1.0, dash="dashed")
    for k, p in enumerate(START):
        d.seg(p, END, color="series1", width=1.1)
        for t in range(4):
            d.dot(ray(p, t), r=1.6 if t == 0 else 0.9)
    d.label(START[0], "p", pos="left")
    d.label(END, r"\xi", pos="right", size="normalsize")
    d.label(1j, r"\eta", pos="above", size="normalsize")
    b.view(-0.2, 3.9, -0.2, 3.0)
    for x, y in ((0, 0.2), (0.7, 0.8), (0.2, 1.4), (0.9, 2.0), (0.1, 2.6)):
        b.arrow((x, y), (x + 2.9, y), color="series1", width=1.1)
        for t in range(4):
            b.point((x + 0.8 * t, y), r=1.6 if t == 0 else 0.9)
