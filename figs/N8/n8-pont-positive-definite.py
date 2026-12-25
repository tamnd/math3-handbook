"""N8, Chapter 10, fig:pont-positive-definite. The tent and the box with their transforms.

The transform of max(0, 1 - |x|) is (sin(pi xi)/(pi xi))^2 >= 0. The transform of the box on [-1, 1] is
sin(2 pi xi)/(pi xi), with the least value -0.4345. The program checks both transforms at xi = 0.7 by the midpoint rule.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def tent(x):
    return max(0.0, 1 - abs(x))


def tent_hat(xi):
    return 1.0 if xi == 0 else (math.sin(PI * xi) / (PI * xi)) ** 2


def box_hat(xi):
    return 2.0 if xi == 0 else math.sin(2 * PI * xi) / (PI * xi)


M = 20000
MID = [-1 + (2 * j + 1) / M for j in range(M)]
assert abs(sum(tent(x) * math.cos(2 * PI * 0.7 * x) for x in MID) * 2 / M - tent_hat(0.7)) < 1e-6
assert abs(sum(math.cos(2 * PI * 0.7 * x) for x in MID) * 2 / M - box_hat(0.7)) < 1e-6
assert round(min(box_hat(j / 5000) for j in range(1, 15000)), 4) == -0.4345

ALT = ("Four panels. Top left: a triangle of height 1 over the interval from -1 to 1. Top right: its transform, a hump "
       "of height 1 with small humps on both sides, nowhere below the axis. Bottom left: a box of height 1 over the "
       "interval from -1 to 1. Bottom right: its transform, a peak of height 2 with waves on both sides; the parts "
       "below the axis are shaded, and the deepest reach -0.4345.")


@figure("n8-pont-positive-definite", size=(FULL * 0.95, 3.0), panels=4, cols=2, share=False, aspect="auto", alt=ALT)
def positive(a, b, c, d):
    a.axes(-2, 2, 0, 1.2, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[1], over=0.12, origin=(-2, 0))
    a.polyline([(-2, 0), (-1, 0), (0, 1), (1, 0), (2, 0)], color="accent", width=1.2)
    b.axes(-3, 3, 0, 1.2, xlabel=r"\xi", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[1], over=0.18, origin=(-3, 0))
    b.function(tent_hat, -3, 3, n=400)
    c.axes(-2, 2, 0, 1.2, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[1], over=0.12, origin=(-2, 0))
    c.segment((-2, 0), (-1, 0), color="accent", width=1.2)
    c.segment((-1, 1), (1, 1), color="accent", width=1.2)
    c.segment((1, 0), (2, 0), color="accent", width=1.2)
    for x in (-1, 1):
        c.point((x, 1), color="accent")
        c.point((x, 0), color="accent", hollow=True)
    d.axes(-3, 3, -0.6, 2.2, xlabel=r"\xi", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0, 1, 2], over=0.18,
           origin=(-3, -0.6))
    d.construction((-3, 0), (3, 0))
    for k in range(3):
        for s in (-1, 1):
            xs = [s * (k + 0.5 + j / 80) for j in range(41)]
            d.region([(x, min(0.0, box_hat(x))) for x in xs], color="accent")
    d.function(box_hat, -3, 3, n=400)
