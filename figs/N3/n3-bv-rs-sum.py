"""N3, Chapter 12, fig:bv-rs-sum.

A Riemann-Stieltjes sum of f(x) = 1 + x^2/4 with the integrator alpha(x) = floor(x) on [0, 3.5], for the partition
of mesh 0.25 with midpoint tags. (a) The graph of f, the tags on the axis, and the three pieces [0.75, 1], [1.75, 2],
[2.75, 3] where alpha changes, each with a bar of height f at its tag. (b) The integrator, with filled dots at the
values and hollow dots at the left limits. The sum is f(0.875) + f(1.875) + f(2.875) = 6.1367, and the integral is
f(1) + f(2) + f(3) = 6.5.

The method: the program forms the sum over all 14 pieces with the increments of floor(x) and checks that only the
three named pieces count.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 1 + x * x / 4


H = 0.25
XS = [H * i for i in range(15)]
TAGS = [(XS[i] + XS[i + 1]) / 2 for i in range(14)]
DA = [math.floor(XS[i + 1]) - math.floor(XS[i]) for i in range(14)]
LIVE = [i for i in range(14) if DA[i] != 0]
assert [XS[i] for i in LIVE] == [0.75, 1.75, 2.75]
S = sum(f(TAGS[i]) * DA[i] for i in range(14))
assert round(S, 4) == 6.1367 and f(1) + f(2) + f(3) == 6.5
ALT = ("Two panels. Left: the parabola y = 1 + x^2/4 on [0, 3.5] with small marks at the 14 midpoints on the axis "
       "and three shaded bars on the pieces ending at 1, 2 and 3, each as high as the curve at its midpoint. Right: "
       "the step graph of floor(x) on [0, 3.5] with jumps of 1 at 1, 2 and 3.")


@figure("n3-bv-rs-sum", size=(FULL * 0.9, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def rs_sum(a, b):
    a.axes(0, 3.7, 0, 4.4, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3, 4])
    for i in LIVE:
        lo, hi, y = XS[i], XS[i + 1], f(TAGS[i])
        a.region([(lo, 0), (hi, 0), (hi, y), (lo, y)], color="series1", edge="series1", width=0.5)
    a.function(f, 0, 3.5, n=120, color="series1", width=1.2)
    for t in TAGS:
        a.point((t, 0), r=0.9, color="muted")
    for i in LIVE:
        a.point((TAGS[i], f(TAGS[i])), r=1.3, color="series1")
    a.label((3.5, f(3.5)), r"f", pos="right", size="footnotesize", color="series1")
    b.axes(0, 3.7, 0, 3.6, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3])
    for k in range(4):
        b.segment((k, k), (min(k + 1, 3.5), k), color="series2", width=1.2)
        b.point((k, k), r=1.3, color="series2")
        if k > 0:
            b.point((k, k - 1), r=1.3, hollow=True, color="series2")
    b.label((3.5, 3), r"\alpha", pos="right", size="footnotesize", color="series2")
