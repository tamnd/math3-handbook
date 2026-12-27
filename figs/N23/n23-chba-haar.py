"""N23, Chapter 12, fig:chba-haar. Two spaces in which a function has more than one best approximation.

Left: the constant 1 and the multiples of x on [0, 1]. Right: f = sin(pi x)(1 - |cos(pi x)|) and the span of 1 and cos(pi x). The
program checks on a grid that |1 - lambda x| <= 1 for 0 <= lambda <= 2 and that |f - c cos(pi x)| <= 1 for |c| <= 1.
"""

import math

from mhb.figlib import FULL, figure

LAMBDAS = [0.5, 1, 1.5, 2]


def f(x):
    return math.sin(math.pi * x) * (1 - abs(math.cos(math.pi * x)))


for _k in range(1001):
    assert all(abs(1 - a * _k / 1000) <= 1 for a in LAMBDAS)
    _x = -1 + _k / 500
    assert all(abs(f(_x) - c / 10 * math.cos(math.pi * _x)) <= 1 + 1e-12 for c in range(-10, 11))
assert abs(f(0.5) - 1) < 1e-12 and abs(f(-0.5) + 1) < 1e-12

ALT = ("Left: a level solid line at height 1 over x from 0 to 1 and four dashed lines from the origin, which end at the heights 0.5, "
       "1, 1.5 and 2. Right: a solid curve over x from minus 1 to 1 with a sharp valley of depth minus 1 at minus one half and a "
       "sharp peak of height 1 at one half, both marked with a dot. It is flat near 0. Two dashed cosine curves with opposite signs "
       "cross the axis at minus one half and one half.")


@figure("n23-chba-haar", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def haar(left, right):
    left.axes(0, 1.02, 0, 2.05, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1, 1.5, 2], over=0.06, zero="", origin=(0, 0))
    for a in LAMBDAS:
        left.segment((0, 0), (1, a), color="series2", width=0.8, dash="dashed")
    left.segment((0, 1), (1, 1), color="series1", width=1.3)
    right.axes(-1.08, 1.02, -1.1, 1.1, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-1, 0, 1],
           over=0.1, zero="", origin=(-1.08, -1.1))
    right.segment((-1.08, 0), (1.02, 0), color="muted", width=0.4)
    for s in (-1, 1):
        right.function(lambda x, s=s: s * math.cos(math.pi * x), -1, 1, n=200, color="series2", width=0.8, dash="dashed")
    right.function(f, -1, 1, n=400, color="series1", width=1.3)
    for x in (-0.5, 0.5):
        right.point((x, f(x)), color="series1", r=1.9)
