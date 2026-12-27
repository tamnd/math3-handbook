"""N23, Chapter 12, fig:chba-kolmogorov. The criterion of Kolmogorov for exp(x) and lines on [-1, 1].

Left: the error of the chord, which is extreme at one point only. Right: the error of the best line, with three extreme points. The
program checks the extreme point ln(sinh 1), the two largest errors and the signs of the dashed functions.
"""

import math

from mhb.figlib import FULL, figure

S = math.sinh(1)
T = math.log(S)
LOW = S - (math.cosh(1) + T * S)
A = math.cosh(1) + LOW / 2


def chord(x):
    return math.exp(x) - math.cosh(1) - S * x


def best(x):
    return math.exp(x) - A - S * x


def q(x):
    return -0.13 * (x + 0.45)


assert abs(T - 0.1614) < 1e-4 and abs(chord(T) + 0.5576) < 1e-4 and abs(A - 1.264279) < 1e-6
assert max(abs(chord(-1 + k / 1000)) for k in range(2001)) <= -chord(T) + 1e-9
assert abs(best(-1) - 0.278802) < 1e-6 and abs(best(1) - 0.278802) < 1e-6 and abs(best(T) + 0.278802) < 1e-6
assert q(-1) > 0 and q(T) < 0 and q(1) < 0

ALT = ("Left: a solid curve that hangs from 0 at x = minus 1 to 0 at x = 1, with its lowest point, a dot, at about minus 0.56 "
       "near x = 0.16. A dashed level line lies at minus 1. Right: a solid curve of the same form between two level lines, with dots "
       "on the upper line at both ends and on the lower line near x = 0.16. A dashed line falls from above the axis at the left "
       "end to below the axis at the middle dot and at the right end.")


@figure("n23-chba-kolmogorov", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def kolmogorov(left, right):
    left.axes(-1.08, 1.02, -1.1, 0.1, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-1, -0.5, 0],
           over=0.08, zero="", origin=(-1.08, -1.1))
    left.segment((-1.08, 0), (1.02, 0), color="muted", width=0.4)
    left.segment((-1, -1), (1, -1), color="series2", width=1.0, dash="dashed")
    left.function(chord, -1, 1, n=200, color="series1", width=1.3)
    left.point((T, chord(T)), color="series1", r=1.9)
    right.axes(-1.08, 1.02, -0.33, 0.33, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-0.2, 0, 0.2],
           over=0.04, zero="", origin=(-1.08, -0.33))
    right.segment((-1.08, 0), (1.02, 0), color="muted", width=0.4)
    for s in (-1, 1):
        right.segment((-1, s * 0.278802), (1, s * 0.278802), color="muted", width=0.4)
    right.segment((-1, q(-1)), (1, q(1)), color="series2", width=1.0, dash="dashed")
    right.function(best, -1, 1, n=200, color="series1", width=1.3)
    for x in (-1, T, 1):
        right.point((x, best(x)), color="series1", r=1.9)
