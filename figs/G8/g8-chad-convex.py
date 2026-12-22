"""G8, Chapter 8, fig:chad-convex.

Two geodesics of unit speed that start at the ends of a segment of length 1: c0 turns 65 degrees away from the segment,
and c1 turns 100 degrees away from it. (a) The geodesics in the disc for -2 <= s <= 2 with the segments between c0(s)
and c1(s) at the times -2, -1, 0, 1, 2. (b) The distance d(c0(s), c1(s)) in the hyperbolic plane (solid) and in the
plane (dashed) for the same start.

The program checks that the second differences of both functions are positive, and prints the values at the five times.
"""

import cmath
import math

from g8chadkit import Disc, dist, move
from g8rcurkit import Plot
from mhb.figlib import FULL, figure

A0, A1 = math.radians(25), math.radians(-10)
P0, P1 = -1j * math.tanh(0.25), 1j * math.tanh(0.25)
assert abs(dist(P0, P1) - 1) < 1e-12


def c(p, a, s):
    return move(p, cmath.rect(math.tanh(s / 2), a))


def hyp(s):
    return dist(c(P0, A0, s), c(P1, A1, s))


def flat(s):
    return abs(1j + s * (cmath.rect(1, A1) - cmath.rect(1, A0)))


for f in (hyp, flat):
    for k in range(-29, 30):
        assert f(k / 10 + 0.1) + f(k / 10 - 0.1) - 2 * f(k / 10) > 0
print({s: (round(hyp(s), 4), round(flat(s), 4)) for s in (-2, -1, 0, 1, 2, 3)})
ALT = ("On the left a disc with two geodesics that come closer to each other from left to right and then separate, with five "
       "segments between them. On the right two curves that bend up. The solid one is steeper at both ends.")


@figure("g8-chad-convex", size=(FULL, 2.45), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def picture(a, b):
    d = Disc(a)
    for s in (-2, -1, 0, 1, 2):
        d.seg(c(P0, A0, s), c(P1, A1, s), color="muted", width=0.8)
    for p, t, col in ((P0, A0, "series1"), (P1, A1, "series2")):
        d.line(p, c(p, t, 1), color=col, width=1.2)
        for s in (-2, -1, 0, 1, 2):
            d.dot(c(p, t, s), r=1.2)
    d.label(c(P0, A0, -1), "c_0(-1)", pos="below")
    d.label(c(P1, A1, -1), "c_1(-1)", pos="above")
    p = Plot(b, (-3, 3.2), (0, 5.4), xlabel="s", ylabel="d", xticks=[(-2, "-2"), (2, "2")], yticks=[(1, "1"), (3, "3"), (5, "5")],
             W=3.2, H=2.3, origin=(0, 0))
    p.f(hyp, -3, 3, color="series3", width=1.3)
    p.f(flat, -3, 3, color="ink", width=1.1, dash="dashed")
    p.label((3, hyp(3)), r"\mathbb{H}^2", pos="right")
    p.label((3, flat(3)), r"\mathbb{R}^2", pos="right")
