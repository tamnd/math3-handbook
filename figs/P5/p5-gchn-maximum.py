"""P5, Chapter 10, fig:gchn-maximum. The proof that the normal law has the largest entropy, in one picture.

Left: the uniform density f on [-sqrt 3, sqrt 3] and the standard normal density g. Right: -log f and the parabola
-log g. The program checks the means 1.792 of -log f under f, and 2.047 of the parabola under f and under g.
"""

import math

from mhb.figlib import FULL, figure

S3 = math.sqrt(3)
F = 1 / (2 * S3)


def g(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def parabola(x):
    return 0.5 * math.log2(2 * math.pi) + x * x / 2 * math.log2(math.e)


STEP = 0.0005
GRID = [(i + 0.5) * STEP for i in range(-20000, 20000)]
assert abs(-math.log2(F) - 1.792) < 6e-4
assert abs(sum(parabola(x) * F for x in GRID if abs(x) < S3) * STEP - 2.047) < 1e-3
assert abs(sum(parabola(x) * g(x) for x in GRID) * STEP - 2.047) < 1e-3

ALT = ("Two panels with the horizontal axis from -3 to 3. Left: a box f of the height 0.29 between -1.73 and 1.73, and a "
       "bell curve g with the height 0.40 at 0 that is lower than the box from about 0.8 to 1.73 on each side. Right: "
       "a flat segment at the height 1.79 between -1.73 and 1.73, marked -log f, and a parabola marked -log g with its "
       "lowest point 1.33 at 0. The parabola crosses the segment near -0.8 and 0.8.")


@figure("p5-gchn-maximum", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def maximum(a, b):
    xs = [i / 40 for i in range(-120, 121)]
    a.axes(-3, 3, 0, 4.2, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[1, 2, 3, 4],
           yticklabels=["0.1", "0.2", "0.3", "0.4"], origin=(-3, 0), over=0.3, zero="")
    b.axes(-3, 3, 0, 6, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[2, 4, 6], origin=(-3, 0), over=0.3, zero="")
    a.polyline([(-S3, 0), (-S3, 10 * F), (S3, 10 * F), (S3, 0)], color="ink", width=1.1)
    a.curve([(x, 10 * g(x)) for x in xs], color="accent")
    a.label((S3, 2.5), "f", pos="right", gap=4)
    a.label((0.45, 10 * g(0.45)), "g", pos="above right", color="accent", gap=2)
    b.polyline([(-S3, -math.log2(F)), (S3, -math.log2(F))], color="ink", width=1.3)
    b.curve([(x, parabola(x)) for x in xs if parabola(x) <= 6.2], color="accent")
    b.label((S3, -math.log2(F)), r"-\log f", pos="right", gap=3)
    b.label((2.2, parabola(2.2)), r"-\log g", pos="left", color="accent", gap=5)
