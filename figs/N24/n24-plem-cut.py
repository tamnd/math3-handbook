"""N24, Chapter 6, fig:plem-cut. The argument of (z - 1)/(z + 1) on a line that crosses the segment from -1 to 1.

The line is z = 0.5 + iy with y from -2 to 2. The program checks the jump by 2 pi at y = 0 and compares the argument
with the imaginary part of the integral of 1/(tau - z) over the segment, computed with the midpoint rule.
"""

import cmath
import math

from mhb.figlib import FULL, figure

X = 0.5


def angle(y):
    z = complex(X, y)
    return cmath.phase((z - 1) / (z + 1))


def integral(y, n=4000):
    z = complex(X, y)
    return sum(2 / n / (-1 + (2 * i + 1) / n - z) for i in range(n))


for _y in (-1.7, -0.4, 0.3, 1.1):
    assert abs(integral(_y).imag - angle(_y)) < 1e-4
assert abs(angle(1e-9) - angle(-1e-9) - 2 * math.pi) < 1e-7

ALT = ("Two pictures. The left one is a graph over y from minus 2 to 2. It falls from about minus 0.9 to minus pi as y comes "
       "to 0 from below, jumps to pi, and falls to about 0.9. The right one shows the segment from minus 1 to 1, a point z "
       "above it, and the angle at z between the lines to the two ends.")


@figure("n24-plem-cut", size=(FULL * 0.72, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def cut(left, right):
    left.axes(-2, 2.4, -math.pi, math.pi, xlabel="y", ylabel="", xticks=[-2, 2], yticks=[-math.pi, math.pi],
              yticklabels=[r"-\pi", r"\pi"], over=0.3, zero="")
    left.function(angle, 1e-6, 2, n=200, color="series1", width=1.3)
    left.function(angle, -2, -1e-6, n=200, color="series1", width=1.3)
    right.aspect = "equal"
    right.view(-1.45, 1.45, -0.75, 1.55)
    z = (X, 1.0)
    right.segment((-1, 0), (1, 0), color="ink", width=1.5)
    right.points([(-1, 0), (1, 0)], color="ink", r=1.6)
    right.segment(z, (-1, 0), color="muted", width=0.7)
    right.segment(z, (1, 0), color="muted", width=0.7)
    right.angle(z, (-1, 0), (1, 0), r=13, color="series1", width=1.0)
    right.point(z, color="ink", r=1.8)
    right.label(z, "z", pos="above", gap=4)
    right.label((-1, 0), "-1", pos="below", size="footnotesize", gap=4)
    right.label((1, 0), "1", pos="below", size="footnotesize", gap=4)
