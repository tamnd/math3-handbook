"""P5, Chapter 10, fig:gchn-densities. Three densities with the variance 1 and their differential entropies.

The uniform density on [-sqrt 3, sqrt 3], the exponential density on both sides of 0 with the rate sqrt 2, and the
standard normal density. The program computes the variance and the entropy of each by a sum over a fine grid.
"""

import math

from mhb.figlib import FULL, figure

S3, S2 = math.sqrt(3), math.sqrt(2)


def uniform(x):
    return 1 / (2 * S3) if abs(x) <= S3 else 0.0


def double(x):
    return math.exp(-S2 * abs(x)) / S2


def normal(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


STEP = 0.0005
GRID = [(i + 0.5) * STEP for i in range(-40000, 40000)]
for g, h in ((uniform, 1.792), (double, 1.943), (normal, 2.047)):
    values = [(x, g(x)) for x in GRID]
    assert abs(sum(x * x * v for x, v in values) * STEP - 1) < 1e-3
    assert abs(-sum(v * math.log2(v) for _, v in values if v > 0) * STEP - h) < 1e-3

ALT = ("Three panels with the same axes, from -3.5 to 3.5 across and from 0 to 0.7 upwards. Left: a flat box of the "
       "height 0.29 between -1.73 and 1.73. Middle: a curve with a sharp peak of the height 0.71 at 0 that falls on both "
       "sides. Right: the bell curve with the height 0.40 at 0. The area below each curve is shaded.")


@figure("p5-gchn-densities", size=(FULL, 1.6), panels=3, aspect="auto", alt=ALT)
def densities(a, b, c):
    xs = [i / 40 for i in range(-140, 141)]
    box = [(-S3, 0), (-S3, uniform(0)), (S3, uniform(0)), (S3, 0)]
    for p, pts, name in ((a, box, "h = 1.792"), (b, [(x, double(x)) for x in xs], "h = 1.943"),
                         (c, [(x, normal(x)) for x in xs], "h = 2.047")):
        pts = [(x, 5 * v) for x, v in pts]
        p.region([(pts[0][0], 0), *pts, (pts[-1][0], 0)], color="accent", k=0.75)
        p.axes(-3.5, 3.5, 0, 3.6, xlabel="", ylabel="", xticks=[-3, 0, 3], yticks=[1, 2, 3],
               yticklabels=["0.2", "0.4", "0.6"], origin=(-3.5, 0), over=0.3, zero="")
        p.polyline(pts, color="accent", width=1.1)
        p.caption = f"${name}$"
