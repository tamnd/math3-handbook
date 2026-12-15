"""N3, Chapter 10, fig:asc-integral-operator.

The integral operator T f(x) = int_0^1 k(x, y) f(y) dy with the kernel k(x, y) = min(x, y) - x y on [0, 1]^2. The
function u = T f solves -u'' = f with u(0) = u(1) = 0. (a) The square waves s_n(y) = sign sin(n pi y) for n = 2
and 5. They lie in the unit ball of C[0, 1] only after rounding the jumps, but the picture is the same. Any two
square waves differ by 2 somewhere, so no subsequence converges uniformly. (b) Their images T s_1, T s_2, T s_5,
with s_1 = 1. The images are smooth, and their maxima 1/8, 1/32 and 1/200 tend to 0.

The method: the program computes T s_n by the midpoint rule with 4000 points, checks T s_1 = x(1 - x)/2, checks
the maxima |T s_n| against 1/(8 n^2), and checks that s_2 and s_5 differ by 2 at y = 0.3.
"""

import math

from mhb.figlib import FULL, figure

N = 4000
YS = [(i + 0.5) / N for i in range(N)]
XS = [j / 200 for j in range(201)]


def square(n):
    return lambda y: 1.0 if math.sin(n * math.pi * y) >= 0 else -1.0


def T(s, x):
    return sum((min(x, y) - x * y) * s(y) for y in YS) / N


IMG = {n: [(x, T(square(n), x)) for x in XS] for n in (1, 2, 5)}
assert all(abs(v - x * (1 - x) / 2) < 1e-6 for x, v in IMG[1])
for n in (1, 2, 5):
    assert abs(max(abs(v) for _, v in IMG[n]) - 1 / (8 * n * n)) < 2e-4
assert square(2)(0.3) - square(5)(0.3) == 2


def steps(n):
    pts = []
    for i in range(n):
        v = 1 if i % 2 == 0 else -1
        pts += [(i / n, v), ((i + 1) / n, v)]
    return pts


ALT = ("Two panels. Left: two square waves between -1 and 1 on the interval from 0 to 1, one with 2 pieces and one "
       "with 5 pieces, the second dashed. Right: three smooth curves on the same interval, at a scale of one eighth: "
       "a parabola of height 1/8, a wave with one hump up and one down of height 1/32, and a small wave with five "
       "humps.")


@figure("n3-asc-integral-operator", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def operator(a, b):
    a.view(-0.12, 1.25, -1.35, 1.4)
    a.axes(0, 1.1, -1.15, 1.15, xlabel="y", ylabel="", xticks=[1], yticks=[-1, 1], over=0.06)
    a.polyline(steps(2), color="series2", width=0.8)
    a.polyline(steps(5), color="series3", width=0.8, dash="dashed")
    a.caption = "$s_2$ and $s_5$"
    b.view(-0.12, 1.25, -0.06, 0.15)
    b.axes(0, 1.1, -0.04, 0.135, xlabel="x", ylabel="", xticks=[1], yticks=[0.125], yticklabels=["1/8"],
           over=0.06)
    for n, col in ((1, "series1"), (2, "series2"), (5, "series3")):
        b.curve(IMG[n], color=col, width=0.8)
    b.label((0.5, 0.125), "T s_1", pos="above", size="scriptsize", color="series1")
    b.caption = "$T s_1$, $T s_2$ and $T s_5$"
