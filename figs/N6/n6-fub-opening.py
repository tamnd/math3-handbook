"""N6, Chapter 7, fig:fub-opening. The area of a set from the lengths of its vertical sections.

The set E is the disc of radius 1 about the origin minus the open disc of radius 0.7 about (0.25, 0), a disc with an off-centre hole.
Its vertical section E_x at x is one interval for |x - 0.25| >= 0.7 and two intervals for -0.45 < x < 0.95. Left: E with the
sections at x = -0.7 and x = 0.4 drawn thick. Right: the graph of x -> m(E_x) on [-1, 1]. The shaded area under it
is the area of E, pi (1 - 0.49) = 0.51 pi, about 1.602.

The program computes m(E_x) in closed form, checks it against a count on a grid of 4000 points, and checks that its
integral is 0.51 pi to three decimals.
"""

import math

from mhb.figlib import FULL, figure

R, r, c = 1.0, 0.7, 0.25


def length(x):
    big = 2 * math.sqrt(max(0.0, R * R - x * x))
    small = 2 * math.sqrt(max(0.0, r * r - (x - c) ** 2))
    return big - small


def pieces(x):
    h = math.sqrt(max(0.0, R * R - x * x))
    if abs(x - c) >= r:
        return [(-h, h)]
    k = math.sqrt(r * r - (x - c) ** 2)
    return [(-h, -k), (k, h)]


N = 4000
for x in (-0.7, 0.0, 0.4, 0.9):
    count = sum(1 for j in range(N) if (lambda y: y * y + x * x <= 1 and (x - c) ** 2 + y * y >= r * r)(
        -1 + 2 * (j + 0.5) / N)) * 2 / N
    assert abs(count - length(x)) < 2e-3, (x, count)
M = 20000
area = sum(length(-1 + 2 * (i + 0.5) / M) for i in range(M)) * 2 / M
assert abs(area - 0.51 * math.pi) < 1e-3, area
assert len(pieces(-0.7)) == 1 and len(pieces(0.4)) == 2

ALT = ("Two panels. Left: a disc with an off-centre hole: the unit disc with a smaller disc cut out to the right of its centre. Two vertical "
       "segments cross it: on the left one segment from bottom to top, on the right two segments, above and below "
       "the hole. Right: the graph of the length of the vertical section against x, a hump that rises to about 1.8 at "
       "x = -0.45 and then dips, with the area under it shaded.")


@figure("n6-fub-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", ratios=(1.0, 1.4), alt=ALT)
def opening(a, b):
    a.aspect = "equal"
    ts = [2 * math.pi * k / 240 for k in range(241)]
    outer = [(math.cos(t), math.sin(t)) for t in ts]
    hole = [(c + r * math.cos(t), r * math.sin(t)) for t in ts]
    a.region(outer, color="accent", k=0.8)
    a.region(hole, color="white", k=0.0)
    a.path(outer, color="ink", width=0.6)
    a.path(hole, color="ink", width=0.6)
    for x in (-0.7, 0.4):
        for lo, hi in pieces(x):
            a.segment((x, lo), (x, hi), color="accent", width=2.0)
        a.helper((x, -1.15), (x, pieces(x)[0][0]))
        a.label((x, -1.15), "x" if x > 0 else "x'", pos="below", size="footnotesize")
    a.label((0.4, -0.83), "E_x", pos="left", size="small")
    a.caption = r"$E$ and two sections"
    xs = [-1 + 2 * i / 400 for i in range(401)]
    b.axes(-1.05, 1.1, 0, 2.1, xlabel="x", ylabel="", xticks=[-1, -0.7, 0.4, 1],
           xticklabels=["-1", "x'", "x", "1"], yticks=[1, 2], over=0.12, origin=(-1.05, 0), zero="")
    b.region([(-1, 0)] + [(x, length(x)) for x in xs] + [(1, 0)], color="accent", k=0.8)
    b.function(length, -1, 1, n=400, color="accent", width=1.1)
    for x in (-0.7, 0.4):
        b.helper((x, 0), (x, length(x)))
        b.point((x, length(x)), r=1.4)
    b.caption = r"$x \mapsto m(E_x)$"
