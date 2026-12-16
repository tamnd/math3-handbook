"""G1, Chapter 9, fig:tych-tube. The tube lemma, and why it does not reach an infinite product.

(a) X x Y as a rectangle [0,4] x [0,2], with the slice {x} x Y at x = 2. An open set N about the slice is drawn as a
wavy region, and the tube W x Y with W = (1.55, 2.45) lies inside it. The program checks with a point-in-polygon test
that the tube lies in N on a grid of points. (b) The cube [0,1]^N as [0,1] x Y, where Y is the product of the
coordinates n >= 1. Y is drawn as a small row of intervals of the same kind as the whole cube, with a question
mark: the tube lemma needs Y to be compact, and that is the statement to prove.
"""

import math

from mhb.figlib import FULL, figure


def wave(t):
    return 0.62 + 0.12 * math.sin(3.2 * t) + 0.06 * math.cos(5.0 * t)


YS = [2.0 * k / 40 for k in range(41)]
N_SET = [(2.0 + wave(y), y) for y in YS] + [(2.0 - wave(y + 0.7), y) for y in reversed(YS)]
W = (1.55, 2.45)


def in_poly(p, poly):
    x, y = p
    s = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            s = not s
    return s


for i in range(11):
    for k in range(1, 40):
        p = (W[0] + (W[1] - W[0]) * i / 10, 2.0 * k / 40)
        assert in_poly(p, N_SET)
assert min(wave(y) for y in YS) > 0.45 and min(wave(y + 0.7) for y in YS) > 0.45
ALT = ("Two panels. (a) A rectangle X times Y with a vertical line, the slice x times Y. A wavy coloured region "
       "around the line is an open set N, and a narrower vertical strip W times Y inside it is the tube. (b) A square "
       "labelled 0 to 1 below and Y at the left, for the cube as the interval times Y. To the right, Y is drawn as a "
       "row of small vertical intervals with dots, a cube of the same kind, with the word compact and a question "
       "mark.")


@figure("g1-tych-tube", size=(FULL, 2.0), panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def tube(a, b):
    a.view(-0.5, 4.4, -0.45, 2.35)
    a.region(N_SET, color="accent", k=0.8, edge="accent", width=0.6)
    a.region([(W[0], 0), (W[1], 0), (W[1], 2), (W[0], 2)], color="accent", k=0.45, edge="accent", width=0.6)
    a.polygon([(0, 0), (4, 0), (4, 2), (0, 2)], color="ink", width=0.7)
    a.segment((2, 0), (2, 2), color="ink", width=1.1)
    a.point((2, 0), r=1.1)
    a.label((2, 0), "x", pos="below", size="scriptsize", gap=3)
    a.label(((W[0] + W[1]) / 2, 2), r"W \times Y", pos="above", size="scriptsize", gap=2)
    a.label((2.0 + wave(0.25), 0.25), "N", pos="right", size="scriptsize", gap=3)
    a.label((4, 0), "X", pos="below", size="scriptsize", gap=3)
    a.label((0, 1), "Y", pos="left", size="scriptsize", gap=3)
    b.view(-0.5, 4.3, -0.45, 2.35)
    b.polygon([(0, 0), (2, 0), (2, 2), (0, 2)], color="ink", width=0.7)
    b.label((0, 0), "0", pos="below", size="scriptsize", gap=3)
    b.label((2, 0), "1", pos="below", size="scriptsize", gap=3)
    b.label((0, 1), "Y", pos="left", size="scriptsize", gap=3)
    for k in range(5):
        x = 2.6 + 0.25 * k
        b.segment((x, 0.55), (x, 1.45), color="ink", width=0.6)
    for x in (3.9, 4.0, 4.1):
        b.point((x, 1.0), r=0.6, color="muted")
    b.label((3.1, 1.45), "Y", pos="above", size="scriptsize", gap=3)
    b.text((3.3, 0.5), "compact?", pos="below", size="scriptsize")
