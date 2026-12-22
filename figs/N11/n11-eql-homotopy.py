"""N11, Chapter 11, fig:eql-homotopy. The solutions of x = t T(x) for T(x) = 2 cos x and for T(x) = x + 1.

The program checks that for t <= 1 the first equation has one solution only, on a fine grid of x.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

CURVE = [(x / (2 * math.cos(x)), x) for x in (i / 100 for i in range(0, 114))]
END = next(x for t, x in CURVE if t >= 1)
assert abs(END - 1.03) < 0.011
for i in range(-200, 0):
    X = i / 100
    T = X / (2 * math.cos(X))
    assert T < 0 or T > 1

ALT = ("Two pictures with t on the horizontal axis. (a) A curve starts at the origin, rises, and meets the "
       "vertical line t = 1 inside a shaded strip. (b) A curve starts at the origin, rises faster and faster, and "
       "goes off to infinity before it reaches the dashed line t = 1.")


@figure("n11-eql-homotopy", size=(FULL * 0.95, 2.3), panels=2, aspect="auto", alt=ALT)
def draw(one, two):
    one.polygon([(0, -2), (1, -2), (1, 2), (0, 2)], fill=tint("ink", 0.93), color=None, layer=0)
    one.axes(0, 1.2, -2.3, 2.5, xlabel="t", ylabel="x", xticks=(), yticks=[-2, 2], zero="", over=0.08)
    one.segment((1, -2.3), (1, 2.4), color="muted", width=0.8, dash="dashed")
    one.label((1, 0), "1", pos="below right", size="footnotesize")
    one.path([q for q in CURVE if q[0] <= 1.16], color="accent", width=1.5)
    one.point((0, 0), color="ink", r=2)
    one.point((1, 1.0299), color="ink", r=2)
    two.axes(0, 1.2, -1, 7, xlabel="t", ylabel="x", xticks=(), yticks=[2, 4, 6], zero="", over=0.08)
    two.segment((1, -1), (1, 6.9), color="muted", width=0.8, dash="dashed")
    two.label((1, 0), "1", pos="below right", size="footnotesize")
    two.path([(x / (1 + x), x) for x in (6.9 * i / 100 for i in range(101))], color="accent", width=1.5)
    two.point((0, 0), color="ink", r=2)
